"""Build a local two-host dialogue lab using TTW assets. Run from Games/TTW."""
from pathlib import Path
import json
import math
import subprocess
import sys
import zlib
from build_listener import group, pack, record, sub
from llr_records import records, fields

TTW = Path('mods/Tale of Two Wastelands')
YUP = Path('mods/YUPTTW 13.9.1/YUPTTW.esm')
PLUGIN = 'LLRStudio.esp'
LINES = json.loads(Path(__file__).with_name('studio').joinpath('lines.json').read_text())
MASTERS = ('FalloutNV DeadMoney HonestHearts OldWorldBlues LonesomeRoad GunRunnersArsenal '
           'Fallout3 Anchorage ThePitt BrokenSteel PointLookout Zeta TaleOfTwoWastelands YUPTTW').split()
CELL = len(MASTERS) << 24 | 0x800
QUEST, TOPIC = CELL+1, CELL+2
GREETING = 0xc8
VOICES = ('MaleOld01','FemaleOld01')
ACTORS = (CELL+3,CELL+4)
QUESTION = 'Did you two ever play for a crowd?'


def ref(value):
    return pack('I',value)


def speaker(template, female):
    # Only the generic test NPC schema is supported. No actor scripts or factions.
    who = ('Kit','Ruby')[female]
    src = dict(fields(template))
    if set(src) != set(('EDID OBND FULL MODL ACBS VTCK RNAM EAMT CNTO AIDT CNAM DATA '
                       'DNAM HNAM LNAM ENAM HCLR NAM4 FGGS FGGA FGTS NAM5 NAM6 NAM7').split()):
        raise ValueError('Unexpected NPC template')
    src.update(EDID='LLRLab'+who, FULL=who+' Mercer', RNAM=ref(0x42c3),
               ACBS=ref(0x12+female)+src['ACBS'][4:], VTCK=ref((0x19fd2,0x19fd5)[female]),
               CNAM=ref(0x15672), CNTO=pack('Ii',(0x2b385,0x18de5)[female],1),
               HNAM=ref((0xa9d6f,0x32d37)[female]), ENAM=ref((0x4256,0x4252)[female]),
               HCLR=(bytes([120,118,110,0]),bytes([106,72,58,0]))[female],
               AIDT=bytes([0,1,50,50])+bytes(16))
    for key in ('FGGS','FGGA','FGTS'):
        src[key]=bytes(len(src[key]))
    return record(b'NPC_',ACTORS[female],b''.join(sub(t.encode(),v) for t,v in src.items()))


def lines():
    for n,key in enumerate(('kit','ruby','kit_reply','ruby_hat')):
        topic = 'GREETING' if n<2 else 'LLRStage'
        path = Path('Sound/Voice')/PLUGIN/VOICES[n%2]/f'LLRVisit_{topic}_{0x805+n:08X}_1.ogg'
        yield n,key,path


def response(n,key):
    # GetIsID == 1 on the speaker. Only the greeting links to the question.
    data = sub(b'DATA',pack('4B',0,0,int(n>=2),0))+sub(b'QSTI',ref(QUEST))
    data += sub(b'TRDT',pack('6I',0,50,0,1,0,1))
    data += sub(b'NAM1',LINES[key])+sub(b'NAM2','')+sub(b'NAM3','')
    data += sub(b'CTDA',pack('If5I',0,1.,72,ACTORS[n%2],0,0,0))
    if n<2:
        data += sub(b'TCLT',ref(TOPIC))
    empty = sub(b'SCHR',bytes(18)+bytes([1,0]))
    return record(b'INFO',CELL+5+n,data+empty+sub(b'NEXT',b'')+empty)


def build():
    templates={i:d for k,i,f,g,d in records(TTW/'FalloutNV.esm','NPC_ CELL')
               if i in (0x108c47,0x108c48,0xe5cce)}
    original=next(d for k,i,f,g,d in records(YUP,'DIAL') if i==GREETING)
    if zlib.crc32(original)!=0x92a32f72:
        raise ValueError('Review the GREETING record for this YUPTTW version')
    greeting = original.replace(sub(b'FULL','GREETING'),sub(b'QSTI',ref(QUEST))+sub(b'FULL','GREETING'))
    if len(greeting)!=len(original)+10:
        raise ValueError('Missing greeting')
    topic = sub(b'EDID','LLRStage')+sub(b'QSTI',ref(QUEST))+sub(b'FULL',QUESTION)
    topic += sub(b'PNAM',pack('f',50.))+sub(b'DATA',bytes(2))
    info=[response(n,key) for n,key,_ in lines()]
    dialog = record(b'DIAL',GREETING,greeting)+group(GREETING,7,b''.join(info[:2]))
    dialog += record(b'DIAL',TOPIC,topic)+group(TOPIC,7,b''.join(info[2:]))
    quest = sub(b'EDID','LLRVisit')+sub(b'DATA',pack('BB6x',1,75))
    npcs=b''.join(speaker(templates[0x108c48-n],n) for n in range(2))

    # Standalone interior. New references only, no doors into existing cells.
    placements = [
        (0x4623a,0,0,0,0), (0x32,0,-170,5,0),
        (0x199b0,0,56,1,0), (0xea227,-43,56,56,180), (0xea228,44,56,56,180),
        (0x28fa2,-164,170,1,180), (0x28fa2,164,170,1,180),
        (0x3bf7,0,-45,165,0), (0x3bf7,0,175,165,0),
        (ACTORS[0],-111,6,5,150), (ACTORS[1],111,6,5,210)]
    refs=b''
    for n,(base,x,y,z,yaw) in enumerate(placements):
        data=sub(b'NAME',ref(base))+sub(b'DATA',pack('6f',x,y,z,0.,0.,math.radians(yaw)))
        refs+=record(b'ACHR' if base in ACTORS else b'REFR',CELL+9+n,data)
    cell=sub(b'EDID','LLRStudioTest')+sub(b'FULL','Last Light - Studio Test')
    cell+=sub(b'DATA',bytes([1]))+sub(b'XCLL',dict(fields(templates[0xe5cce]))['XCLL'])
    inside=record(b'CELL',CELL,cell)+group(CELL,6,group(CELL,9,refs))
    body=group(b'NPC_',0,npcs)+group(b'CELL',0,group(8,2,group(4,3,inside)))
    body+=group(b'DIAL',0,dialog)+group(b'QUST',0,record(b'QUST',QUEST,quest))
    header=sub(b'HEDR',pack('fII',1.34,31,0x809+len(placements)))+sub(b'CNAM','Last Light Radio')
    for master in MASTERS:
        header+=sub(b'MAST',master+'.esm')+sub(b'DATA',bytes(8))
    return record(b'TES4',0,header)+body


if __name__=='__main__':
    raw,out=map(Path,sys.argv[1:])
    blob=build()
    out.mkdir()
    for _,key,path in lines():
        (out/path).parent.mkdir(parents=True,exist_ok=True)
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(raw/(key+'.wav')),
                        '-ar','44100','-ac','1','-c:a','libvorbis','-q:a','6',str(out/path)],check=True)
    (out/PLUGIN).write_bytes(blob)
