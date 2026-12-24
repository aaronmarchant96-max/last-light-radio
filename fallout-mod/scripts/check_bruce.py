from pathlib import Path
from tempfile import TemporaryDirectory
import director as d

clips=d.catalogue()
with TemporaryDirectory() as folder:
    root=Path(folder)
    a=root/'LastLightFrank.txt'
    b=root/'LastLightBruce.txt'
    a.write_text('1234567 1 0 55.5')
    for row in ('','7654321 1 0 55.5','1234567 1 0 54','1234567 0 0 55.5'):
        b.write_text(row)
        assert not d.bruce_hired(root,1332)
    b.write_text('1234567 1 0 55.5')
    assert d.bruce_hired(root,1332)
for hour,hired,expected in ((2,False,False),(20,False,False),(12,True,False),(20,True,True),(2,True,True)):
    s=d.initial()
    s['seed']='bruce'
    selected=False
    for n in range(500):
        d.choose(s,clips,hour+24*(n//25),{'_bruce':hired})
        if s['now'].endswith('-bruce-live'):
            selected=True
            break
    assert selected==expected
d.advance(s,clips,6.01,{'_bruce':True},1)
assert s['now'].endswith('-bruce-live')
d.advance(s,clips,6.01,{},1)
assert not s['now'].endswith('-bruce-live')
print('PASS Bruce signals, shifts, uninterrupted ending, save rollback',clips['1-bruce-live']['length'])
