"""Render polished Trailer v5 Pip-Boy -> CRT logo finale using 100% REAL Fallout: New Vegas
Pip-Boy SFX (extracted locally from Fallout - Sound.bsa into scratch/trailer/pb_sfx, NOT
redistributed in the mod zip) + frame-synchronized CRT flicker & audio crackle-out to black.
"""
import array
import math
import random
import subprocess
import wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops

OUT = Path('/home/aaron/.gemini/antigravity/brain/4777146e-7cf0-4d9e-b36a-b534138336eb/scratch/trailer')
MATCH = OUT / 'match'
PB = OUT / 'pb_sfx'
R5 = '/home/aaron/2026-12-23 18-17-56.mp4'
STATIC_MP3 = '/home/aaron/Downloads/Wasteland Static.mp3'
MUSIC = '/media/aaron/FA601A4A601A0E4F/Games/TTW/RadioDominion/music-inbox/The_Lantern_in_the_Valley.mp3'
SURF = '/media/aaron/FA601A4A601A0E4F/Games/TTW/mods/Last Light - Mercer Landing/sound/fx/llr/nightSurf.wav'

PREVIEW = Path('/home/aaron/Videos/Last-Light-Finale-v5-Preview.mp4')
PREVIEW_TMP = OUT / 'finale_v5_preview_tmp.mp4'
SFX_WAV = OUT / 'finale_v5_sfx_only.wav'
MIX_WAV = OUT / 'finale_v5_mix.wav'
VID_ONLY = OUT / 'crt_finale_v5_video.mp4'

W, H, FPS = 1280, 720, 30
TOTAL_FIN = 366  # 12.20s: clean beam -> raise -> tune -> hold -> morph -> full hold -> crackle-out -> black
SR = 48000
DUR = TOTAL_FIN / FPS

# Key frame timings (verified on R5 luminance jump!)
F_ARM = 81     # 2.70s: exact frame Pip-Boy arm enters frame from bottom (d=10.0)
F_ON = 95      # 3.17s: CRT horizontal phosphor beam ignites
F_LOCK = 116   # 3.87s: 101.7 FM snaps sharp inside Pip-Boy glass
F_MORPH0 = 150 # 5.00s: +1.13s hold ends, 1.254x pixel-locked morph starts
F_MORPH1 = 190 # 6.33s: full-screen logo hold starts (3.60s clean hold!)
F_CRK0 = 298   # 9.93s: crackle-out flicker begins
F_BLACK = 353  # 11.77s: dead black + 0.43s silence tail

# Single source of truth driving BOTH video flicker/static AND audio crackle/dropout!
# frame -> (gain, x_shift_px, snow_level_0_to_1, v_squeeze_1_to_0, h_squeeze_1_to_0)
CRACKLE = {
    # Initial subtle warning sputter
    302: (0.45, -3, 0.45, 1.00, 1.00),
    303: (0.86,  2, 0.20, 1.00, 1.00),
    304: (0.62,  0, 0.30, 1.00, 1.00),
    # Second sharper stutter
    314: (0.28,  4, 0.65, 1.00, 1.00),
    315: (0.88, -2, 0.22, 1.00, 1.00),
    316: (0.36,  1, 0.55, 1.00, 1.00),
    317: (0.94,  0, 0.08, 1.00, 1.00),
    # Losing signal heavily
    323: (0.14, -5, 0.85, 1.00, 1.00),
    324: (0.74,  3, 0.45, 1.00, 1.00),
    325: (0.06,  0, 0.90, 1.00, 1.00),
    326: (0.58, -4, 0.65, 1.00, 1.00),
    327: (0.22,  2, 0.80, 1.00, 1.00),
    328: (0.04,  0, 0.50, 0.96, 1.00),
    # Dying CRT raster collapses vertically toward phosphor sliver
    329: (0.46,  1, 0.72, 0.82, 1.00),
    330: (0.12, -2, 0.60, 0.65, 1.00),
    331: (0.38,  0, 0.55, 0.46, 1.00),
    332: (0.18,  2, 0.42, 0.30, 1.00),
    333: (0.34, -1, 0.35, 0.18, 1.00),
    334: (0.08,  0, 0.22, 0.10, 1.00),
    335: (0.30,  0, 0.18, 0.06, 0.94),
    336: (0.22,  0, 0.15, 0.04, 0.80),
    337: (0.16,  0, 0.10, 0.03, 0.62),
    338: (0.28,  0, 0.08, 0.03, 0.44),
    339: (0.10,  0, 0.06, 0.02, 0.30),
    340: (0.22,  0, 0.05, 0.02, 0.20),
    341: (0.14,  0, 0.04, 0.02, 0.13),
    342: (0.09,  0, 0.03, 0.015, 0.08),
    343: (0.12,  0, 0.02, 0.015, 0.05),
    344: (0.06,  0, 0.02, 0.015, 0.03),
    345: (0.04,  0, 0.01, 0.015, 0.02),
    346: (0.02,  0, 0.00, 0.015, 0.015),
}

def run(cmd):
    subprocess.run(cmd, check=True)

def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)

def xform(im, scx, scy, dcx, dcy, sc):
    inv = 1.0 / sc
    return im.transform(
        (W, H),
        Image.Transform.AFFINE,
        (inv, 0, scx - dcx * inv, 0, inv, scy - dcy * inv),
        resample=Image.Resampling.BICUBIC,
    )

def load_mono_f32(path, ss=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss > 0:
        cmd += ['-ss', f'{ss:.3f}']
    if dur is not None:
        cmd += ['-t', f'{dur:.3f}']
    cmd += ['-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    raw = subprocess.check_output(cmd)
    arr = array.array('f')
    arr.frombytes(raw)
    return arr

def place(buf, clip, t_sec, gain=1.0, max_sec=None):
    i0 = int(t_sec * SR)
    lim = len(clip) if max_sec is None else min(len(clip), int(max_sec * SR))
    for k in range(lim):
        idx = i0 + k
        if 0 <= idx < len(buf):
            buf[idx] += clip[k] * gain

# Fail fast if any required local SFX / logo asset is missing
for req in [
    MATCH / 'logo_pb.png',
    R5, STATIC_MP3, MUSIC, SURF,
    PB / 'ui_pipboy_access_up.wav',
    PB / 'ui_pipboy_access_down.wav',
    PB / 'ui_pipboy_mode.wav',
    PB / 'ui_pipboy_tuner.wav',
    PB / 'ui_pipboy_select.wav',
    PB / 'ui_pipboy_hum_lp.wav',
    PB / 'ui_static_c_01.wav',
    PB / 'ui_static_c_02.wav',
    PB / 'ui_static_c_03.wav',
    PB / 'ui_static_d_01.wav',
    PB / 'ui_static_d_02.wav',
]:
    assert Path(req).exists(), f"Missing required asset: {req}"

# 1. Extract R5 cropped frames
print("1. Extracting R5 frames...")
SRC_F = OUT / 'r5_f_v5b'
if SRC_F.exists():
    for f in SRC_F.glob('*'):
        f.unlink()
SRC_F.mkdir(parents=True, exist_ok=True)
run([
    'ffmpeg', '-y', '-v', 'error', '-ss', '2.80', '-t', '3.40', '-i', R5,
    '-vf', 'crop=1252:704:20:16,scale=1280:720:flags=lanczos,eq=contrast=1.08:saturation=1.05:gamma=1.08,fps=30',
    str(SRC_F / 'f_%03d.png'),
])
r5_list = sorted(SRC_F.glob('f_*.png'))
assert len(r5_list) >= 96

# 2. Load logo + EXACT pixel-verified CRT geometry (verify_r5_edges_grid.png + edge scans!)
# Logo CRT green inner border: (204,117,944,578) = 740x461, center=(574.0, 347.5), aspect=1.605
# In-game Pip-Boy inner glass: (404,144,1026,526) = 622x382, center=(715.0, 335.0), aspect=1.628
logo = Image.open(MATCH / 'logo_pb.png').convert('RGB')
LX0, LY0, LX1, LY1 = 204, 117, 944, 578
LCX, LCY, LW, LH = (LX0 + LX1) / 2.0, (LY0 + LY1) / 2.0, LX1 - LX0, LY1 - LY0
IX0, IY0, IX1, IY1 = 404, 144, 1026, 526
ICX, ICY, IW, IH = (IX0 + IX1) / 2.0, (IY0 + IY1) / 2.0, IX1 - IX0, IY1 - IY0
SCALE_X = LW / IW
SCALE_Y = LH / IH
SCALE_FULL = (SCALE_X + SCALE_Y) * 0.5  # ~1.198x (within 1.4% of exact X/Y lock!)

# Slightly recessed glass crop matched directly to logo CRT luminance
logo_crt = logo.crop((LX0, LY0, LX1, LY1)).resize((IW, IH), Image.Resampling.LANCZOS)
# Soft recessed shadow along inner lip of plastic bezel so screen sits INSIDE the Pip-Boy housing
glass_mask = Image.new('L', (IW, IH), 0)
ImageDraw.Draw(glass_mask).rounded_rectangle((3, 3, IW - 4, IH - 4), radius=34, fill=255)
glass_mask = glass_mask.filter(ImageFilter.GaussianBlur(2.5))

recess_vig = Image.new('L', (IW, IH), 0)
ImageDraw.Draw(recess_vig).rounded_rectangle((10, 10, IW - 11, IH - 11), radius=30, fill=255)
recess_vig = recess_vig.filter(ImageFilter.GaussianBlur(10.0))

# Matched subtle bezel glow (old 84 @ 55,165,72 made IG bezel 6x brighter than logo_pb!)
spill_mask = Image.new('L', (W, H), 0)
ImageDraw.Draw(spill_mask).rounded_rectangle((IX0 - 26, IY0 - 22, IX1 + 26, IY1 + 22), radius=52, fill=24)
spill_mask = spill_mask.filter(ImageFilter.GaussianBlur(22.0))
spill_tint = Image.new('RGB', (W, H), (36, 118, 48))

def match_ig_to_logo_brightness(ig_frame, blend_m):
    """Smoothly darken the outer in-game Pip-Boy shell to match logo_pb's dark vignette during morph."""
    factor = 1.0 - 0.14 * blend_m
    if factor >= 0.999:
        return ig_frame
    return ig_frame.point(lambda v, f=factor: int(v * f))

def add_snow_streaks(im, rect, level, seed):
    if level <= 0.01:
        return im
    out = im.copy()
    x0, y0, x1, y1 = rect
    rw, rh = x1 - x0, y1 - y0
    rng = random.Random(seed)
    dr = ImageDraw.Draw(out)
    n_lines = max(2, int(38 * level))
    for _ in range(n_lines):
        yy = rng.randint(y0, y1 - 1)
        xx = rng.randint(x0, max(x0, x1 - 40))
        ww = rng.randint(25, max(40, int(rw * 0.45)))
        val = rng.randint(int(90 + 80 * level), int(165 + 85 * level))
        th = 1 if rng.random() > 0.25 else 2
        dr.line((xx, yy, min(x1 - 1, xx + ww), yy), fill=(int(val * 0.52), min(255, val), int(val * 0.62)), width=th)
    return out

def apply_crt_life(im, frame_n, rect, intensity=1.0, flicker_mul=1.0, jitter_y=0):
    x0, y0, x1, y1 = rect
    rw, rh = x1 - x0, y1 - y0
    crop = im.crop(rect)
    shimmer = 1.0 + 0.012 * math.sin(frame_n * 0.92) + 0.008 * math.sin(frame_n * 2.37 + 1.1)
    mul = flicker_mul * (1.0 + (shimmer - 1.0) * intensity)
    if abs(mul - 1.0) > 0.002:
        crop = crop.point(lambda v, m=mul: 0 if v <= 0 else (255 if v * m >= 255 else int(v * m)))

    band_pos = ((frame_n * 0.013) % 1.25) - 0.12
    by = int(band_pos * rh)
    band_h = max(14, int(rh * 0.11))
    hum_mask = Image.new('L', (rw, rh), 0)
    hd = ImageDraw.Draw(hum_mask)
    for dy in range(-band_h, band_h + 1):
        yy = by + dy
        if 0 <= yy < rh:
            fall = 0.5 * (1.0 + math.cos(math.pi * dy / band_h))
            hd.line((0, yy, rw, yy), fill=int(24 * fall * intensity))
    crop = Image.composite(ImageChops.add(crop, Image.new('RGB', (rw, rh), (110, 210, 125))), crop, hum_mask)

    if jitter_y != 0:
        crop = crop.transform((rw, rh), Image.Transform.AFFINE, (1, 0, 0, 0, 1, jitter_y))
    out = im.copy()
    out.paste(crop, (x0, y0))
    return out

def render_crackle_frame(base_logo, frame_n):
    if frame_n >= 347:
        return Image.new('RGB', (W, H), (0, 0, 0))
    if frame_n not in CRACKLE:
        return apply_crt_life(base_logo, frame_n, (LX0, LY0, LX1, LY1), intensity=0.72)

    gain, xsh, snow, vsq, hsq = CRACKLE[frame_n]
    fr = base_logo.copy()

    # Horizontal sync glitch shift inside CRT area
    if xsh != 0:
        c = fr.crop((LX0, LY0, LX1, LY1))
        c = c.transform(c.size, Image.Transform.AFFINE, (1, 0, xsh, 0, 1, 0))
        fr.paste(c, (LX0, LY0))

    # Dying CRT collapse: squeeze full frame or CRT screen toward glowing emerald center sliver
    if vsq < 0.99 or hsq < 0.99:
        canvas = Image.new('RGB', (W, H), (0, 0, 0))
        crt_part = fr.crop((LX0, LY0, LX1, LY1))
        nh = max(2, int(LH * vsq))
        nw = max(4, int(LW * hsq))
        # As it collapses into a thin beam, boost phosphor core brightness
        sliver = crt_part.resize((nw, nh), Image.Resampling.BILINEAR)
        if vsq < 0.25:
            glow_core = Image.new('RGB', (nw, nh), (150, 255, 165))
            sliver = Image.blend(sliver, glow_core, min(0.9, (0.25 - vsq) * 3.8))
        px = int(LCX - nw / 2)
        py = int(LCY - nh / 2)
        canvas.paste(sliver, (px, py))
        # Soft phosphor bloom halo around collapsing line/dot
        if vsq < 0.45:
            halo = Image.new('RGB', (W, H), (0, 0, 0))
            hd = ImageDraw.Draw(halo)
            pad = int(14 + 12 * (1.0 - vsq))
            hd.ellipse((px - pad, py - pad // 2, px + nw + pad, py + nh + pad // 2),
                       fill=(int(42 * gain * 2.2), int(160 * gain * 2.2), int(65 * gain * 2.2)))
            halo = halo.filter(ImageFilter.GaussianBlur(10.0))
            canvas = ImageChops.add(canvas, halo)
        fr = canvas
    else:
        fr = fr.point(lambda v, g=gain: int(min(255, v * g)))

    if snow > 0.01:
        rect = (LX0, LY0, LX1, LY1) if vsq >= 0.99 else (max(0, int(LCX - LW * hsq / 2) - 40), max(0, int(LCY - max(24, LH * vsq / 2))), min(W - 1, int(LCX + LW * hsq / 2) + 40), min(H - 1, int(LCY + max(24, LH * vsq / 2))))
        fr = add_snow_streaks(fr, rect, snow, 5000 + frame_n)
    return fr

def compose_on(base, pt, frame_n=None, flicker_mul=1.0, jitter_y=0):
    out = base.copy()
    if pt <= 0.0:
        return out
    gm = spill_mask.point(lambda v: int(v * min(1.0, pt * 1.1) * flicker_mul))
    out = Image.composite(ImageChops.add(out, spill_tint), out, gm)
    screen = Image.new('RGB', (IW, IH), (2, 8, 4))
    if pt < 0.35:
        u = pt / 0.35
        hw = max(6, int((IW * 0.5) * ease_io(u)))
        hh = max(2, int(4 + 14 * u))
        sd = ImageDraw.Draw(screen)
        sd.ellipse((IW // 2 - hw, IH // 2 - hh * 2, IW // 2 + hw, IH // 2 + hh * 2), fill=(72, 210, 96))
        sd.rectangle((IW // 2 - hw, IH // 2 - hh // 2, IW // 2 + hw, IH // 2 + hh // 2), fill=(205, 255, 210))
        screen = screen.filter(ImageFilter.GaussianBlur(4.0))
    else:
        ch = max(8, int(IH * ease_io((pt - 0.35) / 0.65)))
        screen.paste(logo_crt.resize((IW, ch), Image.Resampling.BILINEAR), (0, (IH - ch) // 2))
        fl = max(0.0, 1.0 - (pt - 0.35) / 0.45) * 0.32
        if fl > 0.01:
            screen = ImageChops.add(screen, Image.new('RGB', (IW, IH), (int(48 * fl), int(145 * fl), int(62 * fl))))
        if pt < 0.96:
            screen = add_snow_streaks(screen, (0, 0, IW, IH), (1.0 - (pt - 0.35) / 0.61) * 0.65, 1017 + (frame_n or 0))
    # Subtle recessed edge vignette so the CRT sits naturally inside the bezel
    screen = Image.composite(screen, screen.point(lambda v: int(v * 0.68)), recess_vig)
    out.paste(screen, (IX0, IY0), glass_mask)
    if frame_n is not None and pt >= 1.0:
        out = apply_crt_life(out, frame_n, (IX0, IY0, IX1, IY1), intensity=1.0, flicker_mul=flicker_mul, jitter_y=jitter_y)
    return out

# 3. Render frames
print(f"2. Rendering {TOTAL_FIN} frames (real-SFX sync + crackle-out collapse)...")
CF = OUT / 'crt_f_v5b'
if CF.exists():
    for f in CF.glob('*'):
        f.unlink()
CF.mkdir(parents=True, exist_ok=True)
last_ig = Image.open(r5_list[95]).convert('RGB')
LOCK_FLICKER = {116: (0.80, -2), 117: (1.09, 1), 118: (0.91, 0), 119: (1.04, 0), 120: (0.97, 0)}

for n in range(TOTAL_FIN):
    fmul, jy = LOCK_FLICKER.get(n, (1.0, 0))
    if n < F_ON:
        fr = Image.open(r5_list[n]).convert('RGB')
    elif n < F_LOCK:
        fr = compose_on(Image.open(r5_list[min(len(r5_list) - 1, n)]).convert('RGB'), (n - F_ON) / 20.0, frame_n=n)
    elif n < F_MORPH0:
        fr = compose_on(last_ig, 1.0, frame_n=n, flicker_mul=fmul, jitter_y=jy)
    elif n < F_MORPH1:
        m = ease_io((n - F_MORPH0) / (F_MORPH1 - F_MORPH0))
        ccx, ccy = ICX + (LCX - ICX) * m, ICY + (LCY - ICY) * m
        igs = 1.0 + (SCALE_FULL - 1.0) * m
        ig_lit = match_ig_to_logo_brightness(compose_on(last_ig, 1.0, frame_n=n), m)
        lg_lit = apply_crt_life(logo, n, (LX0, LY0, LX1, LY1), intensity=0.82)
        # Keep the CRT screen itself locked at full brightness while housings dissolve seamlessly!
        ig_w = xform(ig_lit, ICX, ICY, ccx, ccy, igs)
        lg_w = xform(lg_lit, LCX, LCY, ccx, ccy, igs / SCALE_FULL)
        fr = Image.blend(ig_w, lg_w, m)
    elif n < F_CRK0:
        fr = apply_crt_life(logo, n, (LX0, LY0, LX1, LY1), intensity=0.72)
    else:
        fr = render_crackle_frame(logo, n)
    fr.save(CF / f'o_{n:03d}.png')

run([
    'ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', str(CF / 'o_%03d.png'),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', str(VID_ONLY),
])

# 4. Build SFX stem strictly from REAL Fallout: New Vegas Pip-Boy WAVs + Wasteland Static crackle
print("3. Building SFX stem with real Fallout Pip-Boy audio + frame-locked crackle-out...")
pb_up     = load_mono_f32(PB / 'ui_pipboy_access_up.wav')
pb_down   = load_mono_f32(PB / 'ui_pipboy_access_down.wav')
pb_mode   = load_mono_f32(PB / 'ui_pipboy_mode.wav')
pb_tuner  = load_mono_f32(PB / 'ui_pipboy_tuner.wav')
pb_select = load_mono_f32(PB / 'ui_pipboy_select.wav')
pb_hum    = load_mono_f32(PB / 'ui_pipboy_hum_lp.wav')
st_c = [load_mono_f32(PB / f'ui_static_c_0{i}.wav') for i in (1, 2, 3)]
st_d = [load_mono_f32(PB / f'ui_static_d_0{i}.wav') for i in (1, 2)]
static_bed = load_mono_f32(STATIC_MP3, 18.0, 4.0)

n_samp = int(DUR * SR)
sfx = array.array('f', [0.0]) * n_samp

# Real Pip-Boy raise/open sound right at EXACT arm entry frame F_ARM (2.70s)!
place(sfx, pb_up, F_ARM / FPS, gain=0.90)
# Real Pip-Boy mode switch click when CRT ignites (F_ON = 3.17s)
place(sfx, pb_mode, F_ON / FPS, gain=0.72)
# Real Pip-Boy rotary tuner ticks while sweeping into 101.7 FM
place(sfx, pb_tuner, (F_ON + 5) / FPS, gain=0.58)
place(sfx, pb_tuner, (F_ON + 13) / FPS, gain=0.62)
# Real Pip-Boy select click on exact frequency lock-in (F_LOCK = 3.87s)
place(sfx, pb_select, F_LOCK / FPS, gain=0.66)

# Subtle real tuning static sweep (F_ON..F_LOCK) with Chamberlin SVF bandpass + quiet heterodyne
t_on, t_lock = F_ON / FPS, F_LOCK / FPS
svf_low = svf_band = het_phase = 0.0
sw_s, sw_n = int(t_on * SR), int((t_lock - t_on + 0.02) * SR)
for k in range(sw_n):
    idx = sw_s + k
    if idx >= n_samp:
        break
    u = k / max(1, sw_n - 1)
    fc = 650.0 + 1900.0 * (math.sin(math.pi * min(1.0, u * 1.12)) ** 1.1)
    if u > 0.72:
        fc = 1620.0 - 490.0 * ((u - 0.72) / 0.28)
    f_norm = 2.0 * math.sin(math.pi * fc / SR)
    x = static_bed[k % len(static_bed)]
    svf_low += f_norm * svf_band
    svf_high = x - svf_low - (0.48 + 0.28 * (1.0 - u)) * svf_band
    svf_band = max(-1.5, min(1.5, svf_band + f_norm * svf_high))
    env = min(1.0, u / 0.09) * (1.0 if u < 0.87 else max(0.0, (1.0 - u) / 0.13))
    het_phase += 2.0 * math.pi * (2200.0 - 1540.0 * ease_io(u)) / SR
    sfx[idx] += (svf_band * 0.65 + x * 0.10) * env * 0.42 + math.sin(het_phase) * 0.042 * (math.sin(math.pi * u) ** 0.85)

# Authentic Pip-Boy hum loop from F_ON through F_BLACK, ducking with exact CRACKLE dropouts!
hum_s = int(t_on * SR)
hum_end = int(347 / FPS * SR)
for idx in range(hum_s, min(n_samp, hum_end)):
    fr_idx = int((idx / SR) * FPS)
    h_gain = 0.22
    if fr_idx in CRACKLE:
        h_gain *= max(0.15, CRACKLE[fr_idx][0])
    elif fr_idx >= 338:
        h_gain *= max(0.0, 1.0 - (fr_idx - 338) / 9.0)
    dt = (idx - hum_s) / SR
    att = min(1.0, dt / 0.10)
    sfx[idx] += pb_hum[idx % len(pb_hum)] * h_gain * att

# Frame-locked authentic Pip-Boy static crackle bursts synced to EVERY flicker cluster!
place(sfx, st_c[2], 302 / FPS, gain=0.45, max_sec=0.14)
place(sfx, st_c[1], 314 / FPS, gain=0.62, max_sec=0.18)
place(sfx, st_d[0], 323 / FPS, gain=0.72, max_sec=0.28)
place(sfx, st_c[0], 329 / FPS, gain=0.65, max_sec=0.35)
place(sfx, st_d[1], 335 / FPS, gain=0.42, max_sec=0.42)
# Stagger power-down click 35ms after st_c[0] burst to avoid a double-hit at f329
place(sfx, pb_down, (329 / FPS) + 0.035, gain=0.36)

# Fine continuous crackling gate locked sample-by-sample to snow_level across F_CRK0..347
rng = random.Random(1017)
for idx in range(int(F_CRK0 / FPS * SR), min(n_samp, int(349 / FPS * SR))):
    fr_idx = int((idx / SR) * FPS)
    snow = CRACKLE[fr_idx][2] if fr_idx in CRACKLE else 0.0
    if snow > 0.01:
        burst = static_bed[idx % len(static_bed)] * snow * 0.36
        # Sparse sharp vinyl/tube snap impulses proportional to snow intensity
        pop = (rng.random() * 2.0 - 1.0) * 0.34 if rng.random() < (0.0022 * snow) else 0.0
        sfx[idx] += burst + pop

# Soft 25ms end fade to guarantee zero pop into black silence
for k in range(int(0.08 * SR)):
    idx = int(348 / FPS * SR) + k
    if idx < n_samp:
        sfx[idx] *= max(0.0, 1.0 - k / (0.08 * SR))
for idx in range(int(352 / FPS * SR), n_samp):
    sfx[idx] = 0.0

pcm = array.array('h')
for v in sfx:
    s = int(max(-0.95, min(0.95, v)) * 32767)
    pcm.append(s)
    pcm.append(s)
with wave.open(str(SFX_WAV), 'wb') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

# 5. Build music volume curve that ALSO crackles/sputters with the exact CRT dropouts and dies to black!
print("4. Mixing with music bed (sputtering out cleanly with the flicker)...")
# Piecewise volume multiplier in Python so ffmpeg applies frame-exact dropouts
mus_raw = subprocess.check_output([
    'ffmpeg', '-v', 'error', '-ss', '62.3', '-t', f'{DUR:.3f}', '-i', MUSIC,
    '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-',
])
mus_arr = array.array('f')
mus_arr.frombytes(mus_raw)
surf_raw = subprocess.check_output([
    'ffmpeg', '-v', 'error', '-stream_loop', '2', '-i', SURF, '-t', f'{DUR:.3f}',
    '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-',
])
surf_arr = array.array('f')
surf_arr.frombytes(surf_raw)

out_pcm = array.array('h')
chop_rng = random.Random(1018)  # isolated RNG so music chop never shifts SFX crackle snaps
smooth_m = 0.80
for i in range(n_samp):
    t = i / SR
    fr_idx = int(t * FPS)
    # Music target envelope
    if t < 0.45:
        tgt_m = 0.80 * (t / 0.45)
    elif F_ON / FPS - 0.04 <= t <= F_LOCK / FPS:
        tgt_m = 0.38
    elif fr_idx < F_CRK0:
        tgt_m = 0.82
    elif fr_idx in CRACKLE:
        tgt_m = 0.82 * CRACKLE[fr_idx][0]
    elif fr_idx < 347:
        # Decay smoothly to zero during collapse tails between crackle hits
        tgt_m = 0.82 * max(0.0, 1.0 - (fr_idx - F_CRK0) / (347 - F_CRK0)) * 0.45
    else:
        tgt_m = 0.0
    # Tight slew (~1.5ms) so the song visibly/audibly sputters right WITH every flicker frame!
    smooth_m += (tgt_m - smooth_m) * (0.016 if fr_idx >= F_CRK0 else 0.006)
    # Add faint crackle-chopped bit-grit on the song itself during active flicker dropouts
    song_chop = 1.0
    if fr_idx in CRACKLE and CRACKLE[fr_idx][2] > 0.35:
        song_chop = 0.25 if ((i // 180) % 3 == 0 and chop_rng.random() < 0.45 * CRACKLE[fr_idx][2]) else 1.0

    # Surf fades softly after Pip-Boy locks in, dead silence at black
    if t < F_LOCK / FPS:
        sv = 0.16 * min(1.0, t / 0.35)
    elif fr_idx < F_CRK0:
        sv = 0.045
    else:
        sv = 0.045 * max(0.0, 1.0 - (fr_idx - F_CRK0) / 36.0)

    sx = sfx[i] * 0.88
    for ch in (0, 1):
        mv = mus_arr[2 * i + ch] * smooth_m * song_chop if (2 * i + ch) < len(mus_arr) else 0.0
        wv = surf_arr[2 * i + ch] * sv if (2 * i + ch) < len(surf_arr) else 0.0
        mix = max(-0.98, min(0.98, mv + wv + sx))
        out_pcm.append(int(mix * 32767))

mix_tmp = OUT / 'finale_v5b_mix_raw.wav'
with wave.open(str(mix_tmp), 'wb') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(out_pcm.tobytes())

# Loudness normalize preview cleanly (peak <= -1.5 dBTP)
run([
    'ffmpeg', '-y', '-v', 'error', '-i', str(mix_tmp),
    '-af', 'loudnorm=I=-15.5:TP=-1.5:LRA=11', '-c:a', 'pcm_s16le', str(MIX_WAV),
])

print("5. Muxing final preview MP4...")
run([
    'ffmpeg', '-y', '-v', 'error', '-i', str(VID_ONLY), '-i', str(MIX_WAV),
    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', str(PREVIEW_TMP),
])
PREVIEW_TMP.replace(PREVIEW)

# Build 6-frame strip showing arm entry, tuning, lock, crackle stutter, CRT sliver collapse, dead black!
strip = Image.new('RGB', (3 * 426, 2 * 240), (0, 0, 0))
for idx, sn in enumerate([82, 106, 302, 323, 333, 340]):
    im = Image.open(CF / f'o_{sn:03d}.png').resize((426, 240), Image.Resampling.LANCZOS)
    ImageDraw.Draw(im).text((8, 8), f'f{sn} ({sn/FPS:.2f}s)', fill=(255, 255, 0))
    strip.paste(im, ((idx % 3) * 426, (idx // 3) * 240))
strip.save(OUT / 'verify_finale_v5b_strip.png')
mix_tmp.unlink(missing_ok=True)
print(f"DONE -> {PREVIEW} ({PREVIEW.stat().st_size:,} bytes, {DUR:.2f}s)")
