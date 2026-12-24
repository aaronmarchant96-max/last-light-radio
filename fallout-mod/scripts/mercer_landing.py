"""Original pier joinery and station paintwork for the isolated waterfront build."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw, ImageFont, ImageChops


def paint():
    rng=Random(1017)
    sheet=Image.new('RGB',(2048,1024),'#604637')
    d=ImageDraw.Draw(sheet)
    cream='#f3dba6'
    red='#a73f27'
    ochre='#dc9b48'
    for i,col in enumerate(('#284847','#25433f','#213c39')):
        d.rectangle((0,240*i,2047,240*i+239),col)
    d.rounded_rectangle((26,23,2021,696),28,outline=ochre,width=7)
    d.rounded_rectangle((39,36,2008,683),22,outline=cream,width=3)
    def line(text,cx,cy,width,size,font,color,shadow=0):
        face='/usr/share/fonts/opentype/urw-base35/'+font+'.otf'
        while True:
            f=ImageFont.truetype(face,size)
            if d.textlength(text,font=f)<=width:break
            size-=1
        l,t,r,b=d.textbbox((0,0),text,font=f)
        x,y=cx-(l+r)/2,cy-(t+b)/2
        if shadow:d.text((x+shadow,y+shadow),text,font=f,fill=red)
        d.text((x,y),text,font=f,fill=color)
    # The emblem uses the studio banner's UVs directly on the plank faces.
    line('M E R C E R',1250,147,1190,166,'URWBookman-Demi',cream,6)
    line('LANDING',1250,360,1350,255,'URWBookman-Demi',cream,8)
    d.rounded_rectangle((548,502,1956,657),16,fill=red,outline=ochre,width=5)
    line('LAST LIGHT RADIO   /   101.7 FM',1250,580,1320,111,'NimbusSansNarrow-Bold',cream)
    d.rectangle((0,730,750,1018),red)
    d.rectangle((15,744,735,1004),outline=cream,width=7)
    rim=sheet.copy()
    # Stamped metal with a dark return and a narrow highlight along the top.
    for word,y,size,font in [('LISTENER',810,116,'NimbusSansNarrow-Bold'),
                             ('MAIL',934,156,'URWBookman-Demi')]:
        for offset,tone in [(6,'#49291f'),(-3,'#ffffff'),(0,'#fff9e6')]:
            line(word,375,y+offset,655,size,font,tone)
    # Independent seed keeps the weathering on the rest of the pier identical.
    wear=Random(46)
    for edge in (745,1002):
        for _ in range(23):
            x=wear.randrange(12,712)
            y=edge+wear.randrange(-5,6)
            length=wear.randrange(5,32)
            d.line((x,y,x+length,y+1),'#674336',width=5)
            d.line((x,y-2,x+length,y-1),'#d9d2b9',width=3)
    for x in (16,733):
        for _ in range(12):
            y=wear.randrange(745,982)
            d.line((x,y,x+1,y+wear.randrange(3,19)),'#b5aea1',width=5)
    # Keep the long grain strokes from carrying fresh metal into the oak tile.
    worn=sheet.crop((0,730,751,1019))
    sheet.paste(rim.crop((0,730,751,1019)),(0,730))
    line('LISTENER',375,810,655,107,'NimbusSansNarrow-Bold',cream)
    line('MAIL',375,934,650,148,'URWBookman-Demi',cream)
    for j,c in enumerate(('#674634','#925b39','#393835','#84412e','#27231e','#b18652')):
        x=768+208*j
        d.rectangle((x,732,x+207,1023),c)
    for _ in range(7800):
        x=rng.randrange(2048); y=rng.randrange(1024)
        n=rng.choice((-28,-17,12,23))
        col=tuple(max(0,min(255,c+n)) for c in sheet.getpixel((x,y)))
        d.line((x,y,x+rng.randrange(1,76),y),col,width=rng.choice((1,1,2)))
    sheet.paste(worn,(0,730))
    for _ in range(2600):
        x=rng.randrange(2048); y=rng.randrange(720)
        d.line((x,y,x+rng.randrange(1,19),y),rng.choice(('#826445','#4d3727','#26332e')),width=rng.randrange(1,4))
    grain=Image.frombytes('L',sheet.size,rng.randbytes(2048*1024)).point(lambda x:214+x//7)
    return ImageChops.multiply(sheet,grain.convert('RGB'))


def plank_face(m,uvs,j,x,width,z):
    """Split the existing front surface at the badge. No overlapping decals."""
    mid=-52.6
    radius=15.7
    left,right=x-width/2,x+width/2
    def edge(h):
        half=max(.04,radius*(max(0,1-((h-94.6)/radius)**2))**.5)
        return mid-half,mid+half
    def plank(u,h):
        return 2+2043*(u-left)/width,480*j+2+476*(z+8.5-h)/17
    def banner(u,h):
        # Restore the physical aspect of the 206 by 280 studio banner.
        return 1024+846*(u-mid)/radius,700-600*(h-94.6)/radius
    def piece(material,coords,uv):
        key=('pier',len(uvs))
        uvs[key]=[uv(u,h) for u,h in coords]
        m.faces.setdefault(material,[]).append((key,*[(u,-2.5,h) for u,h in coords]))
    low,high=z-8.5,z+8.5
    bottom,top=max(low,94.6-radius),min(high,94.6+radius)
    for a,b in ((low,bottom),(top,high)):
        if b>a:
            piece('paint',[(left,a),(right,a),(right,b),(left,b)],plank)
    # Three continuous strips per band meet at the same edge vertices.
    levels=[bottom+(top-bottom)*i/16 for i in range(17)]
    for a,b in zip(levels,levels[1:]):
        l,r=edge(a)
        u,v=edge(b)
        piece('paint',[(left,a),(l,a),(u,b),(left,b)],plank)
        piece('cloth',[(l,a),(r,a),(v,b),(u,b)],banner)
        piece('paint',[(r,a),(right,a),(right,b),(v,b)],plank)


def build(out):
    import island_models as m
    from dds_dxt import save_dds
    out=Path(out)
    tex=out/'textures/llr'
    tex.mkdir(parents=True,exist_ok=True)
    save_dds(paint(), tex/'mercer.dds', fmt='DXT1', mipmaps=True)
    m.mesh_dir=out/'meshes/llr'
    m.mesh_dir.mkdir(parents=True,exist_ok=True)
    m.faces={}
    for j,key in enumerate(('oak','pine','iron','rust','black','brass')):
        x=768+208*j
        m.RECT[key]=(x+6,1480,x+198,2034)
    m.RECT['mail']=(2,1464,746,2032)
    m.RECT['lamp']=(1800,1158,2040,1336)
    box,rod=m.box,m.rod
    for x in (-61,61):
        box('oak',x,6,63,9,10,126)
        box('iron',x,6,6,10,11,12)
        box('rust',x,6,12,12,13,2)
        for z in (4,9):
            rod('brass',(x,1,z),(x,-1,z),1)
    box('pine',0,6,54,127,6,6)
    uvs={}
    for j,(dx,w) in enumerate(((0,148),(-1,149),(1,147))):
        z=112-17.4*j
        first=len(m.faces['paint'])
        box('oak',dx,0,z,w,5,17)
        del m.faces['paint'][first]
        plank_face(m,uvs,j,dx,w,z)
        for x in (-68,68):
            rod('black',(x,-2,z),(x,-3.2,z),1.5)
            rod('brass',(x,-3,z),(x,-3.6,z),.8,6)
    # Weatherproof slot fixed to the right post. No storage or delivery script.
    box('rust',50,-6,48,32,19,31)
    box('iron',50,-6,64,36,23,3)
    box('black',50,-15.8,56,24,1.2,4)
    box('iron',50,-17,59,27,5,1)
    box('rust',50,-16.1,44,29,1.2,11,front='mail')
    box('brass',60,-16.2,35,4,1,3)
    # Hood and warm bulb are powered along the left post.
    m.line('black',[(-61,0,4),(-61,0,125),(0,0,125),(0,-16,125)],1.3)
    box('iron',0,1,123,6,6,9)
    rod('iron',(0,-16,125),(0,-16,131),3)
    rod('rust',(0,-16,122),(0,-16,125),11,16)
    rod('lamp',(0,-16,117),(0,-16,122),4,12)
    for x in (-5,5):rod('iron',(x,-16,116),(x,-16,122),.45)
    m.emit('Landing',dock=True,face_uvs=uvs)
