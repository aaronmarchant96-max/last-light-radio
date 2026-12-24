"""Build local lip animation using the installed Numen tool in an isolated Wine prefix."""
from build_kit_visit import SCRIPT, segments, voice_path
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

def generate(raw, output):
    if not os.environ.get('WINEPREFIX') or os.environ.get('WINEARCH')!='win32':
        raise SystemExit('Set a dedicated 32-bit WINEPREFIX on Games before launch.')
    tools=Path('mods/Numen 1.7.1/NVSE/Plugins/Numen/LipGenerator')
    with tempfile.TemporaryDirectory(dir=raw) as work:
        for name in ('LipGenerator.exe','FonixData.cdf'):
            shutil.copyfile(tools/name,Path(work)/name)
        for i,(key,_,_) in enumerate(SCRIPT):
            for part,(line,_,_) in enumerate(segments(i),1):
                audio=output/voice_path(i,part)
                assert audio.exists()
                stem=f'{key}{part}'
                # Align to the decoded game asset, including its exact lead-in.
                subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(audio),
                                '-ac','1','-ar','44100',str(Path(work)/(stem+'.wav'))],check=True)
                subprocess.run(['wine','LipGenerator.exe',stem+'.wav',line],cwd=work,
                               check=True,timeout=45,stdout=subprocess.DEVNULL)
                data=(Path(work)/(stem+'.lip')).read_bytes()
                assert len(data)>128 and data[:4]==b'\x01\0\0\0'
                audio.with_suffix('.lip').write_bytes(data)
                print(stem,len(data),flush=True)

if __name__=='__main__':
    generate(*map(Path,sys.argv[1:]))
