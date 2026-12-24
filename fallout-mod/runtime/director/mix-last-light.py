from pathlib import Path as P
import subprocess,wave
root=P.home()/'Games/RadioDominion/kit-elevenlabs'
mix=(root/'mix-christmas-final.py').read_text()
needle="read('skiesintro' if i==28"
assert mix.count(needle)==1
mix=mix.replace(needle,"read('stationident' if i==29 else 'skiesintro' if i==28")
needle="('Happy Times',read('happy')),"
assert mix.count(needle)==1
mix=mix.replace(needle,needle+"('Last Light ident',speech([29],a)),")
(root/'mix-last-light-final.py').write_text(mix)
with (root/'cue.txt').open('w') as log:subprocess.run(['python3','mix-last-light-final.py'],cwd=root,stdout=log,check=True)
with wave.open(str(root/'RadioDominion01.wav')) as w:
 sec=w.getnframes()/w.getframerate()
 assert 2380<sec<2450
 print('duration',sec)
