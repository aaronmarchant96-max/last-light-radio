"""Fast BC1 (DXT1) and BC3 (DXT5) mipmapped DDS writer for Last Light Radio.

Compiles a tiny C shared library on first use (via gcc -O3) into /tmp/llr_dxt.so
so 2048x2048 sheets compress with full Lanczos mipmap chains in <0.15s.

Gamebryo rules:
  - Opaque diffuse atlases (harbor, mercer, ferry, elevator, lenmarks, print0..4):
      fmt='DXT1' with full mipmaps (~6:1 smaller than RGBA8, eliminates Vega 7 cache thrash).
  - Alpha masks & normal maps with specular gloss in alpha (sweep, harbor_n, paper_n):
      fmt='DXT5' with full mipmaps (preserves matte alpha=6/12 so wood/paper never turn shiny).
"""
import ctypes
import struct
import subprocess
from pathlib import Path
from PIL import Image

_C_SRC = r"""
#include <stdint.h>

static inline uint16_t pack565(int r, int g, int b) {
    return (uint16_t)(((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3));
}

static inline void unpack565(uint16_t c, int *r, int *g, int *b) {
    int rv = (c >> 11) & 31;
    int gv = (c >> 5) & 63;
    int bv = c & 31;
    *r = (rv << 3) | (rv >> 2);
    *g = (gv << 2) | (gv >> 4);
    *b = (bv << 3) | (bv >> 2);
}

static void encode_color_block(const uint8_t *px, uint8_t *out) {
    int min_r = 255, min_g = 255, min_b = 255;
    int max_r = 0,   max_g = 0,   max_b = 0;
    for (int i = 0; i < 16; ++i) {
        int r = px[i*4+0], g = px[i*4+1], b = px[i*4+2];
        if (r < min_r) min_r = r; if (r > max_r) max_r = r;
        if (g < min_g) min_g = g; if (g > max_g) max_g = g;
        if (b < min_b) min_b = b; if (b > max_b) max_b = b;
    }
    /* Inset bounding box slightly (1/16) to reduce endpoint outlier error */
    int ir = (max_r - min_r) >> 4;
    int ig = (max_g - min_g) >> 4;
    int ib = (max_b - min_b) >> 4;
    min_r += ir; max_r -= ir;
    min_g += ig; max_g -= ig;
    min_b += ib; max_b -= ib;

    uint16_t c0 = pack565(max_r, max_g, max_b);
    uint16_t c1 = pack565(min_r, min_g, min_b);
    if (c0 < c1) { uint16_t t = c0; c0 = c1; c1 = t; }

    uint32_t idx = 0;
    if (c0 == c1) {
        /* Solid block: c0 > c1 required for 4-color mode unless all indices 0 */
        out[0] = c0 & 0xFF; out[1] = c0 >> 8;
        out[2] = c1 & 0xFF; out[3] = c1 >> 8;
        out[4] = out[5] = out[6] = out[7] = 0;
        return;
    }

    int pr[4], pg[4], pb[4];
    unpack565(c0, &pr[0], &pg[0], &pb[0]);
    unpack565(c1, &pr[1], &pg[1], &pb[1]);
    pr[2] = (2*pr[0] + pr[1] + 1) / 3;
    pg[2] = (2*pg[0] + pg[1] + 1) / 3;
    pb[2] = (2*pb[0] + pb[1] + 1) / 3;
    pr[3] = (pr[0] + 2*pr[1] + 1) / 3;
    pg[3] = (pg[0] + 2*pg[1] + 1) / 3;
    pb[3] = (pb[0] + 2*pb[1] + 1) / 3;

    for (int i = 0; i < 16; ++i) {
        int r = px[i*4+0], g = px[i*4+1], b = px[i*4+2];
        int best = 0, best_d = 0x7fffffff;
        for (int k = 0; k < 4; ++k) {
            int dr = r - pr[k], dg = g - pg[k], db = b - pb[k];
            int d = dr*dr*2 + dg*dg*4 + db*db;
            if (d < best_d) { best_d = d; best = k; }
        }
        idx |= ((uint32_t)best) << (2 * i);
    }
    out[0] = c0 & 0xFF; out[1] = c0 >> 8;
    out[2] = c1 & 0xFF; out[3] = c1 >> 8;
    out[4] = idx & 0xFF; out[5] = (idx >> 8) & 0xFF;
    out[6] = (idx >> 16) & 0xFF; out[7] = (idx >> 24) & 0xFF;
}

static void encode_alpha_block(const uint8_t *px, uint8_t *out) {
    int a_min = 255, a_max = 0;
    for (int i = 0; i < 16; ++i) {
        int a = px[i*4+3];
        if (a < a_min) a_min = a;
        if (a > a_max) a_max = a;
    }
    out[0] = (uint8_t)a_max;
    out[1] = (uint8_t)a_min;
    if (a_max == a_min) {
        for (int i = 2; i < 8; ++i) out[i] = 0;
        return;
    }
    int pal[8];
    pal[0] = a_max; pal[1] = a_min;
    for (int k = 1; k <= 6; ++k) {
        pal[k+1] = ((7 - k) * a_max + k * a_min + 3) / 7;
    }
    uint64_t bits = 0;
    for (int i = 0; i < 16; ++i) {
        int a = px[i*4+3];
        int best = 0, best_d = 9999;
        for (int k = 0; k < 8; ++k) {
            int d = a - pal[k]; if (d < 0) d = -d;
            if (d < best_d) { best_d = d; best = k; }
        }
        bits |= ((uint64_t)best) << (3 * i);
    }
    for (int i = 0; i < 6; ++i) {
        out[2 + i] = (uint8_t)((bits >> (8 * i)) & 0xFF);
    }
}

void compress_surface(const uint8_t *rgba, int w, int h, int is_dxt5, uint8_t *out) {
    int bw = (w + 3) / 4;
    int bh = (h + 3) / 4;
    int stride = is_dxt5 ? 16 : 8;
    uint8_t block[64];
    for (int by = 0; by < bh; ++by) {
        for (int bx = 0; bx < bw; ++bx) {
            for (int py = 0; py < 4; ++py) {
                int sy = by * 4 + py; if (sy >= h) sy = h - 1;
                for (int px_i = 0; px_i < 4; ++px_i) {
                    int sx = bx * 4 + px_i; if (sx >= w) sx = w - 1;
                    const uint8_t *s = rgba + (sy * w + sx) * 4;
                    uint8_t *d = block + (py * 4 + px_i) * 4;
                    d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3];
                }
            }
            uint8_t *dst = out + (by * bw + bx) * stride;
            if (is_dxt5) {
                encode_alpha_block(block, dst);
                encode_color_block(block, dst + 8);
            } else {
                encode_color_block(block, dst);
            }
        }
    }
}
"""

_LIB = None


def _get_lib():
    global _LIB
    if _LIB is not None:
        return _LIB
    so_path = Path('/tmp/llr_dxt_v1.so')
    c_path = Path('/tmp/llr_dxt_v1.c')
    if not so_path.exists():
        c_path.write_text(_C_SRC, encoding='ascii')
        subprocess.run(['gcc', '-O3', '-shared', '-fPIC', str(c_path), '-o', str(so_path)], check=True)
    lib = ctypes.CDLL(str(so_path))
    lib.compress_surface.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
    lib.compress_surface.restype = None
    _LIB = lib
    return lib


def build_dds_bytes(img: Image.Image, fmt: str = 'DXT1', mipmaps: bool = True) -> bytes:
    assert fmt in ('DXT1', 'DXT5'), f'Unsupported DDS format: {fmt}'
    lib = _get_lib()
    im = img.convert('RGBA')
    w0, h0 = im.size
    is_dxt5 = 1 if fmt == 'DXT5' else 0
    block_bytes = 16 if is_dxt5 else 8

    levels = []
    w, h = w0, h0
    cur = im
    while True:
        raw = cur.tobytes()
        bw, bh = max(1, (w + 3) // 4), max(1, (h + 3) // 4)
        out = ctypes.create_string_buffer(bw * bh * block_bytes)
        lib.compress_surface(raw, w, h, is_dxt5, out)
        levels.append(out.raw)
        if not mipmaps or (w == 1 and h == 1):
            break
        nw, nh = max(1, w // 2), max(1, h // 2)
        cur = cur.resize((nw, nh), Image.Resampling.LANCZOS)
        w, h = nw, nh

    # DDS header (124 bytes after b'DDS ')
    DDSD_CAPS = 0x1
    DDSD_HEIGHT = 0x2
    DDSD_WIDTH = 0x4
    DDSD_PIXELFORMAT = 0x1000
    DDSD_MIPMAPCOUNT = 0x20000
    DDSD_LINEARSIZE = 0x80000
    flags = DDSD_CAPS | DDSD_HEIGHT | DDSD_WIDTH | DDSD_PIXELFORMAT | DDSD_LINEARSIZE
    if len(levels) > 1:
        flags |= DDSD_MIPMAPCOUNT

    DDSCAPS_COMPLEX = 0x8
    DDSCAPS_TEXTURE = 0x1000
    DDSCAPS_MIPMAP = 0x400000
    caps = DDSCAPS_TEXTURE | (DDSCAPS_COMPLEX | DDSCAPS_MIPMAP if len(levels) > 1 else 0)

    top_linear = max(1, (w0 + 3) // 4) * max(1, (h0 + 3) // 4) * block_bytes
    pf = struct.pack('<II4sIIIII', 32, 0x4, fmt.encode('ascii'), 0, 0, 0, 0, 0)
    hdr = struct.pack(
        '<7I44s32s5I',
        124, flags, h0, w0, top_linear, 0, len(levels),
        bytes(44), pf, caps, 0, 0, 0, 0
    )
    return b'DDS ' + hdr + b''.join(levels)


def save_dds(img: Image.Image, path, fmt: str = 'DXT1', mipmaps: bool = True):
    path = Path(path)
    path.write_bytes(build_dds_bytes(img, fmt=fmt, mipmaps=mipmaps))
