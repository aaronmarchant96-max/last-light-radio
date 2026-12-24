"""Replacement ground-floor lanes for the private Day Test variant."""
from struct import unpack, iter_unpack
from build_listener import sub, pack, record
from llr_records import fields


def remesh(blob):
    a = dict(fields(blob[24:]))
    v = list(iter_unpack('<3f', a['NVVX']))
    t = list(iter_unpack('<6HI', a['NVTR']))
    # Keep the front door, lift landing, stair and all upper flights in place.
    keep = {18,19,21,27,49,54,65,60,72,75}
    slots = [i for i,r in enumerate(t)
             if i not in keep and max(v[x][2] for x in r[:3]) < 6134]
    assert len(slots)==53 and unpack('<II',a['NVDP'])[1]==49
    free = sorted(set(j for i in slots for j in t[i][:3]) -
                  set(j for i,r in enumerate(t) if i not in slots for j in r[:3]))
    faces = []

    def row(y,*xs):
        result=[]
        for x in xs:
            j = free.pop() if free else len(v)
            if j==len(v):
                v.append(None)
            v[j]=(x,y,6121.)
            result.append(j)
        return result

    def strip(lo,hi):
        # Triangulate two ordered edges along their shorter diagonals.
        i=j=0
        while i+1<len(lo) or j+1<len(hi):
            def dist(p,q):
                return sum((v[p][k]-v[q][k])**2 for k in range(2))
            if j+1==len(hi) or (i+1<len(lo) and dist(lo[i+1],hi[j])<dist(lo[i],hi[j+1])):
                faces.append((lo[i],lo[i+1],hi[j]))
                i+=1
            else:
                faces.append((lo[i],hi[j+1],hi[j]))
                j+=1

    # Approach from the entrance between stove and repair desk.
    south=row(1690,1810,1980)
    turn=row(1807,1750,1790,1860,1960,2010)
    front=row(1834,1660,1780,1860,1965,2100,2185)
    strip([17,86,40],south)
    strip(south,turn)
    strip(turn,front)

    # West aisle, including Kit's side-entry animation at 1768,1865.
    west=front[:2]
    for y,left,right in [(1870,1630,1778),(1930,1620,1750),(2005,1620,1750),(2078,1660,1750)]:
        nxt=row(y,left,right)
        strip(west,nxt)
        west=nxt

    # East aisle, stair mouth and Ruby's east-facing entry at 1942,2046.
    # Pull the stair toe back from the console at 2270,1870.
    v[37]=(2220.,1928.,6120.)
    east=row(1908,1965,2060)
    strip(front[3:],east+[37])
    mid=row(1960,1965,2060)+[28]
    strip(east+[37],mid)
    upper=row(2020,1935,2010,2090)
    strip(mid,upper)
    north=row(2078,1930,1990,2060)
    strip(upper,north)

    # Cross behind the table to the west side of the shared bed.
    cross=row(2124,1715,1770,1850,1930,2000)
    strip(west+north,cross)
    bedside=row(2195,1724,1770)
    strip(cross[:2],bedside)
    strip(bedside,row(2250,1724,1770))
    assert len(faces)==len(slots)
    for i,face in zip(slots,faces):
        t[i]=(*face,65535,65535,65535,0x800)
    directed={}
    for i,r in enumerate(t):
        for j in range(3):
            edge=r[j],r[(j+1)%3]
            assert edge not in directed
            directed[edge]=i
    for i in slots+[27,60,65]:
        r=t[i]
        neighbors=[directed.get((r[(j+1)%3],r[j]),65535) for j in range(3)]
        t[i]=(*r[:3],*neighbors,r[6])
    for i in slots:
        p,q,r=(v[j] for j in t[i][:3])
        assert (q[0]-p[0])*(r[1]-p[1])>(q[1]-p[1])*(r[0]-p[0]), (i,p,q,r)
    for i,r in enumerate(t):
        for j in r[3:6]:
            assert j==65535 or i in t[j][3:6]
    covers=[i for i, in iter_unpack('<H',a['NVCA']) if i not in slots]
    a['NVCA']=b''.join(pack('H',i) for i in covers)

    # Retain the spatial index bounds and untouched entries. Index all bins
    # touched by the new triangle bounding boxes, including boundary cells.
    reindex=set(slots)|{60,72}
    grid=a['NVGD']
    n,dx,dy,x0,y0,*_=unpack('<I8f',grid[:36])
    new=grid[:36]
    pos=36
    for y in range(n):
        for x in range(n):
            size=unpack('<H',grid[pos:pos+2])[0]
            pos+=2
            ids=set(unpack('<%dH'%size,grid[pos:pos+size*2]))-reindex
            pos+=size*2
            for i in reindex:
                xs,ys,_=zip(*(v[j] for j in t[i][:3]))
                if (max(xs)>=x0+x*dx and min(xs)<=x0+(x+1)*dx and
                        max(ys)>=y0+y*dy and min(ys)<=y0+(y+1)*dy):
                    ids.add(i)
            new+=pack('H',len(ids))+b''.join(pack('H',i) for i in sorted(ids))
    assert pos==len(grid)
    a['NVGD']=new
    a['NVTR']=b''.join(pack('6HI',*r) for r in t)
    a['NVVX']=b''.join(pack('3f',*p) for p in v)
    a['DATA']=a['DATA'][:4]+pack('I',len(v))+a['DATA'][8:16]+pack('I',len(covers))+a['DATA'][20:]
    return record(b'NAVM',unpack('<I',blob[12:16])[0],
                  b''.join(sub(k.encode(),d) for k,d in a.items()))
