"""Last Light station process. Uses the installed game's existing clock bridge."""
import argparse
import hashlib
import json
import logging
from logging.handlers import RotatingFileHandler
import math
import os
from pathlib import Path
import sys
import time

import artist_radio
import frank_radio
import purity_radio
import rotation as rules
from playback import ROOT, Audio, catalogue


def process_alive(pid):
    if pid is None:
        return lambda: True
    if os.name!='nt':
        return lambda: Path('/proc',str(pid)).exists()
    import ctypes as c
    api=c.WinDLL('kernel32',use_last_error=True)
    api.OpenProcess.restype=c.c_void_p
    handle=api.OpenProcess(0x100000,0,pid)
    if not handle:
        raise c.WinError(c.get_last_error())
    # One SYNCHRONIZE handle, kept until this process exits, even if the PID is reused.
    return lambda: api.WaitForSingleObject(c.c_void_p(handle),0)==258


def claim(directory):
    stream=(directory/'running.lock').open('a+b')
    stream.seek(0)
    try:
        if os.name=='nt':
            import msvcrt
            msvcrt.locking(stream.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl
            fcntl.flock(stream,fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        stream.close()
        return None
    return stream


def read_clock(path,now):
    try:
        if not -1<=now-path.stat().st_mtime<5:
            return None
        key,h,d,r,*pos=path.read_text(encoding='ascii').split()
        hour,day,scale=map(float,(h,d,r))
        if not (0<=hour<=24 and 0<=day<1e7 and 0<scale<=10000):
            return None
        clock=math.floor(day)*24+hour
        if key in ('0','1','off') and not pos:
            return key!='off',clock,scale,float(key!='off')
        if key=='dock' and len(pos)==3:
            # Mercer Landing table radio, in island world units.
            distance=math.dist((1310,2009,293.84),tuple(map(float,pos)))
            if math.isfinite(distance):
                t=max(0,min(1,(820-distance)/690))
                return False,clock,scale,.68*t*t*(3-2*t)
    except (ValueError,OSError):
        pass
    return None


def save(state,path):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state,allow_nan=False),encoding='utf-8')
    tmp.replace(path)


def restore(path,clips):
    try:
        s=json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(s,dict) or s.get('version')!=2:
            raise ValueError('State version')
        for k,v in rules.initial().items():
            if k in ('clock','now','offset','seconds'):continue
            if type(s[k])!=type(v):raise ValueError(k)
        if not all(math.isfinite(s[k]) and s[k]>=0 for k in ('seconds','offset')):
            raise ValueError('Time')
        if s['clock'] is not None and not math.isfinite(s['clock']):
            raise ValueError('Clock')
        for k in ('artist_listening','talk_start'):
            s.pop(k,None)
        key=s['now']
        if key not in clips or key.startswith(('frank-','purity-')):
            s.update(now=None,offset=0)
        elif s['offset']>=rules.current(s,clips)['length']:
            raise ValueError('Offset')
        return s
    except FileNotFoundError:
        pass
    except (ValueError,TypeError,KeyError):
        logging.warning('Invalid rotation. Retaining a copy and starting fresh.')
        path.replace(path.with_suffix('.invalid'))
    return rules.initial()


def settings(path):
    defaults={'volume':45}
    try:
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        if type(data['volume']) in (float,int) and 0<=data['volume']<=100:
            return data['volume']/100
    except FileNotFoundError:
        save(defaults,path)
    except (TypeError,KeyError,ValueError):
        logging.warning('Ignoring invalid volume')
    return .45


class Station:
    def __init__(self,game,directory,clips,audio):
        self.game,self.directory,self.clips,self.audio=game,directory,clips,audio
        self.history=directory/'rotation.json'
        self.state=restore(self.history,clips)
        self.listener=frank_radio.Listener(game)
        self.water=purity_radio.News(game)
        self.active=self.last=self.previous=None
        self.written=self.checked=self.travel_until=self.ticks=0
        self.travel_stamp=time.time_ns()
        self.context={}
        self.volume=settings(directory/'settings.json')
        self.retry_at=0
        self.route=None


    def silence(self):
        self.audio.stop()
        self.active=None
        self.state.pop('artist_listening',None)
        self.state.pop('talk_start',None)

    def close(self):
        self.silence()
        self.audio.close()
        save(self.state,self.history)

    def tick(self,now,wall):
        s=self.state
        try:
            stamp=(self.game/'LastLightPortableTravel.txt').stat().st_mtime_ns
            if stamp>self.travel_stamp:
                self.travel_stamp=stamp
                self.travel_until=now+120
                self.ticks=0
        except FileNotFoundError:
            pass
        sample=read_clock(self.game/'LastLightPortableState.txt',wall)
        if sample is None:
            if self.last is None:return
            if now<self.travel_until:
                personal=self.route=="pipboy"
                sample=(personal,self.previous,self.scale,float(personal))
            elif now-self.last<.35:
                return  # tolerate a partially written heartbeat
            else:
                logging.info('Heartbeat idle')
                self.silence()
                self.last=self.previous=self.route=None
                self.checked=0
                save(s,self.history)
                return
        tuned,clock,self.scale,gain=sample
        route='pipboy' if tuned else 'dock' if gain else None
        if route!=self.route:
            logging.info('Output %s at %.2f',route,gain)
            self.route=route
        elapsed=0 if self.last is None else now-self.last
        self.last=now
        jumped=False
        before=s['serial']
        prev=self.previous if self.previous is not None else s['clock']
        if prev is not None:
            delta=(clock-prev)*3600/self.scale
            if delta>6 and now<self.travel_until:
                self.travel_until=0
            elif abs(delta)>6:
                jumped=True
                if self.clips.get(s['now'],{}).get('kind')!='serial':s['now']=None
                self.checked=0
                elapsed=0
            elif now<self.travel_until and delta:
                self.ticks+=1
                if self.ticks>=3:self.travel_until=0
        self.previous=clock
        if not self.checked or now-self.checked>=2:
            try:
                data=json.loads((self.directory/'editor.json').read_text(encoding='utf-8'))
                if not isinstance(data,dict) or not all(type(data.get(k)) in (float,int) and
                         math.isfinite(data[k]) for k in ('from_hour','until_hour')):
                    data={}
            except (OSError,ValueError):
                data={}
            self.context=data
            self.context['_western']=artist_radio.western(self.game,clock)
            self.checked=now
        ctx=self.context
        ctx.update(_bruce=rules.bruce_hired(self.game,clock),_clock_jump=jumped,_tuned=tuned)
        player=self.audio if self.active is not None else None
        ctx['_frank_live']=self.listener.poll(s,self.clips,clock,player,self.active,tuned)
        ctx['_water']=self.water.poll(s,self.clips,clock,player,self.active,tuned)
        rules.listened(s,self.clips,tuned,player,self.active)
        artist_radio.listen(s,self.clips,tuned,player,self.active)
        rules.advance(s,self.clips,clock,ctx,elapsed)
        target=s['serial'] if gain else None
        if target!=self.active:
            if self.active is not None:
                self.silence()
                if target is None:logging.info('Tuned out')
            if gain and now>=self.retry_at:
                clip=rules.current(s,self.clips)
                try:
                    self.audio.start(clip,s['offset'],self.volume*gain)
                    self.active=target

                    logging.info('On air %s at %.2f',s['now'],s['offset'])
                except RuntimeError as exc:
                    logging.error('%s',exc)
                    self.retry_at=now+5
                    self.audio.close()
        elif player and player.poll() is not None and rules.current(s,self.clips)['length']-s['offset']>1:
            self.silence()

            self.retry_at=now+2
            logging.warning('Early audio end. Restarting at current offset.')
        elif player:
            player.level(self.volume*gain)
        if before!=s['serial'] or now-self.written>=15:
            save(s,self.history)
            self.written=now


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--game',type=Path,default=ROOT.parent.parent)
    parser.add_argument('--parent',type=int)
    parser.add_argument('--state-dir',type=Path)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    game=args.game.absolute()
    if args.verify:
        catalogue(game,Audio(),True)
        return 0
    base=Path(os.environ.get('LOCALAPPDATA') or os.environ.get('XDG_STATE_HOME') or Path.home()/'.local/state')
    identity=hashlib.sha256(os.path.normcase(str(game)).encode()).hexdigest()[:12]
    folder=args.state_dir or base/'LastLightRadio'/identity
    folder.mkdir(parents=True,exist_ok=True)
    lock=claim(folder)
    if lock is None:return 2
    logging.basicConfig(handlers=[RotatingFileHandler(folder/'radio.log',maxBytes=256000,
                        backupCount=1,encoding='utf-8')],level=logging.INFO,
                        format='%(asctime)s %(levelname)s %(message)s')
    try:
        alive=process_alive(args.parent)
        audio=Audio()
        clips=catalogue(game,audio)
        station=Station(game,folder,clips,audio)
        logging.info('Ready %d blocks. Parent %s',len(clips),args.parent)
        try:
            while alive():
                station.tick(time.monotonic(),time.time())
                time.sleep(.15)
        finally:
            station.close()
            logging.info('Stopped')
    except KeyboardInterrupt:
        pass
    except Exception:
        logging.exception('Station stopped')
        return 1
    finally:
        lock.close()
    return 0


if __name__=='__main__':
    sys.exit(main())
