"""Build LastLightIsland.esp - Foundation pass ("First Playable Visit" v2).

Isolated in TTW-LLR-Studio:
  - 0 overrides of FalloutNV.esm, PointLookout.esm, or any existing cell/quest
  - 0 scripts (all scripted Point Lookout base records cloned script-free)
  - 7x7 exterior cell grid (28,672 x 28,672 units) sloping smoothly into DNAM=-2048 seabed
    to eliminate rectangular water cutoffs
  - Organic multi-lobe island with rocky headland, sandy western cove, uneven coastal hills,
    and alpha-blended wet sand / rocky sand / grass transitions (BTXT + ATXT/VTXT)
  - Single non-overlapping boardwalk pier leading right up to the lighthouse door with
    permanent COCMarkerHeading + XMarkerHeading at Z=275
  - Grounded coastal boulders, driftwood/cattails, windswept trees, harbor buoy, dock bench,
    and offshore sea-stack islets for a believable coastal horizon
  - The original interior navigation geometry is local to the island. Exterior navigation
    and distant scenery remain separate editor work.

Run from Games/TTW:
    python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_island.py <out_dir>
"""
from pathlib import Path
import island_home as home
import island_night as night
import json
import math
import mmap
import random
import struct
import sys
import zlib
from build_listener import group, pack, record, sub
from llr_records import fields

PL = Path('mods/Tale of Two Wastelands/PointLookout.esm')
PLUGIN = 'LastLightIsland.esp'
MASTERS = (
    'FalloutNV DeadMoney HonestHearts OldWorldBlues LonesomeRoad GunRunnersArsenal '
    'Fallout3 Anchorage ThePitt BrokenSteel PointLookout Zeta TaleOfTwoWastelands YUPTTW'
).split()
MOD = len(MASTERS) << 24  # 0x0EXXXXXX inside this plugin's master table

# Base FormIDs in PointLookout.esm (master index 0x0A in MASTERS above)
PL_WRLD = 0x0A000802          # DLC4Pointlookout
PL_INT_CELL = 0x0A00F05A      # DLC04Lighthouse
PL_TOWER = 0x0A00C1A1         # DLC04Lighthouse01 (STAT, no script)
PL_LIGHT = 0x0A00DD3E         # DLC04LighthouseLight01 (STAT, no script)
PL_MECH = 0x0A00DD3C          # DLC04LighthouseLightMech01 (ACTI w/ SCRI -> clone as STAT)
PL_DOOR = 0x0A006BE4          # DLC04LighthouseDoor (DOOR w/ SCRI -> clone script-free)
PL_SECRET = 0x0A01086F        # DLC04LighthouseSecretDoor01 (ACTI w/ SCRI -> clone as STAT)
PL_INT_SHELL = 0x0A010847     # DLC04LighthouseInterior01
PL_INT_STAIRS = 0x0A01084B    # DLC04LighthouseInteriorStairs
PL_INT_STAIRS_END = 0x0A01085D
PL_INT_RAILS = 0x0A01084A
PL_INT_SUPP = 0x0A01085F
PL_INT_SUPP_DOOR = 0x0A01086B
PL_DOCK = 0x0A002F68          # DLC04Boardwalk05 (1039x513 flat pier, top Z=+12, pilings -479)

# Verified PointLookout.esm coastal landscape textures
PL_LTEX_GRASS = 0x0A002CD6    # DLC04DirtGrass
PL_LTEX_SAND = 0x0A003763     # DLC04Sand
PL_LTEX_RSAND = 0x0A003E1F    # DLC04RockySand
PL_LTEX_WETSAND = 0x0A003E21  # DLC04WetSand

# Verified PointLookout.esm coastal rocks, trees, cattails, and props (all 0x0A STATs)
ROCK_BIG = 0x0A0041DA         # DLC04RockCanyon07 (1300x1188x662)
ROCK_MED_A = 0x0A0041CB       # DLC04RockCanyon01 (690x498x419)
ROCK_MED_B = 0x0A0041D7       # DLC04RockCanyon15 (656x480x369)
ROCK_MED_C = 0x0A0041D1       # DLC04RockCanyon08 (662x501x266)
ROCK_SM_A = 0x0A0041D2        # DLC04RockCanyon09 (419x292x224)
ROCK_SM_B = 0x0A0041CE        # DLC04RockCanyon04 (303x218x172)
ROCK_SM_C = 0x0A0041D5        # DLC04RockCanyon13 (164x122x62)
ROCK_SM_D = 0x0A0041D4        # DLC04RockCanyon12 (134x90x39)
ROCK_PILE_A = 0x0A00B002      # DLC04RockCanyonRockPile02
ROCK_PILE_B = 0x0A00B003      # DLC04RockCanyonRubblePile01
TREE_A = 0x0A002B8B           # DLC04Tree01
TREE_B = 0x0A003DA3           # DLC04Tree02
TREE_C = 0x0A004943           # DLC04Tree01DirtGrass
CATTAILS = (0x0A004215, 0x0A00421A, 0x0A00421D)
BENCH_A = 0x0A003749          # DLC04BoardwalkBenchStatic01
CHANNEL_BUOY = 0x0A002BFF     # DLC04Buoy01, upright Point Lookout model

# Verified unscripted character assets (0x00 FalloutNV.esm / 0x06 Fallout3.esm / 0x0A PointLookout.esm)
BOAT_MOORED = 0x060452E1      # Boat01c (moored fishing/utility boat beside dock)
BOAT_WRECK = 0x000F2042       # dlc04boatwrecked01 (half-submerged shoreline wreck)
BEACH_FENCE_1 = 0x000F1E06    # dlc04beachfencestr01
BEACH_FENCE_2 = 0x000F1E07    # dlc04beachfencestr02
WOOD_SHACK = 0x00014F02       # WoodShack01 (generator shed)
GENERATOR = 0x060193CA        # MegatonTurbineGenerator01
GEN_WIRE = 0x000281DD         # GeneratorWire
FUEL_DRUM = 0x0001E009        # Barrel03static
RADIO_MAST = 0x00015795       # RadioTower01 (tall lattice mast, OBND z=-1243..+1242)
RED_LIGHT_PL = 0x0A0122BD     # DLC04RedLight01 (aviation warning glow)
RED_LIGHT_FO3 = 0x0602CA48    # RedLight02
WARM_LIGHT = 0x000FD31F       # NVCraftsmanHomesLightAmb01 (warm exterior/porch glow)
SHACK_ORANGE = 0x0A00F877     # DLC04LightShackOrange01 (cozy interior glow)
GEN_LIGHT = 0x001022D3        # NellisGeneratorLightKeyWarm (shed & basement worklight)
CRATE_WOOD = 0x000E29D5       # DLC03WoodenCrate01Tesla (container/crate)
TOOLBOX = 0x0004525D          # ToolboxContainer
WRENCH = 0x0005B6D0           # Wrench01
LANTERN = 0x0010B187          # GraveLantern has its visible base at the origin after node translation
CONSOLE_PROP = 0x00020AC2     # Console01STATIC (radio/electrical junction)
PLANTER_FLAT = 0x000194A1     # SWSinglePlanter01 (garden patch bed)
PLANTER_BUSH = 0x00021612     # CementPlanterRd01Bush
GARDEN_GNOME = 0x0005B634     # GardenGnome01 (Ruby's touch)

# Interior living quarters (Kit's tinkerer corner vs Ruby's warm home)
RUG_MED = 0x0003ECC5          # TenpennyRug02
RUG_SM = 0x00044619           # RugSmall01
SHELF_WOOD = 0x00025B46       # ShelvesWooden01 (Ruby)
SHELF_METAL = 0x000199B1      # ShelvesMetal01 (Kit)
DESK_WOOD = 0x0005E516        # DeskWoodTop01Container
DINING_TABLE = 0x000D7068     # CardTable01 (80x160x73 cozy kitchen table - NOT 822-unit DLC04DiningTable01!)
LAWN_CHAIR = 0x0A00DA65       # DLC04LawnChair01FURN
QUEEN_R = 0x0008D34B          # SubQueenBed01DirtyR, west entry
BED_L = 0x0008D34C            # SubSingleBed01DirtyL
COFFEE_KETTLE = 0x00025421    # CoffeeKettle
CLIPBOARD = 0x00025235        # Clipboard01
FRAMED_QUOTE = 0x060258E1     # FramedQuote01

FNV_COC_MARKER = 0x00000032
FNV_XMARKER_HEADING = 0x00000034

# Tower walls. The partial landing belongs to StairsEnd02, not Interior06.
PL_INT_02 = 0x0A010A2F        # Z=6824
PL_INT_03 = 0x0A010A2E        # Z=7336
PL_INT_04 = 0x0A010A32        # Z=7848
PL_INT_05 = 0x0A010A31        # Z=8360
PL_INT_06 = 0x0A010A30        # Z=8872 (upper wall shell)
PL_INT_STAIRS_END_2 = 0x0A010869

# Verified unscripted upper-tower broadcast studio props
MIC_PROP = 0x0609DEE3         # SuperDuperMartIntercomMicrophone (FO3, SCRI=False)
HAM_RADIO = 0x0002942E        # HamRadio01
TAPE_MACHINE = 0x0001F534     # TapeMachine01 (reel-to-reel deck)
MONITOR_RADIO = 0x000CD21B    # VintageRadioRepconSTARTON
CONSOLE_ACTI = 0x000041F2     # Console01 (glowing switches/dials)
RECORD_ITEM = 0x00028EE6      # MS06Recording (record/tape canister)
COFFEE_MUG = 0x0003406C       # CoffeeMug01
ASHTRAY = 0x00034057          # Ashtray
CLIPBOARD_2 = 0x00025236      # Clipboard02
CHAIR_WOOD = 0x00015854       # Chair01 (STAT, decorative)
CHAIR_TABLE_L = 0x0006F8C2    # Chair01TableL (FURN, Left -51.9 X entry)
CHAIR_FURN_F = 0x000157F2     # Chair01F (FURN, Front +54.6 Y entry)
NOTE_TEMPLATE = 0x001629CA    # VCFHTrooperNote07 (cloned for listener letters & schedule)
FNV_NPC_MALE = 0x00108C48     # Generic male template (matches build_studio.py)
FNV_NPC_FEMALE = 0x00108C47   # Generic female template (matches build_studio.py)
FNV = Path('mods/Tale of Two Wastelands/FalloutNV.esm')

# New FormIDs owned exclusively by LastLightIsland.esp
FID_MECH = MOD | 0x800
FID_SECRET = MOD | 0x801
FID_DOOR = MOD | 0x802
FID_UPPER_PANEL = MOD | 0x80D
FID_LAST_CALL = MOD | 0x80E
FID_ROAD_RUNNER = MOD | 0x80F
RUBY_GEAR = (
    (FID_ROAD_RUNNER, 1), (0x8ECF5, 12),  # 12 gauge
    (0x3406C, 1), (0x5B63C, 1), (0xA, 2),  # coffee mug, pencil, bobby pins
)
FID_KIT_NPC = MOD | 0x803
FID_RUBY_NPC = MOD | 0x804
FID_NOTE_SCHED = MOD | 0x805
FID_NOTE_MEGA = MOD | 0x806
FID_NOTE_RIVET = MOD | 0x807
FID_NOTE_MOJAVE = MOD | 0x808
# Custom balanced LIGH records (v8 structural lighting repair - zero overrides!)
FID_LIGH_CRATE = MOD | 0x809    # -35% vs NellisGeneratorLightKeyWarm (FNAM 2.0 -> 1.30)
FID_LIGH_STAIR = MOD | 0x80A    # Modest warm industrial wall lamps along stairs
FID_LIGH_WINDOW = MOD | 0x80B   # Soft cool daylight bounce around window frames
FID_LIGH_DESK = MOD | 0x80C     # Localized warm task light over broadcasting desk
FID_WRLD = MOD | 0x810
FID_PERSIST_CELL = MOD | 0x811
FID_INT_CELL = MOD | 0x812
FID_EXT_DOOR_REF = MOD | 0x820
FID_INT_DOOR_REF = MOD | 0x821
FID_DOCK_MARKER = MOD | 0x822
FID_KIT_REF = MOD | 0x824
FID_RUBY_REF = MOD | 0x825

# Layout inside exterior cell (0,0) [0..4096]x[0..4096]
ISLAND_CX, ISLAND_CY = 2320.0, 2060.0
PLATEAU_Z = 256.0
WATER_Z = 0.0
GRID_RANGE = (-3, -2, -1, 0, 1, 2, 3)  # 7x7 = 49 cells (28,672 x 28,672 units)

# Lighthouse slightly east of cell center so the full western pier stays in cell (0,0)
TOWER_POS = (2320.0, 2048.0, 506.0)
MECH_POS = (TOWER_POS[0] - 0.7324, TOWER_POS[1] - 0.1855, TOWER_POS[2] + 3466.1584)
LIGHT_POS = (TOWER_POS[0] - 1.0332, TOWER_POS[1] - 1.3164, TOWER_POS[2] + 3586.1584)
EXT_DOOR_POS = (TOWER_POS[0] - 696.81, TOWER_POS[1] - 190.66, TOWER_POS[2] - 250.61)
EXT_DOOR_YAW = 164.3

# Single non-overlapping boardwalk pier: spans X: 553..1592, Y: 1593..2106, deck top Z=252
DOCK_POS = (1070.0, 1850.0, 240.0)
DOCK_SPAWN = (700.0, 1850.0, 275.0)  # Verified safe Z=275 above Z=252 planks, facing east (+X)

# Interior coordinates kept native to PointLookout.esm DLC04Lighthouse
INT_BASE = (1920.0, 1968.0, 6120.0)
# Point Lookout 0A00F080 uses a centered, X-wide door. The outside
# uses the floor-pivot Y-wide 0A006BE4, which cannot share this transform.
INT_DOOR_BASE = 0x00014D51
INT_DOOR_POS = (1917.10, 1320.17, 6210.14)
INT_DOOR_YAW = 180.0
INT_LANDING = (1918.88, 1392.92, 6124.0, 0.0)
EXT_LANDING = (EXT_DOOR_POS[0] - 94.20, EXT_DOOR_POS[1] - 20.13, 266.0, -105.7)


def ref(v):
    return pack('I', v)


def record_flagged(tag, fid, flags, data):
    return pack('4sIIIIHH', tag, len(data), flags, fid, 0, 15, 0) + data


def load_records(path, wanted):
    found = {}
    with path.open('rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as buf:
        def walk(pos, end):
            while pos < end:
                tag, size, flags, fid = struct.unpack_from('<4sIII', buf, pos)
                if tag == b'GRUP':
                    walk(pos + 24, pos + size)
                    pos += size
                else:
                    if fid in wanted:
                        data = buf[pos + 24:pos + 24 + size]
                        if flags & 0x40000:
                            data = zlib.decompress(data[4:])
                        found[fid] = (tag, data)
                    pos += 24 + size
        walk(0, len(buf))
    missing = wanted - set(found)
    if missing:
        raise KeyError(f'Missing records in {path}: {[hex(x) for x in missing]}')
    return found


def load_pl_records(wanted):
    return load_records(PL, wanted)


def make_note(template_body, fid, edid, title, text):
    fd = dict(fields(template_body))
    body = (
        sub(b'EDID', edid)
        + sub(b'OBND', fd['OBND'])
        + sub(b'FULL', title)
        + sub(b'MODL', fd['MODL'])
        + sub(b'ICON', fd['ICON'])
        + sub(b'DATA', bytes([1]))
        + sub(b'TNAM', text.replace('\n', '\r\n').encode('ascii') + b'\0')
    )
    return record(b'NOTE', fid, body)


def make_host_npc(template_body, fid, female, daily=False):
    """Clone clean script-free, faction-free Kit/Ruby NPC (matches build_studio.py)."""
    who = ('Kit', 'Ruby')[female]
    src = dict(fields(template_body))
    src.update(
        EDID='LLRIsland' + who, FULL=who + ' Mercer', RNAM=ref(0x42C3),
        ACBS=ref(0x12 + female) + src['ACBS'][4:],
        VTCK=ref((0x19FD2, 0x19FD5)[female]),
        CNAM=ref(0x15672),
        CNTO=pack('Ii', (0x11F87C, 0x340D1)[female], 1),
        HNAM=ref((0xA9D6F, 0x32D37)[female]),
        ENAM=ref((0x4256, 0x4252)[female]),
        HCLR=(bytes([120, 118, 110, 0]), bytes([106, 72, 58, 0]))[female],
        AIDT=bytes([0, 1, 50, 50]) + bytes(16),
    )
    name = "ruby_face.json" if female else "kit_face.json"
    face = json.loads(Path(__file__).with_name(name).read_text())
    for key in ('RNAM', 'HNAM', 'ENAM'):
        src[key] = ref(face[key])
    for key, count in (('FGGS', 50), ('FGGA', 30), ('FGTS', 50)):
        src[key] = pack(f'{count}f', *face[key])
    src['LNAM'] = pack('f', face['LNAM'])
    src['HCLR'] = bytes(face['HCLR'])
    parts = face['PNAM']
    data = b''
    for key, value in src.items():
        if key == 'HNAM':
            data += b''.join(sub(b'PNAM', ref(part)) for part in parts)
        data += sub(key.encode(), value)
        if key == 'CNTO' and female:
            for item, count in RUBY_GEAR:
                data += sub(b'CNTO', pack('Ii', item, count))
        if key == 'CNTO' and not female:
            data += sub(b'CNTO', pack('Ii', FID_LAST_CALL, 1))
            data += sub(b'CNTO', pack('Ii', 0x2937E, 24))  # .44 Magnum rounds
            # Kit carries tools and a pencil for the repair log.
            for item in (WRENCH, 0x13B2B2, 0x22109, 0x5B63C):
                data += sub(b'CNTO', pack('Ii', item, 1))
        if key == 'AIDT':
            for package_id, *_ in home.shifts(female, daily):
                data += sub(b'PKID', ref(MOD | package_id))
    return record(b'NPC_', fid, data)


def make_light(template_body, fid, edid, radius, rgb, fade):
    """Clone clean FNV LIGH record with custom radius, RGB color, and FNAM fade."""
    fd = dict(fields(template_body))
    time_i, _rad, _r, _g, _b, a, flg, fo, fov, _fade_v, val = struct.unpack('<iI4BIfffI', fd['DATA'])
    new_data = struct.pack('<iI4BIfffI', time_i, radius, rgb[0], rgb[1], rgb[2], a, flg, fo, fov, _fade_v, val)
    return record(b'LIGH', fid,
                  sub(b'EDID', edid)
                  + sub(b'OBND', fd['OBND'])
                  + sub(b'DATA', new_data)
                  + sub(b'FNAM', pack('f', fade)))


def extract_pl_lighthouse_assembly():
    """Extract every structural DLC04Lighthouse* REFR transform directly from PointLookout.esm
    (0x0A00F05A), preserving exact native (X, Y, Z, rx, ry, rz, xscl). Replaces only the 3
    broken stair/rail pairs with intact equivalents at the exact same native transforms."""
    keep_names = {
        0x0A010847, 0x0A010A2F, 0x0A010A2E, 0x0A010A32, 0x0A010A31, 0x0A010A30,  # Interior01..06
        0x0A01084B, 0x0A010894,  # Stairs / StairsBroke -> intact Stairs
        0x0A01084A, 0x0A010893,  # Rails / RailsBroke -> intact Rails
        0x0A01085D, 0x0A010869,  # StairsEnd01 / StairsEnd02
        0x0A01085F, 0x0A01086B,  # Supports / SupportsDoor
        0x0A010887,              # Window shutters
        0x0A01086F,              # SecretDoor01 -> script-free FID_SECRET
    }
    swap = {
        0x0A010894: 0x0A01084B,  # StairsBroke -> intact Stairs
        0x0A010893: 0x0A01084A,  # RailsBroke -> intact Rails
        0x0A01086F: FID_SECRET,  # SecretDoor01 -> script-free clone
    }
    out = []
    with PL.open('rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as buf:
        def walk(pos, end, ctx=None):
            while pos < end:
                t, s, fl, fi = struct.unpack_from('<4sIII', buf, pos)
                if t == b'GRUP':
                    lbl, gt = struct.unpack_from('<II', buf, pos + 8)
                    walk(pos + 24, pos + s, lbl if gt in (6, 8, 9) else ctx)
                    pos += s
                else:
                    if t == b'REFR' and ctx == PL_INT_CELL:
                        data = buf[pos + 24:pos + 24 + s]
                        if fl & 0x40000:
                            data = zlib.decompress(data[4:])
                        fd = dict(fields(data))
                        if 'NAME' in fd and 'DATA' in fd:
                            nm = struct.unpack('<I', fd['NAME'])[0]
                            if nm in keep_names:
                                d = struct.unpack('<6f', fd['DATA'])
                                xs = struct.unpack('<f', fd['XSCL'])[0] if 'XSCL' in fd else None
                                rot = tuple(math.degrees(v) for v in d[3:6])
                                z = d[2]
                                # Match native +24 Z offset between intact Rails and Stairs on replaced Broke rails
                                if nm == 0x0A010893:
                                    z = round(z) + 24.0
                                out.append((swap.get(nm, nm), (d[0], d[1], z), rot, xs))
                    pos += 24 + s
        walk(0, len(buf))
    return out


def make_achr(fid, npc_fid, pos, rot_deg=(0.0, 0.0, 0.0), persist=True):
    data = sub(b'NAME', ref(npc_fid)) + sub(
        b'DATA', pack('6f', pos[0], pos[1], pos[2],
                      math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2]))
    )
    return record_flagged(b'ACHR', fid, 0x400 if persist else 0, data)


def smoothstep(a, b, x):
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    t = (x - a) / (b - a)
    return t * t * (3.0 - 2.0 * t)


YARD_Z = 208.0


def yard_distance(x, y):
    # Edges follow LAND vertices so the last triangle under each footing is flat.
    mast = math.hypot(max(2944 - x, x - 3712, 0), max(1408 - y, y - 3456, 0))
    shed = math.hypot(max(3072 - x, x - 4096, 0), max(896 - y, y - 2176, 0))
    return min(mast, shed)


# Overlapping shelves below the yard grade keep the old buildings in place.
HEADLANDS = (
    (2090, 3380, 1640, 1360, 178),
    (1390, 3720, 920, 910, 132),
    (3520, 2470, 1430, 1740, 164),
    (2320, 680, 1610, 1480, 150),
    (3100, 120, 1110, 930, 106),
)
SHED_X, SHED_Y = 3712, 1728
SHED_PATH = ((3050, 1190), (3290, 1090), (3560, 1090), (3722, 1210), (3722, 1423))
TRAILS = (
    SHED_PATH,
    ((2780, 3080), (2700, 3490), (2400, 3730), (1920, 3820), (1560, 3680)),
    ((2930, 1510), (3050, 1190), (3190, 860), (2970, 590), (2620, 450), (2220, 270)),
    night.HEADLAND_TRAIL,
)


def trail_distance(x, y, paths=TRAILS):
    distance = math.inf
    for path in paths:
        for (ax, ay), (bx, by) in zip(path, path[1:]):
            dx, dy = bx - ax, by - ay
            t = min(1, max(0, ((x-ax)*dx + (y-ay)*dy) / (dx*dx + dy*dy)))
            distance = min(distance, math.hypot(x-ax-t*dx, y-ay-t*dy))
    return distance


def island_height(wx, wy):
    h = natural_height(wx, wy)
    for x, y, rx, ry, top in HEADLANDS:
        r = math.hypot((wx-x)/rx, (wy-y)/ry)
        if r < 1.45:
            ripple = 12 * math.sin(wx/195) * math.cos(wy/144)
            h = max(h, top + ripple - (top + 460) * smoothstep(.53, 1.45, r))
    blend = smoothstep(0, 768, yard_distance(wx, wy))
    # Retain the original tower footing and soften the transition to the yard.
    radius = math.hypot(wx - TOWER_POS[0], wy - TOWER_POS[1])
    blend = max(blend, 1 - smoothstep(496, 624, radius))
    h = YARD_Z + (h - YARD_Z) * blend
    # Level the complete greenhouse footprint and both door landings.
    apron = greenhouse_distance(wx, wy)
    return 144 + (h - 144) * smoothstep(0, 512, apron) if apron < 512 else h


def greenhouse_distance(x, y):
    return math.hypot(max(1152-x, x-2176, 0), max(-768-y, y-1024, 0))


def natural_height(wx, wy):
    """Organic coastal island with rocky NE headland, western sandy cove, outer shoals,
    and smooth continuous slope down to DNAM defaultLandHeight (-2048) at outer edge."""
    dx = wx - ISLAND_CX
    dy = wy - ISLAND_CY
    dist = math.hypot(dx, dy)
    ang = math.atan2(dy, dx)

    # Organic shoreline radius modulation (multi-harmonic lobes, no flat circle!)
    lobe = (
        1.0
        + 0.16 * math.sin(ang * 2.0 + 0.6)
        + 0.11 * math.cos(ang * 3.0 - 0.9)
        + 0.06 * math.sin(ang * 5.0 + 1.4)
    )
    eff_r = dist / lobe

    # Main island mass (soft flat pad right under tower + door, uneven hills around it)
    if dist < 860.0:
        # Gentle pad around tower & door threshold so footing and pier step sit cleanly
        h = PLATEAU_Z
    else:
        t_shore = smoothstep(820.0, 2250.0, eff_r)
        h = PLATEAU_Z * (1.0 - t_shore) + (-420.0) * t_shore

    # Carve a natural shallow sandy cove on the west side leading right under the pier
    cove_d = math.hypot((wx - 1020.0) * 0.85, (wy - 1850.0) * 1.15)
    if cove_d < 780.0 and wx < 1560.0:
        cove_w = 1.0 - smoothstep(180.0, 780.0, cove_d)
        target_cove = -110.0 + 340.0 * smoothstep(550.0, 1560.0, wx)
        h = h * (1.0 - 0.72 * cove_w) + target_cove * (0.72 * cove_w)

    # Subtle rocky ridge rise on the NE headland (behind the lighthouse, never blocking door)
    ridge_d = math.hypot(wx - 2850.0, wy - 2700.0)
    if ridge_d < 920.0:
        h += 145.0 * (1.0 - smoothstep(120.0, 920.0, ridge_d))

    # Small SE rocky spit for natural silhouette
    spit_d = math.hypot((wx - 3350.0) * 0.9, (wy - 1200.0) * 1.2)
    if spit_d < 750.0:
        h += 180.0 * (1.0 - smoothstep(80.0, 750.0, spit_d))

    # Gentle organic micro-undulation outside the exact tower/door footprint
    if dist > 640.0:
        noise = (
            18.0 * math.sin(wx * 0.0029 + 0.4) * math.cos(wy * 0.0031 - 0.2)
            + 11.0 * math.sin((wx + wy) * 0.0047)
            + 7.0 * math.cos((wx - wy) * 0.0063 + 1.1)
        )
        # Fade micro-noise down far offshore
        h += noise * (1.0 - smoothstep(2200.0, 5000.0, dist))

    # Distant offshore shoals / low sandbars beneath rock sea-stacks (creates horizon depth!)
    for ix, iy, ir, ih in (
        (5100.0, 4800.0, 1100.0, 95.0),     # NE islet shoal
        (-1900.0, 4500.0, 1300.0, 125.0),   # NW rocky skerry
        (-2400.0, -1600.0, 1200.0, 80.0),   # SW reef bar
        (5400.0, -2100.0, 1400.0, 140.0),   # SE headland rock bar
    ):
        d = math.hypot(wx - ix, wy - iy)
        if d < ir:
            h = max(h, -420.0 + (ih + 420.0) * (1.0 - smoothstep(ir * 0.15, ir, d)))

    # Smooth outer apron sloping from -420 down to DNAM (-2048) near edges of 7x7 grid
    # Outer boundary is around [-12288..16384] centered on (2048,2048) -> half-span 14336
    edge_dist = max(abs(wx - 2048.0), abs(wy - 2048.0))
    if edge_dist > 5500.0:
        t_deep = smoothstep(5500.0, 13800.0, edge_dist)
        h = h * (1.0 - t_deep) + (-2048.0) * t_deep

    # Keep the exact pier landing threshold dry and flush below tower door
    if 1480.0 <= wx <= 1650.0 and 1720.0 <= wy <= 1980.0:
        t_pad = 1.0 - smoothstep(1480.0, 1520.0, wx) if wx < 1520.0 else 0.0
        h = max(min(h, PLATEAU_Z), 220.0) * (1.0 - t_pad) + h * t_pad
    if math.hypot(wx - TOWER_POS[0], wy - TOWER_POS[1]) < 620.0:
        h = PLATEAU_Z

    return h


def encode_land(cx, cy, extra_paths=()):
    """Build an engine-valid 33x33 LAND record with organic BTXT + ATXT/VTXT blending."""
    step = 128.0
    heights = [[island_height(cx * 4096.0 + x * step, cy * 4096.0 + y * step)
                for x in range(33)] for y in range(33)]

    q = [[int(round(h / 8.0)) for h in row] for row in heights]
    offset_units = float(q[0][0] * 8)

    deltas = bytearray()
    prev_row_start = q[0][0]
    for y in range(33):
        d0 = max(-128, min(127, q[y][0] - prev_row_start))
        deltas.append(d0 & 0xFF)
        cur = prev_row_start + d0
        prev_row_start = cur
        for x in range(1, 33):
            dx = max(-128, min(127, q[y][x] - cur))
            deltas.append(dx & 0xFF)
            cur += dx
    vhgt = pack('f', offset_units / 8.0) + bytes(deltas) + bytes(3)

    # Vertex normals
    vnml = bytearray()
    for y in range(33):
        for x in range(33):
            xm, xp = max(0, x - 1), min(32, x + 1)
            ym, yp = max(0, y - 1), min(32, y + 1)
            dzdx = (heights[y][xp] - heights[y][xm]) / ((xp - xm) * step)
            dzdy = (heights[yp][x] - heights[ym][x]) / ((yp - ym) * step)
            nx, ny, nz = -dzdx, -dzdy, 1.0
            mag = math.sqrt(nx * nx + ny * ny + nz * nz)
            vnml.extend(struct.pack('3b',
                                    max(-127, min(127, int(round(127 * nx / mag)))),
                                    max(-127, min(127, int(round(127 * ny / mag)))),
                                    max(-127, min(127, int(round(127 * nz / mag))))))

    # Subtle coastal vertex shading (slight cool darkening deep underwater, warm dry grass)
    vclr = bytearray()
    for y in range(33):
        for x in range(33):
            h = heights[y][x]
            if h < -60.0:
                s = int(max(130, min(215, 215 + (h + 60.0) * 0.08)))
                vclr.extend((s - 10, s, min(255, s + 8)))
            elif h < 120.0:
                vclr.extend((242, 236, 224))
            else:
                vclr.extend((248, 248, 244))

    # Quadrant BTXT + alpha-blended ATXT/VTXT beach & rocky sand layers
    tex_subs = b''
    for quad in range(4):
        qx0 = 0 if quad in (0, 2) else 16
        qy0 = 0 if quad in (0, 1) else 16
        q_heights = [heights[qy0 + dy][qx0 + dx] for dy in range(17) for dx in range(17)]
        q_max = max(q_heights)
        q_min = min(q_heights)

        # Base layer chosen for lowest/most common band in quadrant
        base_tex = PL_LTEX_WETSAND if q_min < 20.0 else (PL_LTEX_RSAND if q_max < 185.0 else PL_LTEX_GRASS)
        tex_subs += sub(b'BTXT', pack('IBBH', base_tex, quad, 0xC0, 0xFFFF))

        # Overlay beach sand & grass softly by elevation where the quadrant spans shoreline!
        if base_tex == PL_LTEX_WETSAND and q_max > -20.0:
            entries = []
            for dy in range(17):
                for dx in range(17):
                    h = heights[qy0 + dy][qx0 + dx]
                    op = smoothstep(-35.0, 65.0, h)
                    if op > 0.02:
                        entries.append(pack('H2xf', dy * 17 + dx, op))
            if entries:
                tex_subs += sub(b'ATXT', pack('IBBH', PL_LTEX_SAND, quad, 0xC0, 0))
                tex_subs += sub(b'VTXT', b''.join(entries))

            g_entries = []
            for dy in range(17):
                for dx in range(17):
                    h = heights[qy0 + dy][qx0 + dx]
                    distance = yard_distance(cx * 4096 + (qx0 + dx) * step,
                                             cy * 4096 + (qy0 + dy) * step)
                    op = smoothstep(85.0, 200.0, h) * smoothstep(0, 192, distance)
                    op *= smoothstep(36, 156, trail_distance(cx*4096 + (qx0+dx)*step,
                                                             cy*4096 + (qy0+dy)*step))
                    op *= smoothstep(0, 128, greenhouse_distance(cx*4096 + (qx0+dx)*step,
                                                                 cy*4096 + (qy0+dy)*step))
                    if op > 0.02:
                        g_entries.append(pack('H2xf', dy * 17 + dx, op))
            if g_entries:
                tex_subs += sub(b'ATXT', pack('IBBH', PL_LTEX_GRASS, quad, 0xC0, 1))
                tex_subs += sub(b'VTXT', b''.join(g_entries))
        elif base_tex == PL_LTEX_GRASS and q_min < 195.0:
            entries = []
            for dy in range(17):
                for dx in range(17):
                    h = heights[qy0 + dy][qx0 + dx]
                    op = 1.0 - smoothstep(110.0, 210.0, h)
                    if op > 0.02:
                        entries.append(pack('H2xf', dy * 17 + dx, op))
            if entries:
                tex_subs += sub(b'ATXT', pack('IBBH', PL_LTEX_RSAND, quad, 0xC0, 0))
                tex_subs += sub(b'VTXT', b''.join(entries))

        # A gravel track curves around the bench and stops at the door.
        gravel = []
        for dy in range(17):
            for dx in range(17):
                x = cx * 4096 + (qx0 + dx) * step
                y = cy * 4096 + (qy0 + dy) * step
                weight = 1 - smoothstep(36, 163, trail_distance(x, y, (SHED_PATH,) + extra_paths))
                if weight > .02:
                    gravel.append(pack('H2xf', dy*17+dx, weight))
        if gravel:
            tex_subs += sub(b'ATXT', pack('IBBH', PL_LTEX_RSAND, quad, 0xC0, 2))
            tex_subs += sub(b'VTXT', b''.join(gravel))

    return (
        sub(b'DATA', pack('I', 0x1F))
        + sub(b'VNML', bytes(vnml))
        + sub(b'VHGT', vhgt)
        + sub(b'VCLR', bytes(vclr))
        + tex_subs
    )


def make_ref(fid, base, pos, rot_deg=(0.0, 0.0, 0.0), xscl=None, extra=b'', persist=False):
    data = sub(b'NAME', ref(base)) + extra
    if xscl is not None:
        data += sub(b'XSCL', pack('f', xscl))
    data += sub(b'DATA', pack('6f', pos[0], pos[1], pos[2],
                              math.radians(rot_deg[0]),
                              math.radians(rot_deg[1]),
                              math.radians(rot_deg[2])))
    return record_flagged(b'REFR', fid, 0x400 if persist else 0, data)


def grid_label(x, y):
    return pack('hh', y, x)


# Local 2924 sorts into the same interior block 4 / subblock 2 as the lighthouse.
SHED_CELL = MOD | 0xB6C
SHED_OUT, SHED_IN, SHED_LOG = (MOD | n for n in (0xB50, 0xB51, 0xB52))


LIFT_GATE = 0x61909        # HotelElevatorDoor02
LIFT_BUTTON = 0x7424C      # ElevatorControl01


def freight_lift(fnv, ground, studio):
    """Two independent pairs of load doors share the same clear landing at each stop."""
    doors = refs = b''
    # The gate faces local -Y, the control faces +Y. Mount the button on
    # the fixed side jamb. Keep the old upper panel behind the new gate.
    stops = (
        ('Studio', (2082, 1460, ground + 80, 90), (2084, 1510, ground + 86, 270),
         (1920, 1640, studio + 4, 0)),
        ('Ground', (1921, 1580, studio + 80, 180), (1971, 1578, studio + 86, 0),
         (1995, 1460, ground + 4, 0)),
    )
    for floor, (destination, gate, button, landing) in enumerate(stops):
        for part, (model, pose) in enumerate(((LIFT_GATE, gate), (LIFT_BUTTON, button))):
            offset = floor * 2 + part
            base = MOD | (0xBC0 + offset)
            placed = MOD | (0xBC4 + offset)
            other = MOD | (0xBC4 + (offset ^ 2))
            tag, raw = fnv[model]
            source = dict(fields(raw))
            assert tag == b'DOOR' and 'SCRI' not in source
            name = 'LLRFreightLift' + destination + ('Button' if part else 'Gate')
            doors += record(b'DOOR', base,
                            sub(b'EDID', name) + sub(b'OBND', source['OBND'])
                            + sub(b'FULL', 'Freight Lift - ' + ('Studio' if not floor else 'Ground Floor'))
                            + b''.join(sub(k.encode(), source[k]) for k in ('MODL', 'SNAM', 'ANAM', 'FNAM')))
            link = sub(b'XTEL', pack('I6fI', other, *landing[:3], 0, 0, landing[3], 0))
            refs += make_ref(placed, base, pose[:3], (0, 0, pose[3]), extra=link, persist=True)
    return doors, refs


def shed_door(outside):
    # WoodShack01 and WoodShackInterior use different pivots. Match the
    # installed 120300/120E35 exterior and 1214C8 interior examples.
    if outside:
        fid, other, pos, yaw, scale = SHED_OUT, SHED_IN, (SHED_X + 10, SHED_Y - 305, YARD_Z + 80), 180, 1
        landing = (0, 164, 10, math.pi)
    else:
        fid, other, pos, yaw, scale = SHED_IN, SHED_OUT, (-5, 296, 80), 180, 1
        landing = (SHED_X + 10, SHED_Y - 500, YARD_Z + 14, math.pi)
    x, y, z, facing = landing
    link = sub(b'XTEL', pack('I6fI', other, x, y, z, 0, 0, facing, 0))
    return make_ref(fid, 0x4623C, pos, (0, 0, yaw), xscl=scale, extra=link, persist=True)


def shed_room(lighting):
    data = (sub(b'EDID', 'LLRGeneratorShed') + sub(b'FULL', 'Last Light - Generator Shed')
            + sub(b'DATA', bytes([1])) + sub(b'XCLL', lighting))
    # Keep the doorway and center aisle free. The main turbine stays outside.
    props = (
        (0x4623A, 0, 0, 0, 0, 1),
        (0x75005, -112, -218, 1, 180, 1),
        (SHELF_METAL, 105, -224, 0, 180, 1),
        (DESK_WOOD, -162, 42, 0, 270, 1),
        (SHED_LOG, -149, 58, 58, 278, 1),
        (TOOLBOX, -163, -5, 70, 0, 1),
        (LANTERN, -162, 104, 55.28, 0, 1),
        (WARM_LIGHT, -138, 102, 92, 0, .65),
        (GEN_LIGHT, -65, -142, 164, 0, 1),
        (CONSOLE_PROP, 169, 92, 0, 0, 1),
        (FUEL_DRUM, 162, -140, 0, 10, 1),
        (CRATE_WOOD, 162, -55, 15.3, 0, .9),
        (WRENCH, -157, 25, 58, 30, 1),
        (MOD | home.SOUND, 154, 75, 52, 0, 1),
        (0x13B2B1, 162, -70, 34, 20, 1),
        (0x22109, 162, -40, 34, 75, 1),
    )
    refs = b''.join(make_ref(MOD | (0xB53 + i), base, (x, y, z), (0, 0, yaw), xscl=scale)
                    for i, (base, x, y, z, yaw, scale) in enumerate(props))
    refs += b''.join(make_ref(MOD | (0xCA0 + i), base, pos, rot, xscl=scale)
                     for i, (base, pos, rot, scale) in enumerate(night.shed_placements()))
    return record(b'CELL', SHED_CELL, data) + group(
        SHED_CELL, 6, group(SHED_CELL, 8, shed_door(False)) + group(SHED_CELL, 9, refs))


# 3124 shares the lighthouse interior block and subblock.
GREENHOUSE = MOD | 0xC34
GARDEN_NOTE = MOD | 0xB71
GREENHOUSE_SCALE = 1.125
GREENHOUSE_POS = (1664, 128, 144)


def greenhouse_doors(outside):
    gx, gy, gz = GREENHOUSE_POS
    doors = b''
    for index, side in enumerate((1, -1)):
        outer = MOD | (0xB6D + index)
        inner = MOD | (0xB6F + index)
        if outside:
            pos = (gx, gy + side * 640 * GREENHOUSE_SCALE, gz)
            yaw = 180 if side == 1 else 0
            landing = (0, side * 545 * GREENHOUSE_SCALE, 20, math.radians(yaw))
            fid, target = outer, inner
        else:
            pos = (0, (637 if side == 1 else -643) * GREENHOUSE_SCALE, 0)
            yaw = 0 if side == 1 else 180
            landing = (gx, gy + side * (640 * GREENHOUSE_SCALE + 112), gz + 12, math.radians(yaw))
            fid, target = inner, outer
        x, y, z, angle = landing
        link = sub(b'XTEL', pack('I6fI', target, x, y, z, 0, 0, angle, 0))
        doors += make_ref(fid, 0x12AEF3, pos, (0, 0, yaw), xscl=GREENHOUSE_SCALE,
                          extra=link, persist=True)
    return doors


def greenhouse_room(lighting):
    data = (sub(b'EDID', 'LLRRubyGreenhouse') + sub(b'FULL', "Ruby's Greenhouse")
            + sub(b'DATA', bytes([1])) + sub(b'XCLL', lighting))
    # Adapt the raised beds in FalloutNV.esm world 12A914 to the local shell.
    props = [
        (0x12AEBA, 0, 0, 0, 0),
        (DESK_WOOD, -350, 0, 8, 270),
        (GARDEN_NOTE, -338, 0, 66, 268),
        (TOOLBOX, -350, -55, 78, 0),
        (SHELF_METAL, 364, 0, 8, 90),
        (WARM_LIGHT, -275, 0, 120, 0),
        (GEN_LIGHT, 0, 340, 230, 0),
        (GEN_LIGHT, 0, -340, 230, 0),
    ]
    for x, y, crop in ((192, -284, 0xE9ACF), (184, 294, 0x15F0ED),
                       (-137, -274, 0x15F0EE), (-146, 304, 0x15EB41)):
        props.append((0xF4BF8, x, y, 8, 180 if y > 0 else 0))
        for row, offset in enumerate((-144, -48, 48, 144)):
            for dx in (-44, 44):
                props.append((crop, x+dx, y+offset, 52, (row*73+dx) % 360))
    refs = b''.join(make_ref(MOD | (0xB72+i), base, (x,y,z), (0,0,yaw),
                             xscl=GREENHOUSE_SCALE if base == 0x12AEBA else None)
                    for i, (base,x,y,z,yaw) in enumerate(props))
    # The original exterior shell depends on terrain. Cover both thresholds
    # and the whole room with the same collision tiles as the studio deck.
    for row in range(6):
        for col in range(4):
            refs += make_ref(MOD | (0xBA0 + row*4 + col), 0x18EE1,
                             (256*col - 384, 256*row - 640, 8))
    return record(b'CELL', GREENHOUSE, data) + group(
        GREENHOUSE, 6, group(GREENHOUSE, 8, greenhouse_doors(False)) + group(GREENHOUSE, 9, refs))


def shed_yard():
    """Leave the middle open between the garden trail and the south threshold."""
    for base, x, y, height, yaw, scale in (
        # Rest stop on the lighthouse side, looking out over the southern shore.
        (BENCH_A, 3270, 1330, 33.13, 180, 1),
        (BEACH_FENCE_1, 3260, 1400, -4, 3, 1),
        (BEACH_FENCE_2, 3110, 1392, -4, -7, .95),
        (0xF1E16, 3458, 1312, 0, 12, .9),  # stacked firewood
        (CRATE_WOOD, 3560, 1305, 17, 90, 1),
        (LANTERN, 3560, 1305, 35, 17, 1),
        (WARM_LIGHT, 3560, 1305, 79, 0, .6),
        # Supply drop against the seaward windbreak.
        (BEACH_FENCE_1, 4050, 1190, -4, 90, 1),
        (BEACH_FENCE_1, 4050, 1036, -4, 90, 1),
        (FUEL_DRUM, 3968, 1212, 0, 30, 1),
        (FUEL_DRUM, 3950, 1136, 0, 12, .92),
        (CRATE_WOOD, 3956, 1020, 17, 80, 1),
        (TOOLBOX, 3956, 1020, 49, 80, 1),
    ):
        yield base, (x, y, YARD_Z + height), (0, 0, yaw), scale


def dock_additions():
    """Keep separate local IDs so changes at sea never renumber existing cells."""
    beam = 0x41730  # IndBeamRegMid01, 255 units along local Z.
    # The original boardwalk carries its own piles at the landward end only.
    for x, scale in ((582, 1.91), (852, 1.32), (1122, .86), (1392, .61)):
        for y in (1642, 1850, 2058):
            yield beam, (x, y, 208 - 128 * scale), (0, 0, 0), scale
    # A lower transverse finger pier. Its east edge is X=190 at Z=27.
    yield PL_DOCK, (98, 1850, 23), (0, 0, 90), .36
    for x in (32, 164):
        for y in (1692, 1850, 2008):
            yield beam, (x, y, 13 - 128 * 1.92), (0, 0, 0), 1.92
    # MetalPlank01 collision spans local Y -173..169. Lap both deck edges.
    # With the plank yawed east, rotate about world Y. X rolls it sideways.
    # Collision top is local Z=2. Aim through (190,27) and (550,252).
    pitch = math.degrees(math.atan2(225, 360))
    yield 0x7B21F, (370, 1850, 136.34), (0, pitch, 90), 1.34
    # Boat03a collision ends at X=-6. Deck starts at X=5.84.
    # Keep 0994 stable for the separate ferry connector.
    # Keel at -7, seats near +24 and gunwale above the landing.
    yield 0x452F8, (-66, 1850, 20), (0, 0, 0), 1.0


# Boardwalk05 collision top including its rigid-body translation. The visible
# planks vary a little around this plane. Preserve the existing reference order.
DECK = DOCK_POS[2] + 10.34
LANDING_DECK = 23 + .36 * 10.34
DOCK_SCORECARD = MOD | 0xBB8
DOCK_POLE = 0x14DA1
DOCK_BENCH = 0x0A003746


def island_strings():
    # Keep each 768-unit span on level ground, clear of the doorway landings.
    for x, y, grade, yaw in (
        (1280, 1000, GREENHOUSE_POS[2], 0),
        (3200, 960, YARD_Z, 0),
        (2980, 2480, YARD_Z, -90),
    ):
        dx, dy = (768, 0) if yaw == 0 else (0, 768)
        for u, v in ((x, y), (x + dx, y + dy)):
            yield DOCK_POLE, (u, v, grade), (0, 0, yaw), .68
        yield 0x1CBEE, (x + dx, y + dy, grade + 265), (0, 0, yaw), .75
        yield WARM_LIGHT, (x + dx/2, y + dy/2, grade + 198), (0, 0, 0), .42


def boarding_light():
    # A post light by the skiff and a traveller's case away from the ramp.
    z = LANDING_DECK
    yield 0x3A74A, (123, 1999, z + .9), (0, 0, 0), .68
    yield 0x1679F6, (106, 1705, z + 20.4), (0, 0, 81), 1
    yield WARM_LIGHT, (123, 1999, z + 186), (0, 0, 0), .55
    # A salvaged work light marks the south shoulder of the descent.
    yield 0x36C01, (639, 1661, DECK + 2), (0, 0, 0), .72
    yield WARM_LIGHT, (622, 1661, DECK + 100), (0, 0, 0), .55


def evening_dock():
    """Two seats flank a salvaged cable spool. Preserve the west entry markers."""
    z = DECK
    top = z + .78 * 59.08
    yield 0x0A00DA65, (1000, 1637, z + 33.15), (0, 0, 98), 1
    yield 0x0A00DA65, (1006, 1759, z + 33.15), (0, 0, 82), 1
    yield 0x14DA83, (1019, 1698, z), (0, 0, 0), .78
    yield 0x15197, (1026, 1680, top + 9.2), (0, 0, 12), 1
    yield 0x15197, (1022, 1716, top + 9.2), (0, 0, 133), 1
    yield LANTERN, (1037, 1698, z + .78 * 58.41), (0, 0, 0), 1
    yield WARM_LIGHT, (1037, 1698, top + 40), (0, 0, 0), .45
    yield DOCK_SCORECARD, (1004, 1698, top + .7), (0, 0, 0), 1
    yield 0x5B63C, (1016, 1698, top + .65), (0, 0, 0), 1
    yield 0x8C562, (1009, 1679, top + 5.3), (0, 0, 0), 1


def fishing_dock():
    # The model spans local X -1024..0. Hang its sockets between the two posts.
    yield DOCK_POLE, (1400, 2068, DECK), (0, 0, 0), .68
    yield 0x1CBEE, (1400, 2068, DECK + 265), (0, 0, 0), .75
    yield WARM_LIGHT, (1220, 2055, DECK + 210), (0, 0, 0), .42
    # Lay the rod on its side along the seaward edge, outside the bench entries.
    yield 0x0A00CF14, (1100, 2074, DECK + 2.6), (90, 0, 90), 1
    yield 0x22107, (1162, 2008, DECK + .3), (0, 0, 10), 1
    yield TOOLBOX, (1230, 2013, DECK + 15.2), (0, 0, 82), 1


def generate_island_props():
    """Return list of (base_fid, (wx, wy, wz), (rx, ry, rz), xscl) snapped to terrain."""
    rng = random.Random(20261220)
    items = []

    def clear_of_path(wx, wy):
        if math.hypot(wx - TOWER_POS[0], wy - TOWER_POS[1]) < 920.0:
            return False
        if 380.0 <= wx <= 1760.0 and 1460.0 <= wy <= 2280.0:
            return False
        return True

    # 1. Cleanly spaced coastal rocks & boulders (clear of pier, tower, shack, mast, and garden!)
    for base, wx, wy, sink, yaw, scl in (
        # North shoreline boulders (far clear of RadioTower01)
        (ROCK_MED_B, 1780, 3280,  90, 240, 0.90),
        (ROCK_MED_A, 3860, 3080,  85, 112, 0.95),
        (ROCK_SM_B,  1360, 2760,  45, 140, 1.00),
        (ROCK_SM_A,  2380, 3270,  60,  28, 0.95),
        # SE rocky spit (far clear of WoodShack01)
        (ROCK_BIG,   4040,  480, 110, 195, 0.51),
        (ROCK_MED_C, 3510,  795,  54,  42, 0.49),
        (ROCK_PILE_B, 3750,  660, 30, 160, 0.85),
        # Western cove flankers (strictly outside pier Y: 1460..2280!)
        (ROCK_MED_B, 1080, 2780,  85, 310, 0.82),
        (ROCK_MED_C,  760,  870,  80, 215, 0.80),
        (ROCK_SM_C,  1480, 2480,  15,  55, 1.15),
        (ROCK_SM_D,  1560, 1280,  12, 175, 1.15),
        (ROCK_SM_A,  2440,   30,  55, 275, 0.95),
        (ROCK_MED_B, 2950,   70,  95, 330, 0.82),
        (ROCK_SM_C,  1240, 1300,  18, 290, 1.05),
        (ROCK_SM_D,  2880,  860,  14,  10, 1.15),
    ):
        wz = island_height(wx, wy) - sink
        items.append((base, (wx, wy, wz), (0.0, 0.0, yaw), scl))

    # 2. Windswept coastal trees (wide OBND ~469u - kept strictly clear of shack, mast, and garden!)
    for base, wx, wy, yaw, scl in (
        (TREE_A, 4160, 2520,  22, 0.90),
        (TREE_B, 2120, 3440, 140, 0.88),
        (TREE_C, 3860, 2860, 260, 0.85),
        (TREE_B, 1460, 3260, 310, 0.85),
        (TREE_A,  830,  420, 195, 0.82),
        (TREE_C, 3500,  320,  48, 0.80),
    ):
        if clear_of_path(wx, wy):
            wz = island_height(wx, wy) - 24.0
            items.append((base, (wx, wy, wz), (0.0, 0.0, yaw), scl))

    # 3. Cattails & shoreline scatter around low cove edges (strictly clear of boats & pier!)
    for _ in range(16):
        ang = rng.uniform(0.0, math.tau)
        r = rng.uniform(1350.0, 1850.0)
        wx = ISLAND_CX + math.cos(ang) * r
        wy = ISLAND_CY + math.sin(ang) * r
        # Preserve the original random draws and reference numbering.
        h = natural_height(wx, wy)
        if clear_of_path(wx, wy) and -25.0 <= h <= 115.0:
            base = rng.choice(CATTAILS)
            if yard_distance(wx, wy) < 256:
                wx, wy = (3940, 3520) if wy > 3000 else (4050, 810)
            items.append((base, (wx, wy, island_height(wx, wy) - 6.0), (0.0, 0.0, rng.uniform(0, 360)), rng.uniform(0.85, 1.25)))

    # North rail. Keep the three bench entries open toward the center aisle.
    items.append((DOCK_BENCH, (894, 2025, DECK + 33.13), (0, 0, 180), 1))
    items.append((0x6B54C, (1310, 2009, DECK + .2), (0, 0, 0), 1.15))
    items.append((0x127B45, (1080, 2018, DECK + 19.11), (0, 0, 12), 1))
    items.append((0xEA227, (1310, 2009, DECK + .2 + 37.65*1.15), (0, 0, 0), 1))
    items.append((DOCK_POLE, (632, 2068, DECK), (0, 0, 0), .68))
    items.append((WARM_LIGHT, (812, 2055, DECK + 210), (0, 0, 0), .42))
    items.append((WARM_LIGHT,  (1530.0, 1860.0, 375.0), (0.0, 0.0, 0.0), 1.0))
    items.append((WARM_LIGHT,  (LIGHT_POS[0], LIGHT_POS[1], LIGHT_POS[2] + 40.0), (0.0, 0.0, 0.0), 1.0))
    # Moored boat cleanly clear of pier in open western cove (scaled 0.55 fishing boat)
    items.append((BOAT_MOORED, (220.0, 920.0, -32.0), (0.0, 0.0, 82.0), 0.55))
    items.append((CHANNEL_BUOY, (-710.0, 1460.0, -20.0), (0.0, 0.0, 32.0), .55))
    items.append((CHANNEL_BUOY, (-710.0, 2240.0, -20.0), (0.0, 0.0, 145.0), .55))

    # 4b. Shoreline storytelling: wreck far out on SW shoal + beach dune fences clear of rocks
    items.append((BOAT_WRECK,    (-1350.0, -820.0, -48.0), (4.0, -12.0, 128.0), 0.72))
    items.append((BEACH_FENCE_1, (1120.0, 2410.0, island_height(1120.0, 2410.0) - 6.0), (0.0, 0.0, 18.0), 1.0))
    items.append((BEACH_FENCE_2, (1290.0, 2480.0, island_height(1290.0, 2480.0) - 6.0), (0.0, 0.0, 26.0), 1.0))
    items.append((BEACH_FENCE_1, (1320.0, 1340.0, island_height(1320.0, 1340.0) - 6.0), (0.0, 0.0, -22.0), 1.0))

    # Keep the west side open from the garden to the mast. Preserve reference order.
    z = YARD_Z
    items.extend([
        (WOOD_SHACK, (SHED_X, SHED_Y, z + 275), (0, 0, 180), 1.0),
        (GENERATOR, (3400, 2368, z + 88), (0, 0, 0), .62),
        (FUEL_DRUM, (3670, 2350, z - 2), (0, 0, 48), 1),
        (CONSOLE_PROP, (3170, 2144, z - 2), (0, 0, 90), 1),
        (GEN_WIRE, (3490, 2368, z + 79), (0, 0, 165), 1),
        (TOOLBOX, (3275, 2155, z + 15), (0, 0, 90), 1),
        (WRENCH, (3670, 2350, z + 90), (0, 0, 35), 1),
        (GEN_LIGHT, (3220, 2176, z + 160), (0, 0, 0), 1),
    ])

    mx, my = 3328, 3072
    items.extend([
        (RADIO_MAST, (mx, my, z + 960), (0, 0, 0), .80),
        (RED_LIGHT_PL, (mx, my, z + 1960), (0, 0, 0), 1),
        (RED_LIGHT_FO3, (mx, my, z + 1120), (0, 0, 0), 1),
        (CONSOLE_PROP, (3104, 2656, z - 2), (0, 0, 90), 1),
    ])

    # 4e. Sheltered south garden patch (raised planters, bush beds, fence, Ruby's gnome - zero overlaps!)
    px, py = 2240.0, 1280.0
    pz = island_height(px, py)
    items.append((PLANTER_FLAT,  (px, py, pz + 4.0), (0.0, 0.0, 12.0), 1.0))
    items.append((PLANTER_FLAT,  (px + 290.0, py + 30.0, island_height(px + 290.0, py + 30.0) + 4.0), (0.0, 0.0, 12.0), 1.0))
    items.append((PLANTER_BUSH,  (px - 220.0, py - 40.0, island_height(px - 220.0, py - 40.0) + 28.0), (0.0, 0.0, 64.0), 0.85))
    items.append((PLANTER_BUSH,  (px + 505.0, py + 55.0, island_height(px + 505.0, py + 55.0) + 28.0), (0.0, 0.0, 140.0), 0.90))
    items.append((CRATE_WOOD,    (px - 210.0, py + 150.0, island_height(px - 210.0, py + 150.0) + 18.0), (0.0, 0.0, 18.0), 1.0))
    items.append((GARDEN_GNOME,  (px + 135.0, py - 180.0, island_height(px + 135.0, py - 180.0) + 4.0), (0.0, 0.0, -35.0), 1.0))
    items.append((BEACH_FENCE_1, (px + 10.0, py - 240.0, island_height(px + 10.0, py - 240.0) - 4.0), (0.0, 0.0, 10.0), 1.0))
    items.append((BEACH_FENCE_2, (px + 220.0, py - 205.0, island_height(px + 220.0, py - 205.0) - 4.0), (0.0, 0.0, 12.0), 1.0))

    # 5. Distant coastal horizon: grounded offshore sea-stack islets across outer cells
    for base, wx, wy, sink, yaw, scl in (
        # NE sea-stack cluster
        (ROCK_BIG,   5100, 4800, 120,  40, 2.2),
        (ROCK_MED_A, 5580, 4520,  90, 195, 1.8),
        (ROCK_MED_B, 4640, 5140, 110, 305, 1.7),
        (TREE_A,     5050, 4830,  25,  88, 1.15),
        # NW rocky skerry
        (ROCK_BIG,  -1900, 4500, 115, 130, 2.4),
        (ROCK_MED_C, -2420, 4120,  80,  20, 1.9),
        (ROCK_BIG,  -1420, 4920, 140, 250, 1.6),
        # SW reef bar
        (ROCK_BIG,  -2400, -1600, 150, 210, 2.1),
        (ROCK_MED_B, -1980, -1920, 120,  75, 1.6),
        # SE headland rock ridge
        (ROCK_BIG,   5400, -2100, 110, 320, 2.5),
        (ROCK_MED_A, 5940, -1720,  95,  60, 2.0),
        (ROCK_MED_B, 4820, -2380, 120, 175, 1.8),
        (TREE_B,     5380, -2060,  20, 245, 1.1),
    ):
        wz = island_height(wx, wy) - sink
        items.append((base, (wx, wy, wz), (0.0, 0.0, yaw), scl))

    return items


PRINT_TEX = MOD | 0xB00
PRINT_STAT = MOD | 0xB10
FID_HAZEL_CARD = MOD | 0xB15
FID_SUPPER = MOD | 0xB16


def studio_prints():
    """Use new texture sets and statics so the original posters stay unchanged."""
    textures = b''
    posters = b''
    for i, name in enumerate(('Station', 'Midnight', 'Curiosities', 'OnAir', 'Hazel', 'ListenerWall')):
        texture_index = (0, 1, 2, 0, 3, 4)[i]
        if i != 3:
            textures += record(b'TXST', PRINT_TEX + texture_index,
                sub(b'EDID', 'LLRPaper' + name) + sub(b'OBND', bytes(12))
                + sub(b'TX00', f'llr\\print{texture_index}.dds') + sub(b'TX01', 'llr\\paper_n.dds')
                + sub(b'DNAM', bytes(2)))
        mesh = 'Poster02' if i == 3 else 'Poster01'
        shape = (mesh + ':0').encode('ascii')
        w, h = (48, 37) if i == 3 else (47, 61)
        alternate = pack('II', 1, len(shape)) + shape + pack('II', PRINT_TEX + texture_index, 0)
        posters += record(b'STAT', (MOD | home.BOARD) if i == 5 else PRINT_STAT + i,
            sub(b'EDID', 'LLRPrint' + name) + sub(b'OBND', pack('6h', -w, 0, -h, w, 0, h))
            + sub(b'MODL', 'Architecture\\Urban\\Signage\\' + mesh + '.NIF')
            + sub(b'MODS', alternate))
    return group(b'TXST', 0, textures), posters


def last_call():
    # Use TTW's scoped model and its ammo list. Preserve repeated sound fields.
    base = 0x0600434D
    tag, raw = load_records(FNV.with_name('TaleOfTwoWastelands.esm'), {base})[base]
    source = dict(fields(raw))
    assert tag == b'WEAP' and source['EDID'] == b'Weap44MagnumScoped\0'
    assert 'SCRI' not in source and source['NAM0'] == ref(0x1537E4)
    names = {'EDID': 'LLRKitLastCall', 'FULL': 'Last Call'}
    data = b''.join(sub(key.encode(), names.get(key, val)) for key, val in fields(raw))
    return record(b'WEAP', FID_LAST_CALL, data)


def road_runner():
    # Use the installed TTW override so references resolve against our master list.
    base = 0x0A007473
    tag, raw = load_records(FNV.with_name('TaleOfTwoWastelands.esm'), {base})[base]
    source = dict(fields(raw))
    assert tag == b'WEAP' and source['EDID'] == b'DLC04WeapShotgun\0'
    assert 'SCRI' not in source and source['NAM0'] == ref(0x15367F)
    value, health, weight, damage, capacity = struct.unpack('<IIfHB', source['DATA'])
    assert capacity == 2
    changes = {
        'EDID': 'LLRRubyRoadRunner', 'FULL': 'The Road Runner',
        'DATA': pack('IIfHB', value, health * 5 // 4, weight, damage, capacity),
    }
    data = b''.join(sub(k.encode(), changes.get(k, v)) for k, v in fields(raw))
    return record(b'WEAP', FID_ROAD_RUNNER, data)


def build(daily=False):
    import dock_route
    pl = load_pl_records({PL_WRLD, PL_INT_CELL, PL_MECH, PL_DOOR, PL_SECRET, 0x0A011834})
    fnv = load_records(FNV, {FNV_NPC_MALE, FNV_NPC_FEMALE, NOTE_TEMPLATE, GEN_LIGHT,
                             LIFT_GATE, LIFT_BUTTON} | home.SOURCES)

    # Custom balanced interior LIGH records (zero overrides of vanilla records!)
    ligh_tmpl = fnv[GEN_LIGHT][1]
    ligh_group = group(b'LIGH', 0, (
        make_light(ligh_tmpl, MOD | home.BED_LIGHT, 'LLRHomeReadingLamp', 155, (231, 174, 104), .63)
        + make_light(ligh_tmpl, FID_LIGH_CRATE,  'LLRLightCrateSoft',  192, (182, 158, 112), 1.30)  # -35% vs 2.00
        + make_light(ligh_tmpl, FID_LIGH_STAIR,  'LLRLightStairWarm',  240, (235, 176,  96), 1.15)  # Stair wall lamps
        + make_light(ligh_tmpl, FID_LIGH_WINDOW, 'LLRLightWindowCool', 210, (186, 204, 224), 0.75)  # Window daylight bounce
        + make_light(ligh_tmpl, FID_LIGH_DESK,   'LLRLightDeskTask',   160, (248, 208, 136), 1.45)  # Localized desk task light
        + night.lights(MOD, ligh_tmpl)
        + make_light(ligh_tmpl, MOD | 0xD0E, 'LLRStudioBannerWash', 245, (255, 226, 185), .37)
        + make_light(ligh_tmpl, MOD | night.STAIR_LIGHT, 'LLRPictureLight', 115, (244, 193, 130), .54)
    ))

    # 1. Script-free cloned base records
    mech_fd = dict(fields(pl[PL_MECH][1]))
    stat_mech = record(b'STAT', FID_MECH,
                       sub(b'EDID', 'LLRIslandLighthouseMech')
                       + sub(b'OBND', mech_fd['OBND'])
                       + sub(b'MODL', mech_fd['MODL']))

    sec_fd = dict(fields(pl[PL_SECRET][1]))
    stat_secret = record(b'STAT', FID_SECRET,
                         sub(b'EDID', 'LLRIslandSecretDoor')
                         + sub(b'OBND', sec_fd['OBND'])
                         + sub(b'MODL', sec_fd['MODL']))

    door_fd = dict(fields(pl[PL_DOOR][1]))
    # The upper doorway has no destination. Fill the opening with the original metal model.
    upper_panel = record(b'STAT', FID_UPPER_PANEL,
                         sub(b'EDID', 'LLRUpperDoorPanel')
                         + sub(b'OBND', door_fd['OBND'])
                         + sub(b'MODL', door_fd['MODL']))
    door_rec = record(b'DOOR', FID_DOOR,
                      sub(b'EDID', 'LLRIslandDoor')
                      + sub(b'OBND', door_fd['OBND'])
                      + sub(b'FULL', 'Lighthouse Door')
                      + sub(b'MODL', door_fd['MODL'])
                      + sub(b'SNAM', door_fd['SNAM'])
                      + sub(b'ANAM', door_fd['ANAM'])
                      + sub(b'FNAM', door_fd['FNAM']))

    # Kit and Ruby start beside the dining table
    npc_kit = make_host_npc(fnv[FNV_NPC_MALE][1], FID_KIT_NPC, False, daily)
    npc_ruby = make_host_npc(fnv[FNV_NPC_FEMALE][1], FID_RUBY_NPC, True, daily)
    npc_group = group(b'NPC_', 0, npc_kit + npc_ruby)

    # Handwritten broadcast schedule & listener letters from across the wasteland
    note_tmpl = fnv[NOTE_TEMPLATE][1]
    notes = (
        make_note(
            note_tmpl, FID_NOTE_SCHED, 'LLRBroadcastSchedule',
            'Last Light - Broadcast Schedule',
            'LAST LIGHT RADIO - BOOTH COPY\n\n'
            '06:00 - 18:00  Daytime (Kit & Ruby)\n'
            '   Records, weather notes, sponsor cards.\n'
            '   (Check generator fuel before dark.)\n\n'
            '18:00 - 24:00  Evening (Kit & Ruby)\n'
            '   Letters from the Wasteland. Frank calls in.\n'
            '   Keep the coffee pot on.\n\n'
            '00:00 - 06:00  After Midnight (Kit solo)\n'
            '   Slow records. Quiet mic. Let chords breathe.\n'
            '   Check the ridge click on the hour.\n\n'
            'NOTE: Leave the bottom crate door alone. - K'
        )
        + make_note(
            note_tmpl, FID_NOTE_MEGA, 'LLRLetterMegaton',
            'Letter - Craterside Supply (Megaton)',
            'Kit & Ruby,\n\n'
            'Sending two fresh microfusion batteries and the last tin of\n'
            'cinnamon I was saving for winter. Read BOTH sides of the card\n'
            'this time, please! The volunteer who tested the rad-suit says\n'
            'he is feeling much better about the third toe.\n\n'
            'Keep the lamp burning,\n'
            'Moira Brown\n'
            'Craterside Supply, Megaton'
        )
        + make_note(
            note_tmpl, FID_NOTE_RIVET, 'LLRLetterRivetCity',
            'Letter - Rivet City Night Watch',
            'To the voices on the lighthouse frequency,\n\n'
            'Third shift on the flight deck runs quiet when the fog sits\n'
            'on the river. We keep the little table radio tuned low near\n'
            'the gangway hatch. When that Alberta song comes on, tell\n'
            'Frank half the watch still hums the chorus.\n\n'
            'Don\'t turn the light off.\n'
            '- M. (Flight Deck)'
        )
        + make_note(
            note_tmpl, FID_NOTE_MOJAVE, 'LLRLetterMojave',
            'Letter - Freight Crate Westbound (Mojave)',
            'Kit & Ruby,\n\n'
            'Got this passed three hands west of the mountains by a\n'
            'caravan driver who chalked your names on the crate. Cold\n'
            'clear nights we still catch faint pieces past the pass.\n'
            'Don\'t know how you carry that far. Just glad you do.\n\n'
            '- Ruth, up on the ridge'
        )
    )
    notes += make_note(
        note_tmpl, FID_HAZEL_CARD, 'LLRHazelCard',
        'Last Light No. 01 - Hazel "Nightbird" Holloway',
        'LAST LIGHT RADIO   /   ARTIST SERIES   /   01\n\n'
        'HAZEL "NIGHTBIRD" HOLLOWAY\n\n'
        'The daughter of two electronics scavengers, Hazel taught herself '
        'on a sunburst guitar pulled from a collapsed music shop. '
        'Caravan guards gave her the name Nightbird. She would play '
        'until daybreak, long after the last drink was poured.\n\n'
        'On the back, in green ink:\n\n'
        'To the night watch,\n'
        'I could always tell when you changed shifts. '
        'For half a song there were twice as many people singing along.\n\n'
        'Love,\nHazel Holloway'
    )
    notes += make_note(
        note_tmpl, FID_SUPPER, 'LLRSupper', 'Kit - Before you turn in',
        "Your plate is in the fridge. I left the good fork out.\n\n"
        "That knock you hear every twelve seconds is the loose latch "
        "on the kitchen window. You can quit taking the radio apart.\n\n"
        "Wake me if the fog lifts. You promised me a sunrise.\n\n"
        "Ruby\n\n"
        "P.S. Your harmonica was in the flour again."
    )
    for index, name, title, message in home.LETTERS:
        notes += make_note(note_tmpl, MOD | index, 'LLRHome' + name, title, message)
    notes += make_note(
        note_tmpl, SHED_LOG, 'LLRGeneratorLog', "Kit - Generator Log",
        "11:40 PM   Changed the belt. Kept the old one. Still good for a pinch.\n\n"
        "12:15 AM   Lost the lights for six seconds when the kettle came on. "
        "Ruby kept talking through the whole thing.\n\n"
        "1:10 AM   Moved the kettle to the other circuit.\n\n"
        "Friday   Letter from a man in Rivet City says he heard me ask "
        "where the hell the matches were.\n\n"
        "Check the backup battery on the microphone. Apparently it works.\n\nKit")
    notes += make_note(
        note_tmpl, GARDEN_NOTE, 'LLRRubySeedBook', "Ruby - Seed Book",
        "Save the first two ears for seed. Tie a bit of red thread around them "
        "before Kit gets any ideas.\n\n"
        "The beans from Megaton came up six days early. Send half the next "
        "batch back with the boat.\n\n"
        "Kit, if you're reading this, the peppers by the north door are the hot ones. "
        "I did tell you. Twice.\n\nRuby")
    notes += make_note(
        note_tmpl, DOCK_SCORECARD, 'LLRFirstStar', 'First Star - Running Score',
        "First one to spot a star gets the last cold beer.\n\n"
        "Ruby   14\nKit    11\n\n"
        "Kit, you have counted the light on our own mast three nights running. "
        "I took those off.\n\n"
        "I know where the mast is, Ruby. I like the way you laugh when I point at it.")
    notes += night.notes(MOD, make_note, note_tmpl)
    note_group = group(b'NOTE', 0, notes)

    # 2. Standalone interior cell
    int_fd = dict(fields(pl[PL_INT_CELL][1]))
    int_cell_data = (
        sub(b'EDID', 'LLRIslandInterior')
        + sub(b'FULL', 'Last Light - Lighthouse Interior')
        + sub(b'DATA', bytes([1]))
        + sub(b'XCLL', int_fd['XCLL'])
        + (sub(b'LTMP', int_fd['LTMP']) if 'LTMP' in int_fd else b'')
        + (sub(b'LNAM', int_fd['LNAM']) if 'LNAM' in int_fd else b'')
        + sub(b'XCLW', pack('f', -2147483648.0))
        + (sub(b'XCIM', int_fd['XCIM']) if 'XCIM' in int_fd else b'')
        + (sub(b'XCAS', int_fd['XCAS']) if 'XCAS' in int_fd else b'')
        + (sub(b'XCMO', int_fd['XCMO']) if 'XCMO' in int_fd else b'')
    )

    int_door_xtel = sub(b'XTEL', pack('I6fI', FID_EXT_DOOR_REF,
                                      EXT_LANDING[0], EXT_LANDING[1], EXT_LANDING[2],
                                      0.0, 0.0, math.radians(EXT_LANDING[3]), 0))
    int_persist = (
        make_ref(FID_INT_DOOR_REF, INT_DOOR_BASE, INT_DOOR_POS,
                 (0.0, 0.0, INT_DOOR_YAW), xscl=0.97,
                 extra=int_door_xtel + sub(b'XNDP', pack('II', MOD | home.NAV, home.nav_door_tri())), persist=True)
        # Start beside the ground-floor desk. Both actors fell from the upper studio on entry.
        + make_achr(FID_KIT_REF,  FID_KIT_NPC,  (1700.0, 1920.0, 6124.0), (0.0, 0.0, 100.0), persist=True)
        + make_achr(FID_RUBY_REF, FID_RUBY_NPC, (2010.0, 1880.0, 6124.0), (0.0, 0.0, 285.0), persist=True)
    )

    for index, (x, y) in enumerate(home.SPOTS):
        if daily == 'aisles':
            # Kit's work and idle destinations belong in free space, away from
            # the desk edge and the table's west corner.
            x, y = {4:(1945,1710), 6:(1690,1930)}.get(index, (x,y))
        int_persist += make_ref(MOD | (home.MARKER+index), FNV_XMARKER_HEADING,
                                (x,y,6124), persist=True)
    next_id = MOD | 0x830
    int_temps = [home.navigation(MOD, FID_INT_CELL, FID_INT_DOOR_REF, pl[0x0A011834][1])]
    if daily == 'aisles':
        from aisles import remesh
        int_temps[0] = remesh(int_temps[0])
    # 2a. Structural lighthouse assembly extracted directly from PointLookout.esm (0x0A00F05A)
    #     Replaces only the 3 StairsBroke/RailsBroke pairs with intact equivalents & SecretDoor01 clone.
    for base, pos, rot, xscl in extract_pl_lighthouse_assembly():
        int_temps.append(make_ref(next_id, base, pos, rot, xscl=xscl))
        next_id += 1

    SZ = 8698.0  # StairsEnd02 at 8380 + 317, plus one unit over the grate.
    GF = 6122.0  # Ground floor top surface (exact OBND z_min grounding applied to every item!)
    lift_doors, lift_refs = freight_lift(fnv, GF, SZ)
    door_rec += lift_doors
    int_persist += lift_refs
    for placement in (
        # Living quarters. Reserve former recording gear IDs for older saves.
        (RUG_MED, (1855, 1960, GF), (0, 0, 0)),
        None,  # Retired broadcast desk
        (CHAIR_TABLE_L, (1820, 1865, GF + 26), (0, 0, 0)),     # 085A Kit south seat (faces N, Left entry W 1768,1865)
        (CHAIR_TABLE_L, (1890, 2046, GF + 26), (0, 0, 180)),   # 085B Ruby north seat (faces S, Left entry E 1942,2046)
        None, None,  # Microphones
        (COFFEE_KETTLE, (1792, 1973, GF + 70), (0, 0, 35)),
        (COFFEE_MUG, (1847, 1937, GF + 63), (0, 0, 20)),
        (COFFEE_MUG, (1865, 1983, GF + 63), (0, 0, 195)),
        None,  # Clipboard
        (MOD | home.BED_LIGHT, (1855, 1960, GF + 129), (0, 0, 0)),
        (SHELF_WOOD, (1560, 1960, GF), (0, 0, 270)),
        None, None, None,  # Recordings and radio
        None, None, None,  # Metal rack, recording and tape machine
        # Repair bench faces west beside the power equipment, clear of the first flight.
        (DESK_WOOD,         (2046.0, 1710.0, GF),            (0.0, 0.0, 90.0)),
        (TOOLBOX,           (2065.0, 1767.0, GF + 71.0),     (0.0, 0.0, 0.0)),
        (WRENCH,            (2018.0, 1740.0, GF + 56.0),     (0.0, 0.0, 90.0)),
        (CLIPBOARD_2,       (2025.0, 1701.0, GF + 55.6),     (0.0, 0.0, 90.0)),
        (CONSOLE_PROP,      (2270.0, 1870.0, GF),            (0.0, 0.0, 200.0)),

        # Under stairs / North storage: crates (+17) & softened crate light (-35% vs 2.00)
        (CRATE_WOOD,        (2015.0, 2265.0, GF + 17.0),     (0.0, 0.0, 0.0)),      # OBND z_min=-17
        (CRATE_WOOD,        (2140.0, 1692.0, GF + 17.0),     (0.0, 0.0, 90.0)),
        (TOOLBOX,           (2015.0, 2265.0, GF + 49.0),     (0.0, 0.0, 42.0)),     # Crate top 34 + 15
        (FID_LIGH_CRATE,    (2030.0, 2200.0, GF + 75.0),     (0.0, 0.0, 0.0)),

        # One shared queen, entered from the west. Len's bed follows the NW curve.
        (RUG_SM,            (1790.0, 2180.0, GF),           (0.0, 0.0, 0.0)),
        (QUEEN_R,           (1860.0, 2226.0, GF + 29.0),   (0.0, 0.0, 0.0)),
        (BED_L,             (1667.0, 2140.0, GF + 37.0),   (0.0, 0.0, 330.0)),

        # Entrance (South doorway): lantern, warm entry lamp & visitor notice
        (LANTERN,           (1767.0, 1452.0, GF + 60.0),            (0.0, 0.0, 0.0)),
        (MOD | home.BED_LIGHT, (1795.0, 1452.0, GF + 88.0),     (0.0, 0.0, 0.0)),
        (FRAMED_QUOTE,      (1750.0, 1500.0, GF + 117.0),    (0.0, 0.0, 270.0)),

        # Staircase warm industrial wall lamps (Z=6680..8390)
        (FID_LIGH_STAIR,    (2180.0, 1968.0, 6680.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_STAIR,    (1660.0, 1968.0, 7250.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_STAIR,    (2180.0, 1968.0, 7820.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_STAIR,    (1660.0, 1968.0, 8390.0),        (0.0, 0.0, 0.0)),

        # Soft cool daylight bounces pulled inward from native window shutters
        (FID_LIGH_WINDOW,   (1505.0, 1968.0, 7300.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_WINDOW,   (2310.0, 1968.0, 7586.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_WINDOW,   (1916.0, 1590.0, 7930.0),        (0.0, 0.0, 0.0)),
        (FID_LIGH_WINDOW,   (1545.0, 1967.0, 8386.0),        (0.0, 0.0, 0.0)),

        # Keep the broadcast equipment on the south landing, clear of the spiral.
        (RUG_SM,             (1920.0, 1726.0, SZ + 1.0), (0.0, 0.0, 0.0)),
        (DESK_WOOD,          (1828.0, 1810.0, SZ + 0.0), (0.0, 0.0, 0.0)),
        (DESK_WOOD,          (2012.0, 1810.0, SZ + 0.0), (0.0, 0.0, 0.0)),
        (CHAIR_FURN_F,       (1828.0, 1725.0, SZ + 26.0), (0.0, 0.0, 0.0)),   # 0884 Kit studio seat (FURN)
        (CHAIR_FURN_F,       (2012.0, 1725.0, SZ + 26.0), (0.0, 0.0, 0.0)),   # 0885 Ruby studio seat (FURN)
        (MIC_PROP,           (1843.0, 1815.0, SZ + 64.0), (0.0, 0.0, 0.0)),
        (MIC_PROP,           (1997.0, 1815.0, SZ + 64.0), (0.0, 0.0, 0.0)),
        (HAM_RADIO,          (1776.0, 1812.0, SZ + 62.0), (0.0, 0.0, 0.0)),
        # Keep the rear opening and stair approach clear. Reserve retired v8.2 IDs.
        (CONSOLE_ACTI,       (2078.0, 1648.0, SZ), (0.0, 0.0, 240.0)),
        None,  # Retired upstairs tape machine. Keep 088A reserved.
        None,  # Floor radio
        None,  # Wooden shelf
        (SHELF_METAL,        (2166.0, 1735.0, SZ + 0.0), (0.0, 0.0, 310.0)),
        None,  # West record 1
        None,  # West record 2
        (RECORD_ITEM,        (2146.0, 1712.0, SZ + 50.0), (0.0, 0.0, 310.0)),
        (RECORD_ITEM,        (2186.0, 1758.0, SZ + 50.0), (0.0, 0.0, 310.0)),
        (CLIPBOARD,          (1900.0, 1797.0, SZ + 57.0), (0.0, 0.0, 352.0)),
        (CLIPBOARD_2,        (2060.0, 1812.0, SZ + 57.0), (0.0, 0.0, 350.0)),
        (FID_NOTE_SCHED,     (1803.0, 1797.0, SZ + 57.0), (0.0, 0.0, 5.0)),
        (FID_NOTE_MEGA,      (1987.0, 1812.0, SZ + 57.0), (0.0, 0.0, 320.0)),
        (FID_NOTE_RIVET,     (2047.0, 1818.0, SZ + 57.0), (0.0, 0.0, 15.0)),
        (FID_NOTE_MOJAVE,    (2010.0, 1826.0, SZ + 57.0), (0.0, 0.0, 330.0)),
        (COFFEE_MUG,         (1863.0, 1827.0, SZ + 64.0), (0.0, 0.0, 0.0)),
        (COFFEE_MUG,         (1977.0, 1827.0, SZ + 64.0), (0.0, 0.0, 0.0)),
        None,  # Kettle
        (ASHTRAY,            (1808.0, 1829.0, SZ + 57.0), (0.0, 0.0, 0.0)),
        None,  # Red light
        (FID_LIGH_DESK,      (1920.0, 1780.0, SZ + 190.0), (0.0, 0.0, 0.0)),
        (FID_LIGH_STAIR,     (1920.0, 1730.0, SZ + 252.0), (0.0, 0.0, 0.0)),
        None,  # Plaque
    ):
        if placement is not None:
            if next_id in (MOD | 0x85A, MOD | 0x85B, MOD | 0x874, MOD | 0x875, MOD | 0x884, MOD | 0x885):
                # Keep routine furniture persistent (Group 8) without shifting any FormID.
                int_persist += make_ref(next_id, *placement, persist=True)
            else:
                int_temps.append(make_ref(next_id, *placement))
        next_id += 1

    # FacRmFloor01 has a 256-unit square collision plane. Use 64-unit
    # tiles to follow the curved wall. Leave the northern stair flight open.
    deck_id = MOD | 0xA00
    for row, columns in enumerate((8, 10, 12, 12, 14)):
        y = 1580 + 64 * row
        for col in range(columns):
            x = 1920 + 64 * col - 32 * (columns - 1)
            int_temps.append(make_ref(deck_id, 0x00018EE1, (x, y, SZ), xscl=0.25))
            deck_id += 1

    int_temps.append(make_ref(deck_id, FID_UPPER_PANEL, (1921.0, 1555.0, 8694.0),
                              (0.0, 0.0, 270.0), xscl=0.91))
    deck_id += 1
    # Align the prints with the individual flat faces of the upper wall.
    for base, x, y, z, yaw, scale in (
        (PRINT_STAT,     1612, 1710, 8852, 230, 1.04),
        (PRINT_STAT + 1, 2228, 1710, 8928, 130, 0.88),
        (PRINT_STAT + 2, 2124, 1620, 8928, 150, 0.86),
        (PRINT_STAT + 3, 1921, 1566, 8994, 180, 0.94),
        (FID_LIGH_STAIR, 1712, 1794, 8948,   0, 1.0),
        (FID_LIGH_STAIR, 2110, 1810, 8960,   0, 1.0),
        (FID_LIGH_DESK,  1921, 1690, 8994,   0, 1.0),
        (PRINT_STAT + 4, 1718, 1620, 8928, 210, 0.86),
        (FID_HAZEL_CARD, 1745, 2286, GF + 38, 8, 1.0),
        # Ground floor. Keep additions after existing references for old Studio saves.
        (FID_LIGH_CRATE, 1695, 1960, GF + 150, 0, 1.0),
        (FID_LIGH_CRATE, 2132, 1850, GF + 126, 0, 1.0),
        (FID_LIGH_WINDOW, 1900, 2160, GF + 153, 0, 1.0),
        (FID_LIGH_DESK, 2008, 1705, GF + 125, 0, 1.0),
        # Dinner for two. Table surface is 55 units above the rug.
        (0x6B54A, 1855, 1960, GF, 0, 1.0),  # SubDiningTableDirty01
        (0x5B63D, 1819, 1938, GF + 56, 9, 1.0),
        (0x34078, 1804, 1936, GF + 56, 352, 1.0),
        (0x5B63E, 1893, 1980, GF + 56, 3, 1.0),
        (0x340BC, 1910, 1981, GF + 56, 170, 1.0),
        (FID_SUPPER, 1819, 1938, GF + 58, 347, 1.0),
        (ASHTRAY, 1914, 1937, GF + 56, 17, 1.0),
        (0x34069, 1902, 1947, GF + 62, 32, 1.0),
        (0x32C75, 1921, 1956, GF + 56, 11, 1.0),
        (0x1F35D, 1853, 1960, GF + 55, 0, 1.0),
        # Southwest kitchen. Fridge pivot is central. CookStove extends 95 units behind its front.
        (0x1D90D, 1595, 1804, GF - 9, 240, 1.0),
        (0x7FC0E, 1739, 1737, GF, 230, 1.0),
        (0x8C55E, 1557, 1880, GF + 99, 20, 1.0),
        (0x8C552, 1559, 1900, GF + 98, 85, 1.0),
        (0x8C558, 1557, 1924, GF + 97, 92, 1.0),
        (0x8C554, 1557, 1948, GF + 99, 78, 1.0),
        (0x1519E, 1557, 1973, GF + 104, 15, 1.0),
        (0xC5D24, 1558, 2010, GF + 94, 72, 1.0),
        (0xFC9BB, 1558, 2010, GF + 97, 95, 1.0),
        (0xFC9BC, 1558, 2040, GF + 94, 88, 1.0),
        # Bedside lamp, autograph, paperback and a misplaced harmonica.
        (0x6B54C, 1745, 2296, GF, 0, 1.0),
        (0x1F35D, 1745, 2305, GF + 37, 0, 0.75),
        (MOD | home.BED_LIGHT, 1745, 2296, GF + 83, 0, 1.0),
        (0x6B54C, 1689, 2261, GF, 330, 1.0),
        (0xFC9BA, 1696, 2261, GF + 39, 340, 1.0),
        (0x5B638, 1677, 2262, GF + 38, 314, 1.0),
        (0x81932, 2200, 1750, GF, 120, 1.0),  # Fusion generator
        (FID_LIGH_WINDOW, 1765, 1740, GF + 137, 0, 1.0),
    ):
        int_temps.append(make_ref(deck_id, base, (x, y, z), (0, 0, yaw), xscl=scale))
        deck_id += 1

    for base, x, y, h, yaw, scale in home.furnishings(MOD):
        int_temps.append(make_ref(deck_id, base, (x, y, GF+h), (0, 0, yaw), xscl=scale))
        deck_id += 1
    for index, (_, x, y, z, _) in enumerate(home.BEDS):
        int_temps.append(make_ref(deck_id, MOD | (home.SOUND+index), (x,y,z)))
        deck_id += 1
    for i, (base, pos, yaw) in enumerate(night.stair_displays(MOD)):
        int_temps.append(make_ref(MOD | (0xD10 + i), base, pos, (0, 0, yaw)))
    for i, (base, pos, yaw, scale) in enumerate(night.stair_salvage()):
        int_temps.append(make_ref(MOD | (0xD20 + i), base, pos, (0, 0, yaw), xscl=scale))
    # D24 and D25 retired. Mount signs on fixed headers, above the moving doors.
    for i, (pos, yaw) in enumerate((((2081, 1460, GF+157), 90), ((1921, 1581, SZ+157), 180))):
        int_temps.append(make_ref(MOD | (0xD26+i), MOD | (0xD0A+i), pos, (0, 0, yaw)))
    # Keep new items out of the sequential home list so existing IDs stay fixed.
    for i, (base, x, y, z, yaw, scale) in enumerate((
        (MOD | home.REPAIRS, 2025, 1701, 57.2, 90, .92),
        (0x434F, 2036, 1740, 57.4, 270, 1),  # Standard pickup, 10mm pistol
        (0x31944, 2031, 1778, 60.6, 0, .75),
        (0x13B2B2, 2071, 1704, 57, 0, 1),
    )):
        int_temps.append(make_ref(MOD | (0xD28+i), base, (x,y,GF+z), (0,0,yaw), xscl=scale))
    # North wall above the last spiral flight. Keep the beam off the desks.
    int_temps.append(make_ref(MOD | 0xD2C, MOD | 0xD0D, (1920, 2384, 8922), xscl=1.25))
    for i, z in enumerate((9010, 8824)):
        int_temps.append(make_ref(MOD | (0xD2D+i), MOD | 0xD0E, (1920, 2234, z)))
    night_int_id = MOD | night.REFR_BASE
    for placement in night.interior_placements(MOD, GF, SZ):
        if placement is not None:
            base, pos, rot, scale = placement
            int_temps.append(make_ref(night_int_id, base, pos, rot, xscl=scale))
        night_int_id += 1
    assert night_int_id <= (MOD | 0xCA0), f"Night interior refs overflowed 0xCA0: {hex(night_int_id)}"

    int_block = group(b'CELL', 0,
                      group(4, 2, group(2, 3,
                            record(b'CELL', FID_INT_CELL, int_cell_data)
                            + group(FID_INT_CELL, 6,
                                    group(FID_INT_CELL, 8, int_persist)
                                    + group(FID_INT_CELL, 9, b''.join(int_temps)))
                            + shed_room(int_fd['XCLL'])
                            + greenhouse_room(int_fd['XCLL']))))

    # 3. Standalone exterior worldspace (7x7 ocean/island grid, matching PointLookout water!)
    pl_wrld_fd = dict(fields(pl[PL_WRLD][1]))
    wrld_data = (
        sub(b'EDID', 'LLRLastLightIsland')
        + sub(b'FULL', 'Last Light Island')
        + (sub(b'XEZN', pl_wrld_fd['XEZN']) if 'XEZN' in pl_wrld_fd else b'')
        + (sub(b'CNAM', pl_wrld_fd['CNAM']) if 'CNAM' in pl_wrld_fd else b'')
        + (sub(b'NAM2', pl_wrld_fd['NAM2']) if 'NAM2' in pl_wrld_fd else b'')
        + (sub(b'NAM3', pl_wrld_fd['NAM3']) if 'NAM3' in pl_wrld_fd else b'')
        + sub(b'NAM4', pack('f', WATER_Z))
        + sub(b'DNAM', pack('2f', -2048.0, WATER_Z))
        + (sub(b'ONAM', pl_wrld_fd['ONAM']) if 'ONAM' in pl_wrld_fd else b'')
        + (sub(b'INAM', pl_wrld_fd['INAM']) if 'INAM' in pl_wrld_fd else b'')
        + sub(b'DATA', bytes([0x00]))
        + sub(b'NAM0', pack('2f', -12288.0, -12288.0))
        + sub(b'NAM9', pack('2f', 16384.0, 16384.0))
        + sub(b'NNAM', bytes([0]))
        + (sub(b'XNAM', pl_wrld_fd['XNAM']) if 'XNAM' in pl_wrld_fd else b'')
    )
    wrld_rec = record(b'WRLD', FID_WRLD, wrld_data)

    # Persistent cell (flags=0x400!) holds teleport door + XMarkerHeading
    persist_cell_data = (
        sub(b'EDID', 'LLRLastLightIslandPersist')
        + sub(b'DATA', bytes([0x02]))
        + sub(b'XCLC', pack('iiI', 0, 0, 0))
        + sub(b'XCLW', pack('f', WATER_Z))
    )
    ext_door_xtel = sub(b'XTEL', pack('I6fI', FID_INT_DOOR_REF,
                                      INT_LANDING[0], INT_LANDING[1], INT_LANDING[2],
                                      0.0, 0.0, math.radians(INT_LANDING[3]), 0))
    if daily:
        ext_door_xtel += sub(b'XNDP', pack('II', MOD | dock_route.NAV, dock_route.DOOR_TRI))
    ext_persist_refs = (
        make_ref(FID_EXT_DOOR_REF, FID_DOOR, EXT_DOOR_POS,
                 (0.0, 0.0, EXT_DOOR_YAW), xscl=0.98,
                 extra=ext_door_xtel, persist=True)
        + make_ref(FID_DOCK_MARKER, FNV_XMARKER_HEADING, DOCK_SPAWN,
                   (0.0, 0.0, 90.0), extra=sub(b'EDID', 'LLRIslandDockRef'), persist=True)
    )
    ext_persist_refs += shed_door(True) + greenhouse_doors(True)
    if daily:
        for index, (base, pos, rot, scale) in enumerate(evening_dock()):
            if index < 2:
                ext_persist_refs += make_ref(MOD | dock_route.CHAIRS[index], base, pos, rot,
                                             xscl=scale, persist=True)
    persist_block = (
        record_flagged(b'CELL', FID_PERSIST_CELL, 0x400, persist_cell_data)
        + group(FID_PERSIST_CELL, 6, group(FID_PERSIST_CELL, 8, ext_persist_refs))
    )

    # Bin all exterior props into their owning cell (cx, cy)
    cell_props = {}
    for base, pos, rot, scl in generate_island_props():
        cx = max(-3, min(3, int(math.floor(pos[0] / 4096.0))))
        cy = max(-3, min(3, int(math.floor(pos[1] / 4096.0))))
        cell_props.setdefault((cx, cy), []).append((base, pos, rot, scl))

    landing = list(dock_additions())
    landing.append((0x12A25D, GREENHOUSE_POS, (0, 0, 0), GREENHOUSE_SCALE))
    landing.extend(shed_yard())
    landing.extend(boarding_light())
    landing.extend(evening_dock())
    landing.extend(fishing_dock())
    landing.extend(island_strings())
    assert len(landing) <= 0x80
    night_ext = {}
    night_ext_id = MOD | 0xCB0
    for base, pos, rot, scl in night.exterior_placements(MOD, island_height, DECK, LANDING_DECK, YARD_Z):
        ecx = max(-3, min(3, int(math.floor(pos[0] / 4096.0))))
        ecy = max(-3, min(3, int(math.floor(pos[1] / 4096.0))))
        night_ext.setdefault((ecx, ecy), []).append((night_ext_id, base, pos, rot, scl))
        night_ext_id += 1
    assert night_ext_id <= (MOD | home.NEXT), f"Night exterior refs overflowed NEXT: {hex(night_ext_id)}"
    # Build 7x7 exterior cells grouped by block (cx>>5, cy>>5) -> subblock (cx>>3, cy>>3)
    buckets = {}
    for cy in GRID_RANGE:
        for cx in GRID_RANGE:
            cid = next_id
            next_id += 1
            lid = next_id
            next_id += 1
            cell_edid = 'LLRIslandDock' if (cx == 0 and cy == 0) else f'LLRIslandExtX{cx+3}Y{cy+3}'
            cdata = (
                sub(b'EDID', cell_edid)
                + sub(b'DATA', bytes([0x02]))
                + sub(b'XCLC', pack('iiI', cx, cy, 0))
                + sub(b'XCLW', pack('f', WATER_Z))
            )
            temp_children = record(b'LAND', lid, encode_land(cx, cy))

            if cx == 0 and cy == 0:
                if daily:
                    temp_children += dock_route.mesh(MOD, cid, FID_EXT_DOOR_REF, DECK)
                for base, pos, rot in (
                    (FNV_COC_MARKER, DOCK_SPAWN, (0.0, 0.0, 90.0)),
                    (PL_TOWER,       TOWER_POS,  (0.0, 0.0, 345.0)),
                    (FID_MECH,       MECH_POS,   (0.0, 0.0, 350.0)),
                    (PL_LIGHT,       LIGHT_POS,  (0.0, 0.0, 175.0)),
                    (PL_DOCK,        DOCK_POS,   (0.0, 0.0, 0.0)),
                ):
                    temp_children += make_ref(next_id, base, pos, rot)
                    next_id += 1

            for base, pos, rot, scl in cell_props.get((cx, cy), ()):
                temp_children += make_ref(next_id, base, pos, rot, xscl=scl)
                next_id += 1

            for index, (base, pos, rot, scl) in enumerate(landing):
                if daily and 0x980 + index in dock_route.CHAIRS:
                    assert base == 0x0A00DA65 and (base,pos,rot,scl) == list(evening_dock())[index + 0x980 - dock_route.CHAIRS[0]]
                    continue
                if (cx, cy) == (int(pos[0] // 4096), int(pos[1] // 4096)):
                    temp_children += make_ref(MOD | (0x980 + index), base, pos, rot, xscl=scl)

            for nfid, base, pos, rot, scl in night_ext.get((cx, cy), ()):
                temp_children += make_ref(nfid, base, pos, rot, xscl=scl)

            entry = record(b'CELL', cid, cdata) + group(cid, 6, group(cid, 9, temp_children))
            bkey = (cx >> 5, cy >> 5)
            skey = (cx >> 3, cy >> 3)
            buckets.setdefault(bkey, {}).setdefault(skey, []).append(entry)

    ext_blocks = b''
    for (bx, by), subs in sorted(buckets.items()):
        sub_data = b''
        for (sx, sy), entries in sorted(subs.items()):
            sub_data += group(grid_label(sx, sy), 5, b''.join(entries))
        ext_blocks += group(grid_label(bx, by), 4, sub_data)

    wrld_group = group(b'WRLD', 0, wrld_rec + group(FID_WRLD, 1, persist_block + ext_blocks))
    texture_group, prints = studio_prints()
    body = (
        texture_group
        + group(b'SOUN', 0, home.sounds(MOD, fnv[0x9871B][1])[24:] + night.sounds(MOD, fnv[0x9871B][1]))
        + group(b'STAT', 0, stat_mech + stat_secret + upper_panel + prints + night.statics(MOD))
        + group(b'DOOR', 0, door_rec)
        + ligh_group
        + group(b'WEAP', 0, last_call() + road_runner())
        + npc_group
        + note_group
        + home.packages(MOD, fnv, daily)
        + int_block
        + wrld_group
    )

    def count_entries(buf):
        total = 0
        pos = 0
        while pos < len(buf):
            tag, size = struct.unpack_from('<4sI', buf, pos)
            total += 1
            if tag == b'GRUP':
                total += count_entries(buf[pos + 24:pos + size])
                pos += size
            else:
                pos += 24 + size
        return total

    assert next_id <= (MOD | 0x980), "Exterior references reached landing ID range"
    assert deck_id <= PRINT_TEX
    header = (
        sub(b'HEDR', pack('fII', 1.34, count_entries(body), MOD | (0xD85 if daily else home.NEXT)))
        + sub(b'CNAM', 'Last Light Radio')
    )
    for master in MASTERS:
        header += sub(b'MAST', master + '.esm') + sub(b'DATA', bytes(8))
    if daily:
        return record_flagged(b'TES4', 0, 1, header) + body
    return record(b'TES4', 0, header) + body


if __name__ == '__main__':
    args = sys.argv[1:]
    force = '--force' in args
    pos = [a for a in args if a != '--force']
    if len(pos) != 1:
        raise SystemExit('Usage: build_island.py [--force] <out_dir>')
    out = Path(pos[0])
    target = out / PLUGIN
    if target.exists() and not force:
        raise SystemExit(
            f'Refusing to overwrite existing {target} (protects handcrafted GECK edits). '
            f'Pass --force only if regenerating from scratch.'
        )
    out.mkdir(parents=True, exist_ok=True)
    blob = build()
    from island_prints import print_run
    print_run(out)
    home.render_sound(out)
    night.render_sounds(out)
    pyffi_lib = Path('/media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/llr-night/lib')
    if pyffi_lib.exists() and str(pyffi_lib) not in sys.path:
        sys.path.insert(0, str(pyffi_lib))
    import island_models
    island_models.build(out)
    target.write_bytes(blob)
    print(f'Wrote {target} ({len(blob):,} bytes)')
