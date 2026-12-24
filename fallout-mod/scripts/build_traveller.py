"""Build an unplaced Traveller for local inspection from TTW."""
from llr_records import fields, records, nv, name
from build_listener import pack, sub, record, group
from pathlib import Path

items = {0x103B1C: ('NVStarBottleCap',21), 0x10D8DB: ('BountyHunterDuster',1),
         0x2DD80: ('OutfitLucasSimmsHat',1)}
found = {i:name(dict(fields(d))) for _,i,_,_,d in records(nv,'MISC ARMO') if i in items}
assert found == {i:n for i,(n,count) in items.items()}
base = next(d for _,i,_,_,d in records(nv,'NPC_') if i==0x1532FD)
assert name(dict(fields(base)))=='NVProspectorMale'
body = bytearray()
for tag,v in fields(base):
    if tag in ('CNTO','PKID','SNAM','SCRI','TPLT'):
        continue
    if tag=='EDID':
        v='LLRTraveller'
    if tag=='FULL':
        v='Traveller'
    if tag=='ACBS':
        v=pack('I',0x10)+v[4:-2]+bytes(2)
    if tag=='AIDT':
        for i,(_,count) in items.items():
            body.extend(sub(b'CNTO',pack('Ii',i,count)))
    body.extend(sub(tag.encode(),v))
header=sub(b'HEDR',pack('fII',1.34,2,0x801))+sub(b'MAST',nv.name)+sub(b'DATA',bytes(8))
path=Path('../tmp/llr-lindon/LLRTraveller.esp')
path.write_bytes(record(b'TES4',0,header)+group(b'NPC_',0,record(b'NPC_',0x01000800,body)))
[(tag,fid,flags,groups,data)] = records(path,'NPC_ ACHR')
assert tag=='NPC_' and dict(fields(data))['FULL']==b'Traveller\0'
assert [v for k,v in fields(data) if k=='CNTO']==[pack('Ii',i,n) for i,(_,n) in items.items()]
print('PASS unplaced Traveller, one stack of 21 star caps, placeholder clothing')
