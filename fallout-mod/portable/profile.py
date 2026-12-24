"""Prepare the isolated test profile before starting Mod Organizer."""
from pathlib import Path
import sys
ttw=Path(sys.argv[1]).resolve()
src=ttw/'profiles/TTW-LLR-Island-Night'
dest=ttw/'profiles/TTW-LLR-Portable-Alpha'
if not (ttw/'mods/Last Light - Portable Alpha/NVSE/Plugins/LastLight.dll').is_file():
    raise FileNotFoundError('Install runtime mod first')
dest.mkdir()
(dest/'saves').mkdir()
for ext in ('fos','nvse'):
    save=src/'saves'/('llrpreradio01.'+ext)
    (dest/'saves'/save.name).write_bytes(save.read_bytes())
for path in src.iterdir():
    if path.is_file() and path.suffix.lower() in ('.ini','.txt'):
        (dest/path.name).write_bytes(path.read_bytes())
assert 'LocalSaves=true' in (dest/'settings.ini').read_text()
def emit(p,lines):
    p.write_bytes(('\r\n'.join(lines)+'\r\n').encode())
p=dest/'modlist.txt'
lines=[x for x in p.read_text().splitlines() if x.lstrip('+-')!='Last Light - Portable Alpha']
lines.insert(1,'+Last Light - Portable Alpha')
emit(p,lines)
for name in ('plugins.txt','loadorder.txt'):
    p=dest/name
    order=p.read_text().splitlines()
    order.remove('LastLightIsland.esp')
    order.insert(order.index('LLRKitVisit.esp'),'LastLightIsland.esp')
    assert order.index('LLRStudio.esp') < order.index('LLRKitVisit.esp')
    assert order.index('LastLightIsland.esp') < order.index('LLRIslandFerry.esp')
    emit(p,order)
