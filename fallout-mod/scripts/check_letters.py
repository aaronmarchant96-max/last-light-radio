from pathlib import Path
import tempfile, subprocess,os
import director as d
c=d.catalogue()
d.register_theta(c,d.ROOT/'ThetaSerial')
assert c['0-21']['presenter']==c['letter-eddie']['presenter']=='Ruby Mercer'
assert c['0-21']['source']==str(d.ROOT/'Letters/tracks.wav')
assert all(c['theta-'+str(i)]['presenter']=='Kit Mercer' for i in [1,2,3])
assert d.eligible(c['0-21'],{},18,None) and not d.eligible(c['0-21'],{},17,None)
def song(**kw):return dict(d.initial(),now='0-ferry',seed='letters',**kw)
def finish(s,h,t=True):
 d.advance(s,c,h,{'_tuned':t},d.current(s,c)['length']-s['offset']+.02)
 return s['now']
for h in (6,9,11.99):
 assert finish(song(),h)=='letter-eddie'
for h in (5,12,17,22):
 assert finish(song(),h)!='letter-eddie'
for s in [song(theta_next=2),song(theta_next=3),song(theta_resume=20)]:
 assert finish(s,8)!='letter-eddie'
assert finish(song(),8,False)!='letter-eddie'
s=song()
finish(s,8)
d.advance(s,c,8,{'_tuned':False},1)
assert 'eddie_letter_at' not in s
assert finish(s,9)=='letter-eddie'
assert c[finish(s,9.5)]['kind']=='music'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'state'
 d.save(s,p)
 s=d.restore(c,p)
 assert s['theta_after']==345.5
 assert finish(s,10)!='letter-eddie'
 assert finish(song(theta_after=s['theta_after']),13*24+23)!='theta-1'
 assert finish(song(theta_after=s['theta_after']),14*24+23)=='theta-1'
for key in ['0-21','letter-eddie']:
 clip=c[key]
 subprocess.run(d.command(clip,clip['length']-.6),check=True,timeout=5,env=dict(os.environ,SDL_AUDIODRIVER='dummy'))
print('PASS hosts, eligibility, interrupted appeal, persistence, chronology, silent playback')
