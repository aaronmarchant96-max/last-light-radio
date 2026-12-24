"""Validate generated island records and route connectivity before staging."""
from struct import unpack, iter_unpack
from llr_records import fields, name
from build_island import MOD, EXT_LANDING


def read(blob):
    rows = {}
    def scan(p,end):
        while p<end:
            kind=blob[p:p+4]
            size=unpack('<I',blob[p+4:p+8])[0]
            if kind==b'GRUP':
                assert size>=24
                scan(p+24,p+size)
                p+=size
            else:
                flags,i=unpack('<II',blob[p+8:p+16])
                assert i not in rows, hex(i)
                rows[i]=(kind,flags,blob[p+24:p+24+size])
                p+=24+size
        assert p==end
    scan(0,len(blob))
    return rows


def check(old, new, aisles=False):
    prior,rows=read(old),read(new)
    def data(local):
        return dict(fields(rows[MOD|local][2]))
    assert rows[0][1]==1
    assert rows.keys()-prior.keys()=={MOD|n for n in range(0xd80,0xd85)}
    changed={0,0x803,0x804,0x820,0x9a8,0x9a9,0xb4a,0xb4c}
    if aisles:
        changed.update((0xb1b,0xb48,0xb34,0xb36))
    assert {i&0xffffff for i in prior if prior[i]!=rows[i]}==changed
    for i in prior:
        assert prior[i][0]==rows[i][0]
    for seat in (0x9a8,0x9a9):
        assert prior[MOD|seat][2]==rows[MOD|seat][2] and rows[MOD|seat][1]&1024
    for actor in (0,1):
        ids=[unpack('<I',v)[0] for k,v in fields(rows[MOD|0x803+actor][2]) if k=='PKID']
        hours={}
        for i in ids:
            assert rows[i][0]==b'PACK'
            pkg=data(i)
            _,target,_=unpack('<III',pkg['PLDT'])
            assert rows[target][1]&1024
            start=pkg['PSDT'][3]
            if start==255:
                assert i==ids[-1]
                continue
            for h in range(start,start+unpack('<I',pkg['PSDT'][4:])[0]):
                assert h%24 not in hours
                hours[h%24]=target&0xffffff
        if aisles and not actor:
            assert hours[4]==0x884 and hours[5]==0x85a
        assert hours[6]==hours[19]==0x85a+actor and hours[20]==0x9a8+actor
        assert hours[21]==0x884+actor and hours[(7,22)[actor]]==0x874
        print(('Kit','Ruby')[actor],len(ids),'packages, home fallback hours',sorted(set(range(24))-hours.keys()))
    nav=data(0xd80)
    verts=list(iter_unpack('<3f',nav['NVVX']))
    tris=list(iter_unpack('<6HI',nav['NVTR']))
    cell,n,t,_,_,doors=unpack('<6I',nav['DATA'])
    assert name(data(cell))=='LLRIslandDock' and (n,t,doors)==(len(verts),len(tris),1)
    door,index=unpack('<II',nav['NVDP'])
    assert door==MOD|0x820 and unpack('<II',data(door)['XNDP'])==(MOD|0xd80,index)
    assert unpack('<H',nav['NVGD'][36:38])[0]==t
    assert list(iter_unpack('<H',nav['NVGD'][38:]))==[(q,) for q in range(t)]
    reached=set()
    todo=[index]
    def cross(a,b,p):
        return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    def edges(row):
        return [(row[j],row[(j+1)%3]) for j in range(3)]
    while todo:
        i=todo.pop()
        if i in reached: continue
        reached.add(i)
        tri=tris[i]
        assert cross(*(verts[j] for j in tri[:3]))>0
        assert bool(tri[6]&1024)==(i==index)
        for (a,b),j in zip(edges(tri),tri[3:6]):
            if j!=65535:
                assert tris[j][3+edges(tris[j]).index((b,a))]==i
                todo.append(j)
    assert len(reached)==t
    def inside(p,i):
        return all(cross(verts[a],verts[b],p)>=0 for a,b in edges(tris[i]))
    assert inside(EXT_LANDING,index)
    for seat in (0x9a8,0x9a9):
        x,y,*_=unpack('<6f',data(seat)['DATA'])
        assert any(inside((x-60,y),i) for i in reached)
    print(len(prior),'original records retained,',len(changed),'changed including header,',t,'connected exterior triangles')
