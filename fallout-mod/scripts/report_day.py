"""Report evidence from the last uninterrupted Day Test load. Never control actors."""
from collections import defaultdict
from math import dist
from pathlib import Path
import sys


def report(text):
    lines=text.splitlines()
    start=max(i for i,line in enumerate(lines) if line.startswith('LOAD '))
    header=lines[start].split()
    indices=dict(zip(header[2::2],map(int,header[3::2])))
    island=indices['island']
    if not (0<island<indices['visit']<255 and island<indices['ferry']<255
            and 0<indices['studio']<indices['visit']):
        raise ValueError('Unexpected load order '+str(indices))
    seen=defaultdict(set)
    anchors={}
    warnings=[]
    count=0
    for line in lines[start+1:]:
        if not line.strip(): continue
        tag,day,hour,person,cell,pkg,action,seat,x,y,z,sit,sleep=line.split()
        if tag!='ACT': raise ValueError(line)
        actor=int(person)
        who=('Kit','Ruby')[actor]
        room,task,chair=(int(v,16) for v in (cell,pkg,seat))
        coord=tuple(map(float,(x,y,z)))
        count+=1
        if int(action)==0 and not int(sit) and not int(sleep):
            prev=anchors.get(actor)
            if prev and prev[:2]==[room,task] and dist(coord,prev[2])<10:
                prev[3]+=1
                if prev[3]==5:
                    warnings.append(f'{who} at {hour} travel stalled? {coord} package {pkg}')
            else:
                anchors[actor]=[room,task,coord,0]
        else:
            anchors.pop(actor,None)
        if any(v>>24!=island for v in (task,chair)): continue
        local=chair&0xffffff
        h=int(float(hour))
        target=task&0xffffff
        if int(sleep)==3 and local==0x874 and target==0xb40+4*actor:
            seen[who].add('sleep')
        if int(sit)!=3: continue
        if local==0x85a+actor:
            if h==6 and target==0xd81+actor: seen[who].add('breakfast')
            if h==19 and target==0xb41+4*actor: seen[who].add('supper')
        if local==0x9a8+actor and h==20 and target==0xd83+actor:
            seen[who].add('dock')
        if local==0x884+actor and 0xb48<=target<=0xb4f:
            seen[who].add('studio')
            if h==21: seen[who].add('evening studio')
    if not count: raise ValueError('No samples after LOAD')
    return seen,warnings


if __name__=='__main__':
    observed,alerts=report(Path(sys.argv[1]).read_text())
    for who in ('Kit','Ruby'):
        print(who,'observed',sorted(observed[who]),'unverified',
              sorted({'breakfast','supper','dock','studio','evening studio','sleep'}-observed[who]))
    for alert in alerts: print(alert)
