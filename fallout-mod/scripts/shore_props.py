"""Original shoreline props. Use the existing harbor material atlas."""
from math import sin, cos, pi
from pathlib import Path
from build_listener import record,sub,pack

# Coordinates relative to the south eave. RainBarrel ends at local (0,38,165).
OUTLETS=(-130,100)
MODELS={
    'ChoppingBlock':(0xd97,(-28,-28,-2,28,28,47)),
    'BedLamp':(0xd96,(-5,-10,-20,29,10,6)),
    'PierCleat':(0xd90,(-15,-6,0,15,6,10)),
    'BaitChest':(0xd91,(-23,-15,0,23,15,29)),
    'PowerBay':(0xd92,(-199,-191,-12,200,181,310)),
    'GardenBed':(0xd93,(-70,-29,-4,70,29,63)),
    'NetFloats':(0xd94,(-63,-5,72,63,5,97)),
    'CableRun':(0xd95,(-12,-14,-4,12,365,140)),
}

def statics(mod):
    out=b''
    for key,(fid,bounds) in MODELS.items():
        out+=record(b'STAT',mod|fid,sub(b'EDID','LLR'+key)+sub(b'OBND',pack('6h',*bounds))+
                    sub(b'MODL',f'llr\\{key}.nif'))
    return out


def build(out):
    import island_models as m
    m.mesh_dir=Path(out)/'meshes/llr'
    m.faces={}
    for i,key in enumerate(m.COLORS):
        x,y=1536+256*(i%2),192*(i//2)
        m.RECT[key]=(x+3,y+3,x+252,y+189)
    box,rod,line=m.box,m.rod,m.line
    box('iron',0,0,1,23,11,2)
    for x in (-6,6):
        rod('iron',(x,0,1),(x,0,7),2.3)
        for y in (-3,3):rod('rust',(1.45*x,y,2),(1.45*x,y,2.8),1,6)
    line('iron',[(-14,0,8),(-7,0,6),(7,0,6),(14,0,8)],1.8)
    m.emit('PierCleat')
    # Two straps grip a leaning greenhouse upright. The shade clears head height.
    for z in (-4,3):
        box('iron',0,0,z,7,12,2)
        rod('brass',(3,0,z),(4,0,z),.9)
    line('iron',[(3,0,0),(18,0,0),(18,0,-5)],1.35)
    rod('brass',(18,0,-7),(18,0,-4),3)
    for i in range(16):
        def rim(j,r,z):
            return (18+r*cos(j*pi/8),r*sin(j*pi/8),z)
        points=(rim(i,9,-11),rim(i+1,9,-11),rim(i+1,3,-6),rim(i,3,-6))
        m.quad('teal',*points)
        m.quad('white',*reversed(points))
    rod('lamp',(18,0,-15),(18,0,-7),3,12)
    for side in (-1,1):
        line('iron',[(18,side*8,-11),(18,side*4,-17),(18,0,-17)],.48)
    m.emit('BedLamp')
    # Insulated box for the pair's drinks, with a sprung handle and latch.
    box('teal',0,0,12,40,25,24)
    box('white',0,0,25,41,26,4)
    for x in (-20,20):
        line('iron',[(x,-7,19),(x*1.1,-7,14),(x*1.1,7,14),(x,7,19)],.8)
        box('rust',x,0,4,1,25,5)
    box('iron',0,-13,22,5,2,9)
    box('brass',0,-14,21,3,1,3)
    m.emit('BaitChest')
    # Service canopy. The power unit and controls retain game collision.
    box('slate',0,0,0,380,344,16)
    for x in (-181,181):
        for y in (-162,162):
            box('iron',x,y,144,8,8,288)
            box('rust',x,y,14,14,14,12)
            line('iron',[(x,y,236),(x*.73,y,284)],3)
        box('iron',x,0,284,10,350,9)
    for y in (-162,0,162):box('rust',0,y,288,388,8,6)
    for i in range(32):
        x=-192+12*i
        for a,b,z,w in ((x,x+6,291,294),(x+6,x+12,294,291)):
            pts=((a,-180,z),(b,-180,w),(b,180,w),(a,180,z))
            mat='rust' if i in (3,13,14,27) else 'iron'
            m.quad(mat,*pts)
            m.quad(mat,*reversed(pts))
    for x in (-90,90):
        box('iron',x,0,279,50,12,6)
        box('lamp',x,0,275,42,7,3)
    # Folded sheet-metal gutter strapped to the existing eave beam.
    box('iron',0,-180,282,384,16,2)
    for y in (-187,-173):
        box('iron',0,y,286,384,2,8)
    for x in (-191,191):
        box('iron',x,-180,286,2,12,8)
    for x in (-180,-90,0,90,180):
        box('rust',x,-175,280,4,27,2)
        box('rust',x,-188,285,4,2,11)
    for x in OUTLETS:
        rod('iron',(x,-180,165),(x,-180,282),2.8,6)
        for z in (165,279):
            rod('rust',(x,-180,z-3),(x,-180,z+3),3.65,8)
    m.emit('PowerBay')
    # A sawn round with rough bark, a pale end grain and a split held by a band.
    rod('oak',(0,0,-1),(0,0,45),26,20)
    for i in range(20):
        a=i*pi/10
        x,y=25.6*cos(a),25.6*sin(a)
        rod(('oak','rust','oak','iron')[i%4],(x,y,1),(x,y,42-i%5),1.1,6)
    rod('pine',(0,0,44.8),(0,0,46),24.7,20)
    m.hoop('iron',0,0,34,26.7,.85,axis=2,n=20)
    for radius in (6,13,20):
        m.hoop('oak',1,-1,46,radius,.14,axis=2,n=20)
    line('black',[(-24,0,46),(-15,1,46),(-12,-1,46),(-7,0,46)],.27)
    m.emit('ChoppingBlock')
    # Seed rows, with angled pairs of leaves and two variety stakes.
    box('black',0,0,8,128,46,15)
    for y in (-24,24):
        for z in (5,15):box('oak',0,y,z,136,3,9.5)
    for x in (-65,65):
        for z in (5,15):box('pine',x,0,z,3,46,9.5)
        for y in (-24,24):box('iron',x,y,10,5,5,25)
    for x in range(-50,51,25):
        for y in (-11,11):
            h=28+(x+y)%12
            rod('olive',(x,y,15),(x,y,h),.85,6)
            for j in range(6):
                a=(j*.39+x)*pi
                z=h-11+j*1.5
                start=(x,y,z)
                tip=(x+10*cos(a),y+10*sin(a),z+6)
                p=(x+5*cos(a)-3*sin(a),y+5*sin(a)+3*cos(a),z+4)
                q=(x+5*cos(a)+3*sin(a),y+5*sin(a)-3*cos(a),z+4)
                m.quad('olive',start,p,tip,q)
                m.quad('olive',start,q,tip,p)
    for y in (-11,11):
        box('pine',58,y,27,2,2,25)
        box('paper',58,y-1,39,10,1,6)
    m.emit('GardenBed')
    for j in range(8):
        x=-56+16*j
        h=88-8*cos(pi*x/128)
        rod('red' if j%3==0 else 'paper',(x-3,0,h),(x+3,0,h),3)
    m.emit('NetFloats')
    for y in (0,180,354):
        box('oak',0,y,65,8,8,135)
        for x in (-6,6):
            box('iron',x,y,117,10,4,4)
            for z in (120,124,128):rod('paper',(x,y,z),(x,y,z+2),3)
    for x in (-6,6):
        for a,b in ((0,180),(180,354)):
            line('black',[(x,a+(b-a)*j/12,129-15*sin(pi*j/12)) for j in range(13)],1)
        for y in (0,354):rod('black',(x,y,129),(x,y,1),1)
    m.emit('CableRun')
    # Hang the tires over the western edge and return the lashings to the deck.
    m.hoop('black',0,0,0,14,5.2,axis=1,n=24)
    for x in (-3,3):
        line('cord',[(x,0,14),(x,0,33),(x,14,33)],.9)
    box('iron',0,13,33,10,5,2)
    m.emit('TireBumper')
    # Wind pushes a shirt, trousers and tea towels toward the water.
    for x in (-78,78):box('oak',x,0,55,6,6,116)
    def top(x):return 106-10*cos(pi*x/156)
    line('cord',[(x,0,top(x)) for x in range(-78,79,6)],.65)
    for center,width,length,mat,kind in [(-51,35,48,'teal','shirt'),(-12,24,62,'slate','pants'),
                                         (22,25,35,'paper','cloth'),(53,22,42,'red','cloth')]:
        def point(i,j):
            u=i/12
            x=center+width*(u-.5)
            t=j/8
            return (x+t*2, t*(5+2*sin(6*pi*u)+sin(t*pi)),top(x)-length*t+sin(u*9)*t)
        for i in range(12):
            for j in range(8):
                if kind=='pants' and j>=3 and i in (5,6):continue
                if kind=='shirt' and j>=3 and i in (0,1,10,11):continue
                pts=point(i,j),point(i+1,j),point(i+1,j+1),point(i,j+1)
                m.quad(mat,*pts)
                m.quad(mat,*reversed(pts))
        for i in (2,10):
            x,y,z=point(i,0)
            box('pine',x,y,z,1.6,2.2,5)
    m.emit('LaundryLine')
