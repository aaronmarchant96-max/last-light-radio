"""Read installed Studio and TTW records. Run from Games/TTW. No writes."""
import hashlib
import math
import struct
from pathlib import Path
from llr_records import fields, name, records

ROOT = Path("mods/Tale of Two Wastelands")
NV = ROOT / "FalloutNV.esm"
DC = ROOT / "Fallout3.esm"
ISLAND = Path("mods/Last Light - Island Test/LastLightIsland.esp")


def uint(v):
    return int.from_bytes(v, "little")


def examples(master, actors):
    packages = {i: dict(fields(d)) for _, i, _, _, d in records(master, "PACK")}
    targets = set()
    for _, _, _, _, d in records(master, "NPC_"):
        actor = name(dict(fields(d)))
        if actor not in actors:
            continue
        for k, v in fields(d):
            if k != "PKID" or uint(v) not in packages:
                continue
            a = packages[uint(v)]
            if name(a) not in actors[actor]:
                continue
            target = a.get("PLDT", a.get("PTDT"))
            ref = uint(target[4:8])
            targets.add(ref)
            print(actor, name(a), "start/duration", struct.unpack_from("<BI", a["PSDT"], 3),
                  "target", hex(ref), "conditional", "CTDA" in a)
    refs = {i: uint(dict(fields(d))["NAME"]) for _, i, _, _, d in
            records(master, "CELL WRLD REFR ACHR") if i in targets}
    for kind, i, _, _, d in records(NV, "FURN IDLM NPC_"):
        if i in refs.values():
            print([hex(r) for r in refs if refs[r] == i], kind, name(dict(fields(d))), hex(i))


def conversation():
    for t, i, _, _, d in records(DC, "DIAL INFO"):
        if t == "DIAL":
            topic = name(dict(fields(d)))
        elif i in (0x6017663, 0x6004147, 0x6017690):
            print(topic, hex(i), [(k, hex(uint(v))) for k, v in fields(d)
                                  if k in ("QSTI", "TCLT", "TCLF")],
                  [(hex(uint(v[12:16])), uint(v[20:24])) for k, v in fields(d)
                   if k == "CTDA" and uint(v[8:10]) == 72])


def distance(x, y, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    t = ((x-a[0])*dx + (y-a[1])*dy) / max(dx*dx + dy*dy, 1e-9)
    t = min(1, max(t, 0))
    return math.hypot(x-a[0]-t*dx, y-a[1]-t*dy)


def surface(mesh, points):
    verts = list(struct.iter_unpack("<3f", mesh["NVVX"]))
    tris = list(struct.iter_unpack("<6hI", mesh["NVTR"]))
    door, start = struct.unpack("<II", mesh["NVDP"])
    seen, todo = set(), [start]
    while todo:
        i = todo.pop()
        if i in seen:
            continue
        seen.add(i)
        todo.extend(n for n in tris[i][3:6] if n >= 0)
    print("Door", hex(door), "triangle", start, "graph reach", len(seen), "/", len(tris))
    for label, (x, y, z) in points.items():
        hits = []
        for i, tri in enumerate(tris):
            (ax, ay, az), (bx, by, bz), (cx, cy, cz) = (verts[j] for j in tri[:3])
            det = (by-cy)*(ax-cx) + (cx-bx)*(ay-cy)
            if abs(det) < 1e-6:
                continue
            u = ((by-cy)*(x-cx) + (cx-bx)*(y-cy))/det
            v = ((cy-ay)*(x-cx) + (ax-cx)*(y-cy))/det
            h = u*az + v*bz + (1-u-v)*cz
            if min(u, v, 1-u-v) >= -1e-5 and abs(h-z) <= 40:
                hits.append((i, round(h, 1), i in seen))
        print(label, (round(x), round(y)), hits or "no surface within 40")
        if not hits and label.startswith("0xb"):
            edges = [(distance(x, y, verts[t[j]], verts[t[(j+1)%3]]), i)
                     for i, t in enumerate(tris) if i in seen
                     and all(abs(verts[k][2]-z) <= 40 for k in t[:3])
                     for j in range(3)]
            print("  nearest all-level triangle edge (distance, ID)", min(edges, default=None))


def island():
    raw = ISLAND.read_bytes()
    print(hashlib.sha256(raw).hexdigest(), "master flag", bool(raw[8] & 1))
    bases = {i: (t, name(dict(fields(d)))) for t, i, _, _, d in records(NV, "FURN STAT CONT")}
    points = {}
    for t, i, flags, _, d in records(ISLAND, "CELL NAVM REFR PACK NPC_"):
        a = dict(fields(d))
        local = i & 0xffffff
        if t == "NAVM" and local == 0xB1B:
            mesh = a
        if t == "NPC_" and local in (0x803, 0x804):
            print(name(a), "priority", [hex(uint(v)) for k, v in fields(d) if k == "PKID"])
        if t == "PACK":
            print(name(a), a["PKDT"][4], struct.unpack_from("<BI", a["PSDT"], 3),
                  "location", struct.unpack("<III", a["PLDT"]))
        if t != "REFR":
            continue
        pos = struct.unpack("<6f", a["DATA"])[:3]
        if 0xB30 <= local <= 0xB37:
            points[hex(local)] = pos
        if local in (0x85A, 0x85B, 0x86A, 0x874, 0x875, 0x882, 0x883, 0x884,
                     0x885, 0xA46, 0xA51):
            label = hex(local) + " " + " ".join(bases[uint(a["NAME"])])
            points[label] = pos
    surface(mesh, points)


if __name__ == "__main__":
    island()
    examples(DC, {"BillyCreel": {"MegBillyCreelReadWithMaggie9x4"},
                  "Maggie": {"MegMaggieReadWithBilly9x4"},
                  "Gob": {"MegGobSweep21x3"}, "Nova": {"MegNovaTalkBillyCreel"}})
    examples(NV, {"GSTrudy": {"GSTrudyAtBarPackage8x12"},
                  "GSEasyPete": {"EasyPeteChairPackage8x4"}})
    conversation()
