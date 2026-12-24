"""Build Last Light Radio: Mercer Landing (101.7 FM) Trailer v5 (~65.6s).

Upgrades over v4:
1. Option A typography (~50% bigger, tracked): NimbusSansNarrow-Bold 44px (#e8f2e0)
   + LiberationMono-Regular 22px (#a8e0a4) — tack-sharp on YouTube H.264.
2. 100% honest verified counts from Last-Light-Portable-0.1-bank.zip (station.json):
   26 original songs, 4 in-world ads, nearly 4 hrs unique original audio (3.85 hrs),
   108 banters, 3-part mystery serial (The Theta Signal), 49 voiced island lines.
   Zero "Commonwealth" lore error — strictly Point Lookout / TTW.
3. New cinematography:
   - R8 (19-27-22): Kit walking down red spiral stairs + eye-level glare-free 60 FPS close-up.
   - R9 (19-31-52): Back-angle sea overlook, HERO dock lantern two-shot w/ red lighthouse,
     and dramatic low-angle stormy tower + wide Fresnel beam.
   - R10 (19-34-41): Eye-level Ruby at AUTHORIZED PERSONNEL ONLY door (warm skin balance)
     + Ruby & Kit walking back toward the lighthouse door.
   - Pre-crop delogo removes exact amber cursors (R8: 592,399,25,30; R10: 612,363,26,29).
4. Defining The Theta Signal moment: raw repeating tape signal (reel3.wav 81.40s, 2.70s)
   -> Kit's haunting closer (reel3.wav 201.95s, 7.19s) over stormy tower beam.
5. Approved v5 Pip-Boy -> CRT crackle-out finale (12.20s):
   - Real Fallout: New Vegas Pip-Boy WAVs (extracted locally in scratch/trailer/pb_sfx).
   - Isolated chop_rng = Random(1018) and staggered pb_down (+35ms past st_c[0], gain 0.36).
   - Frame-synced CRT flicker, phosphor collapse, static bursts, and music crackling to -91 dB.
"""
import array
import math
import random
import subprocess
import wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path('/home/aaron/.gemini/antigravity/brain/4777146e-7cf0-4d9e-b36a-b534138336eb/scratch/trailer')
SEG = OUT / 'segs_v5'
SEG.mkdir(parents=True, exist_ok=True)
PB = OUT / 'pb_sfx'
FIN_VID = OUT / 'crt_finale_v5_video.mp4'

DEST = Path('/home/aaron/Videos/Last-Light-Radio-Mercer-Landing-Trailer.mp4')
DEST_TMP = OUT / 'trailer_v5_tmp.mp4'

R1 = '/home/aaron/2026-12-23 17-31-49.mp4'
R2 = '/home/aaron/2026-12-23 17-36-29.mp4'
R3 = '/home/aaron/2026-12-23 17-55-28.mp4'
R4 = '/home/aaron/2026-12-23 18-04-53.mp4'
R8 = '/home/aaron/2026-12-23 19-27-22.mp4'
R9 = '/home/aaron/2026-12-23 19-31-52.mp4'
R10 = '/home/aaron/2026-12-23 19-34-41.mp4'

MOD = Path('/media/aaron/FA601A4A601A0E4F/Games/TTW/mods/Last Light - Mercer Landing')
SURF = str(MOD / 'sound/fx/llr/nightSurf.wav')
MUSIC = '/media/aaron/FA601A4A601A0E4F/Games/TTW/RadioDominion/music-inbox/The_Lantern_in_the_Valley.mp3'
STATIC_MP3 = '/home/aaron/Downloads/Wasteland Static.mp3'
V_KV_HOME = str(MOD / 'sound/Voice/LLRKitVisit.esp/LLRKitVoice/KitVisit_KVHome_00000906_1.ogg')
V_RV_HOME = str(MOD / 'sound/Voice/LLRRubyVisit.esp/LLRRubyVoice/RubyVisit_RVHome_00000904_1.ogg')
THETA_R3 = '/media/aaron/FA601A4A601A0E4F/Games/tmp/curiosities/theta/reel3final/reel3.wav'

F_HEAD = '/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf'
F_MONO = '/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf'

W, H, FPS, SR = 1280, 720, 30, 48000

# Fail fast if any required asset is missing
for req in [
    FIN_VID, R1, R2, R3, R4, R8, R9, R10,
    SURF, MUSIC, STATIC_MP3, V_KV_HOME, V_RV_HOME, THETA_R3, F_HEAD, F_MONO,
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

def run(cmd):
    subprocess.run(cmd, check=True)

def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)

def draw_tracked(dr, xy, text, font, fill, tracking=4):
    x, y = xy
    for ch in text:
        dr.text((x, y), ch, font=font, fill=fill)
        bb = dr.textbbox((0, 0), ch, font=font)
        x += (bb[2] - bb[0]) + tracking

def tracked_width(dr, text, font, tracking=4):
    if not text:
        return 0
    total = 0
    for ch in text:
        bb = dr.textbbox((0, 0), ch, font=font)
        total += (bb[2] - bb[0]) + tracking
    return total - tracking

def make_overlay_v5(path, main_line, sub_line=None, y_pos=592):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    grad = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(grad)
    top_y = y_pos - 62
    for y in range(top_y, H):
        t = min(1.0, (y - top_y) / 68.0)
        gd.line((0, y, W, y), fill=int(162 * t))
    im = Image.composite(Image.new('RGBA', (W, H), (6, 12, 14, 255)), im, grad)
    dr = ImageDraw.Draw(im)

    fh = ImageFont.truetype(F_HEAD, 44)
    mw = tracked_width(dr, main_line, fh, tracking=4)
    mx = (W - mw) // 2
    draw_tracked(dr, (mx + 2, y_pos + 2), main_line, fh, (0, 0, 0, 225), tracking=4)
    draw_tracked(dr, (mx, y_pos), main_line, fh, (232, 242, 224, 250), tracking=4)

    if sub_line:
        fm = ImageFont.truetype(F_MONO, 22)
        sw = tracked_width(dr, sub_line, fm, tracking=3)
        sx = (W - sw) // 2
        sy = y_pos + 56
        draw_tracked(dr, (sx + 1, sy + 1), sub_line, fm, (0, 0, 0, 225), tracking=3)
        draw_tracked(dr, (sx, sy), sub_line, fm, (168, 224, 164, 245), tracking=3)
    im.save(path)

print("1. Rendering Option A tracked title overlays (verified counts only)...")
OV1 = OUT / 'ov5_hook.png'
OV2 = OUT / 'ov5_stats1.png'
OV3 = OUT / 'ov5_stats2.png'
OV4 = OUT / 'ov5_theta.png'
make_overlay_v5(OV1, "A NEW SIGNAL OUT OF POINT LOOKOUT", "101.7 FM  |  LAST LIGHT RADIO", y_pos=592)
make_overlay_v5(OV2, "26 ORIGINAL SONGS  |  4 IN-WORLD ADS", "NEARLY 4 HOURS OF ORIGINAL AUDIO", y_pos=592)
make_overlay_v5(OV3, "108 BANTERS  |  3-PART MYSTERY", "49 VOICED ISLAND LINES", y_pos=592)
make_overlay_v5(OV4, "WASTELAND CURIOSITIES", "THE THETA SIGNAL  |  AFTER MIDNIGHT", y_pos=592)

def make_vf(contrast=1.05, sat=1.06, bright=0.01, gamma=1.08, pre_delogo=None, colorbal=None, vig=True):
    parts = []
    # Apply delogo in RAW 1280x720 source coordinates before cropping/scaling!
    if pre_delogo:
        parts.append(f'delogo={pre_delogo}')
    parts += ['crop=1252:704:20:16', 'scale=1280:720:flags=lanczos']
    if colorbal:
        parts.append(f'colorbalance={colorbal}')
    parts.append(f'eq=contrast={contrast:.2f}:saturation={sat:.2f}:brightness={bright:.2f}:gamma={gamma:.2f}')
    if vig:
        parts.append('vignette=angle=PI/7')
    parts.append(f'fps={FPS},format=yuv420p,setsar=1')
    return ','.join(parts)

FIN_FRAMES = 366
FIN_DUR = FIN_FRAMES / FPS  # 12.20s

# (kind, src, ss, dur, vf, tr_in, ov_png, ov_mode)
# ov_mode: 'both' (fade in & out), 'in' (shared start), 'out' (shared end)
SHOTS = [
    ('vid', R1,  16.4, 3.9, make_vf(1.06, 1.08, 0.02, 1.24), 'fade',      OV1, 'both'),  # 0: Stormy lighthouse + wide beam hook
    ('vid', R4,   4.0, 2.6, make_vf(1.05, 1.06, 0.01, 1.10), 'fade',      None, None),   # 1: Duchess Gambit steam
    ('vid', R4,  23.4, 2.9, make_vf(1.06, 1.08, 0.01, 1.14), 'fade',      None, None),   # 2: MERCER LANDING 101.7 FM sign + skiff
    ('vid', R4,  39.8, 2.4, make_vf(1.05, 1.06, 0.01, 1.12), 'fade',      None, None),   # 3: Ferris wheel behind sign
    ('vid', R1,  22.0, 2.6, make_vf(1.06, 1.08, 0.02, 1.24), 'fadeblack', None, None),   # 4: Smooth dip-to-black crossing -> LifeRing
    ('vid', R9,  10.8, 3.3, make_vf(1.05, 1.07, 0.02, 1.18), 'fade',      None, None),   # 5: Ruby & Kit overlooking stormy sea
    ('vid', R3,   4.0, 2.6, make_vf(1.05, 1.06, 0.01, 1.10), 'fade',      None, None),   # 6: Wide lighthouse interior
    ('vid', R3,  10.2, 2.4, make_vf(1.05, 1.06, 0.01, 1.06), 'fade',      None, None),   # 7: Len's growth marks beside lantern
    ('vid', R3,  22.0, 2.4, make_vf(1.05, 1.08, 0.02, 1.12), 'fade',      None, None),   # 8: WHERE YOU HEAR US map + Nell's note
    ('vid', R3,  48.8, 2.7, make_vf(1.06, 1.08, 0.01, 1.08), 'fade',      None, None),   # 9: Workbench w/ pistol, wrench, tube radio
    ('vid', R3,  57.2, 2.6, make_vf(1.05, 1.08, 0.01, 1.10), 'fade',      None, None),   # 10: Studio tapestry + twin desk mics
    ('vid', R8,  12.6, 2.8, make_vf(1.06, 1.08, 0.01, 1.12), 'fade',      None, None),   # 11: Kit walking down red spiral stairs
    ('vid', R8,  18.6, 4.0, make_vf(1.05, 1.06, 0.00, 1.06, pre_delogo='x=592:y=399:w=25:h=30'), 'fade', None, None),  # 12: Eye-level Kit (60 FPS, zero glare!)
    ('vid', R10,  9.6, 4.0, make_vf(1.05, 1.04, 0.00, 1.08, pre_delogo='x=612:y=363:w=26:h=29', colorbal='rm=0.10:gm=-0.03:bm=-0.07'), 'fade', None, None),  # 13: Eye-level Ruby (warmed!)
    ('vid', R10,  3.7, 2.3, make_vf(1.05, 1.07, 0.02, 1.18), 'fade',      None, None),   # 14: Ruby & Kit walking back to red door
    ('vid', R9,  65.5, 3.6, make_vf(1.06, 1.08, 0.02, 1.18), 'fade',      OV2, 'both'),  # 15: HERO lantern two-shot (clean, ends before Pip-Boy!)
    ('vid', R2,  58.2, 2.8, make_vf(1.07, 1.10, 0.03, 1.24), 'fade',      OV3, 'in'),    # 16: Brightened ON AIR sign
    ('vid', R3,  67.8, 2.9, make_vf(1.05, 1.08, 0.02, 1.10), 'fade',      OV3, 'out'),   # 17: AFTER MIDNIGHT + Wasteland Curiosities
    ('vid', R9,  76.0, 4.8, 'setpts=1.42*PTS,' + make_vf(1.06, 1.08, 0.02, 1.20), 'fade', OV4, 'both'),  # 18: Pure stormy tower + wide beam (smooth 42fps->30fps!)
    ('vid', R3,  78.8, 3.5, make_vf(1.05, 1.08, 0.02, 1.10), 'fade',      None, None),   # 19: Hazel Nightbird + LLR poster
    ('pre', str(FIN_VID), 0.0, FIN_DUR, None,                'fade',      None, None),   # 20: Approved v5 Pip-Boy CRT crackle-out finale
]

XF = 0.42
print("2. Rendering normalized video segments...")
segs = []
for i, (kind, src, ss, dur, vf, tr_in, ov, ov_mode) in enumerate(SHOTS):
    p = SEG / f's{i:02d}.mp4'
    if kind == 'pre':
        p = Path(src)
    elif ov is None:
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.2f}', '-t', f'{dur:.2f}', '-i', src,
             '-an', '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', str(p)])
    else:
        if ov_mode == 'both':
            ovf = f"format=rgba,fade=t=in:st=0.25:d=0.40:alpha=1,fade=t=out:st={dur-0.45:.2f}:d=0.40:alpha=1"
        elif ov_mode == 'in':
            ovf = "format=rgba,fade=t=in:st=0.20:d=0.38:alpha=1"
        else:
            ovf = f"format=rgba,fade=t=out:st={dur-0.45:.2f}:d=0.40:alpha=1"
        fc = f"[0:v]{vf}[bg];[1:v]{ovf}[ov];[bg][ov]overlay=0:0:shortest=1[out]"
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.2f}', '-t', f'{(dur / 1.42 if vf.startswith("setpts=1.42*PTS,") else dur):.2f}', '-i', src,
             '-loop', '1', '-t', f'{dur:.2f}', '-i', str(ov),
             '-filter_complex', fc, '-map', '[out]', '-t', f'{dur:.2f}', '-an',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', str(p)])
    segs.append((p, dur, tr_in))

print("3. Chaining crossfades...")
inputs = []
for p, _, _ in segs:
    inputs += ['-i', str(p)]
filt = []
cur = '[0:v]'
cum = segs[0][1]
for i in range(1, len(segs)):
    xf = 0.72 if segs[i][2] == 'fadeblack' else XF
    off = cum - xf
    nxt = f'[v{i}]'
    filt.append(f'{cur}[{i}:v]xfade=transition={segs[i][2]}:duration={xf:.2f}:offset={off:.2f}{nxt}')
    cur = nxt
    cum = off + segs[i][1]
filt.append(f'{cur}fade=t=in:st=0:d=0.55[vout]')
total_dur = cum
vid_out = OUT / 'video_v5.mp4'
run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(filt),
     '-map', '[vout]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', str(vid_out)])

starts = [0.0]
for i in range(1, len(SHOTS)):
    xf = 0.72 if SHOTS[i][5] == 'fadeblack' else XF
    starts.append(starts[-1] + SHOTS[i - 1][3] - xf)
for i, s in enumerate(starts):
    print(f"   shot {i:02d} @ {s:5.2f}s (dur {SHOTS[i][3]:.2f}s, {SHOTS[i][5]})")
print(f"   TOTAL DURATION: {total_dur:.2f}s")

# Finale timeline anchors (relative to full trailer)
FIN_T0 = starts[20]
F_ARM, F_ON, F_LOCK, F_CRK0 = 81, 95, 116, 298
T_ARM = FIN_T0 + F_ARM / FPS
T_ON = FIN_T0 + F_ON / FPS
T_LOCK = FIN_T0 + F_LOCK / FPS
T_CRK0 = FIN_T0 + F_CRK0 / FPS

# Exact same verified CRACKLE table synced to crt_finale_v5_video.mp4!
CRACKLE = {
    302: (0.45, 0.45), 303: (0.86, 0.20), 304: (0.62, 0.30),
    314: (0.28, 0.65), 315: (0.88, 0.22), 316: (0.36, 0.55), 317: (0.94, 0.08),
    323: (0.14, 0.85), 324: (0.74, 0.45), 325: (0.06, 0.90), 326: (0.58, 0.65),
    327: (0.22, 0.80), 328: (0.04, 0.50), 329: (0.46, 0.72), 330: (0.12, 0.60),
    331: (0.38, 0.55), 332: (0.18, 0.42), 333: (0.34, 0.35), 334: (0.08, 0.22),
    335: (0.30, 0.18), 336: (0.22, 0.15), 337: (0.16, 0.10), 338: (0.28, 0.08),
    339: (0.10, 0.06), 340: (0.22, 0.05), 341: (0.14, 0.04), 342: (0.09, 0.03),
    343: (0.12, 0.02), 344: (0.06, 0.02), 345: (0.04, 0.01), 346: (0.02, 0.00),
}

# Spoken + Theta Signal cue audit (STRICT zero-overlap check!)
st_kv = starts[11] + 0.30
st_rv = starts[13] + 0.66
# Also shift Theta cues -1.0s to match tighter s15 (3.6s vs 4.5s -> 0.9s earlier!)
st_th_tape = 42.10
st_th_kit = 45.15
cues = [
    ('KVHome_1',   st_kv,      5.47, 0.55),
    ('RVHome_1',   st_rv,      7.02, 0.55),
    ('Theta_Tape', st_th_tape, 2.70, 0.55),
    ('Theta_Kit',  st_th_kit,  7.19, 0.30),  # intentional 0.35s breath after tape stop!
]
print("=== VOICE & THETA CUE AUDIT (ZERO OVERLAP CHECK) ===")
for i, (nm, st, dur, min_gap) in enumerate(cues):
    en = st + dur
    print(f"   {nm:11s}: {st:5.2f}s -> {en:5.2f}s (dur {dur:.2f}s)")
    if i > 0:
        gap = st - (cues[i - 1][1] + cues[i - 1][2])
        print(f"     gap after {cues[i - 1][0]}: {gap:.2f}s (min {min_gap:.2f}s)")
        assert gap >= min_gap, f"OVERLAP/TOO TIGHT between {cues[i - 1][0]} and {nm}: {gap:.2f}s"
assert cues[-1][1] + cues[-1][2] <= T_ARM - 1.80, f"Theta_Kit too close to Pip-Boy raise: {cues[-1][1]+cues[-1][2]:.2f} vs {T_ARM:.2f}"
print(f"   Pip-Boy arm @ {T_ARM:.2f}s | CRT on @ {T_ON:.2f}s | Lock @ {T_LOCK:.2f}s | Crackle @ {T_CRK0:.2f}s")
print(f"   Clean swell before Pip-Boy raise: {T_ARM - (cues[-1][1]+cues[-1][2]):.2f}s")

print("4. Mixing sample-accurate Trailer v5 audio...")
def load_f32(path, ss=0.0, dur=None, ch=1, extra_af=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss > 0:
        cmd += ['-ss', f'{ss:.3f}']
    if dur is not None:
        cmd += ['-t', f'{dur:.3f}']
    cmd += ['-i', str(path)]
    if extra_af:
        cmd += ['-af', extra_af]
    cmd += ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    raw = subprocess.check_output(cmd)
    arr = array.array('f')
    arr.frombytes(raw)
    return arr

def place_mono_into_stereo(buf, clip, t_sec, gain=1.0, max_sec=None):
    i0 = int(t_sec * SR)
    lim = len(clip) if max_sec is None else min(len(clip), int(max_sec * SR))
    n = len(buf) // 2
    for k in range(lim):
        idx = i0 + k
        if 0 <= idx < n:
            v = clip[k] * gain
            buf[2 * idx] += v
            buf[2 * idx + 1] += v

n_samp = int(total_dur * SR)

# Load beds & voices
mus_arr = load_f32(MUSIC, ss=13.0, dur=total_dur + 1.0, ch=2)
surf_raw = subprocess.check_output([
    'ffmpeg', '-v', 'error', '-stream_loop', '4', '-i', SURF,
    '-t', f'{total_dur + 1.0:.3f}', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-',
])
surf_arr = array.array('f')
surf_arr.frombytes(surf_raw)
static_bed = load_f32(STATIC_MP3, ss=18.0, dur=6.0, ch=1)

# Voices (gentle highpass removes rumble)
kv_clip = load_f32(V_KV_HOME, ch=1, extra_af='highpass=f=95')
rv_clip = load_f32(V_RV_HOME, ch=1, extra_af='highpass=f=95')
# Theta Signal: raw tape (81.40s, +6 dB boost since mean is -28.3 dB) -> Kit closer (201.95s)
th_tape = load_f32(THETA_R3, ss=81.40, dur=2.70, ch=1,
                   extra_af='afade=t=in:st=0:d=0.06,afade=t=out:st=2.55:d=0.15')
th_kit = load_f32(THETA_R3, ss=201.95, dur=7.19, ch=1,
                  extra_af='highpass=f=90,afade=t=in:st=0:d=0.05,afade=t=out:st=7.02:d=0.17')

# Real Fallout: New Vegas Pip-Boy WAVs
pb_up     = load_f32(PB / 'ui_pipboy_access_up.wav', ch=1)
pb_down   = load_f32(PB / 'ui_pipboy_access_down.wav', ch=1)
pb_mode   = load_f32(PB / 'ui_pipboy_mode.wav', ch=1)
pb_tuner  = load_f32(PB / 'ui_pipboy_tuner.wav', ch=1)
pb_select = load_f32(PB / 'ui_pipboy_select.wav', ch=1)
pb_hum    = load_f32(PB / 'ui_pipboy_hum_lp.wav', ch=1)
st_c = [load_f32(PB / f'ui_static_c_0{i}.wav', ch=1) for i in (1, 2, 3)]
st_d = [load_f32(PB / f'ui_static_d_0{i}.wav', ch=1) for i in (1, 2)]

# Build voice + SFX stereo stems
vox_buf = array.array('f', [0.0]) * (n_samp * 2)
place_mono_into_stereo(vox_buf, kv_clip, st_kv, gain=1.22)
place_mono_into_stereo(vox_buf, rv_clip, st_rv, gain=1.22)
place_mono_into_stereo(vox_buf, th_tape, st_th_tape, gain=1.95)
place_mono_into_stereo(vox_buf, th_kit,  st_th_kit,  gain=1.28)

sfx_buf = array.array('f', [0.0]) * (n_samp * 2)
# Opening subtle radio tune-in static (0.00..1.10s)
place_mono_into_stereo(sfx_buf, st_c[0], 0.05, gain=0.22, max_sec=0.70)
# Subtle static cue dipping into After Midnight / Theta Signal (42.75s)
place_mono_into_stereo(sfx_buf, st_c[1], st_th_tape - 0.25, gain=0.30, max_sec=0.38)
# Finale: real Pip-Boy open/tune/select at exact frame marks!
place_mono_into_stereo(sfx_buf, pb_up,     T_ARM, gain=0.84)
place_mono_into_stereo(sfx_buf, pb_mode,   T_ON,  gain=0.66)
place_mono_into_stereo(sfx_buf, pb_tuner,  FIN_T0 + (F_ON + 5) / FPS, gain=0.52)
place_mono_into_stereo(sfx_buf, pb_tuner,  FIN_T0 + (F_ON + 13) / FPS, gain=0.56)
place_mono_into_stereo(sfx_buf, pb_select, T_LOCK, gain=0.60)

# Radio tuning static sweep (T_ON..T_LOCK) with Chamberlin SVF bandpass + soft heterodyne
svf_low = svf_band = het_phase = 0.0
sw_s, sw_n = int(T_ON * SR), int((T_LOCK - T_ON + 0.02) * SR)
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
    val = ((svf_band * 0.65 + x * 0.10) * env * 0.42 + math.sin(het_phase) * 0.042 * (math.sin(math.pi * u) ** 0.85)) * 0.90
    sfx_buf[2 * idx] += val
    sfx_buf[2 * idx + 1] += val

# Authentic Pip-Boy hum loop across hold -> dying with CRACKLE
hum_s = int(T_ON * SR)
hum_end = int((FIN_T0 + 347 / FPS) * SR)
for idx in range(hum_s, min(n_samp, hum_end)):
    rel_fr = int(((idx / SR) - FIN_T0) * FPS)
    h_gain = 0.20
    if rel_fr in CRACKLE:
        h_gain *= max(0.15, CRACKLE[rel_fr][0])
    elif rel_fr >= 338:
        h_gain *= max(0.0, 1.0 - (rel_fr - 338) / 9.0)
    att = min(1.0, ((idx - hum_s) / SR) / 0.10)
    v = pb_hum[idx % len(pb_hum)] * h_gain * att
    sfx_buf[2 * idx] += v
    sfx_buf[2 * idx + 1] += v

# Frame-locked static crackle bursts synced to CRACKLE + staggered pb_down (+35ms past st_c[0])!
place_mono_into_stereo(sfx_buf, st_c[2], FIN_T0 + 302 / FPS, gain=0.45, max_sec=0.14)
place_mono_into_stereo(sfx_buf, st_c[1], FIN_T0 + 314 / FPS, gain=0.62, max_sec=0.18)
place_mono_into_stereo(sfx_buf, st_d[0], FIN_T0 + 323 / FPS, gain=0.72, max_sec=0.28)
place_mono_into_stereo(sfx_buf, st_c[0], FIN_T0 + 329 / FPS, gain=0.62, max_sec=0.35)
place_mono_into_stereo(sfx_buf, pb_down, FIN_T0 + (329 / FPS) + 0.035, gain=0.36)
place_mono_into_stereo(sfx_buf, st_d[1], FIN_T0 + 335 / FPS, gain=0.42, max_sec=0.42)

# Fine continuous crackle gate across F_CRK0..347 with dedicated SFX RNG
crk_rng = random.Random(1017)
for idx in range(int(T_CRK0 * SR), min(n_samp, int((FIN_T0 + 349 / FPS) * SR))):
    rel_fr = int(((idx / SR) - FIN_T0) * FPS)
    snow = CRACKLE[rel_fr][1] if rel_fr in CRACKLE else 0.0
    if snow > 0.01:
        burst = static_bed[idx % len(static_bed)] * snow * 0.34
        pop = (crk_rng.random() * 2.0 - 1.0) * 0.32 if crk_rng.random() < (0.0022 * snow) else 0.0
        sfx_buf[2 * idx] += burst + pop
        sfx_buf[2 * idx + 1] += burst + pop

# Fade SFX cleanly to zero at F348..F352
for k in range(int(0.08 * SR)):
    idx = int((FIN_T0 + 348 / FPS) * SR) + k
    if idx < n_samp:
        g = max(0.0, 1.0 - k / (0.08 * SR))
        sfx_buf[2 * idx] *= g
        sfx_buf[2 * idx + 1] *= g
for idx in range(int((FIN_T0 + 352 / FPS) * SR), n_samp):
    sfx_buf[2 * idx] = 0.0
    sfx_buf[2 * idx + 1] = 0.0

# Combine music (smooth ducking under dialogue + deeper dip under Theta + tight flicker sputter!) + surf + vox + sfx
out_pcm = array.array('h')
chop_rng = random.Random(1018)  # isolated RNG so music chop never shifts SFX snaps!
smooth_m = 0.0
for i in range(n_samp):
    t = i / SR
    rel_fr = int((t - FIN_T0) * FPS) if t >= FIN_T0 else -1

    # Music target envelope
    if t < 1.35:
        tgt_m = 0.72 * (t / 1.35)
    elif st_th_tape - 0.30 <= t <= st_th_kit + 7.19 + 0.15:
        tgt_m = 0.17  # eerie drop under The Theta Signal!
    elif (st_kv - 0.15 <= t <= st_kv + 5.47 + 0.25) or (st_rv - 0.15 <= t <= st_rv + 7.02 + 0.25):
        tgt_m = 0.28  # clean dialogue ducking
    elif T_ON - 0.04 <= t <= T_LOCK:
        tgt_m = 0.38  # tuning sweep breath
    elif t < T_CRK0:
        tgt_m = 0.78
    elif rel_fr in CRACKLE:
        tgt_m = 0.80 * CRACKLE[rel_fr][0]
    elif rel_fr < 347:
        tgt_m = 0.80 * max(0.0, 1.0 - (rel_fr - F_CRK0) / (347 - F_CRK0)) * 0.45
    else:
        tgt_m = 0.0

    # Smooth ducking during main trailer, crisp 1.5ms sputter during crackle-out!
    rate = 0.016 if (rel_fr >= F_CRK0) else 0.00028
    smooth_m += (tgt_m - smooth_m) * rate

    song_chop = 1.0
    if rel_fr in CRACKLE and CRACKLE[rel_fr][1] > 0.35:
        song_chop = 0.25 if ((i // 180) % 3 == 0 and chop_rng.random() < 0.45 * CRACKLE[rel_fr][1]) else 1.0

    # Surf envelope (low inside lighthouse, up on sea/pier, dies cleanly into black)
    if t < 0.7:
        sv = 0.17 * (t / 0.7)
    elif starts[6] <= t < starts[15]:
        sv = 0.045
    elif starts[16] <= t < starts[18]:
        sv = 0.040
    elif t < T_LOCK:
        sv = 0.15
    elif rel_fr < F_CRK0:
        sv = 0.045
    else:
        sv = 0.045 * max(0.0, 1.0 - (rel_fr - F_CRK0) / 36.0)

    for ch in (0, 1):
        mv = mus_arr[2 * i + ch] * smooth_m * song_chop if (2 * i + ch) < len(mus_arr) else 0.0
        wv = surf_arr[2 * i + ch] * sv if (2 * i + ch) < len(surf_arr) else 0.0
        mix = max(-0.98, min(0.98, mv + wv + vox_buf[2 * i + ch] + sfx_buf[2 * i + ch] * 0.88))
        out_pcm.append(int(mix * 32767))

mix_raw = OUT / 'mix_v5_raw.wav'
with wave.open(str(mix_raw), 'wb') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(out_pcm.tobytes())

# Two-pass safety loudness check -> normalize cleanly (-15.5 LUFS, -1.5 dBTP)
mix_v5 = OUT / 'mix_v5.wav'
run(['ffmpeg', '-y', '-v', 'error', '-i', str(mix_raw),
     '-af', 'loudnorm=I=-15.5:TP=-1.5:LRA=11', '-c:a', 'pcm_s16le', str(mix_v5)])
mix_raw.unlink(missing_ok=True)

print("5. Muxing final Trailer v5 MP4...")
run(['ffmpeg', '-y', '-v', 'error', '-i', str(vid_out), '-i', str(mix_v5),
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', str(DEST_TMP)])
DEST_TMP.replace(DEST)
print(f"DONE -> {DEST} ({DEST.stat().st_size:,} bytes, {total_dur:.2f}s)")
