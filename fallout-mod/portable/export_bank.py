"""Build a private local test bank from an installed Last Light workspace."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys

# No game recordings or show masters in the bank. Resolve these through Data.
STOCK = {
    '0-6':'radio/licensed/mus_coleporter_anything',
    '0-19':'radio/licensed/mus_bobcrosby_happy',
    '0-27':'radionv/MUS_Big_Iron',
    '0-35':'radionv/MUS_Jingle_Jangle_Jingle',
    '1-4':'radionv/MUS_Blue_Moon',
    '1-16':'radionv/MUS_Johnny_Guitar',
    '1-19':'radionv/MUS_Stars_Of_The_Midnight_Range',
    '1-inkspots_idont':'radio/licensed/mus_inkspots_idont',
    '1-inkspots_maybe':'radio/licensed/mus_inkspots_maybe',
    '1-ellafitzgerald_into':'radio/licensed/mus_ellafitzgerald_into',
}
# Exact source offsets approved for extraction from the two mixed programs.
CUTS = {
    '0-7': (466.23, 59.440000),
    '0-15': (1018.63, 211.410000),
    '0-16': (1230.4, 94.440000),
    '0-25': (1954.63, 196.200000),
    '0-28': (2565.88, 62.600000),
    '0-32': (2813.43, 198.400000),
    '1-10': (424.61, 198.400000),
    '1-28': (2065.7, 196.200000),
    '0-9': (559.85, 100.180000),
    '0-22': (1655.3, 279.260000),
    '0-33': (3036.77, 273.980000),
    '0-36': (3535.14, 302.220000),
    '1-11': (3036.77, 273.980000),
    '1-20': (3535.14, 302.220000),
    '1-24': (1655.3, 279.260000),
}


def main():
    ttw, out = (Path(s).resolve() for s in sys.argv[1:])
    os.chdir(ttw)
    src = ttw/'RadioDominion/LastLight'
    sys.path.insert(0,str(src))
    import director as d
    import purity_radio
    clips = d.catalogue()
    d.frank_radio.register(clips,src/'Frank')
    purity_radio.News(clips,src/'Purity',ttw)
    d.register_theta(clips,src/'ThetaSerial')
    if len(clips)!=207 or not STOCK.keys()<=clips.keys():
        raise ValueError('Review source edition before export')
    bank=out/'bank'
    bank.mkdir(parents=True,exist_ok=True)
    jobs={}
    masters={Path(p).resolve() for p in d.play.tracks.values()}
    def convert(key,c):
        item={k:v for k,v in c.items() if k not in ('source','plain','after')}
        if key in STOCK:
            item.update(stock=STOCK[key]+'.mp3',start=0.)
            return item
        path=Path(c.get('source',d.play.tracks[c['key']])).resolve()
        cut=None
        if path in masters:
            if CUTS.get(key)!=(c['start'],round(c['length'],6)):
                raise ValueError((key,c['start']))
            cut=(c['start'],c['length'])
            item['start']=0.
        elif not path.is_relative_to(src) and path.name!='That-Old-Road-OBS.flac':
            raise ValueError(path)
        sig=(path,cut)
        if sig not in jobs:
            suffix='.flac' if cut or path.suffix.lower()=='.wav' else path.suffix.lower()
            if suffix not in ('.mp3','.flac'):raise ValueError(path)
            jobs[sig]=f'{len(jobs):03d}'+suffix
        item['file']=jobs[sig]
        for mode in ('plain','after'):
            if mode in c: item[mode]=convert(key,c[mode])
        return item
    # These four mixes already contain stock recordings, including transition audio.
    public={k:convert(k,v) for k,v in clips.items() if v.get('record') not in STOCK}
    assert len(public)==203
    def write(job):
        (path,cut),name=job
        if shutil.disk_usage(bank).free<1500*1024**2:
            raise OSError('Games volume reserve')
        dest=bank/name
        if cut or path.suffix.lower()=='.wav':
            seek=['-ss',str(cut[0]),'-t',str(cut[1])] if cut else []
            subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',str(path),
                *seek,'-map','0:a:0','-map_metadata','-1','-threads','1',
                '-c:a','flac','-compression_level','5',str(dest)],check=True)
        else:shutil.copyfile(path,dest)
        return name,hashlib.sha256(dest.read_bytes()).hexdigest()
    with ThreadPoolExecutor(3) as pool:
        digests=dict(pool.map(write,jobs.items()))
    if {f.name for f in bank.iterdir()}!=set(digests):
        raise ValueError('Unexpected file in bank')
    (out/'station.json').write_text(json.dumps(dict(clips=public,files=digests),indent=1))
    print('blocks',len(public),'files',len(jobs),'bytes',sum(f.stat().st_size for f in bank.iterdir()))


if __name__=='__main__':main()
