"""Strict binary validator for LastLightIsland.esp.

Run from Games/TTW:
    python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_island.py <mod_dir>
"""
from pathlib import Path
import struct
import sys
import math
from llr_records import fields

PLUGIN = 'LastLightIsland.esp'


def parse_all(raw):
    tag, sz, flags, fid = struct.unpack_from('<4sIII', raw, 0)
    assert tag == b'TES4'
    hdr = dict(fields(raw[24:24 + sz]))
    ver, num_rec, next_id = struct.unpack('<fII', hdr['HEDR'])
    assert abs(ver - 1.34) < 1e-4

    masters = [v.rstrip(b'\0').decode() for k, v in fields(raw[24:24 + sz]) if k == 'MAST']
    mod_prefix = len(masters) << 24

    total_entries = 0
    recs = []
    def walk(pos, end, stack=()):
        nonlocal total_entries
        while pos < end:
            t, s, fl, fi = struct.unpack_from('<4sIII', raw, pos)
            total_entries += 1
            if t == b'GRUP':
                assert s >= 24 and pos + s <= end, f'Bad GRUP size at {pos}'
                lbl, gtype = struct.unpack_from('<II', raw, pos + 8)
                walk(pos + 24, pos + s, stack + ((gtype, lbl),))
                pos += s
            else:
                assert pos + 24 + s <= end, f'Bad record size {t} at {pos}'
                recs.append((t.decode(), fi, fl, stack, raw[pos + 24:pos + 24 + s]))
                pos += 24 + s

    walk(24 + sz, len(raw))
    assert total_entries == num_rec, f'HEDR numRecords={num_rec} != actual={total_entries}'
    return masters, mod_prefix, next_id, recs


def decode_vhgt(vhgt):
    assert len(vhgt) == 1096
    offset = struct.unpack('<f', vhgt[:4])[0]
    deltas = vhgt[4:1093]
    out = []
    prev_row = offset
    idx = 0
    for y in range(33):
        row = []
        d0 = struct.unpack('b', deltas[idx:idx + 1])[0]
        idx += 1
        cur = prev_row + d0
        prev_row = cur
        row.append(cur * 8.0)
        for x in range(1, 33):
            dx = struct.unpack('b', deltas[idx:idx + 1])[0]
            idx += 1
            cur += dx
            row.append(cur * 8.0)
        out.append(row)
    return out


def check(mod_dir):
    path = Path(mod_dir) / PLUGIN
    raw = path.read_bytes()
    masters, mod_prefix, next_id, recs = parse_all(raw)
    assert len(masters) == 14 and 'PointLookout.esm' in masters

    by_fid = {}
    edids = {}
    lands = []
    doors = {}
    for sig, fid, flags, stack, body in recs:
        assert (fid & 0xFF000000) == mod_prefix, f'Override detected! {sig} 0x{fid:08X}'
        assert fid < next_id, f'FormID >= next_id: 0x{fid:08X} >= 0x{next_id:08X}'
        assert fid not in by_fid, f'Duplicate FormID 0x{fid:08X}'
        by_fid[fid] = (sig, flags, stack, body)
        fd = dict(fields(body))
        assert 'SCRI' not in fd, f'Unexpected SCRI script on {sig} 0x{fid:08X}'
        if 'EDID' in fd:
            ed = fd['EDID'].rstrip(b'\0').decode()
            assert ed not in edids, f'Duplicate EDID {ed}'
            edids[ed] = fid
        if sig == 'LAND':
            lands.append((fid, stack, fd))
        if sig == 'REFR' and 'XTEL' in fd:
            doors[fid] = (flags, struct.unpack('<I6fI', fd['XTEL']))

    # Required destinations
    assert 'LLRIslandDock' in edids
    assert 'LLRIslandInterior' in edids
    assert 'LLRLastLightIsland' in edids
    assert (by_fid[edids['LLRLastLightIslandPersist']][1] & 0x400) != 0, 'Persistent cell missing 0x400 flag!'

    # Check 49 LAND records (7x7 ocean/island grid) & round-trip VHGT heights
    assert len(lands) == 49, f'Expected 49 LANDs, got {len(lands)}'
    center_ok = False
    seabed_ok = True
    deep_edge_ok = False
    atxt_layers = 0
    for fid, stack, fd in lands:
        assert len(fd['VNML']) == 3267
        assert len(fd['VCLR']) == 3267
        assert struct.unpack('<I', fd['DATA'])[0] == 0x1F
        subs = list(fields(by_fid[fid][3]))
        btxts = [v for k, v in subs if k == 'BTXT']
        assert len(btxts) == 4 and all(struct.unpack('<IBBH', b)[2:] == (0xC0, 0xFFFF) for b in btxts)
        for idx, (k, v) in enumerate(subs):
            if k == 'ATXT':
                assert len(v) == 8
                assert idx + 1 < len(subs) and subs[idx + 1][0] == 'VTXT'
                vt = subs[idx + 1][1]
                assert len(vt) > 0 and len(vt) % 8 == 0
                atxt_layers += 1
        h = decode_vhgt(fd['VHGT'])
        assert len(h) == 33 and len(h[0]) == 33
        if abs(h[16][18] - 256.0) <= 16.0:
            center_ok = True
        if h[0][0] <= -1500.0:
            deep_edge_ok = True
        if h[0][0] > 200.0:
            seabed_ok = False
        assert stack[-2][0] == 6 and stack[-1][0] == 9
    assert center_ok, 'Center island plateau not at Z~256!'
    assert seabed_ok, 'Outer cell corner too high!'
    assert deep_edge_ok, 'Outer 7x7 apron never slopes down near DNAM -2048!'
    print(f'  LAND OK: 49 cells, {atxt_layers} alpha-blended ATXT/VTXT beach/grass layers')

    # Bidirectional persistent teleport door check
    assert len(doors) == 2, f'Expected 2 linked doors, got {len(doors)}'
    fids = list(doors.keys())
    for a, b in ((fids[0], fids[1]), (fids[1], fids[0])):
        fl, xtel = doors[a]
        assert (fl & 0x400) != 0, f'Door 0x{a:08X} missing Persistent flag'
        assert xtel[0] == b, f'Door 0x{a:08X} XTEL dest 0x{xtel[0]:08X} != 0x{b:08X}'

    # Relative offset verification for tower/mech/light
    pos = {}
    for sig, fid, flags, stack, body in recs:
        if sig == 'REFR':
            fd = dict(fields(body))
            if 'NAME' in fd and 'DATA' in fd:
                name = struct.unpack('<I', fd['NAME'])[0]
                if name in (0x0A00C1A1, 0x0A00DD3E, mod_prefix | 0x800):
                    pos[name] = struct.unpack('<6f', fd['DATA'])[:3]
    tx, ty, tz = pos[0x0A00C1A1]
    mx, my, mz = pos[mod_prefix | 0x800]
    lx, ly, lz = pos[0x0A00DD3E]
    assert abs((mx - tx) - (-0.7324)) < 0.05 and abs((mz - tz) - 3466.1584) < 0.05
    assert abs((lx - tx) - (-1.0332)) < 0.05 and abs((lz - tz) - 3586.1584) < 0.05

    print(f'PASS {path} ({len(raw):,} bytes, {len(recs)} records, 0 overrides, 0 scripts, 49 LANDs, 2-way XTEL OK)')


if __name__ == '__main__':
    check(sys.argv[1])
