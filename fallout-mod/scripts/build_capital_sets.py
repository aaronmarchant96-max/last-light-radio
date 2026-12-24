"""Three ambient receivers. Run from TTW with a new output folder on Games."""
from pathlib import Path
import subprocess, sys, zlib
from build_listener import templates, field, group, pack, sub, record
from llr_records import records, fields

sets = [
    (0x601d6aa, 0xfa4e4558, 0x60403aa, 0xc8053a7a, 0, 9, 'nails1'),
    (0x60043a1, 0x25c04d1b, 0x602e905, 0x916cfef0, 3, 1, 'velvet'),
    (0x6017f43, 0x160e1c6d, 0x60a8605, 0x2877d9aa, 5, 1, 'moretti'),
]
base = 0x07000800
def plugin():
    wanted = {0x6054e8b:0x09a4d76d}
    for cell, crc, ref, check, *_ in sets:
        wanted.update({cell:crc,ref:check})
    src = {}
    for master in ('Fallout3.esm','TaleOfTwoWastelands.esm'):
        for tag,i,flags,path,data in records(Path('mods/Tale of Two Wastelands')/master,'ACTI CELL REFR'):
            if i in wanted:
                if flags & ~0x40000:
                    raise ValueError(hex(i))
                src[i] = data
    if {i:zlib.crc32(data) for i,data in src.items()} != wanted:
        raise ValueError('Unexpected TTW records')
    radio = sub(b'EDID','LLRCapitalReceiver')
    for key in (b'OBND',b'MODL'):
        radio += sub(key,field(src[0x6054e8b],key))
    sample = templates()[b'SOUN']
    sounds = cells = b''
    for n,(cell,_,ref,_,block,part,track) in enumerate(sets):
        sound = sub(b'EDID','LLRCapital'+track)+sub(b'OBND',bytes(12))
        sound += sub(b'FNAM',rf'fx\LastLight\Capital\{track}.wav')
        for key in (b'RNAM',b'SNDD'):
            sound += sub(key,field(sample,key))
        sounds += record(b'SOUN',base+1+n,sound)
        original = src[ref]
        if field(original,b'NAME') != pack('I',0x6054e8b):
            raise ValueError('Wrong radio')
        replacement = b''.join(sub(k.encode(),pack('I',base) if k=='NAME' else v) for k,v in fields(original))
        emitter = sub(b'NAME',pack('I',base+1+n))+sub(b'DATA',field(original,b'DATA'))
        refs = record(b'REFR',ref,replacement)+record(b'REFR',base+4+n,emitter)
        interior = record(b'CELL',cell,src[cell])+group(cell,6,group(cell,9,refs))
        cells += group(block,2,group(part,3,interior))
    header = sub(b'HEDR',pack('fII',1.34,28,0x807))+sub(b'CNAM','Last Light Radio')
    for name in 'FalloutNV DeadMoney HonestHearts OldWorldBlues LonesomeRoad GunRunnersArsenal Fallout3'.split():
        header += sub(b'MAST',name+'.esm')+sub(b'DATA',bytes(8))
    return record(b'TES4',0,header)+group(b'SOUN',0,sounds)+group(b'STAT',0,record(b'STAT',base,radio))+group(b'CELL',0,cells)

if __name__=='__main__':
    data = plugin()
    target = Path(sys.argv[1])
    target.mkdir()
    audio = target/'Sound/fx/LastLight/Capital'
    audio.mkdir(parents=True)
    for *_,track in sets:
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',f'RadioDominion/LastLight/Artists/{track}.flac',
                        '-af','highpass=f=240,lowpass=f=3700,volume=-2dB','-ac','1','-ar','22050',
                        '-c:a','pcm_s16le',str(audio/(track+'.wav'))],check=True)
    (target/'LastLightCapital.esp').write_bytes(data)
