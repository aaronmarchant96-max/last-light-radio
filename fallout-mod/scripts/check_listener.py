"""Read back the Silver Peak encounter without launching the game."""
from pathlib import Path
import struct
import sys
import wave
import zlib


def check(folder):
    raw = (folder/"LastLightListeners.esp").read_bytes()
    forms = {}
    groups = []

    def visit(start, end, path):
        while start < end:
            tag, size, flags, fid = struct.unpack_from("<4sIII", raw, start)
            if tag == b"GRUP":
                assert 24 <= size <= end-start
                groups.append((fid, flags))
                visit(start+24, start+size, path+[(fid, flags)])
                start += size
                continue
            assert fid not in forms and flags == 0
            data = raw[start+24:start+24+size]
            assert len(data) == size
            parts = {}
            pos = 0
            while pos < size:
                key, length = struct.unpack_from("<4sH", data, pos)
                assert key not in parts
                parts[key] = data[pos+6:pos+6+length]
                pos += 6+length
            assert pos == size
            if tag == b"CELL":
                assert fid == 0x15737E and zlib.crc32(data) == 0xF19D2B9E
            if tag == b"REFR":
                assert path == [(0, int.from_bytes(b"CELL","little")), (2,2), (3,2),
                                (6,0x15737E), (9,0x15737E)]
                assert set(parts) == {b"NAME", b"DATA"}
            forms[fid] = tag, parts
            start += 24+size
        assert start == end

    visit(0,len(raw),[])
    head = forms[0][1]
    count, next_id = struct.unpack_from("<II",head[b"HEDR"],4)
    assert count == len(forms)+len(groups)-1 == 15 and next_id == 0x806
    assert head[b"MAST"] == b"FalloutNV.esm\0"
    assert set(forms) == {0,0x15737E,*range(0x1000800,0x1000806)}
    assert forms[0x15737E][0] == b"CELL"
    assert forms[0x1000801][1][b"TNAM"] == (
        b"Can't sleep without those two talking anymore. Funny, considering I've never met either of them.\0")
    positions = {}
    for fid, (kind, parts) in forms.items():
        if kind != b"REFR":
            continue
        base = int.from_bytes(parts[b"NAME"],"little")
        positions[forms[base][0]] = struct.unpack("<6f",parts[b"DATA"])[:3]
    assert set(positions) == {b"NOTE", b"STAT", b"SOUN"}
    assert positions[b"STAT"][:2] == positions[b"SOUN"][:2]
    assert positions[b"NOTE"][1]-positions[b"STAT"][1] >= 24
    for kind in (b"NOTE", b"STAT"):
        x,y,z = positions[kind]
        assert 1970 < x < 2010 and 2140 < y < 2190 and 6862 <= z <= 6864
    fx = forms[0x1000802][1][b"FNAM"].rstrip(b"\0").decode().replace(chr(92), "/")
    with wave.open(str(folder/"Sound"/fx)) as sound:
        assert sound.getparams()[:3] == (1,2,22050)
        n = sound.getnframes()
        samples = sound.readframes(n)
        assert 40 < n/22050 < 90 and len(samples) == n*2 and any(samples)
        print("PASS Silver Peak cell, paper note, radio and emitter, %.2f seconds" % (n/22050))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
