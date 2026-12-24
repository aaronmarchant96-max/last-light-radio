"""Build Kit's optional conversation for the isolated island and dialogue lab."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

from build_listener import group, pack, record, sub
from build_island import load_records
from build_studio import MASTERS as BASE, GREETING, ref
from llr_records import fields, records

MOD = Path('mods/Last Light - Island Test')
LAB = Path('mods/Last Light - Studio Lab/LLRStudio.esp')
ISLAND = MOD / 'LastLightIsland.esp'
PLUGIN = 'LLRKitVisit.esp'
MASTERS = [m+'.esm' for m in BASE] + [LAB.name, ISLAND.name]
LOCAL = len(MASTERS) << 24
KIT = ((len(MASTERS)-1) << 24) | 0x803
QUEST = LOCAL | 0x800
SCRIPT = json.loads(Path(__file__).with_name('studio').joinpath('kit_visit.json').read_text())
TOPICS = {key: LOCAL+0x810+i for i,(key,q,_) in enumerate(SCRIPT) if q}
MAIN = ['Air','Home','Road','Call','Late','Quiet','Bye']
BRANCH = {'Home':['Len'], 'Len':['First'], 'Road':['Band'], 'Air':['Band']}
EXIT = {'Quiet','Bye'}


def links(key):
    if key in EXIT:
        return []
    return BRANCH.get(key, []) + [t for t in MAIN if t != key]


# Keep the full performance together whenever it fits one subtitle.
# Reduce the low-mid buildup in Kit's synthesized speech for close conversation.
DIRECT_EQ = ('highpass=f=62,equalizer=f=245:t=q:w=1.1:g=-4.5,'
             'treble=g=4.5:f=1600,alimiter=limit=0.88:level=0:latency=1')

# Pause boundaries in seconds in the selected studio takes.
BREAKS = {
    'Road': ('Used to lie', 7.05, 7.44),
    'Home': ('Ruby walked', 5.47, 6.45),
    'First': ('I sat', 5.13, 5.80),
    'Late': ('If you picture', 4.61, 4.61),
}


def segments(i):
    key, _, line = SCRIPT[i]
    if key not in BREAKS:
        return [(line,0,None)]
    prefix,end,start = BREAKS[key]
    j = line.index(prefix)
    return [(line[:j].rstrip(),0,end),(line[j:],start,None)]


def voice_path(i, part):
    key, question, _ = SCRIPT[i]
    topic = 'KV'+key if question else 'GREETING'
    return Path('sound/Voice') / PLUGIN / 'MaleOld01' / f'KitVisit_{topic}_{0x900+i:08X}_{part}.ogg'


def response(i, previous=0):
    key, _, text = SCRIPT[i]
    data = sub(b'DATA',pack('4B',0,0,int(key in EXIT),0))
    data += sub(b'QSTI',ref(QUEST)) + sub(b'PNAM',ref(previous))
    for part,(line,_,_) in enumerate(segments(i),1):
        assert len(line.encode('ascii')) <= 149
        data += sub(b'TRDT',pack('6I',0,50,0,part,0,1))
        data += sub(b'NAM1',line) + sub(b'NAM2','') + sub(b'NAM3','')
    data += sub(b'CTDA',pack('If5I',0,1.,72,KIT,0,0,0))
    if key in ('Day','Night'):
        # GetCurrentTime >= 6 or < 6. Conditions are evaluated on the speaker.
        data += sub(b'CTDA',pack('If5I',0x60 if key=='Day' else 0x80,6.,18,0,0,0,0))
    for target in links(key):
        data += sub(b'TCLT',ref(TOPICS[target]))
    empty = sub(b'SCHR',bytes(18)+bytes([1,0]))
    return record(b'INFO',LOCAL+0x900+i,data+empty+sub(b'NEXT',b'')+empty)


def build():
    if hashlib.sha256(LAB.read_bytes()).hexdigest() != 'aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe':
        raise ValueError('Review the lab GREETING and master list before rebuilding')
    _,kit = load_records(ISLAND,{0x0e000803})[0x0e000803]
    actor = dict(fields(kit))
    assert actor['EDID']==b'LLRIslandKit\0' and actor['VTCK']==ref(0x19fd2)
    original = load_records(LAB,{GREETING})[GREETING][1]
    token = sub(b'FULL','GREETING')
    assert original.count(token)==1
    greeting = original.replace(token,sub(b'QSTI',ref(QUEST))+token)
    dialog = record(b'DIAL',GREETING,greeting)
    dialog += group(GREETING,7,response(0)+response(1,LOCAL+0x900))
    for i,(key,question,text) in enumerate(SCRIPT):
        if not question:
            continue
        topic = sub(b'EDID','KV'+key)+sub(b'QSTI',ref(QUEST))+sub(b'FULL',question)
        topic += sub(b'PNAM',pack('f',80.-i))+sub(b'DATA',bytes(2))
        dialog += record(b'DIAL',TOPICS[key],topic)+group(TOPICS[key],7,response(i))
    quest = sub(b'EDID','KitVisit')+sub(b'DATA',pack('BB6x',1,88))
    body = group(b'DIAL',0,dialog)+group(b'QUST',0,record(b'QUST',QUEST,quest))
    count = 2 + 2*(1+len(TOPICS)) + len(SCRIPT) + 1
    header = sub(b'HEDR',pack('fII',1.34,count,LOCAL+0x900+len(SCRIPT)))+sub(b'CNAM','Last Light Radio')
    for name in MASTERS:
        header += sub(b'MAST',name)+sub(b'DATA',bytes(8))
    return record(b'TES4',0,header)+body


def check(root):
    path = root/PLUGIN
    assert path.read_bytes()==build()
    rows = list(records(path,'DIAL INFO QUST'))
    assert len(rows)==len(set(i for _,i,*_ in rows))==2+len(TOPICS)+len(SCRIPT)
    assert [i for _,i,*_ in rows if i<LOCAL]==[GREETING]
    reached = set(MAIN)
    for key in MAIN+['Len']:
        reached.update(links(key))
    assert reached == set(TOPICS)
    for t,n,_,groups,data in rows:
        if t!='INFO':
            continue
        i=n-LOCAL-0x900
        key,q,txt=SCRIPT[i]
        assert groups[-1][1]==TOPICS.get(key,GREETING)
        tags=list(fields(data))
        assert b' '.join(v[:-1] for k,v in tags if k=='NAM1')==txt.encode()
        assert [v for k,v in tags if k=='CTDA'][0]==pack('If5I',0,1.,72,KIT,0,0,0)
        assert [v for k,v in tags if k=='TCLT']==[ref(TOPICS[x]) for x in links(key)]
        for part in range(1,len(segments(i))+1):
            audio = root/voice_path(i,part)
            result = subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(audio),'-f','s16le','-'])
            assert len(result)>24000


if __name__=='__main__':
    src,root=map(Path,sys.argv[1:])
    if str(src)=='check':
        check(root)
    else:
        blob=build()
        root.mkdir(exist_ok=False)
        for i,(key,_,_) in enumerate(SCRIPT):
            for part,(_,start,end) in enumerate(segments(i),1):
                dst=root/voice_path(i,part)
                dst.parent.mkdir(parents=True,exist_ok=True)
                trim=['-ss',str(start)] + (['-to',str(end)] if end else [])
                subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(src/(key+'_kit.wav')),
                                *trim,'-af',DIRECT_EQ,'-ar','24000','-ac','1','-c:a','libvorbis','-q:a','8',str(dst)],check=True)
        (root/PLUGIN).write_bytes(blob)
        check(root)
    print('Validated',sum(len(segments(i)) for i in range(len(SCRIPT))),'voice files and',len(TOPICS),'topics')
