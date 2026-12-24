"""Private exterior changes layered over the checked Aisles reference IDs."""
from math import radians
from struct import unpack_from
from build_listener import pack,sub
from llr_records import fields
from shore_props import MODELS,statics,OUTLETS

# Keep the original grade. Only the gravel blend changes.
PATHS=(((3080,1190),(3110,1720),(3110,2310),(3200,2500),(3200,2816)),
       ((3110,2220),(3310,2210),(3450,2250)),
       ((3110,1190),(2970,940),(2360,915),(1664,970)),
       ((1664,960),(1664,850)),((1664,960),(1360,930)))

# Keyed by placed ID, never by base model. The skiff's disabled duplicate
# and the ferry references are intentionally absent.
def moves(b):
    z,l=b.DECK,b.LANDING_DECK
    return {
        # South edge, facing north toward the arriving boat.
        0xcd1:(100,1680,l,180),0xcdb:(46,1965,l,22),
        0xcd8:(1,1745,l-32,90),0xcd9:(1,1850,l-32,90),0xcda:(1,1955,l-32,90),
        # Move fish prep east of the radio end table, away from the pole.
        0xcd3:(1486,2028,z+.2,0),0xcd4:(1486,2028,z+37.9,0),
        0xcd5:(1484,2026,z+39,72),0xcd6:(1440,2028,z+19.11,0),
        0xcdc:(729,1650,z,118),0xcdd:(804,1650,z,180),
        # Extend the existing mast line to the south. Its socket is local -X.
        0xcbb:(2980,1712,208,270),0xcbc:(3200,1728,208,270),
        0xcbd:(2980,2480,473,270),0xcbe:(2980,2096,406,0),
        0xcbf:(3200,1344,406,0),
        # Machine on raised pad. Console faces west into the clear service lane.
        0x904:(3618,2425,307.4,0),0x905:(3740,2200,208,30),
        0x906:(3300,2400,208,0),0x907:(3344,2410,289,0),
        0x908:(3272,2290,223,90),0x909:(3740,2200,298,35),
        0x90a:(3460,2425,456,0),0x90e:(3280,2680,208,0),
        0xce2:(3580,2425,318,0),
        # Stump and split wood on the shed side of the public walk.
        0xcc5:(3230,1630,208,42),0xcc6:(3226,1626,256,32),
        0xcc7:(3300,1550,212,15),
        **{0xcc8+i:(3550+x,2425-180-38,208,0) for i,x in enumerate(OUTLETS)},
        # A level breakfast spot on the north apron, clear of the landing.
        0xccb:(1920,944,144,90),0xccc:(1846,944,177.15,270),
        0xccd:(1994,944,177.15,90),0xcce:(1920,920,204.1,40),
        0xccf:(1903,967,197.1,15),0xcd0:(1937,960,197.1,195),
        0xcc4:(1420,927,144,0),0xcca:(1400,950,144,0),
    }


def extras(b):
    z,l=b.DECK,b.LANDING_DECK
    # A fixed slot for each addition. Leave holes when retiring details.
    return {
        # Amber pool below the hood, forward of the planks and slot.
        0xda0:(b.MOD|b.night.WINDOW_SPILL,100,1711,l+92,0,.38),
        0xda1:(b.MOD|0xd90,23,1720,l,90,1),
        0xda2:(b.MOD|0xd90,23,1984,l,90,1),
        0xda3:(b.MOD|0xd91,1112,1640,z,180,1),
        0xda4:(b.MOD|0xd94,1340,1635,z,0,1),
        0xda5:(b.MOD|0xd92,3550,2425,208,0,1),
        0xda6:(b.MOD|0xd95,3330,2490,208,0,1),
        0xda7:(0x3e4c2,3440,2706,257,0,1),
        0xda8:(b.MOD|0xd93,1475,1000,144,0,1),
        0xdaa:(b.night.LIGHT_STRAND,3200,1728,473,270,.75),
        0xda9:(b.MOD|0xd93,1216,944,144,90,1),
    }


# Post centers measured on GreenhouseNVInt at the clamp height, scale 1.125.
CLAMPS=((20,-429),(21,-128),(-6,142),(9,435))
BED_X=((192,268),(184,268),(-137,-128),(-146,-128))

def glass_refs(b):
    amber=b.MOD|b.night.WINDOW_SPILL
    lamps={0xdad+i:(b.MOD|0xd96,x,y,154) for i,(x,y) in enumerate(CLAMPS)}
    for local,(x,y) in zip((0xdab,0xdac),CLAMPS[1:3]):
        lamps[local]=(amber,x+18,y,131)
    return lamps

def greenhouse_prop(local,data,b):
    props=dict(fields(data))
    x,y,z,rx,ry,rz=unpack_from('<6f',props['DATA'])
    if local>=0xb7a:
        # Each planter owns the following eight crops. Preserve their offsets.
        old,new=BED_X[(local-0xb7a)//9]
        x+=new-old
    else:
        if local==0xb77:
            x,y,z=-298,0,124
        else:
            px,y=CLAMPS[3 if local==0xb78 else 0]
            x,z=px+18,131
        props['NAME']=pack('I',b.MOD|b.night.WINDOW_SPILL)
    props['DATA']=pack('6f',x,y,z,rx,ry,rz)
    return b''.join(sub(k.encode(),v) for k,v in props.items())

def revise(blob,b):
    changes=moves(b)
    added=extras(b)
    glass=glass_refs(b)
    seen=set()
    def visit(p,end,cell=None):
        out=bytearray()
        while p<end:
            kind,size,flags,fid=unpack_from('<4sIII',blob,p)
            if kind==b'GRUP':
                label,typ=flags,fid
                content=visit(p+24,p+size,label if typ==9 else cell)
                if typ==0 and blob[p+8:p+12]==b'STAT':
                    content+=statics(b.MOD)
                if typ==9 and label==b.GREENHOUSE:
                    for local,(base,x,y,z) in glass.items():
                        content+=b.make_ref(b.MOD|local,base,(x,y,z))
                    seen.add('glass')
                if typ==9 and label==b.MOD|0x8d9:
                    for local,(base,x,y,z,yaw,scale) in added.items():
                        content+=b.make_ref(b.MOD|local,base,(x,y,z),(0,0,yaw),xscl=scale)
                    seen.add('new')
                out+=blob[p:p+4]+pack('I',len(content)+24)+blob[p+8:p+24]+content
                p+=size
                continue
            data=blob[p+24:p+24+size]
            local=fid&0xffffff
            if kind==b'TES4':
                ver,count,_=unpack_from('<fII',data,6)
                data=data[:6]+pack('fII',ver,count+len(added)+len(MODELS)+len(glass),b.MOD|0xdb1)+data[18:]
            if kind==b'STAT' and local in (0xc42,0xc5a,0xc58):
                bounds=(-76,-28,-1,76,13,132) if local==0xc42 else (-82,-3,-3,82,10,114)
                if local==0xc58:
                    bounds=(-20,-6,-20,20,16,35)
                data=b''.join(sub(k.encode(),pack('6h',*bounds) if k=='OBND' else v) for k,v in fields(data))
            if kind==b'REFR' and local==0x9a4:
                assert unpack_from('<I',dict(fields(data))['NAME'])[0]==0x1679f6
                flags|=0x800  # Initially disabled. Preserve suitcase identity in existing saves.
            if kind==b'REFR' and local in changes:
                assert cell==b.MOD|0x8d9 and not flags&0x400
                x,y,z,yaw=changes[local]
                pose=pack('6f',x,y,z,0,0,radians(yaw))
                data=b''.join(sub(k.encode(),pose if k=='DATA' else v) for k,v in fields(data))
                if local==0xcc5:
                    props=dict(fields(data))
                    assert unpack_from('<I',props['NAME'])[0]==b.night.TREE_STUMP
                    props['NAME']=pack('I',b.MOD|0xd97)
                    props['XSCL']=pack('f',1)
                    data=b''.join(sub(k.encode(),v) for k,v in props.items())
                seen.add(local)
            if kind==b'REFR' and 0xb77<=local<0xb9e:
                assert cell==b.GREENHOUSE
                data=greenhouse_prop(local,data,b)
            if kind==b'LAND' and cell==b.MOD|0x8d9:
                data=b.encode_land(0,0,extra_paths=PATHS)
            out+=kind+pack('II',len(data),flags)+blob[p+12:p+24]+data
            p+=24+size
        assert p==end
        return bytes(out)
    result=visit(0,len(blob))
    assert seen==set(changes)|{'new','glass'}
    return result
