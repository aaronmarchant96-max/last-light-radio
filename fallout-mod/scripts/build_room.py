"""From TTW with the staged director on PYTHONPATH. Arguments are voice folder, output folder."""
import json,sys,subprocess
from pathlib import Path
import director as d

calls,out=map(Path,sys.argv[1:])
root=d.ROOT
c=d.catalogue()
out.mkdir(exist_ok=True)
lines=json.loads((calls.parent/'lines.json').read_text())
pairs={'maybe':'1-inkspots_maybe','tour':'1-inkspots_maybe','fire':'1-inkspots_idont',
       'rain':'1-ellafitzgerald_into','flowers':'0-velvet','card':'0-Tickets','road':'0-road',
       'coffeef':'0-ferry','coffeem':'0-marsh'}
def pcm(p,*opts):
    return subprocess.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(p),
        *opts,'-ar','48000','-ac','2','-f','s16le','-'])
index={}
preview=bytearray()
for name,key in pairs.items():
    cue='coffee' if name.startswith('coffee') else name
    intro=b''.join(pcm(calls/(k+'.wav')) for k in lines if k.split('_')[1][:-1]==cue)
    assert 2<len(intro)/192000<40
    if name in ('flowers','card','road'):
        old=c['artist-'+dict(flowers='velvet',card='moretti',road='porch')[name]]
        song=pcm(old['source'])[round(old['lead']*48000)*4:]
    else:
        rec=c[key].get('plain',c[key])
        song=pcm(rec['source'],'-ss',str(rec['start']),'-t',str(rec['length']))
        assert abs(len(song)/192000-rec['length'])<.02
        song+=bytes(144000)
    data=intro+song
    path=out/(name+'.flac')
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar','48000','-ac','2','-i','-',
        '-c:a','flac',str(path)],input=data,check=True)
    assert pcm(path)==data
    index[name]=[key,len(intro)/192000,len(data)/192000]
    print(name,index[name],flush=True)
    if name!='coffeem':
        preview+=intro+bytes(192000)
(out/'index.json').write_text(json.dumps(index,indent=2)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar','48000','-ac','2','-i','-',
    '-b:a','160k',str(calls.parent/'Artist-intros.mp3')],input=preview,check=True)
