"""Build the Silver Peak or Point Lookout scene from local game assets. Run from TTW."""
import io
import mmap
from pathlib import Path
import struct
import subprocess
import sys
import wave
import zlib

MASTER = Path("../steam-library/steamapps/common/Fallout New Vegas/Data/FalloutNV.esm")
CELL = 0x15737E
LOOKOUT_FX = r"fx\LastLight\Lookout.wav"
MESSAGE = "Can't sleep without those two talking anymore. Funny, considering I've never met either of them."
FX = r"fx\LastLight\SilverPeak.wav"


def pack(fmt, *values):
    return struct.pack("<" + fmt, *values)


def sub(tag, data):
    if isinstance(data, str):
        data = data.encode("ascii") + b"\0"
    return pack("4sH", tag, len(data)) + data


def record(tag, fid, data):
    return pack("4sIIIIHH", tag, len(data), 0, fid, 0, 15, 0) + data


def group(label, kind, data):
    if isinstance(label, int):
        label = pack("I", label)
    return pack("4sI4sI8x", b"GRUP", len(data) + 24, label, kind) + data


def templates(master=MASTER, cell=CELL, crc=0xF19D2B9E):
    wanted = {b"ACTI": 0x101F43, b"NOTE": 0x1629CA, b"SOUN": 0x92C56, b"CELL": cell}
    if master != MASTER:
        wanted = {b"CELL": cell}
    found = {}

    def scan(buf, pos, end):
        while pos < end:
            tag, size, flags, fid = struct.unpack_from("<4sIII", buf, pos)
            if tag == b"GRUP":
                if size < 24 or pos + size > end:
                    raise ValueError("Invalid group")
                if fid or buf[pos+8:pos+12] in wanted:
                    scan(buf, pos + 24, pos + size)
                pos += size
            else:
                if wanted.get(tag) == fid:
                    data = buf[pos+24:pos+24+size]
                    found[tag] = zlib.decompress(data[4:]) if flags & 0x40000 else data
                pos += 24 + size
    with master.open("rb") as src, mmap.mmap(src.fileno(), 0, access=mmap.ACCESS_READ) as buf:
        scan(buf, 0, len(buf))
    if found.keys() != wanted.keys() or zlib.crc32(found[b"CELL"]) != crc:
        raise ValueError("Unexpected listener master data")
    return found


def field(data, key):
    pos = 0
    while pos < len(data):
        tag, size = struct.unpack_from("<4sH", data, pos)
        if tag == key:
            return data[pos+6:pos+6+size]
        pos += 6 + size
    raise ValueError(key)


def plugin(lookout=False):
    src = templates()
    masters = [MASTER.name]
    cell_id, block, subblock = CELL, 2, 2
    prefix, fx = "LLRSilverPeak", FX
    if lookout:
        pl = Path("mods/Tale of Two Wastelands/PointLookout.esm")
        masters += ["DeadMoney.esm", "HonestHearts.esm", "OldWorldBlues.esm",
                    "LonesomeRoad.esm", "GunRunnersArsenal.esm", "Fallout3.esm",
                    "Anchorage.esm", "ThePitt.esm", "BrokenSteel.esm", pl.name]
        cell_id, block, subblock = 0x0A00811D, 3, 5
        src[b"CELL"] = templates(pl, cell_id, 0x8D8104D2)[b"CELL"]
        prefix, fx = "LLRLookout", LOOKOUT_FX
    first = (len(masters) << 24) | 0x800
    radio_id, note_id, sound_id = first, first+1, first+2
    radio = sub(b"EDID", prefix+"Radio") + sub(b"OBND", field(src[b"ACTI"], b"OBND"))
    radio += sub(b"MODL", field(src[b"ACTI"], b"MODL"))
    note = sub(b"EDID", prefix+"Letter") + sub(b"OBND", field(src[b"NOTE"], b"OBND"))
    note += sub(b"FULL", "A note by the radio")
    for key in (b"MODL", b"ICON", b"DATA"):
        note += sub(key, field(src[b"NOTE"], key))
    note += sub(b"TNAM", MESSAGE)
    sound = sub(b"EDID", prefix+"Voices") + sub(b"OBND", bytes(12)) + sub(b"FNAM", fx)
    for key in (b"RNAM", b"SNDD"):
        sound += sub(key, field(src[b"SOUN"], key))

    def place(index, base, x, y, z, angle, scale=1):
        data = sub(b"NAME", pack("I", base))
        if scale != 1:
            data += sub(b"XSCL", pack("f", scale))
        data += sub(b"DATA", pack("6f", x, y, z, 0, 0, angle))
        return record(b"REFR", first + 3 + index, data)

    if lookout:
        # Floor between the suitcase and the marker beside the bed.
        refs = place(0, radio_id, 585, 351, 0.6, 0.12, 0.7)
        refs += place(1, note_id, 590, 326, 1.1, -0.24)
        refs += place(2, sound_id, 585, 351, 15, 0)
        refs += place(3, 0x3406C, 611, 345, 9.5, 1.2)
    else:
        # West end of Table02 001575F1. Leave both bottles and star cap alone.
        refs = place(0, radio_id, 1990, 2153, 6862.65, 0.0873)
        refs += place(1, note_id, 1991, 2178, 6863.0, 0.21)
        refs += place(2, sound_id, 1990, 2153, 6883, 0)
    cell = record(b"CELL", cell_id, src[b"CELL"]) + group(cell_id, 6, group(cell_id, 9, refs))
    body = group(b"SOUN", 0, record(b"SOUN", sound_id, sound))
    body += group(b"STAT", 0, record(b"STAT", radio_id, radio))
    body += group(b"NOTE", 0, record(b"NOTE", note_id, note))
    body += group(b"CELL", 0, group(block, 2, group(subblock, 3, cell)))
    header = sub(b"HEDR", pack("fII", 1.34, 15+lookout, 0x806+lookout))
    header += sub(b"CNAM", "Last Light Radio")
    for master in masters:
        header += sub(b"MAST", master) + sub(b"DATA", bytes(8))
    return record(b"TES4", 0, header) + body


def broadcast():
    root = Path("RadioDominion/LastLight")
    clips = [root/"Mercers"/f"{n:03}.mp3" for n in (58, 38, 53, 62, 55, 47)]
    clips.append(root/"KitDay/kit31.wav")
    pcm = bytearray()
    for clip in clips:
        pcm += subprocess.check_output([
            "ffmpeg", "-v", "error", "-xerror", "-i", str(clip), "-vn",
            "-af", "highpass=f=240,lowpass=f=3700,volume=-2dB",
            "-ac", "1", "-ar", "22050", "-f", "s16le", "-"])
        pcm += bytes(44100)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as out:
        out.setparams((1, 2, 22050, 0, "NONE", ""))
        out.writeframes(pcm)
    return buf.getvalue()


if __name__ == "__main__":
    target = Path(sys.argv[1])
    lookout = sys.argv[2:] == ["--lookout"]
    esp, audio = plugin(lookout), broadcast()
    target.mkdir(exist_ok=False)
    path = target/"Sound"/Path((LOOKOUT_FX if lookout else FX).replace(chr(92), "/"))
    path.parent.mkdir(parents=True)
    path.write_bytes(audio)
    (target/("LastLightLookout.esp" if lookout else "LastLightListeners.esp")).write_bytes(esp)
