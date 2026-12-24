"""Run from Games/TTW after staging. Do not touch the running game."""
from pathlib import Path
from check_day import check
from report_day import report
from stage_day import MOD, PROFILE, ORDER
from build_island import build

h='LOAD 1 island 19 studio 20 visit 21 ferry 22\n'
t='ACT 1 20.2 0 130008D9 13000D83 0 00000000 910 1730 250 0 0\n'
s='ACT 1 20.3 0 130008D9 13000D83 6 130009A8 1000 1637 283 3 0\n'
r='ACT 1 22.2 1 13000812 13000B44 4 13000874 1700 1800 6120 0 3\n'
seen,w=report(h+t*6+s+r)
assert len(w)==1 and seen=={'Kit':{'dock'},'Ruby':{'sleep'}}
assert not report(h+s+h+t)[0]
assert not report(h+s.replace('130009A8','140009A8'))[0]
assert not report(h+t*5+s+t*3)[1]
print('Synthetic log checks passed')
mod=Path('mods')/MOD
profile=Path('profiles')/PROFILE
for filename in ('plugins.txt','loadorder.txt'):
    assert (profile/filename).read_text().splitlines()[-5:]==ORDER
assert sorted(ORDER,key=lambda k:(mod/k).stat().st_mtime)==ORDER
for path in (Path(__file__).parent/'daily').rglob('*.txt'):
    assert (mod/path.relative_to(Path(__file__).parent/'daily')).read_bytes()==path.read_bytes()
old=Path('mods/Last Light - Island Night Pass/LastLightIsland.esp').read_bytes()
new=(mod/'LastLightIsland.esp').read_bytes()
assert build()==old and build(daily=True)==new
check(old,new)
print('Both builds match. Profile and script copies match.')
