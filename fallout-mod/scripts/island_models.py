"""Original island props. Build with PyFFI 2.2.3 and Pillow on the Games drive."""
import math
from math import sin, cos, pi, sqrt
from pathlib import Path
import time
import random
from PIL import Image, ImageFont, ImageDraw, ImageChops
import setuptools  # distutils for PyFFI on Python 3.12
if not hasattr(time, 'clock'):
    time.clock = time.perf_counter
from pyffi.formats.nif import NifFormat as N

COLORS = {'oak':'79533a','pine':'a07b50','brass':'d3a65f','cord':'bca077',
          'iron':'393e40','rust':'894435','slate':'334852','red':'ac3326',
          'teal':'276663','white':'eddbb8','black':'191918','olive':'666344',
          'amber':'ffad42','lamp':'ffe5a0','signal':'ff2515','paper':'e6cd96'}
RECT = {}
GLOW = {'amber','lamp','signal','air','ray'}
def atlas(folder):
    folder.mkdir(parents=True,exist_ok=True)
    page = Image.new('RGB',(2048,2048),'#372b24')
    d=ImageDraw.Draw(page)
    art=Path(__file__).resolve().parents[1]/'art'/'night-sheet.png'
    with Image.open(art) as src:
        page.paste(src.resize((1536,1536),Image.Resampling.LANCZOS))
    for i in range(12):
        x,y=384*(i%4),512*(i//4)
        RECT[i]=(x+6,y+7,x+378,y+505)
    for i,(name,color) in enumerate(COLORS.items()):
        x,y=1536+256*(i%2),192*(i//2)
        d.rectangle((x,y,x+255,y+191),'#'+color)
        for j in range(140):
            u,v=randomizer.randrange(235),randomizer.randrange(190)
            d.line((x+u,y+v,x+u+randomizer.randrange(2,21),y+v),
                   tuple(max(0,c-18) for c in page.getpixel((x+u,y+v))))
        RECT[name]=(x+3,y+3,x+252,y+189)
    def label(name,x,y,w,h,lines,ink='#f4deb6',paper='#184a50'):
        d.rectangle((x,y,x+w-1,y+h-1),paper)
        d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=ink,width=3)
        for j,text in enumerate(lines):
            size=int(h/len(lines)*.77)
            while True:
                font=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf',size)
                if d.textlength(text,font=font)<w-36:break
                size-=2
            d.text((x+w/2,y+(j+.52)*h/len(lines)),text,fill=ink,font=font,anchor='mm')
        RECT[name]=(x+1,y+1,x+w-2,y+h-2)
    label('island',0,1536,784,280,['LAST LIGHT ISLAND','MERCER LANDING'])
    label('air',784,1536,512,204,['ON AIR'],'#ffefd6','#c61d10')
    label('chart',1296,1536,480,464,['KIT  /  AFTER MIDNIGHT','12:00   Station ID','12:05   Requests','12:30   Letters',' 1:00   Curiosities','Keep the tape running.'],'#47382c','#eed6a4')
    label('ad',0,1816,520,224,["HAPPY JACK'S",'ATOMIC DINER'],'#ffe49c','#99392b')
    label('parcel',520,1816,264,224,['CRATERSIDE','SUPPLY'])
    label('medical',784,1740,300,300,['NCR','MEDICAL'],'#932a20','#e4d6b4')
    label('spines',1084,1740,212,300,['A - Z','RECORDS'])
    label('growth',1776,1536,264,508,['- LEN  16','', '- LEN  14','','- LEN  12','','- LEN  10'],'#342516','#ac8658')
    from dds_dxt import save_dds
    grain=Image.frombytes('L',page.size,randomizer.randbytes(2048**2)).point(lambda x:218+x//7)
    save_dds(ImageChops.multiply(page,grain.convert('RGB')), folder/'harbor.dds', fmt='DXT1', mipmaps=True)
    save_dds(Image.new('RGBA',(32,32),(128,128,255,6)), folder/'harbor_n.dds', fmt='DXT5', mipmaps=True)
    beam=Image.new('RGBA',(256,128))
    beam.putdata([(255,228,165,round(62*(1-x/255)**1.1*(sin(pi*y/127)**1.45)*min(1,x/3)))
                  for y in range(128) for x in range(256)])
    save_dds(beam, folder/'sweep.dds', fmt='DXT5', mipmaps=True)
    RECT['ray']=(1,2,2046,2045)

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,k):return tuple(x*k for x in a)
def sub(a,b):return add(a,mul(b,-1))
def cross(a,b):
    x,y,z=a;u,v,w=b
    return y*w-z*v,z*u-x*w,x*v-y*u
def unit(a):return mul(a,1/sqrt(sum(x*x for x in a)))
def quad(mat,a,b,c,d):
    faces.setdefault('wood' if mat=='pencil' else 'lift' if mat in ('up','down') else 'ray' if mat=='ray' else 'glow' if mat in GLOW else 'paint',[]).append((mat,a,b,c,d))
def box(mat,x,y,z,w,l,h,front=None):
    p,q=x-w/2,x+w/2
    r,s=y-l/2,y+l/2
    t,u=z-h/2,z+h/2
    ring=[(p,r),(q,r),(q,s),(p,s)]
    for j,(a,b) in enumerate(zip(ring,ring[1:]+ring[:1])):
        quad(front if j==0 and front is not None else mat,(*a,t),(*b,t),(*b,u),(*a,u))
    quad(mat,*[(i,j,u) for i,j in ring])
    quad(mat,*[(i,j,t) for i,j in reversed(ring)])
def rod(mat,a,b,r,n=8):
    axis=unit(sub(b,a))
    v=unit(cross(axis,(0,0,1) if abs(axis[2])<.91 else (1,0,0)))
    w=cross(axis,v)
    rim=[mul(add(mul(v,cos(2*pi*i/n)),mul(w,sin(2*pi*i/n))),r) for i in range(n)]
    for p,q in zip(rim,rim[1:]+rim[:1]):
        quad(mat,add(a,p),add(a,q),add(b,q),add(b,p))
    for j in range(1,n//2):
        poly=(rim[0],rim[j*2-1],rim[j*2],rim[j*2+1])
        quad(mat,*[add(b,v) for v in poly])
        quad(mat,*[add(a,v) for v in reversed(poly)])
def line(mat,pts,r):
    for a,b in zip(pts,pts[1:]):rod(mat,a,b,r,6)
def hoop(mat,x,y,z,r,t,axis=1,n=24):
    pts=[]
    for i in range(n+1):
        p,q=r*cos(2*pi*i/n),r*sin(2*pi*i/n)
        pts.append(add((x,y,z),(p,0,q) if axis==1 else (p,q,0)))
    line(mat,pts,t)

def emit(name,action=None,*,dock=False,face_uvs=None,diffuse=None):
    data=N.Data(version=0x14020007,user_version=11,user_version_2=34)
    data.header.endian_type=N.EndianType.ENDIANLITTLE
    root=N.BSFadeNode();root.flags=14;root.name=name.encode();data.roots=[root]
    node=root
    if name in ('LiftHousing', 'Washstand', 'BaitChest', 'PowerBay', 'GardenBed', 'ChoppingBlock') or dock:
        bs=N.BSXFlags();bs.name=b'BSX';bs.integer_data=2;root.add_extra_data(bs)
        collision=N.bhkCollisionObject();collision.target=root;root.collision_object=collision
        body=N.bhkRigidBodyT();collision.body=body
        body.motion_system=7;body.quality_type=1;body.collision_response=1
        # Fallout uses seven scene units per Havok unit. Keep the gate accessible.
        body.translation.z=128/7
        shape=N.bhkBoxShape();body.shape=shape
        shape.dimensions.x,shape.dimensions.y,shape.dimensions.z=69/7,28/7,128/7
        if name == 'Washstand':
            body.translation.y=-17/7
            body.translation.z=30/7
            shape.dimensions.x,shape.dimensions.y,shape.dimensions.z=67/7,17/7,30/7
        if dock:
            body.translation.y=-3/7
            body.translation.z=62/7
            shape.dimensions.x,shape.dimensions.y,shape.dimensions.z=68/7,10/7,62/7
        if name == 'FerrySign':
            body.translation.x=0
            body.translation.y=0
            body.translation.z=66/7
            shape.dimensions.x,shape.dimensions.y,shape.dimensions.z=8/7,8/7,66/7
        if name in ('BaitChest','PowerBay','GardenBed','ChoppingBlock'):
            w,l,h,z={'ChoppingBlock':(18,18,23,23),'BaitChest':(20,12,13,13),'PowerBay':(190,172,8,0),'GardenBed':(67,25,10,10)}[name]
            body.translation.z=z/7
            shape.dimensions.x,shape.dimensions.y,shape.dimensions.z=w/7,l/7,h/7
        shape.radius=0.05
    if action:
        bs=N.BSXFlags();bs.name=b'BSX';bs.integer_data=1;root.add_extra_data(bs)
        node=N.NiNode();node.flags=14;node.name=b'Motor';root.add_child(node)
        ctrl=N.NiTransformController();node.add_controller(ctrl)
        ctrl.flags=8;ctrl.frequency=1;ctrl.start_time=0;ctrl.stop_time=14 if action=='turn' else 3
        interp=N.NiTransformInterpolator();ctrl.interpolator=interp
        interp.scale=1;interp.rotation.w=1;interp.translation.x=interp.translation.y=interp.translation.z=0
        anim=N.NiTransformData();interp.data=anim
        if action=='turn':
            anim.rotation_type=1;anim.num_rotation_keys=9;anim.quaternion_keys.update_size()
            for i,key in enumerate(anim.quaternion_keys):
                key.time=14*i/8;key.value.w=cos(pi*i/8);key.value.z=sin(pi*i/8)
        else:
            g=anim.scales;g.interpolation=1;g.num_keys=6;g.keys.update_size()
            for k,(t,s) in zip(g.keys,[(0,.01),(.12,1),(.42,1),(.82,.01),(2,.01),(3,.01)]):
                k.time=t;k.value=s
    for j,(kind,parts) in enumerate(faces.items()):
        shape=N.NiTriShape();shape.name=(name+':'+str(j)).encode();shape.flags=14;node.add_child(shape)
        geo=N.NiTriShapeData();shape.data=geo
        geo.num_vertices=len(parts)*4;geo.has_vertices=True;geo.has_normals=True
        geo.num_uv_sets=1
        geo.vertices.update_size();geo.normals.update_size();geo.uv_sets.update_size()
        tris=[]
        for i,(mat,a,b,c,d) in enumerate(parts):
            normal=unit(cross(sub(b,a),sub(c,a)))
            if face_uvs and mat in face_uvs:
                coords=face_uvs[mat]
            else:
                u,v,s,t=RECT[mat]
                coords=((u,t),(s,t),(s,v),(u,v))
            for m,(xyz,uv) in enumerate(zip((a,b,c,d),coords)):
                k=4*i+m
                for dst,src in [(geo.vertices[k],xyz),(geo.normals[k],normal)]:
                    dst.x,dst.y,dst.z=src
                geo.uv_sets[0][k].u,geo.uv_sets[0][k].v=mul(uv,1/2048)
            k=4*i
            tris.extend([(k,k+1,k+2),(k,k+2,k+3)])
        geo.set_triangles(tris);geo.update_center_radius()
        material=N.NiMaterialProperty();material.name=b'Harbor';material.alpha=1
        for c in (material.diffuse_color,material.ambient_color):c.r=c.g=c.b=1
        shape.add_property(material)
        if kind in ('paint','lift','cloth','wood'):
            shader=N.BSShaderPPLightingProperty();shader.shader_type=1
            shader.shader_flags.populate_attribute_values(0x82000101,data)
            shader.shader_flags_2.populate_attribute_values(0x1,data)
            tex=N.BSShaderTextureSet();shader.texture_set=tex;tex.num_textures=6;tex.textures.update_size()
            tex.textures[0]=b'textures\\llr\\harbor.dds';tex.textures[1]=b'textures\\llr\\harbor_n.dds'
            if dock:
                tex.textures[0]=b'textures\\llr\\mercer.dds'
            if diffuse:
                tex.textures[0]=diffuse
            if kind=='lift':
                tex.textures[0]=b'textures\\llr\\elevator.dds'
            if kind=='wood':
                tex.textures[0]=b'textures\\llr\\lenmarks.dds'
            if kind=='cloth':
                tex.textures[0]=b'textures\\llr\\studioflag.dds'
            shape.update_tangent_space()
        else:
            shader=N.BSShaderNoLightingProperty();shader.shader_type=33
            if kind=='ray':
                shader.shader_flags.populate_attribute_values(0x82080148,data)
                shader.shader_flags_2.populate_attribute_values(0x0,data)
            else:
                shader.shader_flags.populate_attribute_values(0x82000100,data)
                shader.shader_flags_2.populate_attribute_values(0x1,data)
            shader.file_name=b'textures\\llr\\'+(b'sweep.dds' if kind=='ray' else b'harbor.dds')
            geo.has_vertex_colors=True;geo.vertex_colors.update_size()
            for c in geo.vertex_colors:c.r=c.g=c.b=c.a=1
            if kind=='ray':
                alpha=N.NiAlphaProperty();alpha.flags=4109;shape.add_property(alpha)
        shape.add_property(shader)
    path=mesh_dir/(name+'.nif')
    with path.open('wb') as f:data.write(f)
    test=N.Data()
    with path.open('rb') as f:test.read(f)
    for block in test.blocks:
        if isinstance(block,N.NiTriShapeData):
            assert block.num_triangles and block.num_uv_sets==1
    faces.clear()

def framed(mat,w,h,depth=1.4,border=2.0,frame='oak'):
    box('paper',0,0.2,0,w,max(0.6,depth-0.4),h,front=mat)
    box(frame,0,0,h/2+border/2,w+2*border,depth+0.8,border)
    box(frame,0,0,-h/2-border/2,w+2*border,depth+0.8,border)
    box(frame,-w/2-border/2,0,0,border,depth+0.8,h)
    box(frame,w/2+border/2,0,0,border,depth+0.8,h)

def build(out):
    global randomizer,mesh_dir,faces
    randomizer=random.Random(1946);faces={}
    mesh_dir=out/'meshes'/'llr';mesh_dir.mkdir(parents=True,exist_ok=True)
    atlas(out/'textures'/'llr')

    # Lighting & landing sign (wide 8-plane Fresnel lighthouse sweep beam)
    for i in range(8):
        a=pi*i/8
        u=(0,cos(a),sin(a))
        start=(95,0,-38);end=(11500,0,-4250)
        p=[add(start,mul(u,-66)),add(end,mul(u,-1420)),add(end,mul(u,1420)),add(start,mul(u,66))]
        quad('ray',*p);quad('ray',p[3],p[2],p[1],p[0])
    emit('Sweep','turn')
    rod('signal',(0,0,-13),(0,0,13),15,16)
    emit('Beacon','pulse')
    box('oak',0,0,0,170,7,61,'island')
    for x in [-73,73]:box('oak',x,5,-50,8,9,169)
    emit('Landing')

    # Studio props: 8 artist LP covers (22 x 1.5 x 22, centered, front -Y)
    for i in range(8):
        box('oak',0,0,0,22,1.5,22,front=i)
        emit(f'Record{i}')

    # RecordRack: wooden LP library rack with upright record spines (z_min = 0)
    box('oak',0,0,1.5,72,22,3)
    box('oak',0,0,36,72,22,3)
    box('oak',0,0,70.5,72,22,3)
    for x in (-34.5,34.5):
        box('oak',x,0,36,3,22,72)
    box('oak',0,10,36,70,2,70)
    spine_colors=['red','teal','slate','pine','rust','olive','paper','black']
    for shelf_z in (3.0,37.5):
        x=-31.5
        idx=0
        while x<30.5:
            t=2.2 if idx%3==0 else 1.7
            h=22.0 if idx%4 else 23.0
            c=spine_colors[(idx+int(shelf_z))%len(spine_colors)]
            box(c,x+t/2,0,shelf_z+h/2,t-0.25,20,h,front='spines' if idx==0 else None)
            x+=t;idx+=1
    emit('RecordRack')

    # OnAirBox: illuminated studio ON AIR lightbox
    box('iron',0,1.5,0,46,7,20)
    box('air',0,-2.2,0,42,0.8,16,'air')
    box('iron',0,-1.8,9,46,2.0,2)
    box('iron',0,-1.8,-9,46,2.0,2)
    box('iron',-22,-1.8,0,2,2.0,16)
    box('iron',22,-1.8,0,2,2.0,16)
    emit('OnAirBox')

    # RecLamp: small red recording indicator lamp (wall/shelf mount)
    box('iron',0,2.5,0,8,2,8)
    rod('iron',(0,1.5,0),(0,-1.5,0),1.4,8)
    box('signal',0,-4.5,0,6.5,6.5,6.5)
    emit('RecLamp')

    # ScheduleBoard, AdCard, AcousticPanel, ListenerPhotos
    framed('chart',32,31,depth=1.4,border=2.0,frame='oak')
    emit('ScheduleBoard')
    framed('ad',26,11.5,depth=0.8,border=1.2,frame='iron')
    emit('AdCard')
    box('oak',0,0.4,0,44,2.8,56)
    for rx in (-18,-10,-2,6,14):
        box('slate',rx,-1.4,0,5.2,1.6,50)
    box('oak',0,-1.0,26.5,44,3.4,3)
    box('oak',0,-1.0,-26.5,44,3.4,3)
    box('oak',-20.5,-1.0,0,3,3.4,50)
    box('oak',20.5,-1.0,0,3,3.4,50)
    emit('AcousticPanel')
    framed(11,34,44,depth=1.4,border=2.0,frame='oak')
    emit('ListenerPhotos')

    # Home story props
    framed(8,26,34,depth=1.4,border=2.2,frame='oak')
    emit('MercerPortrait')
    box('paper',0,0,0,14,0.4,10,front=9)
    emit('AlbertaPostcard')
    framed(10,44,56,depth=1.5,border=2.4,frame='oak')
    emit('RouteMap')

    washstand(out)

    # MedicalBag: Ruby's old NCR medical bag (z_min = 0)
    box('olive',0,0,10,28,15,20,front='medical')
    box('olive',0,0,20.5,28.5,15.5,3)
    box('brass',-7,-8.0,15,2.2,1.0,4)
    box('brass',7,-8.0,15,2.2,1.0,4)
    line('iron',[(-7,0,22),(-7,0,27),(7,0,27),(7,0,22)],1.0)
    emit('MedicalBag')

    # Yard & Dock props
    # LifeRing: painted red/white ring + grab cord
    hoop('white',0,0,0,14.5,3.2,axis=1,n=24)
    for ang_deg in (0,90,180,270):
        a=ang_deg*pi/180
        b=(ang_deg+22)*pi/180
        c=(ang_deg-22)*pi/180
        line('red',[(14.5*cos(c),0,14.5*sin(c)),(14.5*cos(a),0,14.5*sin(a)),(14.5*cos(b),0,14.5*sin(b))],3.35)
    hoop('cord',0,-2.0,0,17.2,0.55,axis=1,n=24)
    emit('LifeRing')

    # TireBumper: black tire + hanging cord
    hoop('black',0,0,0,14.0,5.2,axis=1,n=20)
    rod('cord',(0,0,14.0),(0,0,36.0),0.9,8)
    emit('TireBumper')

    # DryingNet: wooden posts + sagging criss-cross cord fishing net (z_min = 0)
    for x in (-64,64):
        box('oak',x,0,46,6,6,92)
    top_pts=[(-64+128*i/8,0,88-8*sin(pi*i/8)) for i in range(9)]
    bot_pts=[(-64+128*i/8,0,26-6*sin(pi*i/8)) for i in range(9)]
    line('cord',top_pts,1.1)
    line('cord',bot_pts,0.9)
    for i in range(9):
        rod('cord',top_pts[i],bot_pts[i],0.65,6)
    for frac in (0.25,0.5,0.75):
        mid=[(-64+128*i/8,0,(88-8*sin(pi*i/8))*(1-frac)+(26-6*sin(pi*i/8))*frac) for i in range(9)]
        line('cord',mid,0.55)
    emit('DryingNet')

    # LaundryLine: two posts + sagging cord + 4 hanging cloth panels (z_min = 0)
    for x in (-78,78):
        box('oak',x,0,50,5.5,5.5,100)
    def sag(x): return 94-11*sin(pi*(x+78)/156)
    line('cord',[(-78+156*i/12,0,sag(-78+156*i/12)) for i in range(13)],0.65)
    clothes=[(-54,26,38,'white'),(-20,22,32,'teal'),(14,28,36,'paper'),(50,20,30,'red')]
    for cx,cw,ch,cm in clothes:
        top=sag(cx)
        box(cm,cx,0,top-ch/2,cw,1.2,ch)
        for px in (cx-cw*0.32,cx+cw*0.32):
            box('pine',px,0,top+0.5,1.2,2.2,3.0)
    emit('LaundryLine')

    # RainBarrel: wood-stave barrel + iron hoops + angled iron downpipe (z_min = 0)
    rod('oak',(0,0,0),(0,0,56),21,16)
    for hz in (8,20,36,49):
        hoop('iron',0,0,hz,21.4,1.1,axis=2,n=20)
    rod('black',(0,0,55.5),(0,0,57.5),19.2,16)
    line('iron',[(0,18,56),(0,18,92),(0,38,118),(0,38,165)],2.8)
    emit('RainBarrel')

    # MooringRope: coiled rope pile (z_min = 0)
    for ring_r,rz in ((15.0,1.6),(11.6,1.6),(8.2,1.6),(13.2,4.4),(9.8,4.4)):
        hoop('cord',0,0,rz,ring_r,1.6,axis=2,n=20)
    emit('MooringRope')

    # Bicycle: grounded vintage coastal bicycle (z_min = 0, ~72 x 16 x 42 u)
    for wx in (-22.0, 22.0):
        hoop('black',wx,0,15.6,14.0,1.6,axis=1,n=20)
        hoop('iron',wx,0,15.6,12.4,0.6,axis=1,n=20)
        for i in range(8):
            a=pi*i/8
            rod('iron',(wx-12.4*cos(a),0,15.6-12.4*sin(a)),(wx+12.4*cos(a),0,15.6+12.4*sin(a)),0.28,6)
        rod('iron',(wx,-1.8,15.6),(wx,1.8,15.6),1.1,8)
    # Diamond frame (teal) + fork + kickstand
    for a,b in (
        ((-22,0,15.6),(-2,0,15.0)),   # chainstay
        ((-22,0,15.6),(-8,0,30.5)),   # seatstay
        ((-2,0,15.0),(-8,0,33.5)),    # seat tube
        ((-2,0,15.0),(16,0,31.0)),    # down tube
        ((-8,0,30.5),(16,0,31.5)),    # top tube
        ((16,0,31.5),(18,0,26.0)),    # head tube
        ((22,0,15.6),(17,0,30.5)),    # fork
    ):
        rod('teal',a,b,1.15,8)
    # Handlebar stem + swept bars + grips
    rod('iron',(16,0,31.5),(14.5,0,39.5),0.9,8)
    line('iron',[(11,-8.5,40.5),(13,-6.5,40.5),(14.5,0,39.5),(13,6.5,40.5),(11,8.5,40.5)],0.85)
    for sy in (-8.5,8.5):
        rod('black',(11,sy,40.5),(8.5,sy*1.04,40.2),1.15,8)
    # Saddle (oak) & kickstand
    box('oak',-9.5,0,35.2,10.5,6.2,2.8)
    rod('iron',(-3.0,1.2,15.0),(-7.5,8.5,0.6),0.6,6)
    emit('Bicycle')

    # Thermos: brushed iron/red flask + black cup lid (z_min = 0)
    rod('red',(0,0,0),(0,0,13.2),3.2,16)
    rod('iron',(0,0,13.2),(0,0,15.5),3.25,16)
    rod('black',(0,0,15.5),(0,0,18.0),3.1,16)
    emit('Thermos')

    # Ground lift housing. The entrance looks onto a ribbed motor access panel.
    box('slate',0,0,128,136,56,256)
    for x in (-67,67):
        box('iron',x,5,128,6,70,256)
    for z in (5,76,174,249):
        box('iron',0,-29,z,136,4,8)
        for x in (-61,-33,0,33,61):
            rod('brass',(x,-31,z),(x,-32,z),1.15,8)
    box('iron',0,-29,126,80,3,64)
    for z in range(103,153,6):
        box('black',0,-31,z,68,2,3)
        box('iron',0,-32,z+2,70,2,1.5)
    box('iron',0,34,182,130,12,10)
    for x in (-48,48):
        box('rust',x,29,222,5,2,68)
    emit('LiftHousing')

    # Reuse the station print sheet. Small family snapshots give way to full show bills.
    from island_night import STAIR_PRINTS
    for i, (art, *_) in enumerate(STAIR_PRINTS):
        w = (44, 52, 54, 48, 54, 56, 52, 56)[i]
        h = w * 4/3
        trim = ('oak', 'pine', 'iron', 'oak', 'rust', 'red', 'teal', 'iron')[i]
        framed(art, w, h, depth=2.2, border=2.5, frame=trim)
        for side in (-1, 1):
            for end in (-1, 1):
                x, z = side*(w/2+1.25), end*(h/2+1.25)
                rod('brass',(x,-1.5,z),(x,-1.95,z),.65,8)
            rod('iron',(side*9,1.4,h/2+6),(side*9,-7,h/2+6),.8,8)
        box('brass',0,-7,h/2+6,29,5,3)
        box('lamp',0,-7,h/2+4.4,26,3,.6)
        emit(f'StairPrint{i}')

    # One salvaged plank headboard spanning the two independent sleep positions.
    for z in (48, 63, 78):
        box('oak',0,0,z,178,4,14)
    for x in (-89, 89):
        box('pine',x,0,45,6,7,90)
        for z in (48,63,78):
            rod('brass',(x,-3.5,z),(x,-4,z),1,8)
    box('oak',0,0,89,184,8,4)
    emit('MercerHeadboard')

    elevator_signs(out)
    studio_banner(out)


def elevator_signs(out):
    global faces, mesh_dir
    faces={}
    mesh_dir=out/'meshes'/'llr'
    mesh_dir.mkdir(parents=True,exist_ok=True)
    folder=out/'textures'/'llr'
    folder.mkdir(parents=True,exist_ok=True)
    page=Image.new('RGB',(1024,512),'#252820')
    draw=ImageDraw.Draw(page)
    font='/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf'
    cream='#f6dfa9'
    for i,(key,dest,name) in enumerate((('up','TO STUDIO','ElevatorStudio'),
                                       ('down','TO GROUND FLOOR','ElevatorHome'))):
        y=i*256
        draw.rounded_rectangle((6,y+6,1017,y+249),radius=18,fill='#194341',outline=cream,width=6)
        draw.rounded_rectangle((20,y+20,1003,y+235),radius=10,outline='#b0925a',width=2)
        draw.text((512,y+90),'E L E V A T O R',anchor='mm',font=ImageFont.truetype(font,128),fill=cream)
        draw.rectangle((175,y+155,849,y+226),fill='#882e21')
        draw.text((512,y+191),dest,anchor='mm',font=ImageFont.truetype(font,61),fill=cream)
        for x in (45,979):
            for z in (46,210):
                draw.ellipse((x-9,y+z-9,x+9,y+z+9),fill='#ae956c',outline='#261e15',width=3)
                draw.line((x-5,y+z+3,x+5,y+z-3),fill='#382f25',width=3)
        RECT[key]=(2,4*(y+1),2044,4*(y+254))
        box('iron',0,-.25,0,72,2.5,18,front=key)
        emit(name)
    from dds_dxt import save_dds
    rng=random.Random(1946)
    grain=Image.frombytes('L',page.size,rng.randbytes(1024*512)).point(lambda x:217+x//7)
    save_dds(ImageChops.multiply(page,grain.convert('RGB')), folder/'elevator.dds', fmt='DXT1', mipmaps=True)


def studio_banner(out):
    """Four eyelets on the two north facets opposite the broadcast desks."""
    global mesh_dir, faces
    mesh_dir=out/'meshes'/'llr'
    faces={}
    source=Path(__file__).resolve().parents[1]/'art'/'studioflag.dds'
    (out/'textures/llr/studioflag.dds').write_bytes(source.read_bytes())

    def wall(x):
        return -.17696*abs(x)

    def cloth(u,v):
        x=206*(u-.5)
        sag=sin(pi*u)
        fold=sin(12*pi*u+.65*sin(pi*v))*(1.1+1.5*sin(pi*v))
        return (x,wall(x)-7-fold-3*sag,140-280*v-(6+3*v)*sag)

    for i in range(64):
        for j in range(12):
            u,w=i/64,(i+1)/64
            v,t=j/12,(j+1)/12
            key=('fabric',i,j)
            RECT[key]=(u*2048,v*2048,w*2048,t*2048)
            faces.setdefault('cloth',[]).append((key,cloth(u,t),cloth(w,t),cloth(w,v),cloth(u,v)))
    for u in (14/798,784/798):
        for v in (16/1073,1055/1073):
            x,y,z=cloth(u,v)
            rod('iron',(x,y-1,z),(x,wall(x)+1,z),1.7,12)
            hoop('brass',x,y-.7,z,2.6,.55)
    emit('StudioBanner')


def washstand(out):
    # Local -Y faces into the room. Leave the center open around the game sink.
    box('iron',0,-17,4,128,30,8)
    box('oak',0,-16,21,130,31,32)
    for x in (-46,46):
        box('oak',x,-16,46,38,31,20)
        box('pine',x,-17,58,44,36,4)
        box('iron',x,-1,63,44,2,6)
        box('teal',x,-32,31,36,2,46)
        for z in (11,51):
            box('slate',x,-33.3,z,34,1,3)
    for x in (-13,13):
        box('teal',x,-32,22,25,2,28)
    for x in (-63,-28,28,63):
        box('oak',x,-32,31,2,3,48)
    for x,z in ((-36,44),(36,44),(-6,29),(6,29)):
        rod('iron',(x,-33,z),(x,-35,z),.75,8)
        rod('brass',(x,-35,z),(x,-36,z),1.45,10)
    box('iron',0,-33,37,52,2,2)
    emit('Washstand')

    # Board texels are measured upward from the floor at 15 pixels per game unit.
    rng=random.Random(2277)
    page=Image.new('RGB',(224,2040),'#aa825d')
    d=ImageDraw.Draw(page)
    for _ in range(1600):
        x,y=rng.randrange(224),rng.randrange(2040)
        d.line((x,y,x+rng.randrange(-2,3),y+rng.randrange(6,190)),
               rng.choice(('#b48e66','#98714f','#b89066','#a57b53')))
    ink='#30261e'
    strokes={'1':[(1,3),(4,0),(4,10)],'0':[(3,0),(1,2),(0,7),(1,10),(4,10),(6,7),(6,2),(3,0)],
             '2':[(0,2),(2,0),(5,0),(6,2),(5,4),(0,10),(6,10)],
             '4':[(5,10),(5,0),(0,7),(7,7)],'6':[(6,0),(3,1),(0,6),(1,10),(5,10),(6,7),(5,5),(1,6)],
             'L':[(2,0),(0,10),(6,10)],'E':[(7,0),(1,0),(0,10),(6,10)],
             'N':[(0,10),(1,0),(6,10),(7,0)]}
    def pencil(word,x,y,k):
        for char in word:
            d.line([(x+k*a+rng.randrange(-2,3),y+k*b+rng.randrange(-2,3))
                    for a,b in strokes[char]],ink,width=5,joint='curve')
            if char=='E':d.line((x,y+5*k,x+5*k,y+5*k),ink,width=5)
            x+=9*k
    pencil('LEN',38,39,6)
    for age,height in ((10,101),(12,111),(14,121),(16,126)):
        y=2040-height*15
        d.line((2,y,98+rng.randrange(-8,8),y+rng.randrange(-3,4)),ink,width=5)
        pencil(str(age),117,y-25,5)
    from dds_dxt import save_dds
    save_dds(page.resize((256,2048),Image.Resampling.LANCZOS), out/'textures/llr/lenmarks.dds', fmt='DXT1', mipmaps=True)
    RECT['pencil']=(1,1,2047,2047)
    box('oak',0,0,68,14,2.4,136,front='pencil')
    for z in (5,91,128):
        rod('iron',(0,-1.2,z),(0,-1.65,z),.48,8)
    emit('GrowthMarks')
