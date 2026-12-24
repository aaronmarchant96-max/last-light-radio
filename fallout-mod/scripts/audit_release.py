"""Read-only checks for the installed private TTW alpha. No game or MO2 writes."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import unpack_from
from llr_records import fields, name, records

MODS = ['Last Light - Island Night Pass', 'Last Light - Studio Lab',
        'Radio Dominion 101.7', 'Last Light - Portable Alpha']
PLUGINS = ['LastLightIsland.esp', 'LLRKitVisit.esp', 'LLRIslandFerry.esp',
           'LLRStudio.esp', 'CustomPipboyRadio.esm']


def lines(path):
    return [s.strip() for s in path.read_text(encoding='utf-8-sig').splitlines()
            if s.strip() and not s.startswith('#')]


def issues(order, child, masters):
    order = [s.lstrip('*').casefold() for s in order]
    if child.casefold() not in order:
        return [child + ' missing']
    index = order.index(child.casefold())
    return [child + ' needs earlier ' + m for m in masters if m.casefold() not in order[:index]]


def audit(root, profile):
    base = root/'profiles'/profile
    enabled = [s[1:] for s in lines(base/'modlist.txt') if s.startswith('+')]
    orders = {n: lines(base/n) for n in ['plugins.txt', 'loadorder.txt']}
    errors = []
    files = {}
    mods = MODS.copy()
    if profile == 'TTW-LLR-Day-Test':
        mods[0] = 'Last Light - Day Test'
    if profile == 'TTW-LLR-Day-Test-Aisles':
        mods[0] = 'Last Light - Day Test Aisles'
    if profile == 'TTW-LLR-Mercer-Landing':
        mods[0] = 'Last Light - Mercer Landing'
    for mod in mods:
        folder = root/'mods'/mod
        if mod not in enabled or not folder.is_dir():
            errors.append('Missing or disabled ' + mod)
            continue
        paths = [p for p in folder.rglob('*') if p.is_file()]
        print(mod, len(paths), 'files', sum(p.stat().st_size for p in paths), 'bytes')
        for p in paths:
            key = p.relative_to(folder).as_posix().casefold()
            if key in files:
                print('Review shared path', key)
            # modlist.txt is in descending file priority.
            if key not in files or enabled.index(mod) < enabled.index(files[key].relative_to(root/'mods').parts[0]):
                files[key] = p
            if not p.stat().st_size:
                errors.append('Empty ' + key)
    if all(m in enabled for m in MODS[-2:]) and enabled.index(MODS[-1]) > enabled.index(MODS[-2]):
        errors.append('Portable override loses to development script')
    for plugin in PLUGINS:
        path = files.get(plugin.casefold())
        if not path:
            errors.append('Missing ' + plugin)
            continue
        data = path.read_bytes()
        size, flags = unpack_from('<II', data, 4)
        masters = [v.rstrip(b'\0').decode('cp1252') for k,v in fields(data[24:24+size]) if k=='MAST']
        for filename, order in orders.items():
            errors.extend(filename+' '+x for x in issues(order, plugin, masters))
        rows = list(records(path, 'NAVM NAVI CELL WRLD DIAL PACK NPC_ ACHR REFR INFO QUST DOOR'))
        print(plugin, sha256(data).hexdigest(), 'master', bool(flags & 1), dict(Counter(r[0] for r in rows)))
        cells = {i:name(dict(fields(d))) for k,i,_,_,d in rows if k=='CELL'}
        links = {}
        for k,i,f,groups,d in rows:
            if k == 'REFR':
                target = dict(fields(d)).get('XTEL')
                if target:
                    links[i] = unpack_from('<I', target)[0]
            if k == 'PACK':
                r = dict(fields(d))
                schedule = r.get('PSDT', b'')
                if len(schedule) == 8:
                    print(name(r), 'start', schedule[3], 'hours', unpack_from('<I',schedule,4)[0])
            if f & 32:
                errors.append(f'Review deleted {plugin} {k} {i:08X}')
            if k=='NAVM':
                print('NAVM', hex(i), 'parent', cells.get(groups[-1][1], 'unresolved'))
                if not flags & 1:
                    errors.append('Review non-master navmesh in ' + plugin)
        expected = {'LastLightIsland.esp':12, 'LLRIslandFerry.esp':2}.get(plugin)
        if expected:
            print('Teleport endpoints', len(links))
            if len(links) != expected or any(a==b or links.get(b)!=a for a,b in links.items()):
                errors.append('Check teleport pairs in ' + plugin)
        voices = [key[:-4] for key in files if key.startswith('sound/voice/'+plugin.casefold()+'/') and key.endswith('.ogg')]
        if voices:
            missing = [v for v in voices if v+'.lip' not in files]
            print('Voice pairs',len(voices)-len(missing),'of',len(voices))
            if missing:
                errors.append('Review unpaired voice files in '+plugin)
    for message in errors:
        print('REVIEW',message)
    return bool(errors)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--profile',default='TTW-LLR-Portable-Alpha')
    args=parser.parse_args()
    raise SystemExit(audit(args.root,args.profile))
