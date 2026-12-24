"""Continuous contour-driven two-tier rocky shoreline for Last Light Island.

Reads the actual VHGT heightfield from LastLightIsland.esp and covers all 154
main-island Z=0 crossing quads (no radial ray blind spots!) in:
  1. Tier 1 waterline seawall: tangent-aligned coastal boulders/shelves whose
     crests are computed directly from verified PointLookout.esm OBND bounds
     so adjacent silhouettes heavily overlap across Z=0 and seal steep plunges.
  2. Tier 2 upper cliff-break armor: tangent-aligned staggered boulders tucked
     inland along the steep Z=+55..+175 lip to hide exposed 128 u grey ramps.
  3. Dock shoulders + under-ramp low rubble skirts: flanks both sides of the
     wooden pier (Y=1593..2107) tightly and seals the wet bank under the ramp
     while keeping top Z well beneath every deck plank.
  4. Tier 3 organic cattail/reed clumps tucked beside sheltered crevices.
"""
import math
import random
import struct
from llr_records import fields, records

# Verified PointLookout.esm coastal STATs (0x0A master index) with exact OBND bounds:
#   (form_id, min_x, max_x, min_y, max_y, min_z, max_z)
ROCK_SHELF = 0x0A0041D1     # DLC04RockCanyon08: 662x501x266
ROCK_RUGGED = 0x0A0041D7    # DLC04RockCanyon15: 656x480x369
ROCK_MED_A = 0x0A0041CB     # DLC04RockCanyon01: 690x498x419
ROCK_SM_A = 0x0A0041D2      # DLC04RockCanyon09: 419x292x224
ROCK_SM_B = 0x0A0041CE      # DLC04RockCanyon04: 303x218x172
ROCK_RUBBLE = 0x0A00B003    # DLC04RockCanyonRubblePile01: 696x540x134
CATTAILS = (0x0A004215, 0x0A00421A, 0x0A00421D)

ROCK_OBND = {
    ROCK_SHELF:  (-334.0, 328.0, -242.0, 259.0, -135.0, 131.0),
    ROCK_RUGGED: (-326.0, 330.0, -233.0, 247.0, -144.0, 225.0),
    ROCK_MED_A:  (-341.0, 349.0, -256.0, 242.0, -227.0, 192.0),
    ROCK_SM_A:   (-206.0, 213.0, -140.0, 152.0, -111.0, 113.0),
    ROCK_SM_B:   (-144.0, 159.0, -102.0, 116.0,  -87.0,  85.0),
    ROCK_RUBBLE: (-348.0, 348.0, -270.0, 270.0,  -67.0,  67.0),
}

CELL_SIZE = 4096.0
GRID_STEP = 128.0

# Real wooden pier footprint from 0E00098C + 0E0008DF (DLC04Boardwalk05)
DOCK_Y_MIN = 1593.0
DOCK_Y_MAX = 2107.0


def load_heightfield(island_esp, wrld_id=0x0E000810):
    cells = {}
    grids = {}
    land_refs = []
    for tag, fid, flg, grp, body in records(island_esp, 'WRLD CELL LAND REFR'):
        if not grp or not any(g[0] == 1 and g[1] == wrld_id for g in grp):
            continue
        fd = dict(fields(body))
        if tag == 'CELL' and 'XCLC' in fd and len(fd['XCLC']) >= 8:
            cx, cy = struct.unpack_from('<ii', fd['XCLC'], 0)
            cells[fid] = (cx, cy)
        elif tag == 'LAND' and 'VHGT' in fd and len(fd['VHGT']) >= 4 + 33 * 33:
            cid = grp[-1][1]
            offset = struct.unpack_from('<f', fd['VHGT'], 0)[0]
            raw = struct.unpack_from(f'{33 * 33}b', fd['VHGT'], 4)
            g = [[0.0] * 33 for _ in range(33)]
            rv = offset
            for r in range(33):
                rv = offset + raw[0] if r == 0 else rv + raw[r * 33]
                val = rv
                g[r][0] = val * 8.0
                for c in range(1, 33):
                    val += raw[r * 33 + c]
                    g[r][c] = val * 8.0
            grids[cid] = g
        elif tag == 'REFR' and 'DATA' in fd and len(fd['DATA']) >= 24:
            x, y, z = struct.unpack_from('<3f', fd['DATA'], 0)
            base = struct.unpack('<I', fd['NAME'])[0] if 'NAME' in fd else 0
            land_refs.append((fid, base, x, y, z))

    by_xy = {cells[cid]: g for cid, g in grids.items() if cid in cells}
    by_grid_cell = {cells[cid]: cid for cid in grids if cid in cells}

    def height_at(wx, wy):
        cx = math.floor(wx / CELL_SIZE)
        cy = math.floor(wy / CELL_SIZE)
        g = by_xy.get((cx, cy))
        if g is None:
            return None
        fx = (wx - cx * CELL_SIZE) / GRID_STEP
        fy = (wy - cy * CELL_SIZE) / GRID_STEP
        c0 = max(0, min(31, int(fx)))
        r0 = max(0, min(31, int(fy)))
        tx = fx - c0
        ty = fy - r0
        z00 = g[r0][c0]
        z10 = g[r0][c0 + 1]
        z01 = g[r0 + 1][c0]
        z11 = g[r0 + 1][c0 + 1]
        return (z00 * (1 - tx) + z10 * tx) * (1 - ty) + (z01 * (1 - tx) + z11 * tx) * ty

    return by_xy, by_grid_cell, height_at, land_refs


def is_dock_corridor(wx, wy, pad_y=120.0):
    return wx < 1320.0 and (DOCK_Y_MIN - pad_y) <= wy <= (DOCK_Y_MAX + pad_y)


def is_excluded(wx, wy, existing_refs, pad_y=120.0):
    if is_dock_corridor(wx, wy, pad_y=pad_y):
        return True
    # Keep skiff mooring water clear
    if math.hypot(wx - (-66.0), wy - 1850.0) < 300.0:
        return True
    # Keep clear of western boat wreck
    for _fid, base, rx, ry, rz in existing_refs:
        if base == 0x000F2042 and math.hypot(wx - rx, wy - ry) < 240.0:
            return True
    return False


def is_near_non_rock_prop(wx, wy, existing_refs, radius=135.0):
    skip = {
        0x0A0041D1, 0x0A0041D7, 0x0A0041CB, 0x0A0041D2,
        0x0A0041CE, 0x0A0041D5, 0x0A0041DA, 0x0A00B003,
        0x0A004215, 0x0A00421A, 0x0A00421D,
        # Channel buoys are intentionally in water near shore; allow boulders close behind them
        0x0A002B8B, 0x000A4C64, 0x0009AE91,
    }
    for _fid, base, rx, ry, rz in existing_refs:
        if base in skip:
            continue
        if math.hypot(wx - rx, wy - ry) < radius:
            return True
    return False


def tangent_yaw_deg(nx, ny, jitter=0.0):
    """Align local +X (long axis of coastal boulders) with shore tangent (-ny, nx).

    Gamebryo Z-rotation turns +Y -> +X at yaw=+90 deg, so +X -> (cos y, -sin y).
    """
    tx, ty = -ny, nx
    return math.degrees(math.atan2(-ty, tx)) + jitter


def extract_shore_quads(by_xy, ocx, ocy):
    quads = []
    for (cx, cy), g in sorted(by_xy.items()):
        if abs(cx) > 1 or abs(cy) > 1:
            continue
        for r in range(32):
            for c in range(32):
                z00, z10 = g[r][c], g[r][c + 1]
                z01, z11 = g[r + 1][c], g[r + 1][c + 1]
                zs = (z00, z10, z01, z11)
                if not (max(zs) > 0.0 >= min(zs)):
                    continue
                x0 = cx * CELL_SIZE + c * GRID_STEP
                y0 = cy * CELL_SIZE + r * GRID_STEP
                qcx, qcy = x0 + 64.0, y0 + 64.0
                if math.hypot(qcx - ocx, qcy - ocy) >= 3500.0:
                    continue

                # Average exact edge zero-crossings for true waterline midpoint
                pts = []
                edges = (
                    ((x0, y0, z00), (x0 + 128.0, y0, z10)),
                    ((x0, y0 + 128.0, z01), (x0 + 128.0, y0 + 128.0, z11)),
                    ((x0, y0, z00), (x0, y0 + 128.0, z01)),
                    ((x0 + 128.0, y0, z10), (x0 + 128.0, y0 + 128.0, z11)),
                )
                for (ax, ay, az), (bx, by, bz) in edges:
                    if (az > 0.0 >= bz) or (bz > 0.0 >= az):
                        t = az / (az - bz) if abs(az - bz) > 1e-6 else 0.5
                        pts.append((ax + (bx - ax) * t, ay + (by - ay) * t))
                wx = sum(p[0] for p in pts) / len(pts) if pts else qcx
                wy = sum(p[1] for p in pts) / len(pts) if pts else qcy

                # Uphill normal from 4 quad corners
                gx_ = ((z10 - z00) + (z11 - z01)) * 0.5
                gy_ = ((z01 - z00) + (z11 - z10)) * 0.5
                glen = math.hypot(gx_, gy_)
                if glen < 1e-3:
                    nx, ny = (ocx - wx), (ocy - wy)
                    nlen = max(1e-3, math.hypot(nx, ny))
                    nx, ny = nx / nlen, ny / nlen
                else:
                    nx, ny = gx_ / glen, gy_ / glen

                ang = math.atan2(wy - ocy, wx - ocx)
                quads.append({
                    'wx': wx, 'wy': wy,
                    'qcx': qcx, 'qcy': qcy,
                    'nx': nx, 'ny': ny,
                    'lo': min(zs), 'hi': max(zs),
                    'ang': ang,
                })
    quads.sort(key=lambda q: q['ang'])
    return quads


def generate(island_esp, start_fid=0x0F000900):
    rng = random.Random(202603)
    by_xy, by_grid_cell, height_at, existing = load_heightfield(island_esp)

    xs, ys = [], []
    for (cx, cy), g in by_xy.items():
        if abs(cx) > 1 or abs(cy) > 1:
            continue
        for r in range(0, 33, 2):
            for c in range(0, 33, 2):
                if g[r][c] > 20.0:
                    xs.append(cx * CELL_SIZE + c * GRID_STEP)
                    ys.append(cy * CELL_SIZE + r * GRID_STEP)
    ocx = sum(xs) / len(xs)
    ocy = sum(ys) / len(ys)

    placements = []
    next_fid = start_fid

    def add_item(base, x, y, z, rx, ry, rz, scale, tier):
        nonlocal next_fid
        gx = math.floor(x / CELL_SIZE)
        gy = math.floor(y / CELL_SIZE)
        cid = by_grid_cell.get((gx, gy))
        if cid is None:
            return
        placements.append({
            'fid': next_fid,
            'base': base,
            'cell_id': cid,
            'gx': gx,
            'gy': gy,
            'pos': (round(x, 1), round(y, 1), round(z, 1)),
            'rot_deg': (round(rx, 2), round(ry, 2), round(rz, 2)),
            'scale': round(scale, 3),
            'tier': tier,
        })
        next_fid += 1

    def place_rock_at_crest(base, px, py, target_top, yaw, scl, tier, tilt=6.0):
        _x0, _x1, _y0, _y1, z_min, z_max = ROCK_OBND[base]
        pz = target_top - z_max * scl
        # Ensure underwater root is never exposed above water for Tier 1
        if tier == 1:
            max_pz = -36.0 - z_min * scl
            pz = min(pz, max_pz)
        add_item(
            base, px, py, pz,
            rng.uniform(-tilt, tilt), rng.uniform(-tilt, tilt), yaw,
            scl, tier,
        )

    quads = extract_shore_quads(by_xy, ocx, ocy)

    # Full-bodied coastal rock pools (no tiny 303 u SM_B filler leaving seams!)
    water_tall_pool = [
        (ROCK_SHELF,  0.88, 1.14),
        (ROCK_RUGGED, 0.78, 1.04),
        (ROCK_MED_A,  0.72, 0.96),
        (ROCK_SHELF,  0.94, 1.18),
    ]
    water_gentle_pool = [
        (ROCK_SHELF,  0.86, 1.14),
        (ROCK_RUBBLE, 0.90, 1.20),
        (ROCK_RUGGED, 0.74, 0.98),
        (ROCK_SHELF,  0.92, 1.16),
    ]
    upper_pool = [
        (ROCK_SHELF,  0.82, 1.10),
        (ROCK_RUBBLE, 0.88, 1.18),
        (ROCK_RUGGED, 0.72, 0.96),
        (ROCK_SM_A,   0.95, 1.24),
    ]

    tier1_pts = []
    tier2_pts = []

    # --- Tier 1: Continuous overlapping waterline seawall across ALL Z=0 quads ---
    for q in quads:
        wx, wy = q['wx'], q['wy']
        nx, ny = q['nx'], q['ny']
        if is_excluded(wx, wy, existing, pad_y=185.0):
            continue
        if any(math.hypot(wx - bx, wy - by) < 120.0 for bx, by in tier1_pts):
            continue

        pool = water_gentle_pool if q['hi'] <= 60.0 else water_tall_pool
        base, smin, smax = rng.choice(pool)
        scl = rng.uniform(smin, smax)
        out_nudge = rng.uniform(-16.0, 28.0)
        px = wx - nx * out_nudge
        py = wy - ny * out_nudge
        if is_excluded(px, py, existing, pad_y=185.0):
            continue
        # Crest sits cleanly above the quad's uphill corner so no bare grey face shows
        target_top = max(58.0, min(168.0, q['hi'] + rng.uniform(22.0, 48.0)))
        flip = 180.0 if rng.random() < 0.5 else 0.0
        yaw = tangent_yaw_deg(nx, ny, jitter=rng.uniform(-20.0, 20.0) + flip)
        place_rock_at_crest(base, px, py, target_top, yaw, scl, tier=1, tilt=6.0)
        tier1_pts.append((px, py))

    # --- Tier 2: Upper cliff-break capstones along Z=+55..+180 lip (seals grey ramps) ---
    for q in quads:
        wx, wy = q['wx'], q['wy']
        nx, ny = q['nx'], q['ny']
        if is_excluded(wx, wy, existing, pad_y=195.0):
            continue

        # Walk inland up to 240 u to locate the exact upper cliff-break face
        best = None
        for dist in (72.0, 108.0, 144.0, 180.0, 216.0):
            ux = wx + nx * dist
            uy = wy + ny * dist
            uz = height_at(ux, uy)
            if uz is None:
                break
            if 68.0 <= uz <= 178.0:
                best = (ux, uy, uz)
                if uz >= 96.0:
                    break
        if best is None:
            continue
        ux, uy, uz = best
        if is_excluded(ux, uy, existing, pad_y=195.0):
            continue
        if is_near_non_rock_prop(ux, uy, existing, radius=135.0):
            continue
        if any(math.hypot(ux - bx, uy - by) < 155.0 for bx, by in tier2_pts):
            continue

        base, smin, smax = rng.choice(upper_pool)
        scl = rng.uniform(smin, smax)
        target_top = min(215.0, uz + rng.uniform(22.0, 48.0))
        flip = 180.0 if rng.random() < 0.5 else 0.0
        yaw = tangent_yaw_deg(nx, ny, jitter=rng.uniform(-22.0, 22.0) + flip)
        place_rock_at_crest(base, ux, uy, target_top, yaw, scl, tier=2, tilt=5.0)
        tier2_pts.append((ux, uy))

    # --- Dock shoulders + low rubble skirts tucked safely under the wooden ramp ---
    # Real pier occupies X<=1592, Y=1593..2107. Anchors sit at Y=1405..1420 (south)
    # and Y=2280..2295 (north), rotated parallel to the shore (X-facing normal).
    dock_anchors = [
        # South shoulder (inner north faces kiss ~Y=1580..1605 below the pilings)
        (ROCK_SHELF,  790.0, 1390.0,  96.0, 0.80,  86.0, 1),
        (ROCK_RUBBLE, 960.0, 1410.0,  72.0, 0.86,  92.0, 1),
        (ROCK_SHELF, 1110.0, 1420.0, 152.0, 0.78,  84.0, 2),
        # North shoulder (inner south faces kiss ~Y=2095..2120 below the pilings)
        (ROCK_SHELF,  790.0, 2310.0,  98.0, 0.80,  94.0, 1),
        (ROCK_RUBBLE, 960.0, 2290.0,  74.0, 0.86,  88.0, 1),
        (ROCK_SHELF, 1110.0, 2280.0, 154.0, 0.78,  96.0, 2),
        # Low flat rubble skirts RIGHT under the ramp's wet bank (top Z=+52..+58 u,
        # >105 u below ramp underside and >180 u below the Z=240 dock deck!)
        (ROCK_RUBBLE, 955.0, 1650.0,  54.0, 0.76,  88.0, 1),
        (ROCK_RUBBLE, 965.0, 1850.0,  52.0, 0.82,  91.0, 1),
        (ROCK_RUBBLE, 955.0, 2050.0,  54.0, 0.76,  87.0, 1),
    ]
    for base, sx, sy, top_z, scl, yaw, tier in dock_anchors:
        place_rock_at_crest(base, sx, sy, top_z, yaw, scl, tier=tier, tilt=3.0)

    # --- Tier 3: Organic shallow-water cattail/reed clusters in crevices ---
    for q in quads:
        if rng.random() >= 0.34:
            continue
        wx, wy = q['wx'], q['wy']
        nx, ny = q['nx'], q['ny']
        if is_excluded(wx, wy, existing, pad_y=120.0):
            continue
        for _ in range(rng.choice((2, 3))):
            out_d = rng.uniform(-14.0, 56.0)
            lat_d = rng.uniform(-58.0, 58.0)
            rx_ = wx - nx * out_d + (-ny) * lat_d
            ry_ = wy - ny * out_d + nx * lat_d
            if is_excluded(rx_, ry_, existing, pad_y=110.0):
                continue
            rz_ = height_at(rx_, ry_)
            if rz_ is not None and -58.0 <= rz_ <= 26.0:
                add_item(
                    rng.choice(CATTAILS), rx_, ry_, max(-26.0, rz_ - 4.0),
                    0.0, 0.0, rng.uniform(0.0, 360.0), rng.uniform(0.85, 1.32), tier=3,
                )

    return placements, next_fid, (ocx, ocy), existing
