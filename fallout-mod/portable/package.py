"""Package only the named runtime and verified station assets."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED

stage,out=map(Path,sys.argv[1:])
src=Path(__file__).resolve().parent
out.mkdir(parents=True,exist_ok=True)
with ZipFile(Path(os.environ['W'])/'python.zip') as python:
    runtime=['LastLight/'+name for name in python.namelist()]
    for name in python.namelist():
        if python.read(name)!=(stage/'LastLight'/name).read_bytes():
            raise ValueError(name)
runtime+=['LastLight/audio.dll','LastLight/README.md','LastLight/miniaudio-license.txt',
          'NVSE/Plugins/LastLight.dll']
for files,base,prefix in [(list((src/'runtime').glob('*.py')),src/'runtime','LastLight/'),
                         (list((src/'bridge').rglob('*.txt')),src/'bridge','')]:
    for f in files:
        name=prefix+f.relative_to(base).as_posix()
        if f.read_bytes()!=(stage/name).read_bytes():
            raise ValueError(name)
        runtime.append(name)
manifest='LastLight/station.json'
expected=json.loads((stage/manifest).read_text())['files']
bank=[manifest]+['LastLight/bank/'+f for f in expected]
sums=[]
for label,names in [('runtime',runtime),('bank',bank)]:
    path=out/('Last-Light-Portable-0.1-'+label+'.zip')
    tmp=path.with_suffix('.part')
    with ZipFile(tmp,'w') as z:
        for name in sorted(names):
            if shutil.disk_usage(out).free<1400*1024**2:
                raise OSError('Games volume reserve')
            data=(stage/name).read_bytes()
            if name.startswith('LastLight/bank/') and hashlib.sha256(data).hexdigest()!=expected[Path(name).name]:
                raise ValueError(name)
            z.writestr(ZipInfo(name),data,compress_type=ZIP_STORED if '/bank/' in name else ZIP_DEFLATED)
    with ZipFile(tmp) as z:
        for name in names:
            if z.read(name)!=(stage/name).read_bytes():
                raise ValueError(name)
    tmp.replace(path)
    with path.open('rb') as f:
        sums.append(hashlib.file_digest(f,'sha256').hexdigest()+'  '+path.name)
(out/'SHA256SUMS').write_text('\n'.join(sums)+'\n')
print(*sums,sep='\n')
