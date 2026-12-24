"""Export a GECK-edited & finalized LLRIslandInterior NAVM (0x000B1B) for rebuild-safe builds.

Usage:
    python3 -B fallout-mod/scripts/export_interior_navm.py <LastLightIsland.esp>
"""
import json
from pathlib import Path
import struct
import sys
import zlib
from llr_records import fields

OUT_DIR = Path(__file__).with_name('studio')
OUT_BIN = OUT_DIR / 'interior_navm.bin'
OUT_META = OUT_DIR / 'interior_navm.json'


def export_navm(esp_path):
    raw = Path(esp_path).read_bytes()
    navm_body = None
    door_tri = None

    def walk(pos, end):
        nonlocal navm_body, door_tri
        while pos < end:
            tag, size, flags, fid = struct.unpack_from('<4sIII', raw, pos)
            if tag == b'GRUP':
                walk(pos + 24, pos + size)
                pos += size
            else:
                local = fid & 0x00FFFFFF
                if tag == b'NAVM' and local == 0xB1B:
                    body = raw[pos + 24:pos + 24 + size]
                    if flags & 0x40000:
                        body = zlib.decompress(body[4:])
                    navm_body = body
                elif tag == b'REFR' and local == 0x821:
                    body = raw[pos + 24:pos + 24 + size]
                    if flags & 0x40000:
                        body = zlib.decompress(body[4:])
                    fd = dict(fields(body))
                    if 'XNDP' in fd:
                        _, door_tri = struct.unpack('<II', fd['XNDP'])
                pos += 24 + size

    walk(0, len(raw))
    if navm_body is None:
        raise SystemExit(f'NAVM local 0xB1B not found in {esp_path}')
    if door_tri is None:
        raise SystemExit(f'Door REFR local 0x821 XNDP not found in {esp_path}')

    fd = dict(fields(navm_body))
    _, nv, nt, _, _, _ = struct.unpack('<6I', fd['DATA'])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_BIN.write_bytes(navm_body)
    OUT_META.write_text(json.dumps({
        'source': str(esp_path),
        'door_tri': int(door_tri),
        'verts': int(nv),
        'tris': int(nt),
    }, indent=2) + '\n')
    print(f'Exported {OUT_BIN} ({len(navm_body)} bytes, {nv} verts, {nt} tris, door_tri={door_tri})')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: export_interior_navm.py <LastLightIsland.esp>')
    export_navm(sys.argv[1])
