"""From TTW run python3 -B RadioDominion/LastLight/test_director.py."""
from pathlib import Path
import os
import subprocess
import tempfile
from unittest.mock import Mock, patch
import director as d

clips=d.catalogue()
assert len(clips)==197
ident=clips['id-keeping-track']
assert ident['kind']=='ident' and ident['both_shifts'] and 10<ident['length']<35
assert not d.eligible(ident,{},25,23) and d.eligible(ident,{},47,23)
for hour in (2,12,21):
    state=d.initial()
    state.update(now='0-3' if hour>=6 else '1-4',turn=0,couple_left=2)
    for name,block in clips.items():
        if block['kind']=='ident' and name!='id-keeping-track':
            state['last'][name]=hour-1
            state['aired'][name]=0
    d.choose(state,clips,hour,{})
    assert state['now']=='id-keeping-track'
    assert d.command(ident,0)[-1]==ident['source']
    d.advance(state,clips,hour,{},ident['length']+.01)
    assert clips[state['now']]['kind']=='music'
print('PASS Keeping Track at 02, 12 and 21, cooldown and return to music')
assert clips['1-lighthouse']['lo']==0 and clips['1-lighthouse']['hi']==6 and clips['1-lighthouse']['key']=='1'
assert Path(clips['1-sun']['source']).name=='sun-night-shellac.wav'
assert Path(clips['0-sun']['source']).name=='sun.wav'
assert Path(clips['0-14']['source']).name=='kiss-me-daytime.wav'
assert clips['0-14']['performer']=='Danny Dean & The Sundowners'
for rid in ('relay-crates','relay-switchhouse','relay-ridge'):
    assert rid in clips and clips[rid]['key']=='0' and clips[rid]['lo']>=6
for shift in '01':
    ferry, marsh = (clips[shift+suffix] for suffix in ('-ferry','-marsh'))
    assert ferry['performer']==marsh['performer']=='Lindon Kelly'
    assert ferry['title']=='Blackwater Ferry' and marsh['title']=='The Marsh Takes'
    assert ferry['source']!=marsh['source']
assert not any(c['title']=='Under Forgiving Skies' for c in clips.values())
assert all(c['title'] != 'My Atomic Sweetheart' for c in clips.values())
assert all(c['title'] != 'Raise One High, Alberta' for c in clips.values())
for retired in ('0-30','1-7','0-12','0-17','0-alberta','1-alberta'):
    assert retired not in clips
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'old.json'
        d.save(dict(d.initial(),now=retired,offset=67),path)
        resumed=d.restore(clips,path)
        assert resumed['now'] is None and resumed['offset']==0
assert clips['0-road']['title']=="That Old Road's Got Him by the Collar"

def test_ruby():
    c=clips['ruby-live']
    assert c['length']>319 and c['days']==24
    on={'_tuned':True}
    def after_song(hour, ctx):
        state=d.initial()
        state.update(now='0-Neon',offset=clips['0-Neon']['length'])
        d.advance(state,clips,hour,ctx,0)
        return state
    for hour in (18.99,22,23):
        assert after_song(hour,on)['now']!='ruby-live'
    assert after_song(20,{})['now']!='ruby-live'
    assert after_song(20,dict(on,verified=True,from_hour=17,until_hour=23,len_status='resolved'))['now']!='ruby-live'
    assert after_song(19,on)['now']=='ruby-live'
    state=after_song(21.99,on)
    assert state['now']=='ruby-live'
    d.advance(state,clips,22.1,on,10)
    assert state['now']=='ruby-live' and state['offset']==10
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'test.json'
        d.save(state,path)
        assert d.restore(clips,path)==state
    state['ad_at']=0
    d.advance(state,clips,23,on,c['length']-10)
    assert clips[state['now']]['kind']=='music'
    d.choose(state,clips,23,on)
    assert clips[state['now']]['kind']=='ad'
    d.choose(state,clips,23,on)
    assert clips[state['now']]['kind']=='music'
    assert not d.eligible(c,on,21.99+23*24,state['last']['ruby-live'])
    assert d.eligible(c,on,21.99+24*24,state['last']['ruby-live'])
    print('PASS Ruby evening window, tuned only, cooldown, restore, continuous ending and ad separation')

test_ruby()
def test_diner():
    assert clips[d.DINER]['title']=="Happy Jack's Atomic Diner"
    state=d.initial()
    state.update(count=139,turn=0,ad_at=139)
    for key,clip in clips.items():
        if clip['kind']=='ad' and key!=d.DINER:
            state['last'][key]=0
            state['aired'][key]=0
    d.choose(state,clips,12,{})
    assert state['now']!=d.DINER and state['diner_after']==211
    with tempfile.TemporaryDirectory() as folder:
        f=Path(folder)/'test.json'
        d.save(state,f)
        state=d.restore(clips,f)
    for count in (210,211,282):
        state.update(count=count,ad_at=count,turn=0)
        d.choose(state,clips,12+count*24,{})
        assert (state['now']==d.DINER)==(count==211)
    assert state['diner_after']==283
    print('PASS diner cooldown, first run, reload, game time jump and exact boundary')
test_diner()
for stem in ('Neon','TickTock','Tickets','Nail','BlamCo'):
    clip=clips['0-'+stem]
    assert clip['kind']==('ad' if stem=='BlamCo' else 'music')
    assert d.eligible(clip,{},12,None) and not d.eligible(clip,{},2,None)
day, night = clips['0-velvet'], clips['1-velvet']
assert day['title']==night['title']=="My Heart's Got No Discretion"
for item, hour, other, name in [(day,6,0,'day.wav'),(night,0,6,'night.wav')]:
    assert item['kind']=='music' and Path(item['source']).name==name
    assert d.eligible(item,{},hour,None) and not d.eligible(item,{},other,None)
    assert item['length']>274.29
spot=clips['ad-salisbury']
assert spot['kind']=='ad' and spot['length']>83 and 'overlap' not in spot
assert d.eligible(spot,{},12,None) and not d.eligible(spot,{},2,None)
cs=clips['ad-craterside']
assert cs['kind']=='ad' and cs['key']=='0' and cs['title']=='Craterside Supply'
assert d.eligible(cs,{},12,None) and not d.eligible(cs,{},2,None)
from Kit31.map import talk,songs,pairs
for i in (set(talk)|set(songs)|set(pairs)|{'0-3','0-17'})-d.RETIRED-{'0-21'}:
    assert Path(clips[i]['source']).parent==d.ROOT/'Kit31'
old=d.initial()
for tick in range(500):
    d.choose(old,clips,tick%24,{})

assert clips['0-20']['source']==str(d.ROOT/'KitDay/kit31.wav')
assert clips['0-20']['start']==0 and clips['0-20']['kind']=='ident'
for name,idx in [('short',0),('classic',2),('road',6),('together',8)]:
    clip=clips['id-'+name]
    assert d.eligible(clip,{},21 if idx==8 else 2,None)
    assert not d.eligible(clip,{},12,None)
    import wave
    def pcm(p):
        with wave.open(str(p)) as f:
            return f.readframes(f.getnframes())
    first=pcm(d.ROOT/'MidnightIDs'/f'{idx}.wav')
    second=pcm(d.ROOT/'MidnightIDs'/('10.wav' if idx==8 else '1.wav'))
    assert first+bytes(40800)+second in pcm(clip['source'])
glasses=clips['0-glasses']
assert not d.eligible(glasses,{},5.99,None)
assert d.eligible(glasses,{},6,None)
assert not d.eligible(glasses,{},12+168-.01,12)
assert d.eligible(glasses,{},12+168,12)
trial=d.initial()
trial['couple_left']=0
trial['last']={i:11 for i,c in clips.items() if c['kind']=='couple' and i!='0-glasses'}
d.choose(trial,clips,12,{})
assert trial['now']=='0-glasses'
assert len({c['title'] for c in clips.values() if c['kind']=='couple'})==103
def test_couples():
    s=d.initial()
    s['seed']='rotation-test'
    recent={}
    stories=[]
    intervals=set()
    day_songs=0
    last_kind=None
    seen=set()
    for n in range(10000):
        day=n//10
        clock=(12,18,21)[day%3]+24*day
        d.choose(s,clips,clock,{})
        i=s['now']
        c=clips[i]
        if c['kind']=='music':
            day_songs+=1
        if last_kind=='couple':
            assert c['kind']=='music'
        if c['kind']=='couple':
            assert last_kind=='music' and 1<=day_songs<=3
            intervals.add(day_songs)
            day_songs=0
            if i in recent:
                assert clock-recent[i]>=24*c['days']
            recent[i]=clock
            if c.get('family'):
                assert not stories or clock-stories[-1]>=21*24
                stories.append(clock)
            seen.add(i)
        last_kind=c['kind']
        s['seconds']+=c['length']
    assert intervals=={1,2,3} and len(seen)==103
    print('Couple rotation',len(seen),'distinct, spacings',sorted(intervals),'family plays',len(stories))
    for ctx in ({'len_status':'resolved'},{}):
        st=d.initial()
        st['couple_left']=0
        st['last']={i:10 for i,c in clips.items() if c['kind']=='couple' and not c.get('family')}
        d.choose(st,clips,12,ctx)
        assert bool(clips[st['now']].get('family'))==bool(not ctx)
test_couples()
for k in '01':
    pieces=sorted((c['start'],c['start']+c['length']) for c in clips.values() if c['key']==k and 'source' not in c)
    assert all(a[1]<=b[0] for a,b in zip(pieces,pieces[1:]))
for hour,key,window in ((12,'0',12),(2,'1',11)):
    s=d.initial()
    s['seed']='test'
    songs=[]
    ads=[]
    for n in range(1000):
        d.advance(s,clips,hour+24*(n//25),{},0)
        c=clips[s['now']]
        assert (c['key']==key or s['now']=='id-keeping-track') and not c['needs']
        if c['kind']=='music':
            assert c['title'] not in songs[-window:]
            songs.append(c['title'])
        if c['kind']=='ad':
            if ads:
                assert 4<=len(songs)-ads[-1][0]<=8 and c['title']!=ads[-1][1]
            ads.append((len(songs),c['title']))
        s['seconds']+=d.current(s,clips)['length']
        s['offset']=d.current(s,clips)['length']
    assert 'Bring Stanley Home' in songs and 'Wind Coming Off the Ridge' in songs and 'Raise One High, Alberta' not in songs
    assert 'Blackwater Ferry' in songs and 'The Marsh Takes' not in songs
    assert len(set(songs))==(26 if key=="0" else 18)
    assert ('Salisbury Steak' in {title for _,title in ads})==(key=='0')
    print('shift',key,len(songs),'music plays',len(ads),'commercials')
ctx=dict(verified=True,from_hour=8,until_hour=20,ferry_report='current')
report=clips['0-8']
assert d.eligible(report,ctx,10,None) and not d.eligible(report,ctx,20,None)
assert not d.eligible(report,ctx,10,9) and not d.eligible(report,{},10,None)
assert not d.eligible(dict(report,days='once'),ctx,10,1)
s=d.initial()
s.update(now='0-8',offset=3)
d.advance(s,clips,10,{},1)
assert s['now']!='0-8'
with tempfile.TemporaryDirectory(dir='/dev/shm') as tmp:
    file=Path(tmp)/'test.json'
    d.save(s,file)
    other=d.restore(clips,file)
    for item in (s,other):
        d.advance(item,clips,10,{},600)
    assert s==other

# Verify the laugh overlaps a record only on a continuous handoff.
def check_salisbury(jump, tuned):
    s=d.initial()
    s.update(now='ad-salisbury',serial=4,turn=1,offset=spot['length']-.3,clock=12)
    timer=Mock()
    timer.time_ns.return_value=1
    timer.monotonic.side_effect=[10,10.4,10.6]
    travel=Mock()
    travel.stat.return_value.st_mtime_ns=0
    events=iter([(True,12,30),(tuned,12+jump,30),(False,12+jump,30)])
    players=[]
    def launch(args):
        proc=Mock(**{'poll.return_value':None})
        players.append((args[-1],proc))
        return proc
    with patch.object(d,'time',timer),patch.object(d.play,'travel',travel),patch.object(d,'save'),patch.object(d,'restore',return_value=s),patch.object(d,'read_clock',side_effect=events),patch.object(d.subprocess,'Popen',launch):
        try:d.run()
        except StopIteration:pass
    assert players[0][0]==spot['source']
    assert all(not str(file).endswith('chuckle.wav') for file,_ in players)
    if tuned and not jump:
        assert clips[s['now']]['kind']=='music' and len(players)==2
check_salisbury(0,True)
check_salisbury(1,True)
check_salisbury(0,False)

# Simulate game heartbeat, tune away, fast travel, wait, stale heartbeat and retune.
def simulate():
    starts=[]
    events=iter([(10,True,10,0),(11,False,10,0),(13,True,10,0),
                 (14,True,14,1),(15,True,16,1),(21,None,0,1),(23,True,16,1)])
    tm=Mock()
    travel=Mock()
    def tick(_):
        nonlocal sample
        t,on,h,marker=next(events)
        tm.monotonic.return_value=t
        travel.stat.return_value.st_mtime_ns=marker
        sample=None if on is None else (on,h,30)
    def launch(args):
        starts.append((args[-1],float(args[args.index('-ss')+1])))
        return Mock(**{'poll.return_value':None})
    sample=None
    tm.time_ns.return_value=0
    tm.sleep.side_effect=tick
    with patch.object(d,'time',tm),patch.object(d.play,'travel',travel),patch.object(d,'save'),patch.object(d,'restore',return_value=d.initial()),patch.object(d,'read_clock',lambda:sample),patch.object(d.subprocess,'Popen',launch):
        try:d.run()
        except StopIteration:pass
    assert len(starts)==4 and abs(starts[1][1]-starts[0][1]-3)<.001 and starts[2]==starts[3],starts
simulate()
for k in ('0-road','ruby-live','0-Neon','0-TickTock','0-Tickets','0-Nail','0-BlamCo','0-velvet','1-velvet','0-3','1-24','1-ferry','0-glasses','couple-2','couple-100','id-short','0-20','0-18','0-33','1-1'):
    c=clips[k]
    subprocess.run(d.command(c,c['length']-.7),check=True,timeout=4,
                   env=dict(os.environ,SDL_AUDIODRIVER='dummy'))
print('PASS catalogue, rotation, conditions, restore, tuning, travel, wait, stale state and silent ffplay')

def check_player_exit(fail_twice):
    s=d.initial()
    s.update(now='theta-3',serial=383,offset=18,clock=23.5,theta_next=3)
    timer=Mock()
    timer.monotonic.side_effect=[10,10.2,10.4]
    timer.time_ns.return_value=1
    travel=Mock()
    travel.stat.return_value.st_mtime_ns=0
    def process(code):
        return Mock(returncode=code,**{'poll.return_value':code})
    with patch.object(d,'time',timer),patch.object(d.play,'travel',travel),patch.object(d,'save'),patch.object(d,'restore',return_value=s),patch.object(d,'read_clock',return_value=(True,23.5,30)),patch.object(d.subprocess,'Popen',side_effect=[process(1),process(0 if fail_twice else None)]) as launch:
        try:
            d.run()
        except StopIteration:
            assert not fail_twice
        except RuntimeError as error:
            assert fail_twice and 'after retry' in str(error)
    assert launch.call_count==2 and s['serial']==383 and s['theta_next']==3
    args=launch.call_args.args[0]
    assert abs(float(args[args.index('-ss')+1])-18.2)<.001
check_player_exit(False)
check_player_exit(True)
print('PASS single retry, resume offset, bounded repeated failure')
