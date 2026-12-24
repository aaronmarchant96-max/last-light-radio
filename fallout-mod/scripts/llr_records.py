import struct as s,mmap,zlib
from pathlib import Path
nv=Path('../steam-library/steamapps/common/Fallout New Vegas/Data/FalloutNV.esm')
def fields(d):
 p=0
 while p<len(d):
  k,l=s.unpack_from('<4sH',d,p);p+=6
  yield k.decode(),d[p:p+l]
  p+=l
def walk(b,p,end,groups,tags):
 while p<end:
  k,n,f,i=s.unpack_from('<4sIII',b,p)
  if k==b'GRUP':
   if groups or b[p+8:p+12] in tags:
    yield from walk(b,p+24,p+n,groups+[(i,f,p)],tags)
   p+=n;continue
  if k in tags:
   d=b[p+24:p+24+n]
   if f&0x40000:d=zlib.decompress(d[4:])
   yield k.decode(),i,f,groups,d
  p+=n+24
def records(file,tags):
 with open(file,'rb') as h:
  with mmap.mmap(h.fileno(),0,access=mmap.ACCESS_READ) as b:
   yield from walk(b,0,len(b),[],set(tags.encode().split()))
def name(d):return d.get('EDID',b'').rstrip(b'\0').decode('latin1')
