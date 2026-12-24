"""Exercise the private bank without a game, audio output or system service."""
from pathlib import Path
import os
import sys
import tempfile
import time

sys.path.insert(0,str(Path(__file__).resolve().parent/'runtime'))
import station
import rotation

root=Path(sys.argv[1]).resolve()/'LastLight'
audio=station.Audio(Path(os.environ['W']))
with tempfile.TemporaryDirectory() as temp:
    game=Path(temp)
    clips=station.catalogue(game,audio,True,root)
    assert len(clips)==193
    p=game/'LastLightPortableState.txt'
    assert station.read_clock(p,time.time()) is None
    for text in ['off','0 nan 1 30','1 12 3 0','9 1 2 3']:
        p.write_text(text)
        assert station.read_clock(p,time.time()) is None
    p.write_text('1 2 3 30')
    assert station.read_clock(p,time.time())==(True,74,30,1)
    assert station.read_clock(p,time.time()+6) is None
    for bad in ['dock 2 3 30','dock 2 3 30 nan 1 1','off 2 3 30 1']:
        p.write_text(bad)
        assert station.read_clock(p,time.time()) is None
    class Probe:
        starts=0
        def start(self,clip,offset,gain):
            self.starts+=1
            self.level(gain)
        def level(self,gain):self.gain=gain
        def stop(self):self.gain=0
        def poll(self):return None
    probe=Probe()
    radio=station.Station(game,game,clips,probe)
    def listen(text):
        p.write_text(text)
        radio.tick(time.monotonic(),time.time())
        return probe.gain/radio.volume
    assert abs(listen('dock 2 3 30 1310 2009 294')-.68)<.001
    assert not radio.context['_tuned']
    assert 0<listen('dock 2 3 30 1310 1593 294')<.68
    assert listen('0 2 3 30')==1
    assert 0<listen('dock 2 3 30 1310 1593 294')<.68
    assert probe.starts==1
    assert listen('dock 2 3 30 1310 1000 294')==0
    assert listen('off 2 3 30')==0
    audio.level(.5)
    state=rotation.initial()
    state["seed"]="2277"  # The director uses a private generator keyed by the station seed.
    clock=12
    elapsed=0
    seen=set()
    for step in range(5000):
        rotation.advance(state,clips,clock,{'_tuned':True},elapsed)
        seen.add(state['now'])
        elapsed=rotation.current(state,clips)['length']-state['offset']+.001
        assert elapsed>0
        clock+=elapsed/120
    print('5000 transitions',len(seen),'distinct blocks')
    path=game/'rotation.json'
    station.save(state,path)
    assert station.restore(path,clips)['now']==state['now']
    path.write_text('{')
    assert station.restore(path,clips)['now'] is None
