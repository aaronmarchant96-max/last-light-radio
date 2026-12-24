import director as d
from pathlib import Path
import tempfile, subprocess, os
c=d.catalogue()
import purity_radio
purity_radio.News(c,d.ROOT/'Purity',d.play.state.parent)
d.register_theta(c,d.ROOT/'ThetaSerial')
def finish(s,h=23,tuned=True,**extra):
    d.advance(s,c,h,dict(_tuned=tuned,**extra),d.current(s,c)['length']-s['offset']+.01)
    return s['now']
def music():
    return dict(d.initial(),now='0-ferry',turn=0,seed='theta')
for h,tuned,expected in [(22,True,True),(4.999,True,True),(5,True,False),(21.99,True,False),(23,False,False)]:
    assert (finish(music(),h,tuned)=='theta-1')==expected
s=music()
for n in (1,2,3):
    assert finish(s)==f'theta-{n}'
    assert c[finish(s)]['kind']=='music'
assert s['now']=='0-sun'
assert finish(s)!='theta-1'
assert finish(music()|{'theta_after':191},191)=='theta-1'
s=music()|{'theta_next':3}
assert finish(s)=='theta-3'
d.advance(s,c,23,{'_tuned':True},58)
pos=s['offset']
with tempfile.TemporaryDirectory() as t:
    p=Path(t)/'state.json'
    d.save(s,p)
    s=d.restore(c,p)
    assert s['offset']==pos and s['now']=='theta-3'
    d.advance(s,c,23,{'_tuned':False},.1)
    assert s['theta_resume']==pos and s['theta_next']==3
    d.save(s,p)
    s=d.restore(c,p)
    assert finish(s)=='theta-3' and abs(s['offset']-pos-.01)<.001
    d.advance(s,c,34,{'_tuned':True,'_clock_jump':True},.1)
    assert c[s['now']]['kind']=='music' and s['theta_next']==3
assert finish(music(),_water=('purity-0',1))=='purity-0'
for n in (1,2,3):
    clip=c[f'theta-{n}']
    subprocess.run(d.command(clip,clip['length']-.6),check=True,timeout=5,env=dict(os.environ,SDL_AUDIODRIVER='dummy'))
print('PASS time gates, order, music, cooldown, pause, restore, news and silent playback')
