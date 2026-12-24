from pathlib import Path
import os
os.chdir('../test18')
exec(Path('build.py').read_text().split('def publish')[0])
p='../serial19/ThetaSerial/'
assert read('Part 1.wav').startswith(a)
emit(p+'1',read('Part 1.wav'))
intro=a[:round(24.5*r)*6]
emit(p+'2',intro+kit(8)+silence(.12)+b+silence(.55)+kit(7)+silence(1))
c=read('../reel3final/reel3.wav','b97ac04fde6cdb5a91f345769594df062ffd6df209ad01d24c4b751af21b5479')
emit(p+'3',intro+kit(1)+silence(.58)+c)
