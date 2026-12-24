import director as d,artist_radio as a, random
from pathlib import Path
from unittest.mock import Mock
c=d.catalogue()
d.frank_radio.register(c,d.ROOT/'Frank')
assert len(c)==200
assert all(Path(x.get('source',d.play.tracks[x['key']])).exists() for x in c.values())
for west in (False,True):
 ctx={'_western':west,'_tuned':True}
 s=d.initial()
 s['seed']='listeners'
 seen=set()
 for n in range(4500):
  h=24*(n//12)+12
  s['clock']=h
  prev=s.get('now')
  d.choose(s,c,h,ctx)
  row=c[s['now']]
  assert s['now'] not in ('0-marsh','artist-coffeem')
  s['seconds']+=row['length']
  if 'artist' in row:
   name=row['artist']
   assert row['title']==c[row['record']]['title']
   assert name not in a.AFTER or a.AFTER[name] in seen
   assert name not in a.WEST or west
   if prev:assert c[prev]['kind']=='music'
   player=Mock(**{'poll.return_value':None})
   s['offset']=.1
   a.listen(s,c,True,player,s['serial'])
   s['offset']=row['lead']+.1
   a.listen(s,c,True,player,s['serial'])
   seen.add(name)
   assert name in s['artist_heard']
 assert seen=={v['artist'] for v in c.values() if 'artist' in v and v['key']=='0' and v['artist']!='coffeem' and (west or v['artist'] not in a.WEST)},seen
 print(west,sorted(seen))
s=d.initial()
s.update(now='artist-drift1',serial=3,clock=19)
a.listen(s,c,True,player,3)
s['offset']=2
a.listen(s,c,False,player,3)
s['offset']=40
a.listen(s,c,True,player,3)
assert 'drift1' not in s.get('artist_heard',{})
print('PASS interrupted intro')
import tempfile,os
with tempfile.TemporaryDirectory(dir=d.ROOT.parent) as tmp:
 p=Path(tmp)/'LastLightYear.txt'
 for value,expected in [('2277 20.5',False),('2281 20.5',True),('81 20.5',True),('2281 21.5',False),('',False)]:
  p.write_text(value)
  assert a.western(p.parent,492)==expected
 p.write_text('2281 20.5')
 os.utime(p,(1,1))
 assert not a.western(p.parent,492)
assert c['1-ferry']['source']==c['0-ferry']['source']==str(d.ROOT/'Artists/blackwater.wav')
print('PASS year gate and ferry paths')

# Night rotation shares the full title history with bare songs.
s=d.initial()
s['seed']='night'
night=set()
last=-10
for n in range(3000):
 h=24*(n//20)+2
 prev=s['now']
 d.choose(s,c,h,{'_tuned':True})
 clip=c[s['now']]
 assert s['now']!='1-marsh'
 if 'artist' in clip:
  assert c[prev]['kind']=='music' and s['count']-last>=4
  last=s['count']
  night.add(clip['artist'])
 s['seconds']+=clip['length']
assert night=={'tour','rain','fire','maybe'},night
s=d.initial()
s['serial']=300
s['last']['artist-coffeef']=2
s['aired']['artist-coffeef']=30
for h,expected in [(721,None),(722,'artist-coffeem')]:
 assert a.pick(s,c,['0-marsh'],h,{'_tuned':True},random.Random(1))==expected
s['serial']=179
assert not a.pick(s,c,['0-marsh'],800,{'_tuned':True},random.Random(1))
assert not a.pick(s,c,['1-inkspots_maybe'],2,{},random.Random(1))
print('PASS overnight Ink Spots and shared coffee separation')
