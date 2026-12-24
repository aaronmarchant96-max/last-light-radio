"""From TTW use PYTHONPATH=RadioDominion/LastLight python3 -B check_presentations.py."""
from pathlib import Path
from collections import Counter
from unittest.mock import Mock
import tempfile,subprocess,os
import director as d
c=d.catalogue()
player=Mock(**{'poll.return_value':None})
assert len([v for v in c.values() if 'plain' in v])==12
for i,v in c.items():
 for cut in ('plain','after'):
  if cut not in v: continue
  clip=v[cut]
  assert clip['title']==v['title'] and 'artist' not in v
  s=dict(d.initial(),now=i,cut=cut,offset=clip['length']-.6,serial=5,turn=1)
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/'saved.json'
   d.save(s,p)
   assert d.restore(c,p)==s
  assert d.current(s,c)==clip
  args=d.command(clip,s['offset'])
  assert abs(float(args[args.index('-ss')+1])-clip['start']-s['offset'])<.001
  subprocess.run(args,env=dict(os.environ,SDL_AUDIODRIVER='dummy'),timeout=5,check=True)
  d.advance(s,c,10,{},.55)
  assert s['serial']==5
  d.advance(s,c,10,{},.10)
  assert s['serial']==6 and abs(s['offset']-.05)<.001
print('PASS all 12 no-intro cuts and both closing-only cuts, resume, end and offset')
for i,k in [('couple-2','talk_heard'),('0-ferry','intro_heard')]:
 s=dict(d.initial(),now=i,serial=2)
 for offset,tuned in [(.12,True),(2,False),(c[i]['length']-.2,True)]:
  s['offset']=offset
  d.listened(s,c,tuned,player,2)
 assert k not in s
 for offset in [.1,c[i]['length']-.2]:
  s['offset']=offset
  d.listened(s,c,True,player,2)
 assert list(s[k].values())==[2]
print('PASS uninterrupted vs interrupted listening')
for west,h in [(False,12),(True,12),(False,2)]:
 s=d.initial();s['seed']='show'
 stats=Counter();last={};prev=None
 for n in range(8000):
  clock=h+24*(n//12)
  s['clock']=clock
  d.choose(s,c,clock,{'_tuned':True,'_western':west})
  i=s['now'];v=d.current(s,c)
  for offset in (.1,v["length"]-.1):
   s["offset"]=offset
   d.listened(s,c,True,player,s["serial"])
  if v['kind']=='music':
   assert v["title"] not in s.get("_test_recent",[])[-(12 if h==12 else 8):]
   s.setdefault("_test_recent",[]).append(v["title"])
   title=v['title'];mix='artist' if 'artist' in v else 'intro' if 'plain' in c[i] and s.get('cut')!='plain' else 'couple' if prev=='couple' else 'plain'
   assert mix not in ('intro','artist') or last.get(title) not in ('intro','artist')
   last[title]=mix
   stats[mix]+=1
   if mix=="artist":
    prev_clock,prev_serial=s.setdefault("_artists",{}).get(i,(-999,-999))
    assert clock-prev_clock>=240 and s["serial"]-prev_serial>=36
    s["_artists"][i]=(clock,s["serial"])
   if mix=='artist':s.setdefault('artist_heard',{})[v['artist']]=clock
  prev=v['kind']
  s['seconds']+=v['length']
 print(west,h,stats,{k:round(100*v/sum(stats.values()),1) for k,v in stats.items()})
