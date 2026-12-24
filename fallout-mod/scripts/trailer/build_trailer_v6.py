"""Build Last Light Radio: Mercer Landing (101.7 FM) Trailer v6 (~53.6s, radio-first).

Addresses every retention & messaging critique:
1. First 12 seconds sell LISTENING first, across the real TTW wasteland:
   - Capital Wasteland Pip-Boy Radio (Last Light Radio live waveform under Galaxy News Radio!)
   - DC highway overpass -> upbeat Track 1: Duck, Cover & Fight! (006.flac)
   - Point Lookout swamp combat -> punchy in-world Ad: BlamCo Jingle (148.flac)
   - Point Lookout misty marsh -> moody blues Track 2: The Devil Won't Take Me Home (012.mp3)
   All bridged by real ui_pipboy_tuner.wav clicks + brief static blips.
2. Cuts Duchess Gambit, blank-stare green Ruby close-up, static standing Kit close-up,
   repetitive room tour, and extra lighthouse repeats.
3. Moves ON AIR + Hazel "Nightbird" + Wasteland Curiosities cow poster early (~0:18-0:26).
4. Uses 48 kHz / 24-bit broadcast voice masters (zero low-bitrate in-game OGGs):
   - Kit's reel1.wav opening ("Good evening, friends...") over studio mics & descending stairs,
   - Ruby's ruby.wav (ruby06, "If you've got word of Eddie...") over hero dock lantern two-shot
     and walk-back, cutting to WHERE YOU HEAR US map & Len's growth chart.
5. Delivers The Theta Signal (raw tape + Kit's haunting closer) over pure stormy tower beam.
6. Burned-in captions (Option A typography) for EVERY spoken line, ad tag, NOW PLAYING bug,
   and mystery line so muted Nexus/Discord viewers get the complete story.
7. Tight ~7.8s finale (down from 12.2s dead air): real Fallout Pip-Boy open/tune/select,
   pixel-locked (404,144,1026,526)->(204,117,944,578) 1.198x morph, matched bezel glow,
   crisp ~2.8s logo hold, and frame-synced CRT collapse + song crackle-out to -91 dB silence.
"""
import array
import math
import random
import subprocess
import wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

OUT = Path('/home/aaron/.gemini/antigravity/brain/4777146e-7cf0-4d9e-b36a-b534138336eb/scratch/trailer_v6')
PREV = Path('/home/aaron/.gemini/antigravity/brain/4777146e-7cf0-4d9e-b36a-b534138336eb/scratch/trailer')
SEG = OUT / 'segs'
OVD = OUT / 'ovs'
AUD = OUT / 'aud'
SEG.mkdir(parents=True, exist_ok=True)
OVD.mkdir(parents=True, exist_ok=True)

PB = PREV / 'pb_sfx'
MATCH = PREV / 'match'
DEST = Path('/home/aaron/Videos/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4')
DEST_TMP = OUT / 'trailer_v6_tmp.mp4'

# Footage
R1 = '/home/aaron/2026-12-23 17-31-49.mp4'   # Island lighthouse + wide beam
R2 = '/home/aaron/2026-12-23 17-36-29.mp4'   # Studio ON AIR
R3 = '/home/aaron/2026-12-23 17-55-28.mp4'   # Len marks, studio mics, posters
R4 = '/home/aaron/2026-12-23 18-04-53.mp4'   # Mercer Landing sign + skiff
R5 = '/home/aaron/2026-12-23 18-17-56.mp4'   # Golden beam -> Pip-Boy raise
R8 = '/home/aaron/2026-12-23 19-27-22.mp4'   # Kit walking down red spiral stairs
R9 = '/home/aaron/2026-12-23 19-31-52.mp4'   # Hero dock lantern two-shot + stormy tower
R10 = '/home/aaron/2026-12-23 19-34-41.mp4'  # Ruby & Kit walk-back
W2 = '/home/aaron/2026-12-23 21-49-06.mp4'   # Point Lookout misty marsh (retired from Shot 3)
W3 = '/home/aaron/2026-12-23 21-49-55.mp4'   # Point Lookout swamp combat
W4 = '/home/aaron/2026-12-23 21-58-13.mp4'   # Capital Wasteland Pip-Boy radio
D24 = '/home/aaron/2026-12-24 09-42-46.mp4'  # DC Mall laser/blast combat + sunlit Capital Wasteland ridge

MOD = Path('/media/aaron/FA601A4A601A0E4F/Games/TTW/mods/Last Light - Mercer Landing')
SURF = str(MOD / 'sound/fx/llr/nightSurf.wav')
LANTERN = '/media/aaron/FA601A4A601A0E4F/Games/TTW/RadioDominion/music-inbox/The_Lantern_in_the_Valley.mp3'
STATIC_MP3 = '/home/aaron/Downloads/Wasteland Static.mp3'
V_KIT_OPEN = '/media/aaron/FA601A4A601A0E4F/Games/tmp/curiosities/theta/reel1/reel1.wav'
V_RUBY_LET = '/media/aaron/FA601A4A601A0E4F/Games/tmp/curiosities/theta/ruby-letter/ruby.wav'
THETA_R3 = '/media/aaron/FA601A4A601A0E4F/Games/tmp/curiosities/theta/reel3final/reel3.wav'

A_DUCK = str(AUD / 'duck_cover.flac')
A_BLAMCO = str(AUD / 'blamco.flac')
A_DEVIL = str(AUD / 'devil_home.mp3')

F_HEAD = '/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf'
F_MONO = '/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf'

W, H, FPS, SR = 1280, 720, 30, 48000

for req in [
    R1, R2, R3, R4, R5, R8, R9, R10, W3, W4, D24,
    SURF, LANTERN, STATIC_MP3, V_KIT_OPEN, V_RUBY_LET, THETA_R3,
    A_DUCK, A_BLAMCO, A_DEVIL, F_HEAD, F_MONO, MATCH / 'logo_pb.png',
    PB / 'ui_pipboy_access_up.wav', PB / 'ui_pipboy_access_down.wav',
    PB / 'ui_pipboy_mode.wav', PB / 'ui_pipboy_tuner.wav',
    PB / 'ui_pipboy_select.wav', PB / 'ui_pipboy_hum_lp.wav',
    PB / 'ui_static_c_01.wav', PB / 'ui_static_c_02.wav', PB / 'ui_static_c_03.wav',
    PB / 'ui_static_d_01.wav', PB / 'ui_static_d_02.wav',
]:
    assert Path(req).exists(), f"Missing asset: {req}"

def run(cmd):
    subprocess.run(cmd, check=True)

def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)

def draw_tracked(dr, xy, text, font, fill, tracking=3):
    x, y = xy
    for ch in text:
        dr.text((x, y), ch, font=font, fill=fill)
        bb = dr.textbbox((0, 0), ch, font=font)
        x += (bb[2] - bb[0]) + tracking

def tracked_width(dr, text, font, tracking=3):
    if not text:
        return 0
    return sum((dr.textbbox((0, 0), ch, font=font)[2] - dr.textbbox((0, 0), ch, font=font)[0]) + tracking for ch in text) - tracking

def make_title_ov(name, main_line, sub_line=None, y_pos=592):
    p = OVD / f'{name}.png'
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    grad = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(grad)
    top_y = y_pos - 60
    for y in range(top_y, H):
        gd.line((0, y, W, y), fill=int(165 * min(1.0, (y - top_y) / 66.0)))
    im = Image.composite(Image.new('RGBA', (W, H), (6, 12, 14, 255)), im, grad)
    dr = ImageDraw.Draw(im)
    fh = ImageFont.truetype(F_HEAD, 42)
    mw = tracked_width(dr, main_line, fh, tracking=4)
    mx = (W - mw) // 2
    draw_tracked(dr, (mx + 2, y_pos + 2), main_line, fh, (0, 0, 0, 230), tracking=4)
    draw_tracked(dr, (mx, y_pos), main_line, fh, (232, 242, 224, 252), tracking=4)
    if sub_line:
        fm = ImageFont.truetype(F_MONO, 21)
        sw = tracked_width(dr, sub_line, fm, tracking=3)
        sx = (W - sw) // 2
        draw_tracked(dr, (sx + 1, y_pos + 53), sub_line, fm, (0, 0, 0, 230), tracking=3)
        draw_tracked(dr, (sx, y_pos + 52), sub_line, fm, (168, 224, 164, 248), tracking=3)
    im.save(p)
    return p

def make_corner_bug(name, tag, text, align='left'):
    """Crisp corner radio bug readable even when muted on Discord/Nexus (align='right' clears top-left combat HUD!)."""
    p = OVD / f'{name}.png'
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    ft = ImageFont.truetype(F_MONO, 14)
    fx = ImageFont.truetype(F_HEAD, 26)
    tw = tracked_width(dr, tag, ft, tracking=2)
    xw = tracked_width(dr, text, fx, tracking=2)
    bw = max(tw, xw) + 34
    y0 = 36
    if align == 'right':
        x0 = W - bw - 38
        dr.rounded_rectangle((x0, y0, x0 + bw, y0 + 58), radius=4, fill=(8, 16, 14, 190))
        dr.rectangle((x0 + bw - 4, y0, x0 + bw, y0 + 58), fill=(168, 224, 164, 240))
        draw_tracked(dr, (x0 + bw - 16 - tw, y0 + 8), tag, ft, (168, 224, 164, 245), tracking=2)
        draw_tracked(dr, (x0 + bw - 16 - xw, y0 + 25), text, fx, (238, 245, 232, 252), tracking=2)
    else:
        x0 = 38
        dr.rounded_rectangle((x0, y0, x0 + bw, y0 + 58), radius=4, fill=(8, 16, 14, 182))
        dr.rectangle((x0, y0, x0 + 4, y0 + 58), fill=(168, 224, 164, 235))
        draw_tracked(dr, (x0 + 16, y0 + 8), tag, ft, (168, 224, 164, 245), tracking=2)
        draw_tracked(dr, (x0 + 16, y0 + 25), text, fx, (238, 245, 232, 252), tracking=2)
    im.save(p)
    return p

def make_caption(name, speaker, line1, line2=None):
    """Clean high-contrast burned-in subtitle bar for muted playback."""
    p = OVD / f'{name}.png'
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    fs = ImageFont.truetype(F_MONO, 17)
    fc = ImageFont.truetype(F_HEAD, 31)
    lines = [line1] + ([line2] if line2 else [])
    max_w = max(tracked_width(dr, ln, fc, tracking=1) for ln in lines)
    pad_x = 24
    lh = 34
    top_pad = 30 if speaker else 12
    bh = top_pad + len(lines) * lh + 12
    y0 = H - bh - 34
    x0 = (W - (max_w + pad_x * 2)) // 2
    dr.rounded_rectangle((x0, y0, x0 + max_w + pad_x * 2, y0 + bh), radius=5, fill=(6, 12, 12, 198))
    if speaker:
        sw = tracked_width(dr, speaker, fs, tracking=3)
        draw_tracked(dr, ((W - sw) // 2, y0 + 9), speaker, fs, (168, 224, 164, 250), tracking=3)
    for idx, ln in enumerate(lines):
        lw = tracked_width(dr, ln, fc, tracking=1)
        lx = (W - lw) // 2
        ly = y0 + top_pad + idx * lh
        draw_tracked(dr, (lx + 1, ly + 1), ln, fc, (0, 0, 0, 235), tracking=1)
        draw_tracked(dr, (lx, ly), ln, fc, (242, 248, 238, 255), tracking=1)
    im.save(p)
    return p

print("1. Rendering Option A titles, NOW PLAYING bugs, and burned-in captions...")
OV_HOOK   = make_title_ov('ov_hook', '101.7 FM  |  LAST LIGHT RADIO', 'PLAYS EVERYWHERE. FROM MINUTE ONE.')
OV_PL     = make_title_ov('ov_pl',   'POINT LOOKOUT  |  MERCER LANDING', 'RUBY BY DAY. KIT AFTER MIDNIGHT.')
OV_POST1  = make_corner_bug('bug_stats1', 'LAST LIGHT RADIO', '26 ORIGINAL SONGS  |  108 BANTERS')
OV_POST2  = make_corner_bug('bug_stats2', '24-HOUR BROADCAST', 'NEARLY 4 HOURS BEFORE IT REPEATS')
OV_POST3  = make_corner_bug('bug_stats3', 'ORIGINAL SERIES', '4 IN-WORLD ADS  |  3-PART MYSTERY')

BUG_DUCK   = make_corner_bug('bug_duck',   'NOW PLAYING  |  101.7 FM', '"DUCK, COVER & FIGHT!"', align='right')
BUG_BLAMCO = make_corner_bug('bug_blamco', 'IN-WORLD AD  |  101.7 FM', 'BLAMCO JINGLE', align='right')
BUG_DEVIL  = make_corner_bug('bug_devil',  'NOW PLAYING  |  101.7 FM', '"THE DEVIL WON\'T TAKE ME HOME"', align='right')

CAP_KV     = make_caption('cap_kit_open', 'KIT MERCER  |  101.7 FM', '"Good evening, friends. Wherever you happen to be tonight,', 'I appreciate the company."')
CAP_RV1    = make_caption('cap_ruby_ed1', 'RUBY MERCER  |  LISTENER MAIL', '"If you\'ve got word of Eddie, get it to us here at Last Light."')
CAP_RV2    = make_caption('cap_ruby_ed2', 'RUBY MERCER  |  LISTENER MAIL', '"I\'ll see she gets it."')
CAP_TAPE   = make_caption('cap_tape',   'WASTELAND CURIOSITIES  |  THE THETA SIGNAL', '[TAPE PLAYBACK: UNIDENTIFIED SIGNAL]')
CAP_TK1    = make_caption('cap_tk1',    'KIT MERCER', '"But until somebody can tell us what it\'s saying..."')
CAP_TK2    = make_caption('cap_tk2',    'KIT MERCER', '"I suppose we don\'t really know what it\'s asking for. Do we?"')

def make_vf(contrast=1.06, sat=1.06, bright=0.01, gamma=1.10, vig=True, prefix=None):
    parts = []
    if prefix:
        parts.append(prefix)
    parts += ['crop=1252:704:20:16', 'scale=1280:720:flags=lanczos']
    parts.append(f'eq=contrast={contrast:.2f}:saturation={sat:.2f}:brightness={bright:.2f}:gamma={gamma:.2f}')
    if vig:
        parts.append('vignette=angle=PI/7')
    parts.append(f'fps={FPS},format=yuv420p,setsar=1')
    return ','.join(parts)

# 2. Build tight ~7.8s Pip-Boy -> Custom Logo crackle-out finale (pixel-locked 1.198x, ZERO dead air!)
print("2. Rendering tight ~7.8s pixel-matched Pip-Boy crackle-out finale...")
FIN_FRAMES = 234  # 7.80s! (was 12.20s -> trimmed 4.4s of dead air while keeping full impact!)
FIN_DUR = FIN_FRAMES / FPS
F_ARM, F_ON, F_LOCK, F_MORPH0, F_MORPH1, F_CRK0 = 24, 38, 56, 70, 102, 178

# Single source of truth for final 1.7s synchronized crackle-out (f178..f222, pure black f223..f233)
CRACKLE = {
    180: (0.45, -3, 0.45, 1.00, 1.00),
    181: (0.86,  2, 0.20, 1.00, 1.00),
    182: (0.62,  0, 0.30, 1.00, 1.00),
    189: (0.28,  4, 0.65, 1.00, 1.00),
    190: (0.88, -2, 0.22, 1.00, 1.00),
    191: (0.36,  1, 0.55, 1.00, 1.00),
    197: (0.14, -5, 0.85, 1.00, 1.00),
    198: (0.74,  3, 0.45, 1.00, 1.00),
    199: (0.06,  0, 0.90, 1.00, 1.00),
    200: (0.58, -4, 0.65, 1.00, 1.00),
    201: (0.22,  2, 0.80, 1.00, 1.00),
    202: (0.04,  0, 0.50, 0.95, 1.00),
    203: (0.46,  1, 0.72, 0.80, 1.00),
    204: (0.12, -2, 0.60, 0.60, 1.00),
    205: (0.38,  0, 0.55, 0.42, 1.00),
    206: (0.18,  2, 0.42, 0.26, 1.00),
    207: (0.34, -1, 0.35, 0.15, 1.00),
    208: (0.08,  0, 0.22, 0.08, 1.00),
    209: (0.30,  0, 0.18, 0.05, 0.88),
    210: (0.22,  0, 0.15, 0.035, 0.70),
    211: (0.16,  0, 0.10, 0.025, 0.50),
    212: (0.26,  0, 0.08, 0.02, 0.34),
    213: (0.10,  0, 0.05, 0.02, 0.20),
    214: (0.18,  0, 0.04, 0.015, 0.11),
    215: (0.10,  0, 0.03, 0.015, 0.06),
    216: (0.05,  0, 0.02, 0.015, 0.03),
    217: (0.02,  0, 0.00, 0.015, 0.015),
}

# Extract R5 starting at 4.70s so Pip-Boy arm enters right at frame 24 (0.80s!)
SRC_F = OUT / 'r5_f'
if SRC_F.exists():
    for f in SRC_F.glob('*'): f.unlink()
SRC_F.mkdir(parents=True, exist_ok=True)
run(['ffmpeg', '-y', '-v', 'error', '-ss', '4.70', '-t', '1.60', '-i', R5,
     '-vf', 'crop=1252:704:20:16,scale=1280:720:flags=lanczos,eq=contrast=1.08:saturation=1.05:gamma=1.08,fps=30',
     str(SRC_F / 'f_%03d.png')])
r5_list = sorted(SRC_F.glob('f_*.png'))
assert len(r5_list) >= 42

logo = Image.open(MATCH / 'logo_pb.png').convert('RGB')
LX0, LY0, LX1, LY1 = 204, 117, 944, 578
LCX, LCY, LW, LH = (LX0 + LX1) / 2.0, (LY0 + LY1) / 2.0, LX1 - LX0, LY1 - LY0
IX0, IY0, IX1, IY1 = 404, 144, 1026, 526
ICX, ICY, IW, IH = (IX0 + IX1) / 2.0, (IY0 + IY1) / 2.0, IX1 - IX0, IY1 - IY0
SCALE_FULL = ((LW / IW) + (LH / IH)) * 0.5  # 1.198x
logo_crt = logo.crop((LX0, LY0, LX1, LY1)).resize((IW, IH), Image.Resampling.LANCZOS)

glass_mask = Image.new('L', (IW, IH), 0)
ImageDraw.Draw(glass_mask).rounded_rectangle((3, 3, IW - 4, IH - 4), radius=34, fill=255)
glass_mask = glass_mask.filter(ImageFilter.GaussianBlur(2.5))
recess_vig = Image.new('L', (IW, IH), 0)
ImageDraw.Draw(recess_vig).rounded_rectangle((10, 10, IW - 11, IH - 11), radius=30, fill=255)
recess_vig = recess_vig.filter(ImageFilter.GaussianBlur(10.0))
spill_mask = Image.new('L', (W, H), 0)
ImageDraw.Draw(spill_mask).rounded_rectangle((IX0 - 26, IY0 - 22, IX1 + 26, IY1 + 22), radius=52, fill=24)
spill_mask = spill_mask.filter(ImageFilter.GaussianBlur(22.0))
spill_tint = Image.new('RGB', (W, H), (36, 118, 48))

def xform(im, scx, scy, dcx, dcy, sc):
    inv = 1.0 / sc
    return im.transform((W, H), Image.Transform.AFFINE, (inv, 0, scx - dcx * inv, 0, inv, scy - dcy * inv), resample=Image.Resampling.BICUBIC)

def add_snow(im, rect, level, seed):
    if level <= 0.01: return im
    out = im.copy()
    x0, y0, x1, y1 = rect
    rng = random.Random(seed)
    dr = ImageDraw.Draw(out)
    for _ in range(max(2, int(36 * level))):
        yy = rng.randint(y0, y1 - 1)
        xx = rng.randint(x0, max(x0, x1 - 40))
        ww = rng.randint(24, max(40, int((x1 - x0) * 0.45)))
        val = rng.randint(int(90 + 80 * level), int(165 + 85 * level))
        dr.line((xx, yy, min(x1 - 1, xx + ww), yy), fill=(int(val * 0.52), min(255, val), int(val * 0.62)), width=1 if rng.random() > 0.25 else 2)
    return out

def crt_life(im, n, rect, intensity=0.8, fmul=1.0, jy=0):
    x0, y0, x1, y1 = rect
    rw, rh = x1 - x0, y1 - y0
    c = im.crop(rect)
    sh = 1.0 + 0.012 * math.sin(n * 0.92) + 0.008 * math.sin(n * 2.37 + 1.1)
    mul = fmul * (1.0 + (sh - 1.0) * intensity)
    if abs(mul - 1.0) > 0.002:
        c = c.point(lambda v, m=mul: 0 if v <= 0 else (255 if v * m >= 255 else int(v * m)))
    by = int((((n * 0.016) % 1.25) - 0.12) * rh)
    bh = max(14, int(rh * 0.11))
    hm = Image.new('L', (rw, rh), 0)
    hd = ImageDraw.Draw(hm)
    for dy in range(-bh, bh + 1):
        yy = by + dy
        if 0 <= yy < rh:
            hd.line((0, yy, rw, yy), fill=int(24 * 0.5 * (1.0 + math.cos(math.pi * dy / bh)) * intensity))
    c = Image.composite(ImageChops.add(c, Image.new('RGB', (rw, rh), (110, 210, 125))), c, hm)
    if jy != 0:
        c = c.transform((rw, rh), Image.Transform.AFFINE, (1, 0, 0, 0, 1, jy))
    out = im.copy(); out.paste(c, (x0, y0)); return out

def compose_on(base, pt, n=None, fmul=1.0, jy=0):
    out = base.copy()
    if pt <= 0.0: return out
    out = Image.composite(ImageChops.add(out, spill_tint), out, spill_mask.point(lambda v: int(v * min(1.0, pt * 1.1) * fmul)))
    scr = Image.new('RGB', (IW, IH), (2, 8, 4))
    if pt < 0.35:
        u = pt / 0.35
        hw = max(6, int((IW * 0.5) * ease_io(u))); hh = max(2, int(4 + 14 * u))
        sd = ImageDraw.Draw(scr)
        sd.ellipse((IW//2 - hw, IH//2 - hh*2, IW//2 + hw, IH//2 + hh*2), fill=(72, 210, 96))
        sd.rectangle((IW//2 - hw, IH//2 - hh//2, IW//2 + hw, IH//2 + hh//2), fill=(205, 255, 210))
        scr = scr.filter(ImageFilter.GaussianBlur(4.0))
    else:
        ch = max(8, int(IH * ease_io((pt - 0.35) / 0.65)))
        scr.paste(logo_crt.resize((IW, ch), Image.Resampling.BILINEAR), (0, (IH - ch) // 2))
        fl = max(0.0, 1.0 - (pt - 0.35) / 0.45) * 0.32
        if fl > 0.01:
            scr = ImageChops.add(scr, Image.new('RGB', (IW, IH), (int(48 * fl), int(145 * fl), int(62 * fl))))
        if pt < 0.96:
            scr = add_snow(scr, (0, 0, IW, IH), (1.0 - (pt - 0.35) / 0.61) * 0.65, 2000 + (n or 0))
    scr = Image.composite(scr, scr.point(lambda v: int(v * 0.68)), recess_vig)
    out.paste(scr, (IX0, IY0), glass_mask)
    if n is not None and pt >= 1.0:
        out = crt_life(out, n, (IX0, IY0, IX1, IY1), intensity=1.0, fmul=fmul, jy=jy)
    return out

def render_crackle(n):
    if n >= 218: return Image.new('RGB', (W, H), (0, 0, 0))
    if n not in CRACKLE: return crt_life(logo, n, (LX0, LY0, LX1, LY1), intensity=0.72)
    gain, xsh, snow, vsq, hsq = CRACKLE[n]
    fr = logo.copy()
    if xsh != 0:
        c = fr.crop((LX0, LY0, LX1, LY1)).transform((LW, LH), Image.Transform.AFFINE, (1, 0, xsh, 0, 1, 0))
        fr.paste(c, (LX0, LY0))
    if vsq < 0.99 or hsq < 0.99:
        canvas = Image.new('RGB', (W, H), (0, 0, 0))
        nh, nw = max(2, int(LH * vsq)), max(4, int(LW * hsq))
        sliver = fr.crop((LX0, LY0, LX1, LY1)).resize((nw, nh), Image.Resampling.BILINEAR)
        if vsq < 0.25:
            sliver = Image.blend(sliver, Image.new('RGB', (nw, nh), (150, 255, 165)), min(0.9, (0.25 - vsq) * 3.8))
        px, py = int(LCX - nw / 2), int(LCY - nh / 2)
        canvas.paste(sliver, (px, py))
        if vsq < 0.45:
            halo = Image.new('RGB', (W, H), (0, 0, 0))
            pad = int(14 + 12 * (1.0 - vsq))
            ImageDraw.Draw(halo).ellipse((px - pad, py - pad // 2, px + nw + pad, py + nh + pad // 2),
                                         fill=(int(42 * gain * 2.2), int(160 * gain * 2.2), int(65 * gain * 2.2)))
            canvas = ImageChops.add(canvas, halo.filter(ImageFilter.GaussianBlur(10.0)))
        fr = canvas
    else:
        fr = fr.point(lambda v, g=gain: int(min(255, v * g)))
    if snow > 0.01:
        rect = (LX0, LY0, LX1, LY1) if vsq >= 0.99 else (max(0, int(LCX - LW * hsq / 2) - 40), max(0, int(LCY - max(24, LH * vsq / 2))), min(W - 1, int(LCX + LW * hsq / 2) + 40), min(H - 1, int(LCY + max(24, LH * vsq / 2))))
        fr = add_snow(fr, rect, snow, 6000 + n)
    return fr

CF = OUT / 'crt_f'
if CF.exists():
    for f in CF.glob('*'): f.unlink()
CF.mkdir(parents=True, exist_ok=True)
last_ig = Image.open(r5_list[min(len(r5_list) - 1, 38)]).convert('RGB')
LK_FL = {F_LOCK: (0.80, -2), F_LOCK + 1: (1.09, 1), F_LOCK + 2: (0.91, 0), F_LOCK + 3: (1.04, 0)}

for n in range(FIN_FRAMES):
    fm, jy = LK_FL.get(n, (1.0, 0))
    if n < F_ON:
        fr = Image.open(r5_list[min(len(r5_list) - 1, n)]).convert('RGB')
    elif n < F_LOCK:
        fr = compose_on(last_ig, (n - F_ON) / float(F_LOCK - F_ON - 1), n=n)
    elif n < F_MORPH0:
        fr = compose_on(last_ig, 1.0, n=n, fmul=fm, jy=jy)
    elif n < F_MORPH1:
        m = ease_io((n - F_MORPH0) / float(F_MORPH1 - F_MORPH0))
        ccx, ccy = ICX + (LCX - ICX) * m, ICY + (LCY - ICY) * m
        igs = 1.0 + (SCALE_FULL - 1.0) * m
        ig_lit = compose_on(last_ig, 1.0, n=n)
        f_dk = 1.0 - 0.14 * m
        ig_lit = ig_lit.point(lambda v, f=f_dk: int(v * f))
        lg_lit = crt_life(logo, n, (LX0, LY0, LX1, LY1), intensity=0.82)
        fr = Image.blend(xform(ig_lit, ICX, ICY, ccx, ccy, igs), xform(lg_lit, LCX, LCY, ccx, ccy, igs / SCALE_FULL), m)
    elif n < F_CRK0:
        fr = crt_life(logo, n, (LX0, LY0, LX1, LY1), intensity=0.72)
    else:
        fr = render_crackle(n)
    fr.save(CF / f'o_{n:03d}.png')

FIN_VID = OUT / 'crt_fin_v6.mp4'
run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', str(CF / 'o_%03d.png'),
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', str(FIN_VID)])

# 3. Radio-first shot list (~54s total! NO Duchess Gambit, NO green Ruby close-up, NO static Kit close-up!)
# (kind, src, ss, dur, src_dur_override, vf, tr_in, ov_png, ov_mode)
SHOTS = [
    ('vid', W4,  18.8, 3.0, None, make_vf(1.06, 1.08, 0.01, 1.12), 'fade', OV_HOOK,    'both'),  # 0: Capital Wasteland Pip-Boy Radio (Last Light!)
    ('vid', D24, 23.3, 3.9, None, make_vf(1.06, 1.08, 0.02, 1.16), 'fade', BUG_DUCK,   'both'),  # 1: DC Mall laser/orange-blast firefight + Duck, Cover & Fight!
    ('vid', W3,  48.2, 3.6, None, make_vf(1.06, 1.08, 0.02, 1.24), 'fade', BUG_BLAMCO, 'both'),  # 2: Point Lookout swamp firefight + BlamCo ad!
    ('vid', D24, 326.2, 3.5, None, make_vf(1.05, 1.07, 0.01, 1.08), 'fade', BUG_DEVIL, 'both'),  # 3: Sunlit Capital Wasteland ridge + Devil Won't Take Me Home!
    ('vid', R1,  16.4, 3.0, None, make_vf(1.06, 1.08, 0.02, 1.24), 'fadeblack', OV_PL, 'both'),  # 4: Stormy lighthouse + wide beam (Point Lookout!)
    ('vid', R4,  23.4, 3.0, None, make_vf(1.06, 1.08, 0.01, 1.14), 'fade', OV_PL,      'out'),   # 5: MERCER LANDING / 101.7 FM sign + skiff
    ('vid', R2,  58.2, 2.8, None, make_vf(1.07, 1.10, 0.03, 1.24), 'fade', OV_POST1,   'both'),  # 6: ON AIR sign (moved early!)
    ('vid', R3,  78.8, 2.8, None, make_vf(1.05, 1.08, 0.02, 1.10), 'fade', OV_POST2,   'both'),  # 7: Hazel "Nightbird" + LLR poster
    ('vid', R3,  67.8, 2.8, None, make_vf(1.05, 1.08, 0.02, 1.10), 'fade', OV_POST3,   'both'),  # 8: AFTER MIDNIGHT + Wasteland Curiosities cow poster
    ('vid', R3,  57.2, 2.6, None, make_vf(1.05, 1.08, 0.01, 1.10), 'fade', None,       None),    # 9: Studio banner + twin mics
    ('vid', R8,  12.4, 3.4, None, make_vf(1.06, 1.08, 0.01, 1.14), 'fade', None,       None),    # 10: Kit walking down red spiral stairs
    ('vid', R9,  65.5, 3.4, None, make_vf(1.06, 1.08, 0.02, 1.18), 'fade', None,       None),    # 11: HERO dock lantern two-shot (Ruby!)
    ('vid', R10,  3.7, 2.2, None, make_vf(1.05, 1.07, 0.02, 1.18), 'fade', None,       None),    # 12: Ruby & Kit walk back to red door
    ('vid', R3,  22.0, 2.7, None, make_vf(1.05, 1.08, 0.02, 1.12), 'fade', None,       None),    # 13: WHERE YOU HEAR US map + listener mail (ties to Eddie!)
    ('vid', R3,  10.2, 2.7, None, make_vf(1.05, 1.06, 0.01, 1.06), 'fade', None,       None),    # 14: Len's growth chart (subtle emotional beat -> Theta!)
    ('vid', R9,  76.0, 5.5, 3.38, make_vf(1.06, 1.08, 0.02, 1.20, prefix='setpts=1.63*PTS'), 'fade', None, None),  # 15: Pure stormy tower + beam (Theta!)
    ('vid', R9,  10.8, 3.4, None, make_vf(1.05, 1.07, 0.02, 1.18), 'fade', None,       None),    # 16: Quiet sea overlook together (Theta closes!)
    ('pre', str(FIN_VID), 0.0, FIN_DUR, None, None,                'fade', None,       None),    # 17: Tight ~7.8s Pip-Boy crackle-out finale
]

XF = 0.36
print("3. Rendering segments...")
segs = []
for i, (kind, src, ss, dur, src_dur, vf, tr_in, ov, ov_mode) in enumerate(SHOTS):
    p = SEG / f's{i:02d}.mp4'
    if kind == 'pre':
        p = Path(src)
    elif ov is None:
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.2f}', '-t', f'{(src_dur or dur):.2f}', '-i', src,
               '-an', '-vf', vf, '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', str(p)]
        run(cmd)
    else:
        if ov_mode == 'both':
            ovf = f"format=rgba,fade=t=in:st=0.18:d=0.30:alpha=1,fade=t=out:st={dur-0.34:.2f}:d=0.30:alpha=1"
        elif ov_mode == 'out':
            ovf = f"format=rgba,fade=t=out:st={dur-0.34:.2f}:d=0.30:alpha=1"
        else:
            ovf = "format=rgba,fade=t=in:st=0.18:d=0.30:alpha=1"
        fc = f"[0:v]{vf}[bg];[1:v]{ovf}[ov];[bg][ov]overlay=0:0:shortest=1[out]"
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.2f}', '-t', f'{(src_dur or dur):.2f}', '-i', src,
             '-loop', '1', '-t', f'{dur:.2f}', '-i', str(ov),
             '-filter_complex', fc, '-map', '[out]', '-t', f'{dur:.2f}', '-an',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', str(p)])
    segs.append((p, dur, tr_in))

# Compute exact shot start times before burning timed dialogue captions onto the joined video
starts = [0.0]
for i in range(1, len(SHOTS)):
    xf = 0.55 if SHOTS[i][6] == 'fadeblack' else XF
    starts.append(starts[-1] + SHOTS[i - 1][3] - xf)
total_dur = starts[-1] + SHOTS[-1][3]
for i, s in enumerate(starts):
    print(f"   shot {i:02d} @ {s:5.2f}s (dur {SHOTS[i][3]:.2f}s, {SHOTS[i][6]})")
print(f"   TOTAL DURATION: {total_dur:.2f}s")

print("4. Chaining crossfades...")
inputs = []
for p, _, _ in segs:
    inputs += ['-i', str(p)]
filt = []
cur = '[0:v]'
cum = segs[0][1]
for i in range(1, len(segs)):
    xf = 0.55 if segs[i][2] == 'fadeblack' else XF
    off = cum - xf
    nxt = f'[v{i}]'
    filt.append(f'{cur}[{i}:v]xfade=transition={segs[i][2]}:duration={xf:.2f}:offset={off:.2f}{nxt}')
    cur = nxt
    cum = off + segs[i][1]
filt.append(f'{cur}fade=t=in:st=0:d=0.45[vjoin]')
vid_join = OUT / 'video_v6_join.mp4'
run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(filt),
     '-map', '[vjoin]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', str(vid_join)])

# Exact voice / Theta cue anchors (zero overlap asserted programmatically!)
# Exact 48 kHz / 24-bit broadcast master voice cues (ZERO low-bitrate in-game OGGs!)
st_kv   = starts[9] + 0.10   # Kit reel1.wav 24.80s (4.60s): studio mics -> red spiral stairs
st_rv   = starts[11] + 0.45  # Ruby ruby.wav 38.65s (4.40s): hero dock two-shot -> walk-back -> mail map!
st_tape = starts[14] + 0.65  # Raw Theta Signal tape (2.55s): Len's chart -> stormy tower beam
st_tk   = st_tape + 2.85     # Kit closer (7.19s): stormy tower beam -> sea overlook + clean swell!
FIN_T0 = starts[17]
T_ARM = FIN_T0 + F_ARM / FPS
T_ON = FIN_T0 + F_ON / FPS
T_LOCK = FIN_T0 + F_LOCK / FPS
T_CRK0 = FIN_T0 + F_CRK0 / FPS

cues = [
    ('Kit_Open',   st_kv,   4.60, 0.55),
    ('Ruby_Eddie', st_rv,   4.40, 0.55),
    ('Theta_Tape', st_tape, 2.55, 0.55),
    ('Theta_Kit',  st_tk,   7.19, 0.25),
]
print("=== VOICE & THETA CUE AUDIT (ZERO OVERLAP CHECK) ===")
for i, (nm, st, dur, mg) in enumerate(cues):
    print(f"   {nm:11s}: {st:5.2f}s -> {st+dur:5.2f}s (dur {dur:.2f}s)")
    if i > 0:
        gap = st - (cues[i-1][1] + cues[i-1][2])
        print(f"     gap after {cues[i-1][0]}: {gap:.2f}s (min {mg:.2f}s)")
        assert gap >= mg, f"OVERLAP {cues[i-1][0]}->{nm}: {gap:.2f}s"
assert cues[-1][1] + cues[-1][2] <= T_ARM - 0.50, f"Theta_Kit hits Pip-Boy raise: {cues[-1][1]+cues[-1][2]:.2f} vs {T_ARM:.2f}"
print(f"   Pip-Boy arm @ {T_ARM:.2f}s | CRT on @ {T_ON:.2f}s | Lock @ {T_LOCK:.2f}s | Crackle @ {T_CRK0:.2f}s | End @ {total_dur:.2f}s")

# 5. Burn timed dialogue captions directly onto vid_join so muted Discord/Nexus viewers read every beat!
print("5. Burning timed captions...")
cap_plan = [
    (CAP_KV,   st_kv,        st_kv + 4.60),
    (CAP_RV1,  st_rv,        st_rv + 2.75),
    (CAP_RV2,  st_rv + 3.05, st_rv + 4.45),
    (CAP_TAPE, st_tape,      st_tape + 2.55),
    (CAP_TK1,  st_tk,        st_tk + 2.95),
    (CAP_TK2,  st_tk + 3.15, st_tk + 7.19),
]
cap_inputs = ['-i', str(vid_join)]
cap_filt = []
cur = '[0:v]'
for idx, (cp, t0, t1) in enumerate(cap_plan, start=1):
    cap_inputs += ['-loop', '1', '-t', f'{total_dur:.2f}', '-i', str(cp)]
    cap_filt.append(f"[{idx}:v]format=rgba,fade=t=in:st={t0:.2f}:d=0.18:alpha=1,fade=t=out:st={t1-0.20:.2f}:d=0.20:alpha=1[c{idx}]")
    nxt = f"[vc{idx}]"
    cap_filt.append(f"{cur}[c{idx}]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'{nxt}")
    cur = nxt
vid_v6 = OUT / 'video_v6.mp4'
run(['ffmpeg', '-y', '-v', 'error', *cap_inputs, '-filter_complex', ';'.join(cap_filt),
     '-map', cur, '-t', f'{total_dur:.2f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', str(vid_v6)])

# 6. Mix multi-song dial-flip audio + ad + Kit/Ruby + Theta + real Pip-Boy crackle-out!
print("6. Mixing dial-flip music + BlamCo ad + voices + Theta + real Pip-Boy crackle-out...")
def load_f32(path, ss=0.0, dur=None, ch=1, extra_af=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss > 0: cmd += ['-ss', f'{ss:.3f}']
    if dur is not None: cmd += ['-t', f'{dur:.3f}']
    cmd += ['-i', str(path)]
    if extra_af: cmd += ['-af', extra_af]
    cmd += ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    raw = subprocess.check_output(cmd)
    arr = array.array('f'); arr.frombytes(raw); return arr

def place_m(buf, clip, t_sec, gain=1.0, max_sec=None):
    i0 = int(t_sec * SR)
    lim = len(clip) if max_sec is None else min(len(clip), int(max_sec * SR))
    n = len(buf) // 2
    for k in range(lim):
        idx = i0 + k
        if 0 <= idx < n:
            v = clip[k] * gain
            buf[2 * idx] += v; buf[2 * idx + 1] += v

def place_s(buf, clip, t_sec, gain=1.0, max_sec=None):
    i0 = int(t_sec * SR)
    frames = len(clip) // 2
    lim = frames if max_sec is None else min(frames, int(max_sec * SR))
    n = len(buf) // 2
    for k in range(lim):
        idx = i0 + k
        if 0 <= idx < n:
            buf[2 * idx] += clip[2 * k] * gain
            buf[2 * idx + 1] += clip[2 * k + 1] * gain

n_samp = int(total_dur * SR)
# Dial-flip stations!
t_s1 = 0.0                                 # Track 1: Duck, Cover & Fight! (Capital Wasteland)
t_s2 = starts[2] - 0.10                    # Ad: BlamCo Jingle (Point Lookout combat!)
t_s3 = starts[3] - 0.10                    # Track 2: The Devil Won't Take Me Home (PL marsh!)
t_s4 = starts[4] - 0.15                    # Track 3: The Lantern in the Valley (Mercer Landing -> crackle-out!)

duck_c   = load_f32(A_DUCK,   ss=24.0, dur=t_s2 - t_s1 + 0.15, ch=2, extra_af='afade=t=in:st=0:d=0.25,afade=t=out:st=' + f'{t_s2-t_s1-0.05:.2f}' + ':d=0.18')
blamco_c = load_f32(A_BLAMCO, ss=0.0,  dur=t_s3 - t_s2 + 0.15, ch=2, extra_af='afade=t=in:st=0:d=0.08,afade=t=out:st=' + f'{t_s3-t_s2-0.05:.2f}' + ':d=0.18')
devil_c  = load_f32(A_DEVIL,  ss=35.0, dur=t_s4 - t_s3 + 0.15, ch=2, extra_af='afade=t=in:st=0:d=0.12,afade=t=out:st=' + f'{t_s4-t_s3-0.08:.2f}' + ':d=0.22')
lant_c   = load_f32(LANTERN,  ss=28.0, dur=total_dur - t_s4 + 1.0, ch=2, extra_af='afade=t=in:st=0:d=0.45')

mus_buf = array.array('f', [0.0]) * (n_samp * 2)
place_s(mus_buf, duck_c,   t_s1, gain=0.80)
place_s(mus_buf, blamco_c, t_s2, gain=0.86)
place_s(mus_buf, devil_c,  t_s3, gain=0.76)
place_s(mus_buf, lant_c,   t_s4, gain=0.78)

surf_raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-stream_loop', '4', '-i', SURF, '-t', f'{total_dur+1.0:.3f}', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'])
surf_arr = array.array('f'); surf_arr.frombytes(surf_raw)
static_bed = load_f32(STATIC_MP3, ss=18.0, dur=6.0, ch=1)

# ALL 48 kHz / 24-bit broadcast studio WAV masters (identical warmth & presence!)
kv_c    = load_f32(V_KIT_OPEN, ss=24.80, dur=4.60, ch=1, extra_af='highpass=f=90,afade=t=in:st=0:d=0.05,afade=t=out:st=4.44:d=0.16')
rv_c    = load_f32(V_RUBY_LET, ss=38.65, dur=4.40, ch=1, extra_af='highpass=f=90,afade=t=in:st=0:d=0.05,afade=t=out:st=4.22:d=0.18')
th_tape = load_f32(THETA_R3,   ss=81.40, dur=2.55, ch=1, extra_af='afade=t=in:st=0:d=0.05,afade=t=out:st=2.40:d=0.15')
th_kit  = load_f32(THETA_R3,   ss=201.95, dur=7.19, ch=1, extra_af='highpass=f=90,afade=t=in:st=0:d=0.04,afade=t=out:st=7.02:d=0.17')

pb_up     = load_f32(PB / 'ui_pipboy_access_up.wav', ch=1)
pb_down   = load_f32(PB / 'ui_pipboy_access_down.wav', ch=1)
pb_mode   = load_f32(PB / 'ui_pipboy_mode.wav', ch=1)
pb_tuner  = load_f32(PB / 'ui_pipboy_tuner.wav', ch=1)
pb_select = load_f32(PB / 'ui_pipboy_select.wav', ch=1)
pb_hum    = load_f32(PB / 'ui_pipboy_hum_lp.wav', ch=1)
st_c = [load_f32(PB / f'ui_static_c_0{i}.wav', ch=1) for i in (1, 2, 3)]
st_d = [load_f32(PB / f'ui_static_d_0{i}.wav', ch=1) for i in (1, 2)]

vox_buf = array.array('f', [0.0]) * (n_samp * 2)
place_m(vox_buf, kv_c,    st_kv,   gain=1.24)
place_m(vox_buf, rv_c,    st_rv,   gain=1.24)
place_m(vox_buf, th_tape, st_tape, gain=1.95)
place_m(vox_buf, th_kit,  st_tk,   gain=1.30)

sfx_buf = array.array('f', [0.0]) * (n_samp * 2)
# Opening Pip-Boy radio switch-on right at 0.05s!
place_m(sfx_buf, pb_up,    0.04, gain=0.62)
place_m(sfx_buf, pb_tuner, 0.42, gain=0.46)
# Crisp tuner click + short static blip on every dial flip!
for ts in (t_s2, t_s3, t_s4):
    place_m(sfx_buf, pb_tuner, ts - 0.04, gain=0.68)
    place_m(sfx_buf, st_c[2],  ts - 0.02, gain=0.34, max_sec=0.14)
# Static cue dipping into Theta Signal
place_m(sfx_buf, st_c[1], st_tape - 0.22, gain=0.34, max_sec=0.32)
# Finale real Pip-Boy open/tune/select!
place_m(sfx_buf, pb_up,     T_ARM, gain=0.84)
place_m(sfx_buf, pb_mode,   T_ON,  gain=0.66)
place_m(sfx_buf, pb_tuner,  FIN_T0 + (F_ON + 5) / FPS, gain=0.52)
place_m(sfx_buf, pb_tuner,  FIN_T0 + (F_ON + 12) / FPS, gain=0.56)
place_m(sfx_buf, pb_select, T_LOCK, gain=0.60)

# Tuning static sweep across T_ON..T_LOCK
svf_low = svf_band = het_phase = 0.0
sw_s, sw_n = int(T_ON * SR), int((T_LOCK - T_ON + 0.02) * SR)
for k in range(sw_n):
    idx = sw_s + k
    if idx >= n_samp: break
    u = k / max(1, sw_n - 1)
    fc = 650.0 + 1900.0 * (math.sin(math.pi * min(1.0, u * 1.12)) ** 1.1)
    if u > 0.72: fc = 1620.0 - 490.0 * ((u - 0.72) / 0.28)
    f_norm = 2.0 * math.sin(math.pi * fc / SR)
    x = static_bed[k % len(static_bed)]
    svf_low += f_norm * svf_band
    svf_high = x - svf_low - (0.48 + 0.28 * (1.0 - u)) * svf_band
    svf_band = max(-1.5, min(1.5, svf_band + f_norm * svf_high))
    env = min(1.0, u / 0.09) * (1.0 if u < 0.87 else max(0.0, (1.0 - u) / 0.13))
    het_phase += 2.0 * math.pi * (2200.0 - 1540.0 * ease_io(u)) / SR
    val = ((svf_band * 0.65 + x * 0.10) * env * 0.42 + math.sin(het_phase) * 0.042 * (math.sin(math.pi * u) ** 0.85)) * 0.90
    sfx_buf[2 * idx] += val; sfx_buf[2 * idx + 1] += val

# Hum loop + frame-locked crackle-out bursts + staggered pb_down!
hum_s, hum_end = int(T_ON * SR), int((FIN_T0 + 218 / FPS) * SR)
for idx in range(hum_s, min(n_samp, hum_end)):
    rf = int(((idx / SR) - FIN_T0) * FPS)
    hg = 0.20 * (max(0.15, CRACKLE[rf][0]) if rf in CRACKLE else (max(0.0, 1.0 - (rf - 208) / 10.0) if rf >= 208 else 1.0))
    att = min(1.0, ((idx - hum_s) / SR) / 0.10)
    v = pb_hum[idx % len(pb_hum)] * hg * att
    sfx_buf[2 * idx] += v; sfx_buf[2 * idx + 1] += v

place_m(sfx_buf, st_c[2], FIN_T0 + 180 / FPS, gain=0.45, max_sec=0.14)
place_m(sfx_buf, st_c[1], FIN_T0 + 189 / FPS, gain=0.62, max_sec=0.18)
place_m(sfx_buf, st_d[0], FIN_T0 + 197 / FPS, gain=0.72, max_sec=0.28)
place_m(sfx_buf, st_c[0], FIN_T0 + 203 / FPS, gain=0.62, max_sec=0.35)
place_m(sfx_buf, pb_down, FIN_T0 + (203 / FPS) + 0.035, gain=0.36)
place_m(sfx_buf, st_d[1], FIN_T0 + 209 / FPS, gain=0.42, max_sec=0.42)

crk_rng = random.Random(1017)
for idx in range(int(T_CRK0 * SR), min(n_samp, int((FIN_T0 + 219 / FPS) * SR))):
    rf = int(((idx / SR) - FIN_T0) * FPS)
    snow = CRACKLE[rf][2] if rf in CRACKLE else 0.0
    if snow > 0.01:
        burst = static_bed[idx % len(static_bed)] * snow * 0.34
        pop = (crk_rng.random() * 2.0 - 1.0) * 0.32 if crk_rng.random() < (0.0022 * snow) else 0.0
        sfx_buf[2 * idx] += burst + pop; sfx_buf[2 * idx + 1] += burst + pop

for k in range(int(0.08 * SR)):
    idx = int((FIN_T0 + 219 / FPS) * SR) + k
    if idx < n_samp:
        g = max(0.0, 1.0 - k / (0.08 * SR))
        sfx_buf[2 * idx] *= g; sfx_buf[2 * idx + 1] *= g
for idx in range(int((FIN_T0 + 223 / FPS) * SR), n_samp):
    sfx_buf[2 * idx] = 0.0; sfx_buf[2 * idx + 1] = 0.0

# Master sum with dialogue ducking + Theta dip + crisp 1.5ms crackle sputter!
out_pcm = array.array('h')
chop_rng = random.Random(1018)
sm = 0.90
for i in range(n_samp):
    t = i / SR
    rf = int((t - FIN_T0) * FPS) if t >= FIN_T0 else -1
    if st_tape - 0.25 <= t <= st_tk + 7.19 + 0.15:
        tgt = 0.18
    elif (st_kv - 0.15 <= t <= st_kv + 4.60 + 0.20) or (st_rv - 0.15 <= t <= st_rv + 4.40 + 0.20):
        tgt = 0.28
    elif T_ON - 0.04 <= t <= T_LOCK:
        tgt = 0.38
    elif t < T_CRK0:
        tgt = 0.95
    elif rf in CRACKLE:
        tgt = 0.95 * CRACKLE[rf][0]
    elif rf < 218:
        tgt = 0.95 * max(0.0, 1.0 - (rf - F_CRK0) / (218 - F_CRK0)) * 0.45
    else:
        tgt = 0.0
    sm += (tgt - sm) * (0.016 if rf >= F_CRK0 else 0.00032)
    chop = 1.0
    if rf in CRACKLE and CRACKLE[rf][2] > 0.35:
        chop = 0.25 if ((i // 180) % 3 == 0 and chop_rng.random() < 0.45 * CRACKLE[rf][2]) else 1.0
    # Subtle coastal surf on Point Lookout / Mercer Landing (quiet in studio, silent at black)
    if t < starts[2]: sv = 0.0
    elif t < starts[4]: sv = 0.05
    elif t < starts[6]: sv = 0.14
    elif t < starts[11]: sv = 0.035
    elif t < T_LOCK: sv = 0.11
    elif rf < F_CRK0: sv = 0.04
    else: sv = 0.04 * max(0.0, 1.0 - (rf - F_CRK0) / 30.0)
    for ch in (0, 1):
        mv = mus_buf[2 * i + ch] * sm * chop
        wv = surf_arr[2 * i + ch] * sv if (2 * i + ch) < len(surf_arr) else 0.0
        mix = max(-0.98, min(0.98, mv + wv + vox_buf[2 * i + ch] + sfx_buf[2 * i + ch] * 0.88))
        out_pcm.append(int(mix * 32767))

mix_raw = OUT / 'mix_v6_raw.wav'
with wave.open(str(mix_raw), 'wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(out_pcm.tobytes())
mix_v6 = OUT / 'mix_v6.wav'
run(['ffmpeg', '-y', '-v', 'error', '-i', str(mix_raw), '-af', 'loudnorm=I=-15.5:TP=-1.5:LRA=11', '-c:a', 'pcm_s16le', str(mix_v6)])
mix_raw.unlink(missing_ok=True)

print("7. Muxing Trailer v6 MP4...")
run(['ffmpeg', '-y', '-v', 'error', '-i', str(vid_v6), '-i', str(mix_v6),
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', str(DEST_TMP)])
DEST_TMP.replace(DEST)
print(f"DONE -> {DEST} ({DEST.stat().st_size:,} bytes, {total_dur:.2f}s)")
