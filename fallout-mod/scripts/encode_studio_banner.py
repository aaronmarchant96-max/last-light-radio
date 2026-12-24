"""Encode the supplied studio canvas. Requires Pillow 11.3 or newer."""
from io import BytesIO
from pathlib import Path
import struct
import sys
from PIL import Image


def encode(source, output):
    with Image.open(source) as im:
        assert im.size == (864, 1152), 'Expected the original banner sheet'
        # Sample inside the sewn edges. Mesh proportions undo the square packing.
        canvas = im.convert('RGB').resize((1024, 1024), Image.Resampling.LANCZOS,
                                        box=(33, 41, 831, 1114))
    levels = []
    for i in range(11):
        size = 1024 >> i
        level = canvas.resize((size, size), Image.Resampling.LANCZOS)
        buf = BytesIO()
        level.save(buf, 'DDS', pixel_format='DXT1')
        blob = buf.getvalue()
        assert blob[84:88] == b'DXT1'
        if not i:
            header = bytearray(blob[:128])
        assert len(blob[128:]) == max(1, size // 4)**2 * 8
        levels.append(blob[128:])
    struct.pack_into('<I', header, 8, 0xA1007)
    struct.pack_into('<I', header, 20, len(levels[0]))
    struct.pack_into('<I', header, 28, len(levels))
    struct.pack_into('<I', header, 108, 0x401008)
    output.write_bytes(header + b''.join(levels))


if __name__ == '__main__':
    encode(Path(sys.argv[1]), Path(sys.argv[2]))
