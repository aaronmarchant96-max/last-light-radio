"""Public water news, triggered only by the current load."""
import time
import wave


def read(path, clock):
    try:
        if not 0 <= time.time()-path.stat().st_mtime <= 3:
            return
        token, a, b, day = path.read_text().split()
        if (len(token)==7 and token.isdecimal() and a in ('0','1') and b in ('0','1')
                and abs(float(day)*24-clock)<.05):
            return token, a=='1', b=='1'
    except (ValueError, OSError):
        return


class News:
    def __init__(self, clips, bank, game):
        self.game = game
        self.start = None
        self.bootstrap = bank/'current-load.txt'
        for n, title in enumerate(('Project Purity', 'Water caravans')):
            path = bank/f'{n}.wav'
            with wave.open(str(path)) as audio:
                length = audio.getnframes()/audio.getframerate()
            clips[f'purity-{n}'] = dict(key='0',kind='purity',source=str(path),
                title='Kit and Ruby - '+title,start=0.,length=length,needs={},
                days='once',lo=6,hi=24)

    def signal(self, clock):
        load = read(self.game/'LastLightFrank.txt', clock)
        if not load:
            return
        path = self.game/'LastLightPurity.txt'
        if path.exists():
            row = read(path, clock)
            if row and row[0]==load[0]:
                return row
        else:
            try:
                token, day = self.bootstrap.read_text().split()
                if token==load[0] and clock>=float(day)*24:
                    return token, True, True
            except (ValueError,OSError):
                pass

    def poll(self,s,clips,clock,player,active,tuned):
        row = self.signal(clock)
        i = s['now']
        if i in ('purity-0','purity-1'):
            if (not row or row[0]!=s.get('news_load') or not row[1]
                    or (i=='purity-1' and not row[2]) or not tuned):
                s.update(now=None,turn=1)
                self.start=None
                return
            if player and active==s['serial'] and player.poll() is None:
                if self.start is None or self.start[0]!=active:
                    self.start=active,time.monotonic()
                if (s['offset']>=clips[i]['length']-1 and
                        time.monotonic()-self.start[1]>=clips[i]['length']-1.5):
                    s.setdefault('news_heard',{})[i]=s['count']
            return
        self.start=None
        if row and tuned and row[1] and clock%24>=6:
            heard=s.get('news_heard',{})
            if 'purity-0' not in heard:
                return 'purity-0',row[0]
            if row[2] and 'purity-1' not in heard and s['count']>=heard['purity-0']+3:
                return 'purity-1',row[0]
