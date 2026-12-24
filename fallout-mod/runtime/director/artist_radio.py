"""Daytime and overnight artist links. Variants share the original song's rotation history."""
import json
import time

WEST={'drift1','drift2','bruce','buck1'}
AFTER={'drift2':'drift1','nails2':'nails1'}

def register(clips, root):
    for name,(key,lead,length) in json.loads((root/'index.json').read_text()).items():
        path=root/(name+'.flac')
        if not path.is_file():
            raise FileNotFoundError(path)
        clips['artist-'+name]=dict(clips[key],artist=name,record=key,source=str(path),
                                    start=0.,length=length,lead=lead)
        clips["artist-"+name].pop("plain",None)

def western(game,clock):
    path=game/'LastLightYear.txt'
    try:
        year,days=map(float,path.read_text().split())
        return (0<=time.time()-path.stat().st_mtime<5 and abs(days*24-clock)<.05
                and (2281<=year<2400 or 81<=year<100))
    except (OSError,ValueError):
        return False

def pick(s,clips,ids,clock,ctx,rng):
    if not ctx.get('_tuned') or (clock%24>=6 and s.get('artist_skip',0)):
        return None
    heard=s.get('artist_heard',{})
    choices=[]
    for i,c in clips.items():
        name=c.get('artist')
        if not name or c['record'] not in ids:
            continue
        if name.startswith('coffee') and any(
                key.startswith('artist-coffee') and
                (clock-when<30*24 or s['serial']-s['aired'].get(key,-200)<150)
                for key,when in s['last'].items()):
            continue
        if name in WEST and not ctx.get('_western'):
            continue
        if name in AFTER and AFTER[name] not in heard:
            continue
        if clock-s['last'].get(i,-1e9)<10*24 or s['serial']-s['aired'].get(i,-100)<36:
            continue
        choices.append(i)
    if choices:
        rng.shuffle(choices)
        return min(choices,key=lambda i:(clips[i]['artist'] in heard,s['aired'].get(i,-1)))

def listen(s,clips,tuned,player,active):
    c=clips.get(s['now'],{})
    name=c.get('artist')
    if not name or name in s.get('artist_heard',{}):
        return
    if not tuned or not player or active!=s['serial'] or player.poll() is not None:
        s.pop('artist_listening',None)
        return
    if s['offset']<.8:
        s['artist_listening']=active
    if s.get('artist_listening')==active and s['offset']>=c['lead']:
        s.setdefault('artist_heard',{})[name]=s['clock']
        s.pop('artist_listening',None)
