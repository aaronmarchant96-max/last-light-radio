"""Furnish the lighthouse living quarters using local masters and original station material."""
import json
from pathlib import Path
import struct
from build_listener import group, pack, record, sub
from llr_records import fields

# Local offsets below are added to the island's master prefix.
BOARD = 0xB17
SHOPPING, REPLY, RADIO_LOG = 0xB18, 0xB19, 0xB1A
NAV = 0xB1B
BED_LIGHT = 0xB1C
SOUND = 0xB20
MARKER, PACKAGE = 0xB30, 0xB40
NEXT = 0xD80
SOURCES = {0x13784F, 0x3FFB, 0x33D97, 0x9871B, 0x10655E}
AUTHORED_NAVM = Path(__file__).with_name('studio') / 'interior_navm.bin'
AUTHORED_NAVM_META = Path(__file__).with_name('studio') / 'interior_navm.json'
REPAIRS = 0xD0C
LETTERS = (
    (REPAIRS, 'BenchRepairs', "Kit's repair list - before the next boat",
     "BEFORE THE NEXT BOAT\n\n"
     "[ ] Get the salt out of the set. See if the coil in the coffee tin fits.\n"
     "[ ] Mend the aerial lead. Leave enough slack to open the window this time.\n"
     "[ ] Try Nell and her dad at half past seven. If she answers, get Ruby.\n"
     "[ ] Fix the catch on the toolbox.\n\n"
     "Kit, I fixed the catch. You still owe me a coffee tin.\n"
     "R."),
    (SHOPPING, 'Market', 'Next boat - shopping list',
     "Two tins of coffee. Three if he's still taking repairs in trade.\n"
     "Flour, dish soap, matches, lamp oil.\n"
     "One little brush for the back of the stove.\n"
     "Six feet of copper wire. Kit says twelve. Get eighteen.\n\n"
     "Ask about the parcel from Megaton before he casts off."),
    (REPLY, 'Post', 'Ruby - outgoing mail',
     "Dear Nell,\n\nI put your picture up where we can see it every morning. "
     "Kit says you got the number of windows exactly right. He went outside "
     "in the rain to count them.\n\nYou asked if we can see your house from up here. "
     "I'm afraid we can't. But on a clear night we can hear your dad's little "
     "transmitter just fine.\n\nYour friend,\nRuby\n\n"
     "Fold this one into the book for the next eastbound boat."),
    (RADIO_LOG, 'Dial', "Kit's bench - dial readings",
     "Third mark past the worn spot. Rivet City, clear after sundown.\n"
     "Sixth mark. Same whistle even with the aerial down. Check the socket.\n"
     "Ninth. Nell and her dad, half past seven. Leave the dial here for Ruby.\n\n"
     "Crossword, seventeen across. A bird that never sleeps, nine letters. "
     "NIGHTBIRD. Should have got that one sooner."),
)


def furnishings(mod):
    # Heights are above the stone floor. Coordinates follow the actual shelf collision planes.
    yield from (
        (0x9DEC6, 1637, 1756, 0, 235, .76),   # Prep cabinet, mesh top at 62.85
        (0x340A7, 1627.58, 1767.71, 68.25, 235, .69),
        (0x22104, 1644.62, 1738.14, 69.7, 18, 1),
        # Washstand faces east. Both draining boards have a 60-unit top.
        (0x9D786, 1749, 1500, 0, 270, .92),
        (mod | 0xD30, 1749, 1500, 0, 270, 1),
        (0x340A0, 1769, 1549, 60.3, 11, 1),
        (0x5B63F, 1769, 1549, 62, 1, .92),
        (0x340BC, 1768, 1563, 60.6, 90, 1),
        (0x5B63B, 1757, 1535, 68, 50, 1),
        (mod | SHOPPING, 1641.26, 1751.66, 63.05, 235, .76),
        # Shelves face east. The 11, 37, 63 and 92 unit surfaces come from ShelvesWooden01.
        (0x2541B, 1570, 1883, 22, 32, 1),
        (0x22107, 1566, 1917, 12, 75, 1),
        (0x340A7, 1568, 1950, 19, 3, 1),
        (0x22106, 1570, 1988, 20, 190, 1),
        (0x34068, 1567, 2037, 12, 90, .9),
        (0x74EE1, 1568, 1883, 38, 82, 1),
        (0x8C562, 1570, 1929, 42, 89, 1),
        (0x5B63B, 1568, 1955, 45, 0, 1),
        (0x3406C, 1571, 1974, 46, 110, 1),
        (0x2541C, 1568, 2017, 39, 0, .89),
        (0x340A0, 1568, 2017, 41, 0, 1),
        (0x8C554, 1568, 1890, 70, 93, 1),
        (0x8C552, 1570, 1911, 69, 74, 1),
        (0x3406C, 1570, 1985, 72, 16, 1),
        (mod | REPLY, 1574, 2015, 65, 82, .94),
        (0x5B63C, 1575, 2031, 64, 5, 1),
        (0xCD18B, 1565, 2050, 93, 106, 1),
        # Mail wall, clear of the dishes and spine of the shelf.
        (mod | BOARD, 1518, 1968, 181, 270, 1.10),
        # Ruby's dresser and keepsakes by the west wall.
        (0x9DEC6, 1581, 2101, 0, 290, .80),
        (0x21612, 1575, 2086, 73, 0, .16),
        (0x22110, 1589, 2119, 69, 126, .85),
        (0xFC9BF, 1585, 2105, 68, 12, .80),
        (0xAFC32, 1539, 2107, 130, 340, .74),
        (0x2ED7A, 1609, 2229, 141, 320, .82),
        # Repair bench. Heights include the 55.28-unit desktop and each mesh pivot.
        (0xCC0FE, 2061, 1664, 56.4, 90, .58),  # HamRadioDestroyed
        (0x13B2B1, 2024, 1645, 58.9, 0, .8),
        (0x22102, 2023, 1666, 59, 0, 1),
        (0x22109, 2024, 1676, 58, 0, 1),
        (0x31944, 2061, 1726, 61, 0, .8),
        (mod | RADIO_LOG, 2048, 1704, 55.6, 90, .8),
        (0x5B63C, 2026, 1714, 56, 85, 1),
        (0x33BC6, 2176, 1699, 0, 125, 1),
        (0x155D2, 2293, 1819, 95, 17, .95),
        (0x155D3, 2294, 1819, 48, 18, 1),
        (0x11C564, 2043, 1542, 140, 0, 1),
    )
    for y in (1906, 1917):
        yield (0x8C55E, 1571, y, 44, 90, 1)
    for y in (1933, 1944, 1955, 1966):
        yield (0x151A3, 1570, y, 70, 10, 1)
    for i in range(5):
        yield (0xFC9BA + i, 1570, 2046, 65 + 2.5*i, 74+7*i, .9)
    for i in range(3):
        yield (0xFC9BA+i, 1626, 2123, 42+3*i, 18-7*i, .72)


SPOTS = ((1904, 2135), (1736, 2108), (1768, 1865), (1942, 2046),
         (1985, 1710), (1654, 1990), (1768, 1930), (2000, 1850))
# Keep B40-B47 stable in saves. New studio packages precede the Home fallback.
STUDIO_HOURS = (
    ((0, 6), (16, 2), (20, 4)),
    ((6, 4), (11, 1), (14, 5), (21, 1)),
)


def shifts(person, daily=False):
    base = PACKAGE + person * 4
    yield base, 0x13784F, 'Rest', 0x874, (7, 22)[person], 7, 0
    yield base + 1, 0x10655E, 'Supper', 0x85A + person, 19, 1, 0
    if daily:
        from dock_route import CHAIRS
        early = int(daily == 'aisles' and not person)
        yield 0xD81 + person, 0x10655E, 'Breakfast', 0x85A + person, 6-early, 1+early, 0
        yield 0xD83 + person, 0x10655E, 'Dock', CHAIRS[person], 20, 1, 0
    for index, (hour, duration) in enumerate(STUDIO_HOURS[person]):
        if daily == 'aisles' and not person and hour == 0:
            duration -= 1
        if daily and hour == (20, 6)[person]:
            hour += 1
            duration -= 1
        yield (0xB48 + person * 4 + index, 0x10655E, f'Studio{hour:02d}',
               0x884 + person, hour, duration, 0)
    yield base + 2, 0x33D97, 'Chores', MARKER + 4 + person, (14, 10)[person], (2, 1)[person], 84
    yield base + 3, 0x33D97, 'Home', MARKER + 6 + person, 255, 0, 132


def packages(mod, source, daily=False):
    result = b''
    for person, name in enumerate(('Kit', 'Ruby')):
        for fid, base, task, target, hour, duration, radius in shifts(person, daily):
            changes = {'EDID': 'LLR' + name + task,
                       'PLDT': pack('III', 0, mod | target, radius),
                       'PSDT': pack('4BI', 255, 255, 0, hour, duration)}
            data = b''.join(sub(k.encode(), changes.get(k, v)) for k, v in fields(source[base][1]))
            result += record(b'PACK', mod | fid, data)
    return group(b'PACK', 0, result)


def nav_door_tri():
    if AUTHORED_NAVM.exists() and AUTHORED_NAVM_META.exists():
        meta = json.loads(AUTHORED_NAVM_META.read_text())
        return int(meta['door_tri'])
    return 49


def navigation(mod, cell, door, data):
    # Reuse GECK-exported finalized interior navmesh verbatim when present so rebuilds never undo it.
    if AUTHORED_NAVM.exists():
        raw = AUTHORED_NAVM.read_bytes()
        dtri = nav_door_tri()
        source = dict(fields(raw))
        d0, nv, nt, nvex, ngrid, _ = struct.unpack('<6I', source['DATA'])
        assert nv > 0 and nt > 0 and 0 <= dtri < nt, 'Invalid authored interior_navm.bin'
        source['DATA'] = pack('6I', cell, nv, nt, nvex, ngrid, 1)
        source['NVDP'] = pack('II', door, dtri)
        return record(b'NAVM', mod | NAV, b''.join(sub(k.encode(), v) for k, v in source.items()))

    # Retain Point Lookout's local geometry and spatial grid. Only the bottom exit exists here.
    source = dict(fields(data))
    assert struct.unpack('<6I', source['DATA']) == (0x0A00F05A, 241, 247, 0, 19, 3)
    assert list(struct.iter_unpack('<II', source['NVDP'])) == [
        (0x0A00F082, 139), (0x0A00F081, 12), (0x0A00F080, 49)]
    assert 'NVEX' not in source
    source['DATA'] = pack('6I', cell, 241, 247, 0, 19, 1)
    source['NVDP'] = pack('II', door, 49)

    # Flatten the 8 sunken Point Lookout basement-ramp vertices (v[3..10], Z=5736..6071)
    # up to the closed Z=6120 stone floor so dining chairs and west bed sit on walkable NAVM.
    verts = bytearray(source['NVVX'])
    for vi in range(3, 11):
        z_off = vi * 12 + 8
        z_val = struct.unpack_from('<f', verts, z_off)[0]
        assert z_val < 6110.0, f'Expected sunken ramp vertex v[{vi}] < 6110, got {z_val}'
        struct.pack_into('<f', verts, z_off, 6120.0)
    source['NVVX'] = bytes(verts)

    triangles = bytearray(source['NVTR'])
    for index in (139, 12):
        flags = struct.unpack_from('<I', triangles, index*16+12)[0]
        struct.pack_into('<I', triangles, index*16+12, flags & ~0x400)
    # Sever the inaccessible underground north cellar tunnel (tri 6 <-> tri 22).
    # Keep cellar vertices v[11..16], v[225] at Z=5736 so NVGD.minZ stays unchanged.
    assert struct.unpack_from('<H', triangles, 6 * 16 + 6)[0] == 22
    assert struct.unpack_from('<H', triangles, 22 * 16 + 6)[0] == 6
    struct.pack_into('<H', triangles, 6 * 16 + 6, 0xFFFF)
    struct.pack_into('<H', triangles, 22 * 16 + 6, 0xFFFF)
    source['NVTR'] = bytes(triangles)
    return record(b'NAVM', mod | NAV, b''.join(sub(k.encode(), v) for k,v in source.items()))


# Looping 3D emitters, with different periods to avoid a synchronized cycle.
BEDS = (('Motor', 2198, 1752, 6164, 7), ('Pier', 1920, 1340, 6220, 10),
        ('Shutter', 1918, 2325, 6362, 9), ('Plumbing', 1753, 1500, 6160, 6),
        ('Treads', 2090, 2120, 6330, 7), ('Overhead', 1920, 1850, 6450, 9))


def sounds(mod, template):
    source = dict(fields(template))
    result = b''
    for i, (name, *_, radius) in enumerate(BEDS):
        snd = bytearray(source['SNDD'])
        assert len(snd)==36 and snd[4:6]==b'\x10\x10'
        snd[:2] = bytes((3, radius))
        snd[8:10] = pack('H', 0)
        data = sub(b'EDID', 'LLRHome'+name) + sub(b'OBND', source['OBND'])
        data += sub(b'FNAM', 'fx\\llr\\home'+name+'.wav') + sub(b'RNAM', bytes(1)) + sub(b'SNDD', snd)
        result += record(b'SOUN', mod | (SOUND+i), data)
    return group(b'SOUN', 0, result)


def render_sound(out):
    """Create local mono PCM loops. The overhead music is an original short waltz."""
    import math
    import random
    import wave
    from array import array
    root = out/'sound'/'fx'/'llr'
    root.mkdir(parents=True, exist_ok=True)
    rate = 22050
    rng = random.Random(808)
    sin = math.sin
    tau = math.tau
    for (name, *_), duration in zip(BEDS, (11, 23, 29, 43, 37, 48)):
        samples = array('f', [0]) * (rate*duration)

        def note(t, hz, length, gain, decay, slide=0):
            for j in range(round(rate*length)):
                u = j/rate
                env = min(1, u*100, (length-u)*30) * math.exp(-decay*u)
                samples[(round(rate*t)+j)%len(samples)] += gain*env*sin(tau*u*(hz+slide*u))
        if name == 'Motor':
            for j in range(len(samples)):
                t = j/rate
                phase = tau*59*t + .43*sin(tau*t*3/11)
                samples[j] = (.048*sin(phase)+.026*sin(phase*2)+.013*sin(phase*4))*(.92+.08*sin(phase/11))
        elif name in ('Pier','Shutter'):
            slow = fast = 0
            for j in range(len(samples)):
                t = tau*j/len(samples)
                n = rng.uniform(-1,1)
                fast += (.17 if name=='Pier' else .053)*(n-fast)
                slow += .018*(n-slow)
                samples[j] = (fast-slow)*(.06+.039*sin(t*5+.9*sin(t*3))+.019*sin(2*t))
            if name=='Shutter':
                for t in (6, 6.12, 20.5):
                    note(t, 720, .15, .022, 27)
                    note(t, 272, .16, .038, 27)
        elif name=='Plumbing':
            for t in (8, 8.29, 20, 32):
                note(t, 164, .5, .073, 17)
                note(t, 506, .32, .037, 19)
        elif name=='Treads':
            for t in (5, 23, 23.65):
                for i in range(13):
                    note(t+i*.027, 323-i*6, .078, .014, 19, 28)
                    note(t+i*.027, 131-i*2, .084, .024, 20)
        else:
            melody = [64,67,69,72,71,67,64,62,60,64,67,69,67,64,62,59,
                      60,62,64,67,69,72,74,72,71,67,64,62,65,64,62,60]
            for i, pitch in enumerate(melody):
                t = i*1.5
                hz = 440*2**((pitch-69)/12)
                note(t, hz, 1.5, .031, 1.7)
                note(t, hz*2.001, 1.5, .007, 2.4)
                note(t, hz/2, 1.5, .023, 2)
                for beat in (.5, 1):
                    note(t+beat, hz*.75, .47, .013, 6)
                    note(t+beat, hz, .47, .009, 7)
        with wave.open(str(root/('home'+name+'.wav')), 'wb') as w:
            w.setparams((1, 2, rate, 0, 'NONE', ''))
            pcm = array('h', (round(v*32767*min(1, j/256, (len(samples)-1-j)/256))
                              for j,v in enumerate(samples)))
            w.writeframes(pcm.tobytes())
