"""Point Lookout harbor signpost for the Last Light skiff berth.

Single-post cantilevered Chesapeake pier sign:
  - Sturdy weathered oak mooring post bolted to 17E's flat west rim (x=0, y=0, z=0..124)
  - Wrought-iron cross-arm + diagonal brace extending west (-X) over the skiff bow
  - Double-sided 3-plank painted harbor board (68 x 42 u) readable from both
    the Duchess Gambit approach (-Y) and the Point Lookout boardwalk (+Y),
    with the studioflag.dds lighthouse medallion inset cleanly on both faces
  - Single warm hooded dock lantern centered above the hanging board
"""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw, ImageFont, ImageChops


# Hanging board dimensions (local Gamebryo units)
BOARD_CX = -41.0
BOARD_W = 68.0
BOARD_LEFT = BOARD_CX - BOARD_W / 2.0   # -75.0
BOARD_RIGHT = BOARD_CX + BOARD_W / 2.0  #  -7.0
BOARD_Z_CENTER = 82.0
PLANK_H = 13.6
PLANK_STEP = 14.0
HALF_D = 2.0
BADGE_RADIUS = 9.0
BADGE_INSET = 11.5  # from viewer's left edge on each face


def paint():
    rng = Random(1017)
    sheet = Image.new('RGB', (2048, 1024), '#604637')
    d = ImageDraw.Draw(sheet)
    cream = '#fff0c8'
    red = '#b9472c'
    ochre = '#efb156'
    for i, col in enumerate(('#284847', '#25433f', '#213c39')):
        d.rectangle((0, 240 * i, 2047, 240 * i + 239), col)
    d.rounded_rectangle((26, 23, 2021, 696), 28, outline=ochre, width=8)
    d.rounded_rectangle((41, 38, 2006, 681), 22, outline=cream, width=4)

    def line(text, cx, cy, width, size, font, color, shadow=0):
        face = '/usr/share/fonts/opentype/urw-base35/' + font + '.otf'
        while True:
            f = ImageFont.truetype(face, size)
            if d.textlength(text, font=f) <= width:
                break
            size -= 1
        l, t, r, b = d.textbbox((0, 0), text, font=f)
        x, y = cx - (l + r) / 2, cy - (t + b) / 2
        if shadow:
            d.text((x + shadow, y + shadow), text, font=f, fill=red)
        d.text((x, y), text, font=f, fill=color)

    # Material swatches: oak, pine, iron, rust, black, brass
    for j, c in enumerate(('#674634', '#925b39', '#393835', '#84412e', '#27231e', '#b18652')):
        x = 768 + 208 * j
        d.rectangle((x, 732, x + 207, 1023), c)

    # Layer 1: wood grain UNDER the painted lettering so strokes never slash across letters
    for _ in range(4500):
        x = rng.randrange(2048)
        y = rng.randrange(1024)
        n = rng.choice((-20, -13, 9, 15))
        col = tuple(max(0, min(255, c + n)) for c in sheet.getpixel((x, y)))
        d.line((x, y, x + rng.randrange(1, 58), y), col, width=rng.choice((1, 1, 2)))

    # Re-paint crisp border outlines and red footer plaque over the background grain
    d.rounded_rectangle((26, 23, 2021, 696), 28, outline=ochre, width=8)
    d.rounded_rectangle((41, 38, 2006, 681), 22, outline=cream, width=4)
    d.rounded_rectangle((635, 514, 1958, 657), 16, fill=red, outline=ochre, width=6)

    # Layer 2: razor-sharp destination lettering on top of the grain
    text_cx = 1320
    line('S K I F F   T O', text_cx, 84, 1180, 82, 'NimbusSansNarrow-Bold', cream, 4)
    line('M E R C E R', text_cx, 206, 1210, 152, 'URWBookman-Demi', cream, 6)
    line('LANDING', text_cx, 382, 1310, 210, 'URWBookman-Demi', cream, 8)
    line('LAST LIGHT RADIO  /  101.7 FM', 1296, 586, 1260, 96, 'NimbusSansNarrow-Bold', cream)

    # Layer 3: restrained coastal salt-spray chips & fine paper/paint grain
    for _ in range(700):
        x = rng.randrange(2048)
        y = rng.randrange(720)
        d.line((x, y, x + rng.randrange(2, 7), y), rng.choice(('#7d5f41', '#4d3727', '#26332e')), width=1)
    grain = Image.frombytes('L', sheet.size, rng.randbytes(2048 * 1024)).point(lambda x: 238 + x // 16)
    return ImageChops.multiply(sheet, grain.convert('RGB'))


def double_sided_plank(m, uvs, j, cx, w, z_plank, h=PLANK_H, half_d=HALF_D):
    """Add one horizontal oak plank with non-mirrored painted + badge faces on both -Y and +Y."""
    left, right = cx - w / 2.0, cx + w / 2.0
    low, high = z_plank - h / 2.0, z_plank + h / 2.0

    # Oak body gives edges, top, and bottom; replace both -Y (first) and +Y (third) faces.
    first = len(m.faces['paint'])
    m.box('oak', cx, 0, z_plank, w, half_d * 2.0, h)
    # In island_models.box: j=0 is -Y, j=1 is +X, j=2 is +Y, j=3 is -X.
    del m.faces['paint'][first + 2]
    del m.faces['paint'][first]

    def emit_face(sign_y):
        # sign_y == -1: front facing south (-Y), viewer left = -X (left -> right)
        # sign_y == +1: back facing north (+Y), viewer left = +X (right -> left)
        y_pos = sign_y * half_d
        mid_x = (left + BADGE_INSET) if sign_y < 0 else (right - BADGE_INSET)

        def edge(zh):
            half = max(0.04, BADGE_RADIUS * (max(0.0, 1.0 - ((zh - BOARD_Z_CENTER) / BADGE_RADIUS) ** 2)) ** 0.5)
            return mid_x - half, mid_x + half

        def plank_uv(xu, zh):
            horiz = (xu - left) if sign_y < 0 else (right - xu)
            return 2.0 + 2043.0 * horiz / w, 480.0 * j + 2.0 + 476.0 * (high - zh) / h

        def banner_uv(xu, zh):
            dx = (xu - mid_x) if sign_y < 0 else (mid_x - xu)
            # Match mercer_landing.py aspect ratio for studioflag.dds medallion
            return 1024.0 + 846.0 * dx / BADGE_RADIUS, 700.0 - 600.0 * (zh - BOARD_Z_CENTER) / BADGE_RADIUS

        def piece(material, x_pair_a, x_pair_b, za, zb, uv_fn):
            xa1, xa2 = x_pair_a
            xb1, xb2 = x_pair_b
            if sign_y < 0:
                coords = [(xa1, za), (xa2, za), (xb2, zb), (xb1, zb)]
            else:
                # Reverse horizontal order so normal is (0, +1, 0) and text reads left-to-right
                coords = [(xa2, za), (xa1, za), (xb1, zb), (xb2, zb)]
            key = ('ferry', len(uvs))
            uvs[key] = [uv_fn(u, zh) for u, zh in coords]
            m.faces.setdefault(material, []).append((key, *[(u, y_pos, zh) for u, zh in coords]))

        bottom = max(low, BOARD_Z_CENTER - BADGE_RADIUS)
        top = min(high, BOARD_Z_CENTER + BADGE_RADIUS)
        if bottom > low:
            piece('paint', (left, right), (left, right), low, bottom, plank_uv)
        if high > top:
            piece('paint', (left, right), (left, right), top, high, plank_uv)
        if top > bottom:
            levels = [bottom + (top - bottom) * i / 16 for i in range(17)]
            for a, b in zip(levels, levels[1:]):
                la, ra = edge(a)
                lb, rb = edge(b)
                if sign_y < 0:
                    piece('paint', (left, la), (left, lb), a, b, plank_uv)
                    piece('cloth', (la, ra), (lb, rb), a, b, banner_uv)
                    piece('paint', (ra, right), (rb, right), a, b, plank_uv)
                else:
                    piece('paint', (ra, right), (rb, right), a, b, plank_uv)
                    piece('cloth', (la, ra), (lb, rb), a, b, banner_uv)
                    piece('paint', (left, la), (left, lb), a, b, plank_uv)

    emit_face(-1)
    emit_face(+1)


def render_proof(sheet, banner_path, out_dir, mesh_path):
    """Render both a crisp board face proof and an elevation/front wireframe proof."""
    from pyffi.formats.nif import NifFormat as N

    face = sheet.crop((0, 0, 2048, 720)).convert('RGBA')
    banner = Image.open(banner_path).convert('RGBA')
    # Place circular mask preview matching the mesh badge UV projection
    badge_px_r = int(round(2048 * BADGE_RADIUS / BOARD_W))
    badge_cx_px = int(round(2048 * BADGE_INSET / BOARD_W))
    badge_cy_px = 360
    # Crop central circle corresponding to u in [1024-846..1024+846]/2048, v in [100..1300]/2048
    bw, bh = banner.size
    crop = banner.crop((int(bw * 178 / 2048), int(bh * 100 / 2048), int(bw * 1870 / 2048), int(bh * 1300 / 2048)))
    crop = crop.resize((badge_px_r * 2, badge_px_r * 2), Image.Resampling.LANCZOS)
    mask = Image.new('L', (badge_px_r * 2, badge_px_r * 2), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, badge_px_r * 2 - 1, badge_px_r * 2 - 1), fill=255)
    face.paste(crop, (badge_cx_px - badge_px_r, badge_cy_px - badge_px_r), mask)
    face.save(out_dir / 'Ferry-Sign.png')

    # Silhouette / wireframe proof from the actual emitted NIF vertices
    d = N.Data()
    with open(mesh_path, 'rb') as f:
        d.read(f)
    canvas = Image.new('RGB', (1200, 620), '#1f282c')
    dr = ImageDraw.Draw(canvas)
    dr.text((24, 16), 'FRONT VIEW (-Y -> +Y, facing Duchess Gambit)   |   POST at x=0, ARM west (-X)', fill='#f3dba6')
    dr.text((700, 16), 'SIDE VIEW (west rim edge, Y vs Z)', fill='#f3dba6')
    # Water & deck baseline
    def pt_front(x, z):
        return (int(500 + x * 4.2), int(560 - z * 3.8))
    def pt_side(y, z):
        return (int(920 + y * 5.0), int(560 - z * 3.8))
    dr.line((40, 560, 640, 560), fill='#5b736c', width=2)
    dr.line((720, 560, 1140, 560), fill='#5b736c', width=2)
    for blk in d.blocks:
        if isinstance(blk, N.NiTriShapeData):
            vs = blk.vertices
            for t in blk.triangles:
                p = [vs[i] for i in (t.v_1, t.v_2, t.v_3)]
                col = '#d8b46a' if len(blk.triangles) > 6 else '#9fb7b3'
                # front
                fp = [pt_front(v.x, v.z) for v in p]
                dr.line(fp + [fp[0]], fill=col, width=1)
                # side
                sp = [pt_side(v.y, v.z) for v in p]
                dr.line(sp + [sp[0]], fill=col, width=1)
    # Mark deck edge and skiff water clearance line
    dr.text((50, 570), 'Board: 68 x 42 u double-sided  |  Total height: 138.5 u  |  Post-only Havok box', fill='#9fb7b3')
    canvas.save(out_dir / 'Ferry-Sign-Wireframe.png')


def build(out, banner_path=None):
    import island_models as m
    from dds_dxt import save_dds
    out = Path(out)
    tex = out / 'textures/llr'
    tex.mkdir(parents=True, exist_ok=True)
    sheet = paint()
    save_dds(sheet, tex / 'ferry.dds', fmt='DXT1', mipmaps=True)
    if banner_path is None:
        banner_path = Path('/media/aaron/FA601A4A601A0E4F/Games/TTW/mods/Last Light - Mercer Landing/textures/llr/studioflag.dds')

    m.mesh_dir = out / 'meshes/llr'
    m.mesh_dir.mkdir(parents=True, exist_ok=True)
    m.faces = {}
    for j, key in enumerate(('oak', 'pine', 'iron', 'rust', 'black', 'brass')):
        x = 768 + 208 * j
        m.RECT[key] = (x + 6, 1480, x + 198, 2034)
    m.RECT['lamp'] = (1800, 1158, 2040, 1336)  # warm glow tile in harbor.dds (BSShaderNoLightingProperty)
    box, rod = m.box, m.rod

    # 1. Single sturdy weathered oak mooring post (z=0..132)
    box('oak', 0, 0, 66, 10, 10, 132)
    box('iron', 0, 0, 6, 12.4, 12.4, 12)
    box('rust', 0, 0, 13, 14.4, 14.4, 2)
    for sx in (-1, 1):
        for z in (4, 9):
            rod('brass', (sx * 6.0, -4.0, z), (sx * 6.0, -6.4, z), 0.9, 6)
            rod('brass', (sx * 6.0, 4.0, z), (sx * 6.0, 6.4, z), 0.9, 6)
    # Iron post cap & small brass finial collar
    box('iron', 0, 0, 133.5, 12.4, 12.4, 3)
    rod('rust', (0, 0, 135), (0, 0, 137), 3.6, 8)
    rod('brass', (0, 0, 137), (0, 0, 138.5), 2.1, 8)

    # 2. Wrought-iron cantilevered cross-arm extending west (-X) over the water
    box('iron', -35, 0, 114, 82, 4, 4)          # spans x=-76..+6
    box('rust', 6.5, 0, 114, 2.2, 5.2, 5.2)    # east backplate bolt cap
    rod('iron', (-76, 0, 114), (-78.5, 0, 114), 2.6, 8)  # west tip knob
    rod('rust', (-76.5, 0, 114), (-76.5, 0, 111.5), 1.4, 8)
    # Overhead wrought-iron tension stay rod ABOVE the arm (zero board overlap)
    rod('iron', (-5, 0, 130), (-36, 0, 115.5), 1.4, 8)
    box('rust', -5.5, 0, 130, 3.0, 5.2, 4.2)
    box('rust', -36, 0, 115.8, 4.2, 5.0, 2.8)
    # Two iron hanger straps suspending the 3-plank board from the arm
    for hx in (-20.0, -62.0):
        rod('iron', (hx, 0, 112), (hx, 0, 102.4), 1.15, 8)
        box('rust', hx, 0, 112.0, 4.2, 5.0, 2.4)
        box('iron', hx, -2.3, 101.2, 3.2, 1.0, 4.2)
        box('iron', hx, 2.3, 101.2, 3.2, 1.0, 4.2)
        rod('brass', (hx, -2.6, 100.6), (hx, -3.2, 100.6), 0.65, 6)
        rod('brass', (hx, 2.6, 100.6), (hx, 3.2, 100.6), 0.65, 6)

    # 3. Double-sided hanging 3-plank harbor board (68 x 42 u, centered at x=-41, z=82)
    uvs = {}
    for j, z_plank in enumerate((96.0, 82.0, 68.0)):
        double_sided_plank(m, uvs, j, BOARD_CX, BOARD_W, z_plank)
        # Small corner iron tie straps + brass rivets holding the planks together
        for ex in (BOARD_LEFT + 3.0, BOARD_RIGHT - 3.0):
            for sy in (-1, 1):
                rod('black', (ex, sy * 2.0, z_plank), (ex, sy * 2.8, z_plank), 1.0, 6)
                rod('brass', (ex, sy * 2.7, z_plank), (ex, sy * 3.1, z_plank), 0.55, 6)
    # Vertical iron edge battens keeping the 3 planks rigid
    for ex in (BOARD_LEFT + 3.0, BOARD_RIGHT - 3.0):
        box('black', ex, 0, BOARD_Z_CENTER, 1.8, 5.0, 39.0)

    # 4. Single warm hooded pier lamp centered above the board (x=-41, y=0)
    m.line('black', [(0, -5.2, 12), (0, -5.2, 118.5), (-41, -5.2, 118.5), (-41, 0, 118.5), (-41, 0, 116.0)], 0.95)
    rod('iron', (-41, 0, 115.5), (-41, 0, 119.5), 2.5, 8)
    rod('rust', (-41, 0, 112.5), (-41, 0, 115.5), 9.5, 16)
    rod('lamp', (-41, 0, 107.8), (-41, 0, 112.5), 3.4, 12)
    for ox, oy in ((-4.2, 0), (4.2, 0), (0, -4.2), (0, 4.2)):
        rod('iron', (-41 + ox, oy, 106.8), (-41 + ox, oy, 112.8), 0.35, 6)

    m.emit('FerrySign', dock=True, face_uvs=uvs, diffuse=b'textures\\llr\\ferry.dds')

    mesh_path = out / 'meshes/llr/FerrySign.nif'
    preview_dir = out / 'preview'
    preview_dir.mkdir(parents=True, exist_ok=True)
    render_proof(sheet, banner_path, preview_dir, mesh_path)

    # Report exact bounds for build_ferry.py OBND
    from pyffi.formats.nif import NifFormat as N
    d = N.Data()
    with open(mesh_path, 'rb') as f:
        d.read(f)
    xs, ys, zs = [], [], []
    uv_min, uv_max = [9.0, 9.0], [-9.0, -9.0]
    for b in d.blocks:
        if isinstance(b, N.NiTriShapeData):
            for v in b.vertices:
                xs.append(v.x); ys.append(v.y); zs.append(v.z)
            for uv in b.uv_sets[0]:
                uv_min[0] = min(uv_min[0], uv.u); uv_min[1] = min(uv_min[1], uv.v)
                uv_max[0] = max(uv_max[0], uv.u); uv_max[1] = max(uv_max[1], uv.v)
    print(f'FerrySign.nif built ({mesh_path.stat().st_size:,} bytes)')
    print(f'  Bounds: X=[{min(xs):.2f}, {max(xs):.2f}] Y=[{min(ys):.2f}, {max(ys):.2f}] Z=[{min(zs):.2f}, {max(zs):.2f}]')
    print(f'  UV range: u=[{uv_min[0]:.4f}, {uv_max[0]:.4f}] v=[{uv_min[1]:.4f}, {uv_max[1]:.4f}]')


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2:
        raise SystemExit('Usage: ferry_sign.py <out_dir>')
    build(sys.argv[1])
