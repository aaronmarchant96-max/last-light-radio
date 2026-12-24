"""From the TTW root, create a new private Day Test without selecting it."""
from pathlib import Path
import os
import shutil
from hashlib import sha256
from build_island import build
from check_day import check

PROFILE = 'TTW-LLR-Day-Test'
MOD = 'Last Light - Day Test'
ORDER = ['CustomPipboyRadio.esm','LastLightIsland.esp','LLRStudio.esp',
         'LLRKitVisit.esp','LLRIslandFerry.esp']


def stage(aisles=False):
    if not __debug__:
        raise RuntimeError('Tests require assertions')
    src=Path('profiles/TTW-LLR-Portable-Alpha')
    dest=Path("profiles")/(PROFILE+"-Aisles" if aisles else PROFILE)
    mod=Path('mods')/(MOD+' Aisles' if aisles else MOD)
    night=Path('mods/Last Light - Island Night Pass')
    if mod.exists() or dest.exists():
        raise FileExistsError('Choose new test names. Preserve any existing saves and edits.')
    assert 'LocalSaves=true' in (src/'settings.ini').read_text()
    assert shutil.disk_usage('.').free>1800*1024**2
    island=ORDER[1]
    baseline=(night/island).read_bytes()
    assert baseline==build(), 'Night source and install differ'
    daily=build(daily='aisles' if aisles else True)
    check(baseline,daily,aisles)
    if aisles:
        from check_aisles import check_aisles
        check_aisles(build(daily=True),daily)
    shutil.copytree(night,mod)
    (mod/island).write_bytes(daily)
    # Override just these two plugin files so timestamp sorting cannot touch
    # either shared dependency. Their scripts and sounds still come from MO2.
    for folder,filename in [('Radio Dominion 101.7',ORDER[0]),('Last Light - Studio Lab',ORDER[2])]:
        shutil.copyfile(Path('mods')/folder/filename,mod/filename)
    shutil.copytree(Path(__file__).parent/'daily/NVSE',mod/'NVSE')
    last=Path('mods/YUPTTW 13.9.1/YUPTTW.esm')
    stamp=int(last.stat().st_mtime)+86400
    for index,filename in enumerate(ORDER):
        ts=stamp+index*86400
        os.utime(mod/filename,(ts,ts))
        print(filename,sha256((mod/filename).read_bytes()).hexdigest())
    dest.mkdir()
    (dest/'saves').mkdir()
    for ext in ('fos','nvse'):
        f=src/'saves'/('llrpreradio01.'+ext)
        shutil.copyfile(f,dest/'saves'/f.name)
    for f in src.iterdir():
        if f.is_file() and f.suffix.lower() in ('.txt','.ini'):
            shutil.copyfile(f,dest/f.name)
    for filename in ('plugins.txt','loadorder.txt','modlist.txt'):
        path=dest/filename
        lines=path.read_text().splitlines()
        if filename=='modlist.txt':
            lines[lines.index('+'+night.name)]='-'+night.name
            lines.insert(1,'+'+mod.name)
        else:
            for plugin in ORDER:
                lines.remove(plugin)
            assert lines[-1]=='YUPTTW.esm'
            lines.extend(ORDER)
        path.write_bytes(('\r\n'.join(lines)+'\r\n').encode())
    print('Staged',dest)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--aisles',action='store_true')
    stage(parser.parse_args().aisles)
