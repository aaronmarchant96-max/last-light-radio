import wave,subprocess,hashlib,os,shutil,struct,math
from pathlib import Path
from array import array
os.chdir(Path(__file__).resolve().parent)
p=Path('DayMaster.wav')
c=Path('cue.txt')
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='3bd55da273709397b23a71a771f8b65eef702fe3c163e2e3c9d9a0fb683ae101'
assert old[36:40]==b'data'
audio=array('h',subprocess.check_output(['ffmpeg','-v','error','-i','../music-inbox/Duck_Cover_and_Fight.mp3','-ar','44100','-ac','1','-f','s16le','-']))
assert 210<len(audio)/44100<213
rms=math.sqrt(sum(x*x for x in audio)/len(audio))
gain=32767*10**(-17.8/20)/rms
cap=21000
def level(x):
 v=abs(x)*gain
 return round(math.copysign(v if v<=cap else cap+6000*math.tanh((v-cap)/6000),x))
clip=array('h',map(level,audio))
print('seconds',len(clip)/44100,'peak',max(map(abs,clip)),'rms',math.sqrt(sum(x*x for x in clip)/len(clip)))
payload=clip.tobytes()+bytes(31752)
offset=44+round(698.27*44100)*2
header=bytearray(old[:44])
for idx in (4,40):struct.pack_into('<I',header,idx,struct.unpack_from('<I',old,idx)[0]+len(payload))
lines=[]
for line in c.read_text().splitlines():
 name,t,d=line.rsplit(' ',2)
 if name=='Capital features and commercials':lines.append(f'Duck, Cover & Fight! {t} {len(clip)/44100:.2f}')
 if float(t)>=698.27:line=f'{name} {float(t)+len(payload)/88200:.2f} {d}'
 lines.append(line)
assert sum('Duck, Cover' in x for x in lines)==1
shutil.copyfile(c,'cue-before-duck.txt')
tmp=Path('DayMaster.duck.tmp')
assert shutil.disk_usage('.').free-len(old)-len(payload)>2**30+4000000
try:
 with tmp.open('xb') as f:
  f.write(header);f.write(old[44:offset]);f.write(payload);f.write(old[offset:]);f.flush();os.fsync(f.fileno())
 with wave.open(str(tmp)) as w:print('day',w.getnframes()/44100)
 with tmp.open('rb') as f:
  for x in (header,old[44:offset],payload,old[offset:]):assert f.read(len(x))==x
 tmp.replace(p)
finally:
 if tmp.exists():tmp.unlink()
c.write_text('\n'.join(lines)+'\n')
