"""Night Pass additions for Last Light Island: custom props, lighting, story details, and ambient loops.

All local FormIDs live strictly at 0xC40+ so existing Island Lift IDs (0x800..0xC34) never shift.
"""
import math
import random
import struct
import wave
from array import array
from pathlib import Path
from build_listener import group, pack, record, sub
from llr_records import fields

# Local FormID allocation (all >= 0xC40)
STAT_BASE = 0xC40       # 0xC40..0xC5F (32 custom NIF STAT records)
WINDOW_SPILL = 0xC60    # Warm exterior window spill LIGH
HEADLAND_LOG = 0xC61    # Kit's north-headland watch log NOTE
SOUND_BASE = 0xC64      # 0xC64..0xC6B (8 ambient SOUN loops)
REFR_BASE = 0xC70       # 0xC70+ (interior + shed + exterior Night Pass REFRs)

# Exact mesh bounds (minX, minY, minZ, maxX, maxY, maxZ) from PyFFI audit of out/meshes/llr/*.nif
MODELS = (
    ('Sweep',           (105, -490, -4740, 9900, 490, -13)),
    ('Beacon',          (-15, -15, -13, 15, 15, 13)),
    ('Landing',         (-85, -4, -134, 85, 10, 34)),
    ('Record0',         (-11, -1, -11, 11, 1, 11)),
    ('Record1',         (-11, -1, -11, 11, 1, 11)),
    ('Record2',         (-11, -1, -11, 11, 1, 11)),
    ('Record3',         (-11, -1, -11, 11, 1, 11)),
    ('Record4',         (-11, -1, -11, 11, 1, 11)),
    ('Record5',         (-11, -1, -11, 11, 1, 11)),
    ('Record6',         (-11, -1, -11, 11, 1, 11)),
    ('Record7',         (-11, -1, -11, 11, 1, 11)),
    ('RecordRack',      (-36, -11, 0, 36, 11, 72)),
    ('OnAirBox',        (-23, -3, -10, 23, 5, 10)),
    ('RecLamp',         (-4, -8, -4, 4, 4, 4)),
    ('ScheduleBoard',   (-18, -1, -18, 18, 1, 18)),
    ('AdCard',          (-14, -1, -7, 14, 1, 7)),
    ('AcousticPanel',   (-22, -3, -28, 22, 2, 28)),
    ('ListenerPhotos',  (-19, -1, -24, 19, 1, 24)),
    ('MercerPortrait',  (-15, -1, -19, 15, 1, 19)),
    ('AlbertaPostcard', (-7, 0, -5, 7, 0, 5)),
    ('RouteMap',        (-24, -1, -30, 24, 1, 30)),
    ('GrowthMarks',     (-7, -2, 0, 7, 2, 136)),
    ('MedicalBag',      (-14, -8, 0, 14, 8, 28)),
    ('LifeRing',        (-18, -3, -18, 18, 3, 18)),
    ('TireBumper',      (-18, -5, -18, 18, 5, 36)),
    ('DryingNet',       (-67, -3, 0, 67, 3, 92)),
    ('LaundryLine',     (-81, -3, 0, 81, 3, 100)),
    ('RainBarrel',      (-22, -22, 0, 22, 41, 165)),
    ('MooringRope',     (-17, -17, 0, 17, 17, 6)),
    ('Bicycle',         (-37, -10, 0, 37, 10, 42)),
    ('Thermos',         (-3, -3, 0, 3, 3, 18)),
    ('LiftHousing',     (-70, -33, 0, 70, 40, 256)),
)

FID_BY_NAME = {name: STAT_BASE + i for i, (name, _) in enumerate(MODELS)}
assert len(MODELS) == 32 and STAT_BASE + len(MODELS) <= WINDOW_SPILL

# Ambient sound beds: (name, radius_index_byte, duration_s)
SOUNDS = (
    ('Surf',           28, 31),
    ('WoodCreak',      14, 29),
    ('Gulls',          36, 41),
    ('GenHum',         16, 17),
    ('MastWind',       24, 23),
    ('StudioHum',      10, 19),
    ('MetalGroan',     12, 37),
    ('MuffledStation', 12, 27),
)

# Vanilla form IDs (verified from FalloutNV.esm / PointLookout.esm)
MIST_HALF = 0x0009AE91      # FXMistLow01HalfVis (MSTT)
MIST_LONG = 0x000A4C64      # FXMistLow01LongHalfVis (MSTT)
TAPE_MACHINE = 0x0001F534   # TapeMachine01 (ACTI, verified SCRI=False)
SCRIPT_PAPER = 0x000E44AA   # HVRangerNoteItem (MISC)
BINOCULARS = 0x000E6346     # WeapNVBinoculars (WEAP)
TREE_STUMP = 0x00015444     # TreeStump01 (STAT, obnd z_min=-10, max=89)
HATCHET = 0x0011A8E4        # WeapNVHatchet (WEAP)
FIREWOOD = 0x000F1E16       # dlc04firewood01 (STAT)
TABLE_DINING = 0x0006B54A   # SubDiningTableDirty01 (STAT, top Z=+55)
TABLE_END = 0x0006B54C      # SubEndtableDirty01 (STAT, top Z=+37)
CUTTING_BOARD = 0x0003406E  # BoardCutting (MISC, z_min=0)
KNIFE = 0x0005B639          # Knife01 (MISC, z_min=0)
BUCKET = 0x00127B45         # BucketSTATIC (STAT, z_min=-19)
CAMP_GRILL = 0x0007C245     # CampGrill01 (STAT, z_min=0)
KETTLE = 0x00025421         # CoffeeKettle (MISC, z_min=-15)
MUG = 0x0003406C            # CoffeeMug01 (MISC, z_min=-8)
DOCK_BENCH = 0x0A003746     # DLC04BoardwalkBench02FURN (seat top Z=+33.13 from ground)
LAWN_CHAIR = 0x0A00DA65     # DLC04LawnChair01FURN (z_min=-33.15)
FISHING_ROD = 0x0A00CF14    # DLC04FishingPole01
DOCK_POLE = 0x00014DA1      # RamshacklePoleSht01
LIGHT_STRAND = 0x0001CBEE   # RamshacklePoleLightsLng01
WARM_LIGHT = 0x000FD31F

# Worn north-headland spur path appended to TRAILS
HEADLAND_TRAIL = ((1980, 2320), (2060, 2860), (2110, 3300), (2112, 3630))

WATCH_LOG_TEXT = (
    "Oct 14  Clear. Cold breeze off the bay. Fishing skiff north of the shoal\n"
    "        at dawn, heading inland. Came back by four. No signal lamp.\n\n"
    "Oct 19  Low fog past the outer buoys. Heard an engine round midnight\n"
    "        going south. Didn't turn in.\n\n"
    "Oct 23  Rain all afternoon. Ruby says my boots are ruining the rug.\n"
    "        Sat out till dark anyway. Water looked flat as glass.\n\n"
    "Nov 2   Frost on the bench. Small rowboat near the reed bank. Just\n"
    "        checking crab traps. He waved twice.\n\n"
    "Nov 8   Clear enough to see the bend past Point Lookout.\n"
    "        Still keep the thermos full. - K"
)


# Local offsets on measured flat faces of the lighthouse, from home to studio.
# Index into the existing print sheet, wall midpoint, center height, yaw.
STAIR_PRINTS = (
    (8, 312.715, -263.335, 6724, 129.899),
    (9, -312.715, 263.335, 7008, 309.899),
    (10, 312.715, -263.335, 7292, 129.899),
    (11, 204.110, 354.790, 7450, 30.089),
    (2, -204.110, -354.790, 7734, 210.089),
    (3, -204.110, 354.790, 8112, 329.911),
    (1, 312.715, -263.335, 8428, 129.899),
    (0, 204.110, 354.790, 8586, 30.089),
)
STAIR_LIGHT = 0xD08


def stair_displays(mod):
    for i, (_, x, y, z, yaw) in enumerate(STAIR_PRINTS):
        angle = math.radians(yaw)
        dx, dy = -math.sin(angle), -math.cos(angle)
        # Frame back is 1.5 units behind its pivot.
        yield mod | (0xD00 + i), (1920+x+1.6*dx, 1968+y+1.6*dy, z), yaw
        yield mod | STAIR_LIGHT, (1920+x+34*dx, 1968+y+34*dy, z+27), 0


# Game furnishings break up the framed series. Clock face points along local +X.
def stair_salvage():
    for base, x, y, z, yaw, scale, depth, turn in (
        (0xF1E19, 204.110, 354.790, 6882, 30.089, 1.0, .3, 0),
        (0x2555D, -204.110, -354.790, 7166, 210.089, .78, .3, 0),
        (0x24478, 312.715, -263.335, 7860, 129.899, 1.35, .5, 0),
        (0x1F0C5, -204.110, -354.790, 8302, 210.089, 1.12, 3.3, 90),
    ):
        a = math.radians(yaw)
        yield base, (1920+x-depth*math.sin(a), 1968+y-depth*math.cos(a), z), yaw+turn, scale


def statics(mod):
    out = b''
    for name, bounds in MODELS:
        fid = mod | FID_BY_NAME[name]
        out += record(
            b'STAT', fid,
            sub(b'EDID', 'LLRNight' + name)
            + sub(b'OBND', pack('6h', *bounds))
            + sub(b'MODL', f'llr\\{name}.nif')
        )
    for i in range(len(STAIR_PRINTS)):
        name = f'StairPrint{i}'
        out += record(b'STAT', mod | (0xD00+i),
                      sub(b'EDID', 'LLR' + name)
                      + sub(b'OBND', pack('6h', -31, -10, -40, 31, 2, 47))
                      + sub(b'MODL', f'llr\\{name}.nif'))
    out += record(b'STAT', mod | 0xD09, sub(b'EDID', 'LLRMercerHeadboard')
                  + sub(b'OBND', pack('6h', -92, -4, 0, 92, 4, 91))
                  + sub(b'MODL', 'llr\\MercerHeadboard.nif'))
    for i, name in enumerate(('ElevatorStudio', 'ElevatorHome')):
        out += record(b'STAT', mod | (0xD0A+i), sub(b'EDID', 'LLR'+name)
                      + sub(b'OBND', pack('6h', -36, -2, -9, 36, 1, 9))
                      + sub(b'MODL', f'llr\\{name}.nif'))
    out += record(b'STAT', mod | 0xD0D, sub(b'EDID', 'LLRStudioBanner')
                  + sub(b'OBND', pack('6h', -105, -34, -151, 105, 2, 141))
                  + sub(b'MODL', 'llr\\StudioBanner.nif'))
    out += record(b'STAT', mod | 0xD30, sub(b'EDID', 'LLRWashstand')
                  + sub(b'OBND', pack('6h', -68, -37, 0, 68, 1, 66))
                  + sub(b'MODL', 'llr\\Washstand.nif'))
    return out


def lights(mod, template_body):
    """Clone FNV light record for gentle amber window spill (flicker disabled)."""
    fd = dict(fields(template_body))
    time_i, _rad, _r, _g, _b, a, flg, fo, fov, _fade_v, val = struct.unpack('<iI4BIfffI', fd['DATA'])
    # Clear dynamic/flicker bits (0x08/0x40/0x80) so windows glow steadily.
    steady_flg = flg & ~0xC8
    new_data = struct.pack('<iI4BIfffI', time_i, 320, 255, 190, 112, a, steady_flg, fo, fov, _fade_v, val)
    return record(
        b'LIGH', mod | WINDOW_SPILL,
        sub(b'EDID', 'LLRWindowSpill')
        + sub(b'OBND', fd['OBND'])
        + sub(b'DATA', new_data)
        + sub(b'FNAM', pack('f', 0.65))
    )


def notes(mod, make_note_fn, template_body):
    return make_note_fn(template_body, mod | HEADLAND_LOG, 'LLRHeadlandLog', 'Watch log', WATCH_LOG_TEXT)


def sounds(mod, template_body):
    source = dict(fields(template_body))
    result = b''
    for i, (name, radius, _) in enumerate(SOUNDS):
        snd = bytearray(source['SNDD'])
        assert len(snd) == 36 and snd[4:6] == b'\x10\x10'
        snd[:2] = bytes((3, radius))
        snd[8:10] = pack('H', 0)
        data = (
            sub(b'EDID', 'LLRNight' + name)
            + sub(b'OBND', source['OBND'])
            + sub(b'FNAM', f'fx\\llr\\night{name}.wav')
            + sub(b'RNAM', bytes(1))
            + sub(b'SNDD', snd)
        )
        result += record(b'SOUN', mod | (SOUND_BASE + i), data)
    return result


def sound_fid(mod, name):
    for i, (n, _, _) in enumerate(SOUNDS):
        if n == name:
            return mod | (SOUND_BASE + i)
    raise KeyError(name)


def render_sounds(out):
    """Render quiet, non-competing mono 22050 Hz PCM loops under sound/fx/llr/night*.wav."""
    root = out / 'sound' / 'fx' / 'llr'
    root.mkdir(parents=True, exist_ok=True)
    rate = 22050
    sin = math.sin
    tau = math.tau
    rng = random.Random(2281)

    for name, _, dur in SOUNDS:
        n = rate * dur
        buf = array('f', [0.0]) * n
        if name == 'Surf':
            lp = 0.0
            for j in range(n):
                t = tau * j / n
                swell = 0.35 + 0.65 * (0.5 + 0.5 * sin(t * 4.0 + 0.4 * sin(t * 2.0))) ** 2
                wn = rng.uniform(-1.0, 1.0)
                lp += 0.035 * (wn - lp)
                buf[j] = lp * swell * 0.16
        elif name == 'WoodCreak':
            for ct in (4.5, 11.2, 19.0, 25.4):
                length = 0.42
                for j in range(round(rate * length)):
                    u = j / rate
                    env = min(1.0, u * 45.0, (length - u) * 18.0) * math.exp(-5.0 * u)
                    f0 = 112.0 + 18.0 * sin(tau * u * 3.0)
                    buf[(round(rate * ct) + j) % n] += 0.055 * env * (sin(tau * u * f0) + 0.35 * sin(tau * u * f0 * 2.03))
        elif name == 'Gulls':
            for gt in (6.0, 18.5, 29.0, 34.2):
                length = 0.55
                for j in range(round(rate * length)):
                    u = j / rate
                    env = min(1.0, u * 22.0, (length - u) * 10.0)
                    hz = 2150.0 - 650.0 * (u / length) + 90.0 * sin(tau * u * 7.0)
                    buf[(round(rate * gt) + j) % n] += 0.022 * env * sin(tau * u * hz)
        elif name == 'GenHum':
            for j in range(n):
                u = j / rate
                buf[j] = 0.028 * (sin(tau * 60.0 * u) + 0.45 * sin(tau * 120.0 * u) + 0.18 * sin(tau * 180.0 * u))
        elif name == 'MastWind':
            hp = 0.0
            lp = 0.0
            for j in range(n):
                t = tau * j / n
                gust = 0.45 + 0.55 * (0.5 + 0.5 * sin(t * 3.0))
                wn = rng.uniform(-1.0, 1.0)
                hp += 0.11 * (wn - hp)
                lp += 0.025 * (wn - lp)
                buf[j] = (hp - lp) * gust * 0.065
        elif name == 'StudioHum':
            for j in range(n):
                u = j / rate
                buf[j] = 0.014 * (sin(tau * 60.0 * u) + 0.25 * sin(tau * 180.0 * u))
        elif name == 'MetalGroan':
            for mt in (8.0, 24.5):
                length = 1.1
                for j in range(round(rate * length)):
                    u = j / rate
                    env = min(1.0, u * 10.0, (length - u) * 6.0) * math.exp(-2.1 * u)
                    hz = 92.0 - 14.0 * (u / length)
                    buf[(round(rate * mt) + j) % n] += 0.048 * env * (sin(tau * u * hz) + 0.4 * sin(tau * u * hz * 1.49))
        elif name == 'MuffledStation':
            lp = 0.0
            chord = (261.63, 329.63, 392.0, 493.88)
            for j in range(n):
                u = j / rate
                env = 0.5 + 0.5 * sin(tau * j / n * 3.0)
                raw = sum(sin(tau * hz * u) for hz in chord) * 0.012 * env
                raw += rng.uniform(-0.015, 0.015)
                lp += 0.06 * (raw - lp)
                buf[j] = lp * 0.85

        with wave.open(str(root / f'night{name}.wav'), 'wb') as w:
            w.setparams((1, 2, rate, 0, 'NONE', ''))
            pcm = array('h', (
                max(-32767, min(32767, round(v * 32767 * min(1.0, j / 512, (n - 1 - j) / 512))))
                for j, v in enumerate(buf)
            ))
            w.writeframes(pcm.tobytes())


def interior_placements(mod, gf, sz):
    """Return interior placements with None reserving retired reference IDs."""
    s = lambda name: mod | FID_BY_NAME[name]
    # Match the two flat wall faces carrying the Hazel and Curiosities prints.
    # Positive offset runs toward the outside of each wall, away from the lift.
    def display(name, side, offset, height, scale=1.0):
        yaw = 180 - side * 30
        x = (1718 if side < 0 else 2124) + side * (offset * math.cos(math.pi/6) - 1)
        y = 1620 + offset * 0.5 + math.sqrt(3)
        return (s(name), (x, y, sz + height), (0, 0, yaw), scale)

    items = [
        display(f'Record{i}', -1 if i < 4 else 1, (6, 34)[i % 2],
                (148, 120)[i // 2 % 2])
        for i in range(8)
    ]
    items += [
        (s('RecordRack'), (1656, 1694, sz), (0, 0, 230), 0.85),
        None, None,  # Keep the original high ON AIR print and clear the lift.
        None, None, None,  # Panels covered door trim and shelving.
        None,  # Floor reel deck crowded the desk and rack.
        display('ScheduleBoard', -1, -30, 134),
        None,  # Diner card on moving gate.
        display('ListenerPhotos', 1, -30, 134),
        None, None,  # Preserve the original desk notes and two mugs.
        # Soft studio hum bed
        (sound_fid(mod, 'StudioHum'), (1920, 1790, sz + 88), (0, 0, 0), 1.0),

        # --- Downstairs Home (GF = 6122.0; preserves Nell's BOARD at (1518,1968,GF+181)) ---
        (s('MercerPortrait'), (1716.7, 2329.5, gf + 116), (0, 0, 329.91), 1.0),
        (s('GrowthMarks'), (1749, 1398, gf), (0, 0, 270), 1.0),
        (s('MedicalBag'), (1970, 2265, gf), (0, 0, 8), 1.0),
        (s('RouteMap'), (2242, 1760, gf + 135), (0, 0, 108), 1.0),
        (s('AlbertaPostcard'), (1741, 2344.6, gf + 88), (0, 0, 329.91), 1.0),
        (MUG, (1855, 1958, gf + 63), (0, 0, 88), 1.0),  # Third mug on dining table
        (sound_fid(mod, 'MetalGroan'), (2050, 2100, 7050), (0, 0, 0), 1.0),
        None,  # C8C retired. Keep the front entrance open.
    ]
    return items


def shed_placements():
    """Return list of (base_fid, (x, y, z), (rx, ry, rz), xscl) for LLRGeneratorShed."""
    # Hang Len's small fishing rod horizontally on the west wall, clear of workbench/desk.
    return [(FISHING_ROD, (-186, -65, 92), (90, 0, 0), 0.72)]


def exterior_placements(mod, island_height, deck, landing_deck, yard_z):
    """Return list of (base_fid, (x, y, z), (rx, ry, rz), xscl) binned by cell."""
    s = lambda name: mod | FID_BY_NAME[name]
    spill = mod | WINDOW_SPILL
    items = [
        # --- Night skyline & lighting ---
        (s('Sweep'), (2319, 2047, 4092), (0, 0, 0), 1.0),
        # Visible pulsing bulb at mast tip (do NOT add a second LIGH at 3328,3072,2168)
        (s('Beacon'), (3328, 3072, 2168), (0, 0, 0), 1.0),
        # Subtle warm window spill outside lighthouse, shed porch, and greenhouse north pane
        (spill, (1640, 1960, 440), (0, 0, 0), 1.0),
        (spill, (2180, 2150, 720), (0, 0, 0), 1.0),
        (spill, (2319, 2047, 4060), (0, 0, 0), 1.0),
        (spill, (3640, 1140, 290), (0, 0, 0), 1.0),
        (spill, (1664, 920, 225), (0, 0, 0), 1.0),
        # Thin low coastal mist around outer water perimeter (clear of dock deck & yard)
        (MIST_LONG, (-1100, 1850, -32), (0, 0, 0), 1.0),
        (MIST_LONG, (2100, 4450, -32), (0, 0, 90), 1.0),
        (MIST_HALF, (4700, 1200, -30), (0, 0, 25), 1.0),
        (MIST_HALF, (1200, -450, -30), (0, 0, 140), 1.0),
    ]

    # Inter-building sagging light strands (Lighthouse yard -> Shed path, and yard -> Mast)
    for x, y, yaw in ((2560, 1420, -24), (2980, 2480, -90)):
        gz = island_height(x, y)
        dx, dy = (round(768 * math.cos(math.radians(yaw))), round(768 * math.sin(math.radians(yaw))))
        gx2, gy2 = x + dx, y + dy
        gz2 = island_height(gx2, gy2)
        if not (x == 2980 and y == 2480):  # Keep existing Lift poles at (2980,2480) unduplicated
            items.append((DOCK_POLE, (x, y, gz), (0, 0, yaw), 0.68))
            items.append((DOCK_POLE, (gx2, gy2, gz2), (0, 0, yaw), 0.68))
            items.append((LIGHT_STRAND, (gx2, gy2, max(gz, gz2) + 265), (0, 0, yaw), 0.75))
            items.append((WARM_LIGHT, ((x + gx2) / 2, (y + gy2) / 2, (gz + gz2) / 2 + 198), (0, 0, 0), 0.36))
        else:
            # One extra lower midpoint glow along the yard-to-mast span
            items.append((WARM_LIGHT, (2980, 2096, gz + 175), (0, 0, 0), 0.30))

    # --- North headland sea-watch (bench yaw=0 faces +Y north to open sea; >245u clear of TREE_B 2120,3440) ---
    hz = island_height(2112, 3685)
    bench_seat_z = hz + 33.13
    items.extend([
        (DOCK_BENCH, (2112, 3685, bench_seat_z), (0, 0, 0), 1.0),
        (BINOCULARS, (2078, 3684, bench_seat_z + 14.0), (0, 0, 20), 1.0),
        (s('Thermos'), (2142, 3683, bench_seat_z), (0, 0, 0), 1.0),
        (mod | HEADLAND_LOG, (2118, 3686, bench_seat_z + 0.6), (0, 0, 348), 1.0),
    ])

    # --- Yard life ---
    lz = island_height(1440, 2340)
    cz = island_height(2480, 1740)
    bz = island_height(2560, 2140)
    r1z = island_height(2220, 1720)
    r2z = island_height(3575, 1510)
    bkz = island_height(1515, 1655)
    items.extend([
        (s('LaundryLine'), (1440, 2340, lz), (0, 0, 18), 1.0),
        (TREE_STUMP, (2480, 1740, cz + 5.5), (0, 0, 42), 0.55),
        (HATCHET, (2484, 1736, cz + 55.0), (65, 10, 125), 1.0),
        (FIREWOOD, (2548, 1768, cz + 4.0), (0, 0, 15), 0.85),
        (s('RainBarrel'), (2220, 1720, r1z), (0, 0, 250), 1.0),
        (s('RainBarrel'), (3575, 1510, r2z), (0, 0, 180), 1.0),
        (s('Bicycle'), (1515, 1655, bkz), (0, 0, 72), 1.0),
        # Outdoor breakfast overlook table + 2 chairs + kettle + 2 mugs
        (TABLE_DINING, (2560, 2140, bz), (0, 0, 90), 0.82),
        (LAWN_CHAIR, (2492, 2140, bz + 33.15), (0, 0, 270), 1.0),
        (LAWN_CHAIR, (2628, 2140, bz + 33.15), (0, 0, 90), 1.0),
        (KETTLE, (2558, 2116, bz + 45.1 + 12.3), (0, 0, 40), 1.0),
        (MUG, (2542, 2162, bz + 45.1 + 6.6), (0, 0, 15), 1.0),
        (MUG, (2576, 2158, bz + 45.1 + 6.6), (0, 0, 195), 1.0),
    ])

    # --- Dock life additions (keeps boarding lane Y=1787..1987 & evening chairs X=1000..1037,Y=1637..1759 clear) ---
    items.extend([
        (s('Landing'), (1470, 2045, deck + 134), (0, 0, 90), 1.0),
        (s('DryingNet'), (1340, 1635, deck), (0, 0, 0), 1.0),
        # Fish cleaning station on north pier edge (Y >= 2005, clear of lane)
        (TABLE_END, (1385, 2020, deck), (0, 0, 0), 1.0),
        (CUTTING_BOARD, (1382, 2020, deck + 37.3), (0, 0, 6), 1.0),
        (KNIFE, (1396, 2016, deck + 37.9), (0, 0, 58), 1.0),
        (BUCKET, (1344, 2020, deck + 19.1), (0, 0, 0), 1.0),
        # Life ring on north pier post
        (s('LifeRing'), (632, 2056, deck + 115), (0, 0, 0), 1.0),
        # Tire bumpers along seaward face of lower finger pier
        (s('TireBumper'), (12, 1745, landing_deck - 14), (0, 0, 90), 1.0),
        (s('TireBumper'), (12, 1850, landing_deck - 14), (0, 0, 90), 1.0),
        (s('TireBumper'), (12, 1955, landing_deck - 14), (0, 0, 90), 1.0),
        # Mooring ropes clear of landing ramp and seats
        (s('MooringRope'), (55, 1965, landing_deck), (0, 0, 22), 1.0),
        (s('MooringRope'), (660, 1642, deck), (0, 0, 118), 1.0),
        # Camp grill on south pier shoulder
        (CAMP_GRILL, (805, 1645, deck), (0, 0, 180), 1.0),
    ])

    # --- Exterior ambient sound emitters ---
    items.extend([
        (sound_fid(mod, 'Surf'), (120, 1850, 30), (0, 0, 0), 1.0),
        (sound_fid(mod, 'Surf'), (2112, 3760, 60), (0, 0, 0), 1.0),
        (sound_fid(mod, 'WoodCreak'), (380, 1850, 140), (0, 0, 0), 1.0),
        (sound_fid(mod, 'Gulls'), (-220, 1500, 380), (0, 0, 0), 1.0),
        (sound_fid(mod, 'GenHum'), (3400, 2368, yard_z + 110), (0, 0, 0), 1.0),
        (sound_fid(mod, 'MastWind'), (3328, 3072, yard_z + 750), (0, 0, 0), 1.0),
        (sound_fid(mod, 'MuffledStation'), (1580, 1850, 285), (0, 0, 0), 1.0),
    ])
    return items
