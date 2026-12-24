"""Check the private aisle variant against the original Day Test bytes."""
from struct import unpack, iter_unpack
from llr_records import fields
from check_day import read, MOD


def check_aisles(day, candidate):
    before,after=read(day),read(candidate)
    assert before.keys()==after.keys()
    changed={i&0xffffff for i in before if before[i]!=after[i]}
    assert changed=={0xb1b,0xb48,0xd81,0xb34,0xb36},changed
    a=dict(fields(after[MOD|0xb1b][2]))
    verts=list(iter_unpack('<3f',a['NVVX']))
    tris=list(iter_unpack('<6HI',a['NVTR']))
    assert unpack('<6I',a['DATA'])==(MOD|0x812,len(verts),len(tris),0,len(a['NVCA'])//2,1)
    assert unpack('<II',a['NVDP'])==(MOD|0x821,49)
    connected=set()
    pending=[49]
    while pending:
        i=pending.pop()
        if i in connected: continue
        connected.add(i)
        row=tris[i]
        for j,k in enumerate(row[3:6]):
            if k==65535: continue
            other=tris[k]
            idx=other[3:6].index(i)
            assert (row[j],row[(j+1)%3])==(other[(idx+1)%3],other[idx])
            pending.append(k)
    floor={i for i,r in enumerate(tris) if max(verts[j][2] for j in r[:3])<6134}
    assert floor<=connected
    assert any(verts[tris[i][0]][2]>8650 for i in connected)
    def cross(a,b,p):
        return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    def inside(x,y):
        for i in floor:
            a,b,c=(verts[k] for k in tris[i][:3])
            if min(cross(a,b,(x,y)),cross(b,c,(x,y)),cross(c,a,(x,y)))>=0:
                return True
        return False
    for i in floor:
        a,b,c=(verts[k] for k in tris[i][:3])
        assert cross(a,b,c)>0
    grid=dict(fields(after[MOD|0xb1b][2]))['NVGD']
    n,dx,dy,x0,y0,*_=unpack('<I8f',grid[:36])
    offset=36
    bins=[]
    for j in range(n*n):
        count=unpack('<H',grid[offset:offset+2])[0]
        offset+=2
        bins.append(unpack('<%dH'%count,grid[offset:offset+count*2]))
        offset+=count*2
    assert offset==len(grid)
    for i in floor:
        x,y,_=(sum(c)/3 for c in zip(*(verts[k] for k in tris[i][:3])))
        assert i in bins[int((y-y0)/dy)*n+int((x-x0)/dx)]
    edges={tuple(sorted((r[j],r[(j+1)%3]))) for i in floor for r in (tris[i],) for j in range(3)}
    for i,j in edges:
        a,b=verts[i],verts[j]
        for k,l in edges:
            c,d=verts[k],verts[l]
            if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:
                raise AssertionError((a,b,c,d))
    for local in range(0xb34,0xb38):
        ref = dict(fields(after[MOD|local][2]))
        x,y,*_ = unpack('<6f',ref['DATA'])
        assert inside(x,y),hex(local)
    for xy in [(1768,1865),(1942,2046),(1752,2237),(1730,2197),
               (1919,1393),(1995,1460),(1985,1710),(1654,1990),(2000,1850)]:
        assert inside(*xy),xy
    for xy in [(2270,1870),(2245,1905),(1630,1765),(1637,1756),(1739,1737),(1820,1865),(1890,2046),
               (2046,1710),(1560,1960),(1860,2226),(1667,2140)]:
        assert not inside(*xy),xy
    for x in range(1775,1936,5):
        for y in range(1915,2005,5):
            assert not inside(x,y),(x,y)
    print(len(connected),'connected triangles, both entries and bedroom reachable, furniture probes clear')
