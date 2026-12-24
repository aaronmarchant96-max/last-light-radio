"""Structural and audio checks for the private studio prototype. Run from TTW."""
from pathlib import Path
import subprocess,sys,struct
from build_studio import PLUGIN, MASTERS, TTW, YUP, CELL, ACTORS, GREETING, QUEST, TOPIC, LINES, lines, ref
from llr_records import fields, records

root = Path(sys.argv[1])
esp = root/PLUGIN
blob = esp.read_bytes()
def visit(start,end):
    n=0
    while start<end:
        t,size=struct.unpack_from('<4sI',blob,start)
        if t==b'GRUP':
            assert size>=24
            n+=visit(start+24,start+size)
            start+=size
        else:
            payload=blob[start+24:start+24+size]
            assert sum(6+len(v) for k,v in fields(payload))==size
            start+=24+size
        n+=1
    assert start==end
    return n

header=list(fields(blob[24:24+struct.unpack_from('<I',blob,4)[0]]))
_,count,nextid=struct.unpack('<fII',header[0][1])
assert visit(0,len(blob))==count+1==32
assert [v[:-5].decode() for k,v in header if k=='MAST']==MASTERS
assert all((TTW/(m+'.esm')).exists() for m in MASTERS)
rows=list(records(esp,'NPC_ CELL REFR ACHR DIAL INFO QUST'))
data={i:dict(fields(d)) for k,i,f,g,d in rows}
assert len(rows)==len(data)==21
assert set(data)==set(range(CELL,CELL+20))|{GREETING}
assert nextid==0x814
base=next(d for k,i,f,g,d in records(YUP,'DIAL') if i==GREETING)
override=next(d for k,i,f,g,d in rows if i==GREETING)
assert override.replace(b'QSTI\x04\x00'+ref(QUEST),b'')==base
assert data[CELL]['EDID']==b'LLRStudioTest\0'
assert data[QUEST]['DATA'][0]&1
assert data[TOPIC]['QSTI']==ref(QUEST)
assert [int.from_bytes(data[i]['NAME'],'little') for k,i,f,g,d in rows if k=='ACHR']==list(ACTORS)
assert sum(data[i].get('NAME')==ref(0x32) for i in data)==1
for k,i,f,g,d in rows:
    assert f==0
    if k in ('REFR','ACHR'):
        assert [(t,v) for t,v,_ in g[1:]]==[(2,8),(3,4),(6,CELL),(9,CELL)]
        assert len(data[i]['DATA'])==24
    if k=='INFO':
        n=i-CELL-5
        assert g[-1][:2]==(7,GREETING if n<2 else TOPIC)
        assert data[i]['QSTI']==ref(QUEST)
        assert struct.unpack('<If5I',data[i]['CTDA'])==(0,1,72,ACTORS[n%2],0,0,0)
        assert data[i].get('TCLT')==(ref(TOPIC) if n<2 else None)
for n,key,path in lines():
    assert data[CELL+5+n]['NAM1'][:-1].decode()==LINES[key]
    assert data[ACTORS[n%2]]['VTCK']==ref((0x19fd2,0x19fd5)[n%2])
    pcm=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(root/path),'-ar','16000','-ac','1','-f','s16le','-'])
    assert 1<len(pcm)/32000<14 and max(memoryview(pcm).cast('h'))>1000
    print(key,round(len(pcm)/32000,2))
print('PASS record sizes, IDs, masters, host conditions, greeting preservation and audio decoding')
