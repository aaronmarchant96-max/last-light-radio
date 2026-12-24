"""Run with PYTHONPATH pointing at the director, from TTW."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
import director as d
import purity_radio as p

with TemporaryDirectory() as folder:
    root=Path(folder)
    clips=d.catalogue()
    water=p.News(clips,d.ROOT/'Purity',root)
    water.bootstrap=root/'load'
    a=root/'LastLightFrank.txt'
    b=root/'LastLightPurity.txt'
    s=d.initial()
    music=next(i for i,c in clips.items() if c['kind']=='music' and c['key']=='0')
    s.update(now=music,count=20)
    player=Mock()
    player.poll.return_value=None
    clock=55*24+12
    def poll(tuned=True):
        return water.poll(s,clips,clock,player,s['serial'],tuned)
    assert not poll()
    a.write_text('1234567 1 0 55.5')
    water.bootstrap.write_text('1234567 55.17')
    assert poll()[0]=='purity-0'
    for line in ('','1234567 0 0 55.5','1234567 1 1 54','7654321 1 1 55.5'):
        b.write_text(line)
        assert not poll()
    b.write_text('1234567 1 0 55.5')
    assert not poll(False)
    ctx={'_water':poll(),'_tuned':True}
    s['offset']=clips[music]['length']-1
    d.advance(s,clips,clock,ctx,.5)
    assert s['now']==music
    d.advance(s,clips,clock,ctx,.51)
    assert s['now']=='purity-0'
    a.write_text('7654321 0 0 55.5')
    poll()
    assert s['now'] is None and 'news_heard' not in s
    a.write_text('1234567 0 0 55.5')
    s.update(now=music,turn=0)
    d.choose(s,clips,clock,ctx)
    with patch.object(p.time,'monotonic',side_effect=[0,28]):
        poll()
        s['offset']=28
        poll()
    assert s['news_heard']=={'purity-0':20}
    s.update(now=music,count=23)
    assert not poll()
    b.write_text('1234567 1 1 55.5')
    s['count']=22
    assert not poll()
    s['count']=23
    assert poll()[0]=='purity-1'
    s['news_heard']['purity-1']=23
    assert not poll()
    print('OK quest gating, playback boundary, reload, listening and spacing')
