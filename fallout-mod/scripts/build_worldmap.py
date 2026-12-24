"""Generate an authentic Bethesda-style orthographic Pip-Boy World Map for Last Light Island.

Matches vanilla Fallout 3 / New Vegas / Point Lookout world map visuals
(studied directly from dlc04worldmap.dds, dlc04bogmap.dds, dlc01pittworldmap.dds):
  - High-contrast satellite/orthographic greyscale render (R=G=B, auto-tints to Pip-Boy HUD):
    near-black water (~10-20), mottled coastal terrain (~30-95), sunlit roofs/piers (170-235),
    bright crisp white frame/ticks/crosshairs (230-255).
  - Target histogram matching DLC04WorldMap: p10 ~ 12, p50 ~ 35, p90 ~ 100, p99 ~ 185.
  - Real 49-cell VHGT heightfield relief + directional NW sun hillshade + multi-octave terrain
    mottling + SE cast shadows under every building, tree, mast, and pier.
  - ZERO baked-in text labels and ZERO compass rose (authentic vanilla style; avoids colliding
    with the Pip-Boy "Place Marker" UI).
  - Exact 1:1 coordinate lock matching LLRIslandFerry.esp WRLD 0E000810:
    MNAM=(1024, 1024, -1, 1, 1, -1), ONAM=(1.0, 0.0, 0.0), spanning [-4096..+8192]^2.
  - Writes 1024x1024 DXT5 (mips=0, 1,048,704 B matching dlc04worldmap.dds byte size).
"""
import math
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

import dds_dxt
import shore_ring

SIZE = 1024
CELL_MIN_X, CELL_MAX_X = -1, 1   # X = -4096 .. +8192 (12,288 u)
CELL_MIN_Y, CELL_MAX_Y = -1, 1   # Y = -4096 .. +8192 (12,288 u)
WX0 = CELL_MIN_X * 4096.0
WX1 = (CELL_MAX_X + 1) * 4096.0
WY0 = CELL_MIN_Y * 4096.0
WY1 = (CELL_MAX_Y + 1) * 4096.0
SPAN_X = WX1 - WX0
SPAN_Y = WY1 - WY0
FRAME_PAD = 78


def w2p(wx, wy):
    return (wx - WX0) / SPAN_X * SIZE, (WY1 - wy) / SPAN_Y * SIZE


def scale_u(dist_u):
    return dist_u / SPAN_X * SIZE


def make_fbm_noise(size, octaves, seed=1017):
    """Fast smooth multi-octave value noise via bilinear-upsampled Pillow L grids."""
    rng = random.Random(seed)
    acc = [0.0] * (size * size)
    amp_sum = 0.0
    for grid_n, amp in octaves:
        small = Image.new('L', (grid_n, grid_n))
        small.putdata([rng.randint(0, 255) for _ in range(grid_n * grid_n)])
        up = small.resize((size, size), Image.Resampling.BICUBIC)
        data = up.getdata()
        for i, v in enumerate(data):
            acc[i] += (v / 255.0 - 0.5) * amp
        amp_sum += amp
    return [v / max(1e-6, amp_sum) for v in acc]


def poly_crag(cx, cy, base_r, rng, verts=14, wob=0.28, aspect=1.0, rot=0.0):
    pts = []
    ca, sa = math.cos(rot), math.sin(rot)
    for k in range(verts):
        ang = 2.0 * math.pi * k / verts
        rr = base_r * (1.0 + rng.uniform(-wob, wob))
        lx = math.cos(ang) * rr * aspect
        ly = math.sin(ang) * rr
        pts.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    return pts


def render_worldmap(island_esp: Path, preview_dir: Path | None = None) -> Image.Image:
    _by_xy, _by_grid_cell, height_at, _refs = shore_ring.load_heightfield(island_esp)
    shore_items, _next_id, _centroid, _existing = shore_ring.generate(island_esp, start_fid=0x0F000900)

    # 1. Sample 512x512 elevation field + upscale smoothly to 1024x1024
    HALF = 512
    hz_lo = [0.0] * (HALF * HALF)
    for j in range(HALF):
        wy = WY1 - (j + 0.5) / HALF * SPAN_Y
        row_o = j * HALF
        for i in range(HALF):
            wx = WX0 + (i + 0.5) / HALF * SPAN_X
            z = height_at(wx, wy)
            hz_lo[row_o + i] = -900.0 if z is None else z

    # Multi-octave organic mottling matching Point Lookout marsh/rock/scrub textures
    fbm_macro = make_fbm_noise(SIZE, [(16, 0.55), (36, 0.30), (72, 0.15)], seed=201)
    fbm_micro = make_fbm_noise(SIZE, [(96, 0.50), (192, 0.35), (384, 0.15)], seed=302)
    fbm_wave = make_fbm_noise(SIZE, [(18, 0.45), (52, 0.35), (120, 0.20)], seed=403)

    # Upsample heightfield cleanly to 1024 float-like lookup via 16-bit signed image? Simple bilinear in Python!
    def z_at(px, py):
        fx = max(0.0, min(HALF - 1.001, px * 0.5))
        fy = max(0.0, min(HALF - 1.001, py * 0.5))
        i0, j0 = int(fx), int(fy)
        tx, ty = fx - i0, fy - j0
        o = j0 * HALF + i0
        z0 = hz_lo[o] * (1.0 - tx) + hz_lo[o + 1] * tx
        z1 = hz_lo[o + HALF] * (1.0 - tx) + hz_lo[o + HALF + 1] * tx
        return z0 * (1.0 - ty) + z1 * ty

    # Compose mottled terrain base (dark ocean ~8..18, rich rocky/scrub land ~32..96)
    out_l = bytearray(SIZE * SIZE)
    z_grid = [0.0] * (SIZE * SIZE)
    for y in range(SIZE):
        ro = y * SIZE
        for x in range(SIZE):
            z = z_at(x, y)
            z_grid[ro + x] = z

    for y in range(SIZE):
        ro = y * SIZE
        ym = max(0, y - 2) * SIZE
        yp = min(SIZE - 1, y + 2) * SIZE
        for x in range(SIZE):
            idx = ro + x
            z = z_grid[idx]
            xm = max(0, x - 2)
            xp = min(SIZE - 1, x + 2)
            if z <= 0.0:
                # Near-black authentic Fallout water with delicate coastal shallows
                depth = min(1.0, max(0.0, -z / 520.0))
                val = 18.0 - 10.0 * depth + fbm_wave[idx] * 9.0
                if -55.0 <= z <= 0.0:
                    val += 14.0 * (1.0 + z / 55.0)
                elif -140.0 <= z < -55.0:
                    val += 5.0 * (1.0 + (z + 55.0) / 85.0)
                out_l[idx] = int(max(3, min(42, val)))
            else:
                # Directional NW sun hillshade (matching real Point Lookout relief!)
                dzdx = (z_grid[ro + xp] - z_grid[ro + xm]) / (4.0 * (SPAN_X / SIZE))
                dzdy = (z_grid[ym + x] - z_grid[yp + x]) / (4.0 * (SPAN_Y / SIZE))
                shade = (-dzdx * 0.72 + dzdy * 0.72) * 3.1
                elev = min(1.0, z / 320.0)
                # Crushed mottled coastal soil/grass/rock texture (zero flat vector look!)
                mottle = fbm_macro[idx] * 48.0 + fbm_micro[idx] * 42.0
                val = 42.0 + 36.0 * elev + 44.0 * shade + mottle
                # Wet shoreline stone/bank darkening & subtle eroded edge highlight
                if z < 22.0:
                    val = val * 0.72 + 20.0
                elif z < 44.0 and abs(shade) > 0.15:
                    val += 18.0 * max(0.0, shade)
                # Subtle worn scrub patches inside the island plateau
                if z > 120.0 and fbm_macro[idx] > 0.18:
                    val -= 14.0
                out_l[idx] = int(max(16, min(168, val)))

    base_l = Image.frombytes('L', (SIZE, SIZE), bytes(out_l))
    canvas = base_l.convert('RGBA')

    # Subtle worn dirt yard / lighthouse clearing & footpath tracks (drawn organically!)
    ground_ov = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    gdr = ImageDraw.Draw(ground_ov)
    # Gravel yard around generator shed & lighthouse skirt
    yx0, yy0 = w2p(3120.0, 2900.0)
    yx1, yy1 = w2p(4080.0, 1080.0)
    gdr.rounded_rectangle((yx0, yy0, yx1, yy1), radius=24, fill=(88, 88, 88, 120))
    lx, ly = w2p(2320.0, 2048.0)
    gdr.ellipse((lx - 72, ly - 72, lx + 72, ly + 72), fill=(86, 86, 86, 130))
    # Organic thin footpath tracks (matches Point Lookout trail tone ~110..145!)
    trails = [
        [(1540, 1850), (1860, 1860), (2080, 1940)],
        [(1950, 1820), (1840, 1380), (1710, 960), (1664, 840)],
        [(2520, 1960), (2940, 1840), (3360, 1660), (3660, 1480)],
        [(2940, 1840), (3180, 2320), (3310, 2700), (3328, 3072)],
        [(2280, 2500), (2180, 3040), (2112, 3685)],
    ]
    for pts in trails:
        ppts = [w2p(x, y) for x, y in pts]
        gdr.line(ppts, fill=(132, 132, 132, 155), width=6, joint='curve')
        gdr.line(ppts, fill=(64, 64, 64, 95), width=2, joint='curve')
    ground_ov = ground_ov.filter(ImageFilter.GaussianBlur(1.4))
    canvas = Image.alpha_composite(canvas, ground_ov)

    # 2. SE Directional Cast Shadow layer (gives authentic orthographic 3D depth like The Pitt / PL!)
    shd = Image.new('L', (SIZE, SIZE), 0)
    sdr = ImageDraw.Draw(shd)
    SH_X, SH_Y = 18, 16  # sun from NW -> shadows fall SE

    # Outer sea stacks (organic rock stacks shaded NW -> SE)
    rng = random.Random(1017)
    outer_rocks = [
        (-2400.0, -1600.0, 260.0),
        (-1900.0,  4500.0, 240.0),
        (-1420.0,  4920.0, 200.0),
        ( 4040.0,   480.0, 220.0),
        ( 5100.0,  4800.0, 240.0),
        ( 5400.0, -2100.0, 260.0),
    ]
    rock_polys = []
    for rx, ry, rad in outer_rocks:
        cx, cy = w2p(rx, ry)
        rr = max(6.0, scale_u(rad))
        p_out = poly_crag(cx, cy, rr * 1.15, rng, 16, 0.30, aspect=rng.uniform(0.85, 1.2), rot=rng.random() * math.pi)
        p_in = poly_crag(cx - 3, cy - 3, rr * 0.58, rng, 10, 0.25)
        rock_polys.append((p_out, p_in))
        sdr.polygon([(x + 8, y + 7) for x, y in p_out], fill=145)

    # Pier, lighthouse, greenhouse, shed, mast, trees shadows
    px0, py0 = w2p(-419.0, 2107.0)
    px1, py1 = w2p(1592.0, 1593.0)
    sdr.rectangle((px0 + 8, py0 + 10, px1 + 8, py1 + 10), fill=150)

    gx0, gy0 = w2p(1410.0, 848.0)
    gx1, gy1 = w2p(1918.0, -592.0)
    sdr.rectangle((gx0 + 14, gy0 + 12, gx1 + 14, gy1 + 12), fill=175)

    sx0, sy0 = w2p(3430.0, 2120.0)
    sx1, sy1 = w2p(3980.0, 1340.0)
    sdr.rectangle((sx0 + 16, sy0 + 13, sx1 + 16, sy1 + 13), fill=185)

    # Long dramatic lighthouse tower shadow stretching SE!
    lr = scale_u(610.0)
    sdr.polygon([
        (lx + lr * 0.55, ly - lr * 0.65),
        (lx + 115, ly + 88),
        (lx + 65, ly + 130),
        (lx - lr * 0.55, ly + lr * 0.68),
    ], fill=185)
    sdr.ellipse((lx - lr + 10, ly - lr + 10, lx + lr + 10, ly + lr + 10), fill=195)

    # Slender radio mast lattice shadow
    mx, my = w2p(3328.0, 3072.0)
    sdr.line((mx, my, mx + 86, my + 74), fill=175, width=7)

    # Real island trees (DLC04Tree01/02 exact coordinates!)
    trees = [
        (1460, 3260, 175), (2120, 3440, 165), (5380, -2060, 160),
        (3500, 320, 230), (3860, 2860, 225),
    ]
    for tx_w, ty_w, tr_w in trees:
        tx, ty = w2p(tx_w, ty_w)
        tr = scale_u(tr_w)
        sdr.ellipse((tx - tr + 10, ty - tr + 9, tx + tr + 10, ty + tr + 9), fill=155)

    shd = shd.filter(ImageFilter.GaussianBlur(4.2))
    shd_layer = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 255))
    shd_layer.putalpha(shd)
    canvas = Image.alpha_composite(canvas, shd_layer)

    # 3. Riprap rocky shoreline boulders (muted stone relief shaded from NW, NOT bright green bubbles!)
    rk = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    rkd = ImageDraw.Draw(rk)
    for item in shore_items:
        if item['base'] in shore_ring.CATTAILS:
            continue
        bx, by, _bz = item['pos']
        px, py = w2p(bx, by)
        r = max(2.2, scale_u(76.0 * item['scale']))
        p = poly_crag(px, py, r, rng, 7, 0.34, aspect=rng.uniform(0.75, 1.35), rot=rng.random() * math.pi)
        # Tiny dark underside shadow on SE side
        rkd.polygon([(x + 1.5, y + 1.5) for x, y in p], fill=(12, 12, 12, 145))
        tone = rng.randint(68, 108) if item['base'] != shore_ring.ROCK_RUBBLE else rng.randint(52, 82)
        rkd.polygon(p, fill=(tone, tone, tone, 215), outline=(tone + 34, tone + 34, tone + 34, 150))
    rk = rk.filter(ImageFilter.GaussianBlur(1.0))
    canvas = Image.alpha_composite(canvas, rk)

    # 4. Outer sea stacks painted with realistic rocky NW-lit highlights (soft edges, no sharp outlines)
    stk = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    sdr2 = ImageDraw.Draw(stk)
    for p_out, p_in in rock_polys:
        sdr2.polygon(p_out, fill=(56, 56, 56, 225), outline=(88, 88, 88, 105), width=1)
        sdr2.polygon(p_in, fill=(98, 98, 98, 210), outline=(128, 128, 128, 95), width=1)
    stk = stk.filter(ImageFilter.GaussianBlur(1.1))
    canvas = Image.alpha_composite(canvas, stk)
    dr = ImageDraw.Draw(canvas)

    # 5. Realistic weathered trees (cluster canopy lobes with NW highlights)
    for tx_w, ty_w, tr_w in trees:
        tx, ty = w2p(tx_w, ty_w)
        tr = scale_u(tr_w)
        for _ in range(9):
            ox = rng.uniform(-tr * 0.45, tr * 0.45)
            oy = rng.uniform(-tr * 0.45, tr * 0.45)
            lr_t = tr * rng.uniform(0.32, 0.56)
            lit = 54 + int(max(0.0, (-ox - oy) / max(1.0, tr)) * 42)
            dr.ellipse((tx + ox - lr_t, ty + oy - lr_t, tx + ox + lr_t, ty + oy + lr_t),
                       fill=(lit, lit, lit, 225), outline=(max(20, lit - 24), max(20, lit - 24), max(20, lit - 24), 160))

    # 6. Overhead orthographic buildings & piers (crisp sunlit roofs + plank/rib detail!)
    # (a) Main wooden pier (DLC04Boardwalk05: weathered bright planks + dark gaps)
    dr.rectangle((px0, py0, px1, py1), fill=(112, 112, 112, 255), outline=(218, 218, 218, 255), width=2)
    for wx_p in range(-390, 1580, 72):
        xp, _ = w2p(wx_p, 1850.0)
        tone = rng.randint(128, 178)
        dr.line((xp, py0 + 2, xp, py1 - 2), fill=(tone, tone, tone, 240), width=3)
        dr.line((xp + 2, py0 + 2, xp + 2, py1 - 2), fill=(48, 48, 48, 180), width=1)
    # Stringer edges lit on NW, shaded on SE
    dr.line((px0, py0 + 1, px1, py0 + 1), fill=(225, 225, 225, 255), width=2)
    dr.line((px0, py1 - 1, px1, py1 - 1), fill=(72, 72, 72, 255), width=2)
    # Moored skiff hull tucked alongside west end
    bsx, bsy = w2p(-510.0, 1850.0)
    dr.polygon([(bsx - 6, bsy - 10), (bsx, bsy - 20), (bsx + 6, bsy - 10),
                (bsx + 6, bsy + 14), (bsx - 6, bsy + 14)],
               fill=(206, 206, 206, 255), outline=(36, 36, 36, 255))
    dr.line((bsx, bsy - 16, bsx, bsy + 11), fill=(75, 75, 75, 210), width=1)
    # Channel buoys
    for bx, by in [(-710.0, 1460.0), (-710.0, 2240.0)]:
        px, py = w2p(bx, by)
        dr.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(75, 75, 75, 255), outline=(225, 225, 225, 255), width=2)
        dr.ellipse((px - 1, py - 1, px + 1, py + 1), fill=(245, 245, 245, 255))

    # (b) Greenhouse (pitched glass roof: NW slope brighter, SE slope shaded, structural ribs!)
    mid_gx = (gx0 + gx1) * 0.5
    dr.rectangle((gx0, gy0, mid_gx, gy1), fill=(168, 168, 168, 255))
    dr.rectangle((mid_gx, gy0, gx1, gy1), fill=(108, 108, 108, 255))
    for wy_r in range(-520, 820, 130):
        _, yr = w2p(1664.0, wy_r)
        dr.line((gx0 + 1, yr, gx1 - 1, yr), fill=(225, 225, 225, 210), width=1)
    dr.rectangle((gx0, gy0, gx1, gy1), outline=(235, 235, 235, 255), width=2)
    dr.line((mid_gx, gy0, mid_gx, gy1), fill=(245, 245, 245, 255), width=2)

    # (c) Generator shed yard pad + pitched corrugated metal roof
    yx0, yy0 = w2p(3260.0, 2720.0)
    yx1, yy1 = w2p(4020.0, 1130.0)
    dr.rectangle((yx0, yy0, yx1, yy1), fill=(92, 92, 92, 195), outline=(175, 175, 175, 210), width=1)
    mid_sx = (sx0 + sx1) * 0.5
    dr.rectangle((sx0, sy0, mid_sx, sy1), fill=(184, 184, 184, 255))
    dr.rectangle((mid_sx, sy0, sx1, sy1), fill=(116, 116, 116, 255))
    for ry_c in range(int(sy0) + 4, int(sy1), 5):
        dr.line((sx0 + 1, ry_c, sx1 - 1, ry_c), fill=(72, 72, 72, 85), width=1)
    dr.rectangle((sx0, sy0, sx1, sy1), outline=(238, 238, 238, 255), width=2)
    dr.line((mid_sx, sy0, mid_sx, sy1), fill=(246, 246, 246, 255), width=2)
    # West-facing consoles
    for kx, ky in [(3280.0, 2680.0), (3300.0, 2400.0)]:
        px, py = w2p(kx, ky)
        dr.rectangle((px - 4, py - 7, px + 4, py + 7), fill=(215, 215, 215, 255), outline=(40, 40, 40, 255))

    # (d) Radio mast steel lattice base (clean overhead truss X, no fake concentric sonar rings!)
    dr.rectangle((mx - 10, my - 10, mx + 10, my + 10), fill=(96, 96, 96, 240), outline=(232, 232, 232, 255), width=2)
    dr.line((mx - 10, my - 10, mx + 10, my + 10), fill=(242, 242, 242, 255), width=2)
    dr.line((mx + 10, my - 10, mx - 10, my + 10), fill=(242, 242, 242, 255), width=2)
    dr.ellipse((mx - 3, my - 3, mx + 3, my + 3), fill=(255, 255, 255, 255))

    # (e) Hero Lighthouse tower (layered NW-lit stone collar, iron gallery rail, domed lantern room!)
    # Outer weathered concrete base shaded NW -> SE
    for k in range(18):
        ang = 2.0 * math.pi * k / 18.0
        a2 = 2.0 * math.pi * (k + 1.05) / 18.0
        lit = 148 + int((-math.cos(ang) * 0.65 - math.sin(ang) * 0.65) * 62)
        dr.pieslice((lx - lr, ly - lr, lx + lr, ly + lr),
                    math.degrees(ang), math.degrees(a2), fill=(lit, lit, lit, 255))
    dr.ellipse((lx - lr, ly - lr, lx + lr, ly + lr), outline=(236, 236, 236, 255), width=2)
    # Recessed gallery deck ring
    gr = lr * 0.66
    dr.ellipse((lx - gr, ly - gr, lx + gr, ly + gr), fill=(92, 92, 92, 255), outline=(218, 218, 218, 255), width=2)
    # Upper sunlit iron roof dome + Fresnel lantern core
    dr_r = lr * 0.42
    dr.ellipse((lx - dr_r, ly - dr_r, lx + dr_r, ly + dr_r), fill=(185, 185, 185, 255), outline=(248, 248, 248, 255), width=2)
    dr.ellipse((lx - dr_r * 0.46, ly - dr_r * 0.46, lx + dr_r * 0.46, ly + dr_r * 0.46), fill=(250, 250, 250, 255))

    # Subtle authentic satellite film grain across the whole map
    grain = make_fbm_noise(SIZE, [(256, 0.5), (512, 0.5)], seed=707)
    g_im = canvas.convert('L')
    gp = bytearray(g_im.tobytes())
    for i in range(len(gp)):
        gp[i] = max(0, min(255, int(gp[i] + grain[i] * 14.0)))
    canvas = Image.frombytes('L', (SIZE, SIZE), bytes(gp)).convert('RGBA')

    # 7. Exact Bethesda fine white grid + ruler ticks + 4 corner registration crosshairs
    grid_ov = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid_ov)
    f0, f1 = FRAME_PAD, SIZE - FRAME_PAD
    n_grid = 20  # fine crisp Fallout survey grid density matching DLC04WorldMap!
    step_px = (f1 - f0) / n_grid
    for k in range(1, n_grid):
        p = f0 + k * step_px
        col = (242, 242, 242, 68 if k % 5 == 0 else 42)
        gd.line((p, f0, p, f1), fill=col, width=1)
        gd.line((f0, p, f1, p), fill=col, width=1)
    canvas = Image.alpha_composite(canvas, grid_ov)

    dr = ImageDraw.Draw(canvas)
    # Soft bright misty rounded outer frame halo (matched to DLC04WorldMap brightness)
    haze = Image.new('L', (SIZE, SIZE), 0)
    ImageDraw.Draw(haze).rounded_rectangle((12, 12, SIZE - 13, SIZE - 13), radius=104, fill=255)
    ImageDraw.Draw(haze).rounded_rectangle((f0 + 2, f0 + 2, f1 - 2, f1 - 2), radius=8, fill=0)
    haze = haze.filter(ImageFilter.GaussianBlur(22.0))
    canvas = Image.composite(Image.new('RGBA', (SIZE, SIZE), (218, 218, 218, 255)), canvas, haze.point(lambda v: int(v * 0.42)))
    dr = ImageDraw.Draw(canvas)

    # Crisp bright white inner border + ruler ticks + mid-edge ticks + corner target circles
    dr.rectangle((f0, f0, f1, f1), outline=(250, 250, 250, 255), width=2)
    dr.rectangle((f0 + 8, f0 + 8, f1 - 8, f1 - 8), outline=(215, 215, 215, 165), width=1)
    for t in range(1, 40):
        pos = f0 + (f1 - f0) * t / 40.0
        tk = 12 if t % 2 == 0 else 6
        dr.line((pos, f0, pos, f0 + tk), fill=(250, 250, 250, 245), width=1)
        dr.line((pos, f1 - tk, pos, f1), fill=(250, 250, 250, 245), width=1)
        dr.line((f0, pos, f0 + tk, pos), fill=(250, 250, 250, 245), width=1)
        dr.line((f1 - tk, pos, f1, pos), fill=(250, 250, 250, 245), width=1)
    mid = SIZE // 2
    for d in [(mid, f0 - 18, mid, f0 + 20), (mid, f1 - 20, mid, f1 + 18),
              (f0 - 18, mid, f0 + 20, mid), (f1 - 20, mid, f1 + 18, mid)]:
        dr.line(d, fill=(255, 255, 255, 255), width=2)
    for cx, cy in [(48, 48), (SIZE - 48, 48), (48, SIZE - 48), (SIZE - 48, SIZE - 48)]:
        dr.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), outline=(252, 252, 252, 255), width=2)
        dr.line((cx - 28, cy, cx + 28, cy), fill=(252, 252, 252, 235), width=1)
        dr.line((cx, cy - 28, cx, cy + 28), fill=(252, 252, 252, 235), width=1)

    # 8. Soft rounded outer alpha mask matching DLC04WorldMap.dds
    mask = Image.new('L', (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle((10, 10, SIZE - 11, SIZE - 11), radius=108, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(9.0))
    canvas.putalpha(mask)

    if preview_dir is not None:
        preview_dir.mkdir(parents=True, exist_ok=True)
        canvas.save(preview_dir / 'LastLightWorldMap_raw.png')
        # Histogram QA print matching dlc04worldmap stats
        g = canvas.convert('L')
        hist = g.histogram(); tot = sum(hist)
        def pct(q):
            s = 0
            for v, c in enumerate(hist):
                s += c
                if s >= tot * q: return v
            return 255
        print(f"Map lum histogram: p10={pct(0.1)} p50={pct(0.5)} p90={pct(0.9)} p99={pct(0.99)} (DLC04 ref: 14, 37, 103, 187)")
        bg = Image.new('RGBA', (SIZE, SIZE), (4, 14, 8, 255))
        comp = Image.alpha_composite(bg, canvas).convert('RGB')
        r_ch, g_ch, b_ch = comp.split()
        green_sim = Image.merge('RGB', (
            r_ch.point(lambda v: int(v * 0.14)),
            g_ch.point(lambda v: min(255, int(v * 0.96 + 8))),
            b_ch.point(lambda v: int(v * 0.30)),
        ))
        green_sim.save(preview_dir / 'LastLightWorldMap_pipboy_sim.png')
    return canvas


def main():
    if len(sys.argv) < 2:
        raise SystemExit('Usage: build_worldmap.py <out_dds> [preview_dir]')
    out_dds = Path(sys.argv[1])
    preview_dir = Path(sys.argv[2]) if len(sys.argv) >= 3 else None
    island_esp = Path('mods/Last Light - Mercer Landing/LastLightIsland.esp')
    if not island_esp.exists():
        raise SystemExit(f'Missing {island_esp} (run from Games/TTW)')
    im = render_worldmap(island_esp, preview_dir)
    out_dds.parent.mkdir(parents=True, exist_ok=True)
    dds_dxt.save_dds(im, out_dds, fmt='DXT5', mipmaps=False)
    print(f'Wrote {out_dds} ({out_dds.stat().st_size:,} bytes, 1024x1024 DXT5 mips=0)')


if __name__ == '__main__':
    main()
