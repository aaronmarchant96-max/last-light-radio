"""Add a NavMesh Info Map to LastLightIsland.esp when the plugin has none.

The island plugin ships four navmeshes and no NAVI record. On the December 23,
2026 Point Lookout skiff crossing, the game stopped on the loading screen and
the last error line was a missing NavMeshInfo for dock navmesh 0E000D80.
"""
from pathlib import Path
from struct import pack, unpack_from
import sys

from llr_records import fields, records

MOD = 0x0E000000
WORLD = MOD | 0x810
NAVI = MOD | 0xDB3
NEXT_ID = MOD | 0xDB4
BASE_COUNT = 997
BASE_NEXT = MOD | 0xDB3


def sub(tag, data):
    return pack('<4sH', tag, len(data)) + data


def record(tag, fid, data):
    return pack('<4sIIIIHH', tag, len(data), 0, fid, 0, 15, 0) + data


def group(label, data):
    return pack('<4sI4sI8x', b'GRUP', len(data) + 24, label, 0) + data


def centers(path):
    cells = {}
    for tag, fid, flg, grp, body in records(str(path), 'WRLD CELL NAVM'):
        if tag != 'CELL':
            continue
        props = dict(fields(body))
        interior = props.get('DATA', b'\x00')[0] == 1
        grid = unpack_from('<hh', props['XCLC']) if 'XCLC' in props else (0, 0)
        cells[fid] = (interior, grid)
    rows = []
    for tag, fid, flg, grp, body in records(str(path), 'WRLD CELL NAVM'):
        if tag != 'NAVM':
            continue
        props = dict(fields(body))
        parent = unpack_from('<I', props['DATA'])[0]
        verts = props['NVVX']
        xs, ys, zs = [], [], []
        for i in range(0, len(verts), 12):
            x, y, z = unpack_from('<3f', verts, i)
            xs.append(x)
            ys.append(y)
            zs.append(z)
        interior, grid = cells[parent]
        if interior:
            world_or_cell = parent
            gx = gy = 0
        else:
            world_or_cell = WORLD
            gx, gy = grid
        rows.append((
            fid,
            world_or_cell,
            gx,
            gy,
            sum(xs) / len(xs),
            sum(ys) / len(ys),
            sum(zs) / len(zs),
        ))
    rows.sort()
    assert [row[0] for row in rows] == [MOD | 0xB1B, MOD | 0xD80, MOD | 0xDB1, MOD | 0xDB2]
    return rows


def navi_record(rows):
    body = sub(b'NVER', pack('<I', 11))
    for nav, parent, gx, gy, x, y, z in rows:
        body += sub(b'NVMI', pack('<IIIhh3fI', 0, nav, parent, gy, gx, x, y, z, 0))
    # FNV NAVI pairs each NVMI with an NVCI connection block.
    # Empty counted arrays are valid when a mesh has no recorded links.
    for nav, parent, gx, gy, x, y, z in rows:
        body += sub(b'NVCI', pack('<IIII', nav, 0, 0, 0))
    return record(b'NAVI', NAVI, body)


def apply(blob, path):
    tes4_size = unpack_from('<I', blob, 4)[0]
    tes4 = blob[24:24 + tes4_size]
    version, count, next_id = unpack_from('<fII', tes4, 6)
    assert (count, next_id) == (BASE_COUNT, BASE_NEXT), (count, hex(next_id))
    assert b'NAVI' not in blob
    rows = centers(path)
    new_tes4 = tes4[:6] + pack('<fII', version, count + 2, NEXT_ID) + tes4[18:]
    return blob[:4] + pack('<I', len(new_tes4)) + blob[8:24] + new_tes4 + blob[24 + tes4_size:] + group(b'NAVI', navi_record(rows))


def check(blob, path):
    tes4_size = unpack_from('<I', blob, 4)[0]
    version, count, next_id = unpack_from('<fII', blob, 24 + 6)
    assert (count, next_id) == (BASE_COUNT + 2, NEXT_ID)
    found = []
    for tag, fid, flg, grp, body in records(str(path), 'NAVI'):
        found.append((fid, body))
    assert len(found) == 1 and found[0][0] == NAVI
    props = list(fields(found[0][1]))
    assert props[0][0] == 'NVER' and unpack_from('<I', props[0][1])[0] == 11
    nvmi = [payload for tag, payload in props if tag == 'NVMI']
    nvci = [payload for tag, payload in props if tag == 'NVCI']
    assert len(nvmi) == 4
    assert len(nvci) == 4
    rows = centers(path)
    for payload, row in zip(nvmi, rows):
        nav, parent, gy, gx = unpack_from('<IIhh', payload, 4)
        assert (nav, parent, gx, gy) == (row[0], row[1], row[2], row[3])
        assert len(payload) == 32
    for payload, row in zip(nvci, rows):
        nav, standard, preferred, doors = unpack_from('<IIII', payload, 0)
        assert (nav, standard, preferred, doors) == (row[0], 0, 0, 0)
        assert len(payload) == 16
    print('navi', hex(NAVI), 'meshes', len(nvmi), 'next', hex(next_id), 'count', count)


if __name__ == '__main__':
    target = Path(sys.argv[1])
    before = target.read_bytes()
    after = apply(before, target)
    target.write_bytes(after)
    check(after, target)
    print('wrote', target, len(after))
