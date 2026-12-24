"""Verify greenhouse and shed navigation against the pre-nav Mercer plugin."""
from hashlib import sha256
from pathlib import Path
from struct import unpack
import sys
from llr_records import fields
import island_nav as nav

BASE = '4d64e90a6e2ab7fe44bec0d0c6a0e81c0d336017a159a6eebafaebb097e587da'


def read(blob):
    rows = {}

    def scan(pos, end):
        while pos < end:
            kind = blob[pos:pos + 4]
            size = unpack('<I', blob[pos + 4:pos + 8])[0]
            if kind == b'GRUP':
                scan(pos + 24, pos + size)
                pos += size
                continue
            fid = unpack('<I', blob[pos + 12:pos + 16])[0]
            assert fid not in rows, hex(fid)
            rows[fid] = (kind, blob[pos + 24:pos + 24 + size])
            pos += 24 + size
        assert pos == end

    scan(0, len(blob))
    return rows


def check(before, after):
    assert sha256(before).hexdigest() == BASE
    assert after == nav.apply(before)
    nav.check(after)
    old, new = read(before), read(after)
    added = {fid & 0xFFFFFF for fid in new.keys() - old.keys()}
    changed = {fid & 0xFFFFFF for fid in old if old[fid] != new[fid]}
    assert added == {0xDB1, 0xDB2}
    assert changed == {0, 0xB51, 0xB6F, 0xB70}
    assert all(old[fid] == new[fid] for fid in old if (fid & 0xFFFFFF) not in changed)
    for door in (0xB51, 0xB6F, 0xB70):
        prev, cur = dict(fields(old[nav.MOD | door][1])), dict(fields(new[nav.MOD | door][1]))
        assert prev['XTEL'] == cur['XTEL'] and 'XNDP' not in prev and 'XNDP' in cur
    for local in list(range(0xB72, 0xB9E)) + list(range(0xBA0, 0xBB8)) + [0xDAB, 0xDAC, 0xDAD, 0xDAE, 0xDAF, 0xDB0]:
        assert old[nav.MOD | local] == new[nav.MOD | local]
    for local in (0xB1B, 0xD80, 0x820, 0x821, 0x803, 0x804):
        assert old[nav.MOD | local] == new[nav.MOD | local]
    print('before', BASE)
    print('after', sha256(after).hexdigest())
    print('added', sorted(hex(i) for i in added), 'changed', sorted(hex(i) for i in changed))


if __name__ == '__main__':
    before = Path(sys.argv[1]).read_bytes()
    after = Path(sys.argv[2]).read_bytes()
    check(before, after)
