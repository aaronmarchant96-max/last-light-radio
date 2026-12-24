"""Build LLRIslandFerry.esp: two-way Point Lookout <-> Last Light Island skiff connector.

Preserves TaleOfTwoWastelands.esm overrides for Point Lookout WRLD 0x0A000802 / CELL 0x0A003E25
and disables only Last Light Island's static Boat03a (0x0E000994) to prevent overlapping boats.

Point Lookout berth sits on DLC04Boardwalk17E's dead-flat west rim (X=-3936.7, water Z=-1700),
30+ u south of 17D's splintered overhang (Y=-6550.3), 85+ u north of Nadine/Tobar markers
(Y=-6852/-6886), and 90+ u west of pier debris, leaving >280 u of open boardwalk.

Every prop Z is verified by 4-corner + center triangle raycast against DLC04Boardwalk17E:3.

Usage (from Games/TTW):
    PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B build_ferry.py <out_dir>
"""
import math
import struct
import sys
from pathlib import Path

from build_listener import group, pack, record, sub
from llr_records import fields, records
import build_island as b
import shore_ring

PLUGIN = 'LLRIslandFerry.esp'
MASTERS = [m + '.esm' for m in b.MASTERS] + ['LastLightIsland.esp']
MOD = len(MASTERS) << 24  # 0x0F000000

# Local FormIDs (preserve 0F000800..0F000807; duplicate light 0F000809 intentionally removed)
DOOR_TO_PL = MOD | 0x800
DOOR_TO_ISLAND = MOD | 0x801
REF_ISLAND_SKIFF = MOD | 0x802
REF_PL_SKIFF = MOD | 0x803
REF_PL_LANTERN = MOD | 0x804
REF_PL_LIGHT = MOD | 0x805
STAT_FERRY_SIGN = MOD | 0x806
REF_PL_SIGN = MOD | 0x807
STAT_PIER_CLEAT = MOD | 0x80A
STAT_MOORING_ROPE = MOD | 0x80B
STAT_TIRE_BUMPER = MOD | 0x80C
STAT_BAIT_CHEST = MOD | 0x80D
STAT_LIFE_RING = MOD | 0x80E
REF_PL_CLEAT_N = MOD | 0x810
REF_PL_CLEAT_S = MOD | 0x811
REF_PL_ROPE = MOD | 0x812
REF_PL_BUMPER_N = MOD | 0x813
REF_PL_BUMPER_S = MOD | 0x814
REF_PL_CHEST = MOD | 0x815
REF_PL_LIFERING = MOD | 0x816
NEXT_ID = MOD | 0x820

# FerrySign.nif: single-post cantilevered harbor signpost, double-sided 68x42 u board,
# post-only Havok collision box. Exact NIF vertex bounds: X=[-78.5,7.6] Y=[-9.5,9.5] Z=[0,138.5]
FERRY_SIGN_OBND = (-79, -10, 0, 8, 10, 139)

# Point Lookout side (worldspace 0x0A000802, persistent cell 0x0A003E25)
PL_WRLD = 0x0A000802
PL_PERSIST = 0x0A003E25

# Moored skiff parallel to 17E's straight west rim (water Z=-1700, keel -1707, gunwale -1653).
# East gunwale at -3952.5 clears the hanging tire fenders (-3951.2) and stringer (-3941.0).
PL_SKIFF_POS = (-4014.0, -6680.0, -1680.0)
PL_SKIFF_LANDING = (-3890.0, -6680.0, -1637.0, 90.0)  # yaw 90° east onto flat 17E deck (-1643.2)

# Standing Placement Rule — why Kit & Ruby keep each berth piece in this exact spot:
# 1. Signpost: bolted to 17E's solid rim by the skiff bow; double-sided hanging board cantilevers
#    WEST over the water so BOTH Duchess Gambit arrivals (south) and Point Lookout walkers (north)
#    read "SKIFF TO MERCER LANDING / 101.7 FM" head-on without blocking the boardwalk.
#    5-pt raycast spread=0.29 u, min=-1639.24, max=-1638.95.
PL_SIGN_POS = (-3926.0, -6596.0, -1639.2)
PL_SIGN_ROT = (0.0, 0.0, 0.0)
# Single warm hooded light tucked directly under the signpost bulb (local x=-41, z=108).
# Slightly brighter scale (0.60) so MERCER LANDING reads cleanly against Duchess Gambit in fog.
PL_LIGHT_POS = (-3967.0, -6596.0, -1531.0)
# Red/white harbor life ring mounted flush on the signpost post's east face (local z=42, clear of board z=61..103).
PL_LIFERING_POS = (-3917.7, -6596.0, -1597.2)

# 2. Bow & stern mooring cleats: tie off the skiff flush along the flat west timber edge.
#    N: 5-pt spread=0.39 u, min=-1642.38 | S: 5-pt spread=0.58 u, min=-1644.96.
PL_CLEAT_N_POS = (-3928.0, -6632.0, -1642.4)
PL_CLEAT_S_POS = (-3928.0, -6752.0, -1645.0)

# 3. Coiled mooring line: stowed beside the bow cleat and signpost base, clear of the walking lane.
#    5-pt spread=0.33 u, min=-1642.27.
PL_ROPE_POS = (-3902.0, -6632.0, -1642.3)

# 4. Two hanging tire fenders: cushion the skiff hull against 17E's west stringer beam (X=-3941.0).
#    Gamebryo yaw +90° points TireBumper local +Y rope loop EAST over the deck lip (X=-3932).
#    Z = deck_edge_z(-3932, y) - 32.5 so each rope loop rests flush on the plank.
PL_BUMPER_N_POS = (-3946.0, -6642.0, -1675.3)  # deck edge Z=-1642.77
PL_BUMPER_S_POS = (-3946.0, -6722.0, -1671.2)  # deck edge Z=-1638.66

# 5. Kit's weathered gear/bait chest: shifted closer to the stern cleat (0.5 u clear east of CLEAT_S).
#    Flat top lid at local Z=27.0 holds the single stern GraveLantern so night visitors spot the step.
#    5-pt spread=1.88 u, min=-1645.15, max=-1643.27.
PL_CHEST_POS = (-3908.0, -6776.0, -1645.0)
PL_LANTERN_POS = (-3908.0, -6772.0, -1618.0)  # chest_z (-1645.0) + flat lid height (27.0)

# Last Light Island side (worldspace 0x0E000810, persistent cell 0x0E000811)
ISL_WRLD = b.FID_WRLD             # 0x0E000810
ISL_PERSIST = b.FID_PERSIST_CELL  # 0x0E000811
ISL_SWEEP_STAT = 0x0E000C40       # LLRNightSweep (expand rotating OBND to match wider Sweep.nif)
ISL_SWEEP_OBND = (-11500, -11500, -5700, 11500, 11500, 60)
ISL_STATIC_BOAT = 0x0E000994
ISL_FAKE_GARDEN_BEDS = (0x0E000DA8, 0x0E000DA9)  # weird low-poly GardenBed.nif boxes beside laundry/bicycle
ISL_EXT_CONSOLES = (0x0E000906, 0x0E00090E)      # Console01STATIC behind shed facing east into turbine canopy
ISL_YARD_CHAIRS = (                              # DLC04LawnChair01FURN faces local -Y; flip 180 deg toward table 0E000CCB
    (0x0E000CCC, math.radians(270.0)),           # west chair (1846,944): 90 -> 270 deg (east toward table)
    (0x0E000CCD, math.radians(90.0)),            # east chair (1994,944): 270 -> 90 deg (west toward table)
)
ISL_LIFE_RING = 0x0E000CD7                       # LLRNightLifeRing floating 11u south of RamshacklePoleSht01
ISL_LIFE_RING_POS = (632.0, 2064.8, 320.0)       # seated flush against pole south face (Y=2066.4..2075.2) at chest height
ISL_SHED_CELL = 0x0E000B6C
ISL_SHED_CONSOLE = 0x0E000B5C     # Handled in NVSE InteriorFix.txt (no interior CELL override!)
ISL_LH_CELL = 0x0E000812
ISL_COAT_HANGER = 0x0E000A8E      # Handled in NVSE InteriorFix.txt (no interior CELL override!)
ISL_SKIFF_POS = (-66.0, 1850.0, 20.0)
ISL_SKIFF_LANDING = (72.0, 1850.0, 32.0, 90.0)  # yaw 90° east onto lower deck (Z=26.7)

# Boat03a base bounds from FalloutNV.esm (0x452F8)
BOAT_OBND = (-61, -124, -27, 61, 124, 27)
BOAT_MODL = 'Vehicles\\Boat03a.nif'

# Reused verified LLR harbor props already installed in mods/Last Light - Mercer Landing/meshes/llr/
BERTH_STATS = (
    (STAT_FERRY_SIGN, 'LLRFerrySign', FERRY_SIGN_OBND, 'llr\\FerrySign.nif'),
    (STAT_PIER_CLEAT, 'LLRFerryPierCleat', (-15, -6, 0, 15, 6, 10), 'llr\\PierCleat.nif'),
    (STAT_MOORING_ROPE, 'LLRFerryMooringRope', (-17, -17, 0, 17, 17, 6), 'llr\\MooringRope.nif'),
    (STAT_TIRE_BUMPER, 'LLRFerryTireBumper', (-19, -6, -19, 19, 16, 34), 'llr\\TireBumper.nif'),
    (STAT_BAIT_CHEST, 'LLRFerryBaitChest', (-23, -15, 0, 23, 13, 27), 'llr\\BaitChest.nif'),
    (STAT_LIFE_RING, 'LLRFerryLifeRing', (-18, -4, -18, 18, 4, 18), 'llr\\LifeRing.nif'),
)


def raw_record(tag, fid, flags, data):
    return b.record_flagged(tag, fid, flags, data)


def make_door_base(door_tmpl, fid, edid, full_name):
    fd = dict(fields(door_tmpl))
    data = (
        sub(b'EDID', edid)
        + sub(b'OBND', pack('6h', *BOAT_OBND))
        + sub(b'FULL', full_name)
        + sub(b'MODL', BOAT_MODL)
        + sub(b'SNAM', fd['SNAM'])
        + sub(b'ANAM', fd['ANAM'])
        + sub(b'FNAM', fd['FNAM'])
    )
    return record(b'DOOR', fid, data)


def make_stat(fid, edid, obnd, modl):
    return record(
        b'STAT', fid,
        sub(b'EDID', edid)
        + sub(b'OBND', pack('6h', *obnd))
        + sub(b'MODL', modl)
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


def load_exact(path, tags, wanted):
    out = {}
    for tag, fid, flg, grp, body in records(path, tags):
        if fid in wanted:
            out[fid] = (tag.encode('ascii'), flg, grp, body)
    return out


# Last Light Island Pip-Boy World Map settings (matches build_worldmap.py 1:1!)
# Covers cells X=-1..1 ([-4096..+8192]), Y=-1..1 ([-4096..+8192]) centered at (2048,2048).
ISL_WRLD_NAME = "Mercer's Landing"
ISL_MAP_ICON = 'llr\\Interface\\Worldmap\\LastLightWorldMap.dds'
ISL_MAP_MNAM = (1024, 1024, -1, 1, 1, -1)
ISL_MAP_ONAM = (1.0, 0.0, 0.0)
ISL_MAP_DATA = b'\x01'  # Small World flag


def patch_wrld_map(body):
    """Attach Pip-Boy World Map ICON/MNAM/ONAM/DATA to WRLD 0E000810 without touching other fields."""
    out = b''
    for tag, val in fields(body):
        if tag in ('FULL', 'ICON', 'MNAM', 'ONAM', 'DATA'):
            if tag == 'FULL':
                out += sub(b'FULL', ISL_WRLD_NAME)
            continue
        out += sub(tag.encode('ascii'), val)
        if tag == 'DNAM':
            out += sub(b'ICON', ISL_MAP_ICON)
            out += sub(b'MNAM', pack('IIhhhh', *ISL_MAP_MNAM))
            out += sub(b'ONAM', pack('3f', *ISL_MAP_ONAM))
        elif tag == 'INAM':
            out += sub(b'DATA', ISL_MAP_DATA)
    return out


def set_ref_transform(body, pos=None, yaw_rad=None):
    out = bytearray()
    pos_idx = 0
    found = False
    while pos_idx + 6 <= len(body):
        k = body[pos_idx:pos_idx + 4]
        ln = struct.unpack_from('<H', body, pos_idx + 4)[0]
        val = body[pos_idx + 6:pos_idx + 6 + ln]
        if k == b'DATA' and ln == 24:
            x, y, z, rx, ry, rz = struct.unpack('<6f', val)
            if pos is not None:
                x, y, z = pos
            if yaw_rad is not None:
                rz = yaw_rad
            val = struct.pack('<6f', x, y, z, rx, ry, rz)
            found = True
        out += k + struct.pack('<H', len(val)) + val
        pos_idx += 6 + ln
    assert found, 'Missing DATA subrecord on REFR'
    return bytes(out)


def set_ref_yaw(body, yaw_rad):
    return set_ref_transform(body, yaw_rad=yaw_rad)


def build(island_esp, ttw_esm=None):
    if ttw_esm is None:
        ttw_esm = Path('mods/Tale of Two Wastelands/TaleOfTwoWastelands.esm')
    assert ttw_esm.exists(), f'Missing {ttw_esm}'
    assert island_esp.exists(), f'Missing {island_esp}'

    ttw = load_exact(ttw_esm, 'WRLD CELL', {PL_WRLD, PL_PERSIST})
    assert PL_WRLD in ttw and PL_PERSIST in ttw, 'Missing PL WRLD/CELL in TaleOfTwoWastelands.esm'

    # Locate exact owning cell & static boat / fake garden bed / exterior console / life-ring records from LastLightIsland.esp
    # NOTE: Do NOT override interior CELL records (0E000812 / 0E000B6C) here — an ESP overriding an interior CELL
    # with a temp GRUP 9 can drop LastLightIsland.esp's 299 temp walls/floors on existing interior saves!
    # Interior fixes (0E000A8E Disable, 0E000B5C SetAngle Z 180) live safely in NVSE InteriorFix.txt.
    wanted_isl = {b.FID_DOOR, ISL_WRLD, ISL_PERSIST, ISL_STATIC_BOAT, *ISL_FAKE_GARDEN_BEDS, *ISL_EXT_CONSOLES, *(fid for fid, _ in ISL_YARD_CHAIRS), ISL_LIFE_RING}
    isl_init = load_exact(island_esp, 'DOOR WRLD CELL REFR', wanted_isl)
    assert all(k in isl_init for k in wanted_isl), f'Missing island records: {wanted_isl - set(isl_init)}'
    boat_tag, boat_flg, boat_grp, boat_body = isl_init[ISL_STATIC_BOAT]
    # llr_records.walk stores (group_type, group_label, offset)
    boat_cell_id = boat_grp[-1][1]
    boat_bkey = boat_grp[2][1]  # type 4 grid label
    boat_skey = boat_grp[3][1]  # type 5 grid label
    isl_cell = load_exact(island_esp, 'WRLD CELL', {boat_cell_id})[boat_cell_id]

    door_tmpl = isl_init[b.FID_DOOR][3]
    door_group = group(
        b'DOOR', 0,
        make_door_base(door_tmpl, DOOR_TO_PL, 'LLRFerryToPointLookout', 'Skiff to Point Lookout')
        + make_door_base(door_tmpl, DOOR_TO_ISLAND, 'LLRFerryToIsland', "Skiff to Mercer's Landing")
    )
    stat_group = group(
        b'STAT', 0,
        b''.join(make_stat(*entry) for entry in BERTH_STATS)
        + make_stat(ISL_SWEEP_STAT, 'LLRNightSweep', ISL_SWEEP_OBND, 'llr\\Sweep.nif')
    )

    # Point Lookout side (byte-identical TTW WRLD/CELL overrides + grounded persistent berth REFRs)
    pl_xtel = sub(b'XTEL', pack(
        'I6fI', REF_ISLAND_SKIFF,
        ISL_SKIFF_LANDING[0], ISL_SKIFF_LANDING[1], ISL_SKIFF_LANDING[2],
        0.0, 0.0, math.radians(ISL_SKIFF_LANDING[3]), 0
    ))
    # Note: build_island.make_ref() takes rotation in DEGREES and converts via math.radians()!
    yaw90 = (0.0, 0.0, 90.0)
    pl_refs = (
        b.make_ref(REF_PL_SKIFF, DOOR_TO_ISLAND, PL_SKIFF_POS, (0.0, 0.0, 0.0), extra=pl_xtel, persist=True)
        + b.make_ref(REF_PL_SIGN, STAT_FERRY_SIGN, PL_SIGN_POS, PL_SIGN_ROT, persist=True)
        + b.make_ref(REF_PL_LIFERING, STAT_LIFE_RING, PL_LIFERING_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_LIGHT, b.WARM_LIGHT, PL_LIGHT_POS, (0.0, 0.0, 0.0), xscl=0.60, persist=True)
        + b.make_ref(REF_PL_CLEAT_N, STAT_PIER_CLEAT, PL_CLEAT_N_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_CLEAT_S, STAT_PIER_CLEAT, PL_CLEAT_S_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_ROPE, STAT_MOORING_ROPE, PL_ROPE_POS, (0.0, 0.0, 20.0), persist=True)
        + b.make_ref(REF_PL_BUMPER_N, STAT_TIRE_BUMPER, PL_BUMPER_N_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_BUMPER_S, STAT_TIRE_BUMPER, PL_BUMPER_S_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_CHEST, STAT_BAIT_CHEST, PL_CHEST_POS, yaw90, persist=True)
        + b.make_ref(REF_PL_LANTERN, b.LANTERN, PL_LANTERN_POS, (0.0, 0.0, 0.0), persist=True)
    )
    pl_wrld_rec = raw_record(ttw[PL_WRLD][0], PL_WRLD, ttw[PL_WRLD][1], ttw[PL_WRLD][3])
    pl_cell_rec = raw_record(ttw[PL_PERSIST][0], PL_PERSIST, ttw[PL_PERSIST][1], ttw[PL_PERSIST][3])
    pl_block = pl_wrld_rec + group(
        PL_WRLD, 1,
        pl_cell_rec + group(PL_PERSIST, 6, group(PL_PERSIST, 8, pl_refs))
    )

    # Last Light Island side (persistent skiff + disable static Boat03a in its exact owning cell)
    isl_xtel = sub(b'XTEL', pack(
        'I6fI', REF_PL_SKIFF,
        PL_SKIFF_LANDING[0], PL_SKIFF_LANDING[1], PL_SKIFF_LANDING[2],
        0.0, 0.0, math.radians(PL_SKIFF_LANDING[3]), 0
    ))
    isl_refs = b.make_ref(REF_ISLAND_SKIFF, DOOR_TO_PL, ISL_SKIFF_POS, (0.0, 0.0, 0.0), extra=isl_xtel, persist=True)
    isl_wrld_rec = raw_record(isl_init[ISL_WRLD][0], ISL_WRLD, isl_init[ISL_WRLD][1], patch_wrld_map(isl_init[ISL_WRLD][3]))
    isl_persist_rec = raw_record(isl_init[ISL_PERSIST][0], ISL_PERSIST, isl_init[ISL_PERSIST][1], isl_init[ISL_PERSIST][3])
    boat_cell_rec = raw_record(isl_cell[0], boat_cell_id, isl_cell[1], isl_cell[3])
    # Disable static Boat03a (0E000994) in its cell (0E0008D5), disable the two fake GardenBed
    # boxes (0E000DA8/DA9) in dock cell (0E0008D9), turn exterior shed consoles (0E000906/90E)
    # 180 deg west toward the yard, and dress the bare Z=0 shoreline perimeter with varied
    # Point Lookout coastal boulders, flat rubble skirts, and shallow cattail clusters.
    shore_items, next_id, _centroid, _existing = shore_ring.generate(island_esp, start_fid=MOD | 0x900)

    # Collect exact owning (block_key, subblock_key) and byte-exact CELL records from LastLightIsland.esp
    ext_needed = {boat_cell_id, *(item['cell_id'] for item in shore_items)}
    for gfid in ISL_FAKE_GARDEN_BEDS:
        ext_needed.add(isl_init[gfid][2][-1][1])
    for cfid in ISL_EXT_CONSOLES:
        ext_needed.add(isl_init[cfid][2][-1][1])
    for chfid, _ in ISL_YARD_CHAIRS:
        ext_needed.add(isl_init[chfid][2][-1][1])
    ext_needed.add(isl_init[ISL_LIFE_RING][2][-1][1])
    ext_cells_info = load_exact(island_esp, 'WRLD CELL', ext_needed)
    assert ext_needed.issubset(ext_cells_info), f'Missing island cells: {ext_needed - set(ext_cells_info)}'

    # Accumulate temporary (type 9) REFR bytes per owning cell
    cell_temp_refs = {}

    def add_temp(cid, raw_rec):
        cell_temp_refs[cid] = cell_temp_refs.get(cid, b'') + raw_rec

    add_temp(boat_cell_id, raw_record(boat_tag, ISL_STATIC_BOAT, boat_flg | 0x0800, boat_body))
    for gfid in ISL_FAKE_GARDEN_BEDS:
        gtag, gflg, ggrp, gbody = isl_init[gfid]
        add_temp(ggrp[-1][1], raw_record(gtag, gfid, gflg | 0x0800, gbody))
    for cfid in ISL_EXT_CONSOLES:
        ctag_e, cflg_e, cgrp_e, cbody_e = isl_init[cfid]
        add_temp(cgrp_e[-1][1], raw_record(ctag_e, cfid, cflg_e, set_ref_yaw(cbody_e, math.pi)))
    for chfid, chyaw in ISL_YARD_CHAIRS:
        chtag, chflg, chgrp, chbody = isl_init[chfid]
        add_temp(chgrp[-1][1], raw_record(chtag, chfid, chflg, set_ref_yaw(chbody, chyaw)))
    ltag, lflg, lgrp, lbody = isl_init[ISL_LIFE_RING]
    add_temp(lgrp[-1][1], raw_record(ltag, ISL_LIFE_RING, lflg, set_ref_transform(lbody, pos=ISL_LIFE_RING_POS, yaw_rad=0.0)))
    for item in shore_items:
        add_temp(
            item['cell_id'],
            b.make_ref(item['fid'], item['base'], item['pos'], item['rot_deg'], xscl=item['scale'], persist=False),
        )

    # Group cells by exact (type 4 block label, type 5 sub-block label) copied from LastLightIsland.esp
    blocks = {}
    for cid in sorted(cell_temp_refs):
        ctag_c, cflg_c, cgrp_c, cbody_c = ext_cells_info[cid]
        bkey = cgrp_c[2][1]
        skey = cgrp_c[3][1]
        cell_chunk = raw_record(ctag_c, cid, cflg_c, cbody_c) + group(cid, 6, group(cid, 9, cell_temp_refs[cid]))
        blocks.setdefault(bkey, {}).setdefault(skey, b'')
        blocks[bkey][skey] += cell_chunk

    ext_groups = b''
    for bkey, submap in sorted(blocks.items()):
        sub_bytes = b''.join(group(skey, 5, chunk) for skey, chunk in sorted(submap.items()))
        ext_groups += group(bkey, 4, sub_bytes)

    isl_block = isl_wrld_rec + group(
        ISL_WRLD, 1,
        isl_persist_rec + group(ISL_PERSIST, 6, group(ISL_PERSIST, 8, isl_refs))
        + ext_groups
    )

    body = door_group + stat_group + group(b'WRLD', 0, pl_block + isl_block)
    header = (
        sub(b'HEDR', pack('fII', 1.34, count_entries(body), max(NEXT_ID, next_id)))
        + sub(b'CNAM', 'Last Light Radio')
    )
    for m in MASTERS:
        header += sub(b'MAST', m) + sub(b'DATA', bytes(8))
    return record(b'TES4', 0, header) + body


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: build_ferry.py <out_dir>')
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    island_esp = Path('mods/Last Light - Mercer Landing/LastLightIsland.esp')
    if not island_esp.exists():
        island_esp = Path('mods/Last Light - Island Night Pass/LastLightIsland.esp')
    blob = build(island_esp)
    target = out / PLUGIN
    target.write_bytes(blob)
    print(f'Wrote {target} ({len(blob):,} bytes)')
