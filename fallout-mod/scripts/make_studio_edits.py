"""From LastLight, build local playback copies. Keep the original radio masters."""
import hashlib, wave
from pathlib import Path
out=Path('StudioEdits')
out.mkdir(exist_ok=True)
for src,checksum,dest,start,duration in [
 ('VelvetValentines/day.wav','a642bbc71856a83dde6ddb7b4ff0c98ea3455b3058cc08f77e80eebb741de053','day.wav',14.75,.96),
 ('Mama/Ruby-Mercer-Live.wav','fe5ca343b639a84873e029d69ba107274c330c8995d3646f46118831e19c9878','Ruby-Mercer-Live.wav',349.88,1.44)]:
 assert hashlib.sha256(Path(src).read_bytes()).hexdigest()==checksum
 with wave.open(src) as w:
  rate=w.getframerate()
  params=w.getparams()
  before=w.readframes(round(start*rate))
  w.readframes(round(duration*rate))
  after=w.readframes(w.getnframes())
 with wave.open(str(out/dest),'wb') as w:
  w.setparams(params)
  w.writeframes(before+after)
 with wave.open(str(out/dest)) as w:
  assert w.readframes(w.getnframes())==before+after
  print(dest,w.getnframes()/rate,hashlib.sha256((out/dest).read_bytes()).hexdigest())
