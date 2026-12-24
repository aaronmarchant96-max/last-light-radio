"""Build local lip animation for Ruby's dialogue using Numen LipGenerator in a 32-bit Wine prefix."""
from build_ruby_visit import BARKS, HELLO, SCRIPT, bark_path, segments, voice_path
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile


def generate(raw, output):
    if not os.environ.get('WINEPREFIX') or os.environ.get('WINEARCH') != 'win32':
        raise SystemExit('Set a dedicated 32-bit WINEPREFIX on Games before launch.')
    tools = Path('mods/Numen 1.7.1/NVSE/Plugins/Numen/LipGenerator')
    jobs = []
    for i, (key, _, _) in enumerate(SCRIPT):
        for part, (line, _, _) in enumerate(segments(i), 1):
            jobs.append((output / voice_path(i, part), f'{key}{part}', line))
    for who, key, topic, line, fid in BARKS:
        if who != 'Ruby':
            continue
        name = 'HELLO' if topic == HELLO else 'GOODBYE'
        jobs.append((output / bark_path(who, name, fid), f'Bark{key}', line))
    with tempfile.TemporaryDirectory(dir=raw) as work:
        for name in ('LipGenerator.exe', 'FonixData.cdf'):
            shutil.copyfile(tools / name, Path(work) / name)
        for audio, stem, line in jobs:
            assert audio.exists()
            # Align to the decoded game asset, including its exact lead-in.
            subprocess.run(
                ['ffmpeg', '-v', 'error', '-xerror', '-i', str(audio),
                 '-ac', '1', '-ar', '44100', str(Path(work) / (stem + '.wav'))],
                check=True
            )
            subprocess.run(
                ['wine', 'LipGenerator.exe', stem + '.wav', line],
                cwd=work, check=True, timeout=45, stdout=subprocess.DEVNULL
            )
            data = (Path(work) / (stem + '.lip')).read_bytes()
            assert len(data) > 128 and data[:4] == b'\x01\0\0\0'
            audio.with_suffix('.lip').write_bytes(data)
            print(stem, len(data), flush=True)


if __name__ == '__main__':
    generate(*map(Path, sys.argv[1:]))
