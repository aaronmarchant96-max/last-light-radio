"""Build a private Waterfront test from the verified Aisles candidate."""
import hashlib
from pathlib import Path
import os
import shutil
import sys
import build_island as b
from check_day import read
from llr_records import fields
from stage_day import ORDER
import shore_layout as layout
import mercer_landing
import shore_props
import island_nav
from struct import unpack
from math import cos,sin,dist

PROFILE='TTW-LLR-Mercer-Landing'
MOD='Last Light - Mercer Landing'
BASE='Last Light - Day Test Aisles'
original=Path('mods')/BASE
target=Path('mods')/MOD
profile=Path('profiles')/PROFILE


def verify(old,new):
    a,c=read(old),read(new)
    assert c.keys()-a.keys()=={b.MOD|i for i in list(layout.extras(b))+list(layout.glass_refs(b))+[v[0] for v in layout.MODELS.values()]}
    assert not a.keys()-c.keys()
    allowed={0,0xc42,0xc58,0xc5a,0x8da,0x9a4,*layout.moves(b),*range(0xb77,0xb9e)}
    assert all(a[i]==c[i] for i in a if (i&0xffffff) not in allowed)
    assert c[b.MOD|0x9a4][1]&0x800
    def props(local):
        return dict(fields(c[b.MOD|local][2]))
    def pose(local):
        return unpack('<6f',props(local)['DATA'])
    for i,(old,bed_x) in enumerate(layout.BED_X):
        for j in range(9):
            local=0xb7a+9*i+j
            prev=dict(fields(a[b.MOD|local][2]))
            assert prev['NAME']==props(local)['NAME']
            x,*rest=unpack('<6f',prev['DATA'])
            assert pose(local)==(x+bed_x-old,*rest)
        assert bed_x-116>=150 if bed_x>0 else bed_x+116<=-12
    for i,light in enumerate((0xb79,0xdab,0xdac,0xb78)):
        x,y,z=pose(0xdad+i)[:3]
        assert pose(light)[:3]==(x+18,y,z-23)
    for i,dx in enumerate(shore_props.OUTLETS):
        x,y,z,_,_,yaw=pose(0xcc8+i)
        u,v,w=pose(0xda5)[:3]
        assert yaw==0 and (x,y+38,z+165)==(u+dx,v-180,w+165)
        assert all(b.island_height(x+a,y+d)==z for a in (-22,22) for d in (-22,22))
    assert unpack('<I',props(0xcc5)['NAME'])[0]==b.MOD|0xd97
    assert pose(0xcc6)[2:5]==(pose(0xcc5)[2]+48,0,0)
    for local in layout.moves(b):
        if local==0xcc5:continue
        assert dict(fields(a[b.MOD|local][2]))['NAME']==props(local)['NAME']
    for local in (0x994,0x9a8,0x9a9,0x9aa,0x820,0x821,0xb1b,0xd80):
        assert a[b.MOD|local]==c[b.MOD|local]
    for k in ('VHGT','VNML','VCLR'):
        assert dict(fields(a[b.MOD|0x8da][2]))[k]==props(0x8da)[k]
    for wire,start,end in [(0xcbd,0xcbb,0x9c0),(0xdaa,0x9bc,0xcbc)]:
        x,y,z,_,_,angle=pose(wire)
        length=1024*unpack('<f',props(wire)['XSCL'])[0]
        assert dist((x-length*cos(angle),y+length*sin(angle),z-265),pose(start)[:3])<.01
        assert dist((x,y,z-265),pose(end)[:3])<.01
    for local in (0x904,0x905,0x906,0x90e,0xcc4,0xcc8,0xcc9,0xcca,0xccb,0xccc,0xccd,0xda5,0xda7,0xda8,0xda9):
        x,y,z,*_=pose(local)
        expected=144 if y<1024 else 208
        assert all(round(b.island_height(128*(x//128+i),128*(y//128+j))/8)*8==expected
                   for i in (0,1) for j in (0,1)),hex(local)
    assert pose(0xcd1)[1]+28<1738 and pose(0xcd1)[0]-76>6
    assert pose(0xda3)[0]-23>1037+25
    assert pose(0xccb)[0]-145>1664+90
    for loc in (0xda8,0xda9):
        assert pose(loc)[1]-(29 if loc==0xda8 else 70)>864
    print('Records',len(a),len(c),'unchanged',sum(c[i]==a[i] for i in a))
    print('Island SHA256',hashlib.sha256(new).hexdigest())


def stage():
    if not __debug__: raise RuntimeError('Assertions required')
    assert not target.exists() and not profile.exists()
    assert shutil.disk_usage('.').free>1800*1024**2
    previous=(original/ORDER[1]).read_bytes()
    assert previous==b.build('aisles')
    data=layout.revise(previous,b)
    verify(previous,data)
    scratch=Path('tmp/shore/candidate')
    shutil.copytree(original,scratch)
    p=scratch/ORDER[1]
    stamp=p.stat().st_mtime
    p.write_bytes(data)
    os.utime(p,(stamp,stamp))
    mercer_landing.build(scratch)
    shore_props.build(scratch)
    assert sorted(ORDER,key=lambda name:(scratch/name).stat().st_mtime)==ORDER
    source=Path('profiles/TTW-LLR-Day-Test-Aisles')
    assert 'LocalSaves=true' in (source/'settings.ini').read_text()
    config=Path('tmp/shore/newprofile')
    config.mkdir()
    (config/'saves').mkdir()
    for ext in ('fos','nvse'):
        src=source/'saves'/('llrpreradio01.'+ext)
        shutil.copyfile(src,config/'saves'/src.name)
    for src in source.iterdir():
        if src.is_file() and src.suffix.lower() in ('.ini','.txt'):
            shutil.copyfile(src,config/src.name)
    path=config/'modlist.txt'
    contents=path.read_bytes()
    assert contents.count(('+'+BASE).encode())==1
    path.write_bytes(contents.replace(('+'+BASE).encode(),('+'+MOD).encode()))
    scratch.rename(target)
    config.rename(profile)


if __name__=='__main__':
    sys.path.insert(0,str(Path('tmp/llr-night/lib').resolve()))
    if sys.argv[1:]==['--check']:
        previous=(original/ORDER[1]).read_bytes()
        data=(target/ORDER[1]).read_bytes()
        rebuilt=layout.revise(b.build('aisles'),b)
        verify(previous,rebuilt)
        assert data==island_nav.apply(rebuilt)
        island_nav.check(data)
    else:
        stage()
