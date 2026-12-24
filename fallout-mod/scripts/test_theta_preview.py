import os, tempfile, wave
from pathlib import Path
from unittest.mock import patch, Mock
import director as d,theta_preview as t
os.environ['SDL_AUDIODRIVER']='dummy'
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'queued.wav'
 def make():
  with wave.open(str(p),'wb') as w:
   w.setparams((2,2,48000,0,'NONE','')); w.writeframes(bytes(192000*2))
 make()
 samples=iter([None,(False,6,30),(True,6,30),(True,6,30),(False,7,30),None,(True,1,30)])
 t.audition(p,lambda:next(samples,(True,1,30)),d.command,d.play.stop)
 assert not p.exists() and (p.parent/'reviewed.wav').exists()
 print('PASS silent playback, untune, missing state, retune, completion')
 make()
 ctx=d.initial()
 events=iter([(False,12,30),(True,12,30),(True,12,30),(True,12,30)])
 proc=Mock()
 proc.poll.return_value=None
 with patch.object(d,'save'),patch.object(d,'restore',return_value=ctx),patch.object(d,'read_clock',side_effect=events),patch.object(t,'audition') as a,patch.object(d.subprocess,'Popen',return_value=proc) as popen:
  try:d.run(p)
  except StopIteration:pass
  assert a.call_count==1 and popen.call_count==1
  assert str(p) not in popen.call_args.args[0]
 print('PASS once on tune, normal rotation resumes')
