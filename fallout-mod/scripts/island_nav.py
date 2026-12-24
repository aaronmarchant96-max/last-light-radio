"""Add greenhouse and shed navigation to a Mercer Landing island plugin."""
from struct import pack, unpack, unpack_from
from build_listener import record, sub
from llr_records import fields

MOD = 0x0E000000
GREENHOUSE = MOD | 0xC34
SHED = MOD | 0xB6C
GREEN_NAV = MOD | 0xDB1
SHED_NAV = MOD | 0xDB2
GREEN_DOORS = ((MOD | 0xB6F, (0.0, 613.12)), (MOD | 0xB70, (0.0, -613.12)))
SHED_DOOR = (MOD | 0xB51, (0.0, 164.0))
NEXT_ID = MOD | 0xDB3
BASE_NREC = 995
BASE_NEXT = MOD | 0xDB1


def _cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _inside(verts, tri, point):
    a, b, c = (verts[i] for i in tri[:3])
    return (_cross(a, b, point) >= -0.01 and _cross(b, c, point) >= -0.01
            and _cross(c, a, point) >= -0.01)


class Mesh:
    def __init__(self, z):
        self.z = z
        self.verts = []
        self.faces = []

    def vertex(self, x, y):
        point = (float(x), float(y), float(self.z))
        if point not in self.verts:
            self.verts.append(point)
        return self.verts.index(point)

    def row(self, y, *xs):
        return [self.vertex(x, y) for x in xs]

    def strip(self, lo, hi):
        i = j = 0
        while i + 1 < len(lo) or j + 1 < len(hi):
            def dist(p, q):
                return sum((self.verts[p][k] - self.verts[q][k]) ** 2 for k in range(2))
            if j + 1 == len(hi) or (i + 1 < len(lo) and dist(lo[i + 1], hi[j]) < dist(lo[i], hi[j + 1])):
                self.faces.append((lo[i], lo[i + 1], hi[j]))
                i += 1
            else:
                self.faces.append((lo[i], hi[j + 1], hi[j]))
                j += 1

    def door_tri(self, point):
        hits = [i for i, face in enumerate(self.faces) if _inside(self.verts, face, point)]
        assert len(hits) == 1, (point, hits)
        return hits[0]

    def record(self, fid, cell, doors):
        edges = {}
        for i, face in enumerate(self.faces):
            assert _cross(*(self.verts[j] for j in face)) > 0, (i, face)
            for a, b in zip(face, face[1:] + face[:1]):
                assert (a, b) not in edges
                edges[(a, b)] = i
        door_tris = {tri: door for door, tri in doors}
        triangles = b''
        for i, face in enumerate(self.faces):
            adj = [edges.get((b, a), 65535) for a, b in zip(face, face[1:] + face[:1])]
            triangles += pack('<6HI', *face, *adj, 0xC00 if i in door_tris else 0x800)
        xs = [v[0] for v in self.verts]
        ys = [v[1] for v in self.verts]
        zs = [v[2] for v in self.verts]
        grid = pack('<I8fH', 1, max(xs) - min(xs), max(ys) - min(ys),
                    min(xs), min(ys), min(zs) - 1, max(xs), max(ys), max(zs) + 1,
                    len(self.faces))
        grid += b''.join(pack('<H', i) for i in range(len(self.faces)))
        nvdp = b''.join(pack('<IHH', door, tri, 0) for door, tri in doors)
        return record(b'NAVM', fid,
                      sub(b'NVER', pack('<I', 11))
                      + sub(b'DATA', pack('<6I', cell, len(self.verts), len(self.faces),
                                          0, 0, len(doors)))
                      + sub(b'NVVX', b''.join(pack('<3f', *p) for p in self.verts))
                      + sub(b'NVTR', triangles)
                      + sub(b'NVDP', nvdp)
                      + sub(b'NVGD', grid))


def greenhouse_mesh():
    # Floor tiles sit at Z 8. The east lane stays between the posts and the beds.
    mesh = Mesh(8.0)
    rows = [
        mesh.row(650, -48, 48),
        mesh.row(580, -48, 48),
        mesh.row(520, 56, 132),
        mesh.row(435, 72, 132),
        mesh.row(300, 72, 132),
        mesh.row(28, 72, 132),
        mesh.row(-28, 72, 132),
        mesh.row(-300, 72, 132),
        mesh.row(-429, 72, 132),
        mesh.row(-520, 56, 132),
        mesh.row(-580, -48, 48),
        mesh.row(-650, -48, 48),
    ]
    for north, south in zip(rows, rows[1:]):
        mesh.strip(south, north)
    # Cross aisle between the north and south beds, then west to Ruby's desk.
    north = mesh.row(28, -290, -160, -40, 72)
    south = mesh.row(-28, -290, -160, -40, 72)
    mesh.strip(south, north)
    doors = tuple((door, mesh.door_tri(point)) for door, point in GREEN_DOORS)
    return mesh, doors


def shed_mesh():
    # Interior landing is (0, 164, 10). Keep the center aisle clear of the wall props.
    mesh = Mesh(2.0)
    rows = [
        mesh.row(190, -32, 40),
        mesh.row(140, -32, 40),
        mesh.row(0, -32, 56),
        mesh.row(-170, -32, 56),
    ]
    for north, south in zip(rows, rows[1:]):
        mesh.strip(south, north)
    doors = ((SHED_DOOR[0], mesh.door_tri(SHED_DOOR[1])),)
    return mesh, doors


def _add_xndp(data, nav, tri):
    props = dict(fields(data))
    assert 'XTEL' in props and 'XNDP' not in props
    out = b''
    inserted = False
    pos = 0
    while pos < len(data):
        tag, size = unpack_from('<4sH', data, pos)
        chunk = data[pos:pos + 6 + size]
        out += chunk
        if tag == b'XTEL' and not inserted:
            out += sub(b'XNDP', pack('<IHH', nav, tri, 0))
            inserted = True
        pos += 6 + size
    assert inserted
    return out


def _rewrite(buf, patches, inserts):
    out = bytearray()
    pos = 0
    while pos < len(buf):
        tag = buf[pos:pos + 4]
        size = unpack_from('<I', buf, pos + 4)[0]
        if tag == b'GRUP':
            label = unpack_from('<I', buf, pos + 8)[0]
            kind = unpack_from('<I', buf, pos + 12)[0]
            content = _rewrite(buf[pos + 24:pos + size], patches, inserts)
            if kind == 9 and label in inserts:
                content = inserts[label] + content
            out += buf[pos:pos + 4] + pack('<I', len(content) + 24) + buf[pos + 8:pos + 24] + content
            pos += size
            continue
        flags, fid = unpack_from('<II', buf, pos + 8)
        data = buf[pos + 24:pos + 24 + size]
        if fid in patches:
            data = patches[fid](data)
        out += tag + pack('<I', len(data)) + buf[pos + 8:pos + 24] + data
        pos += 24 + size
    assert pos == len(buf)
    return bytes(out)


def apply(blob):
    tes4_size = unpack_from('<I', blob, 4)[0]
    tes4 = blob[24:24 + tes4_size]
    version, count, next_id = unpack_from('<fII', tes4, 6)
    assert (count, next_id) == (BASE_NREC, BASE_NEXT)
    green, green_doors = greenhouse_mesh()
    shed, shed_doors = shed_mesh()
    door_tri = {door: tri for door, tri in green_doors + shed_doors}
    patches = {
        door: (lambda data, nav=GREEN_NAV, tri=door_tri[door]: _add_xndp(data, nav, tri))
        for door, _ in GREEN_DOORS
    }
    patches[SHED_DOOR[0]] = lambda data: _add_xndp(data, SHED_NAV, door_tri[SHED_DOOR[0]])
    inserts = {
        GREENHOUSE: green.record(GREEN_NAV, GREENHOUSE, green_doors),
        SHED: shed.record(SHED_NAV, SHED, shed_doors),
    }
    body = _rewrite(blob[24 + tes4_size:], patches, inserts)
    new_tes4 = tes4[:6] + pack('<fII', version, count + 2, NEXT_ID) + tes4[18:]
    return blob[:4] + pack('<I', len(new_tes4)) + blob[8:24] + new_tes4 + body


def _nav(data):
    props = dict(fields(data))
    verts = list(unpack_from('<3f', props['NVVX'], i) for i in range(0, len(props['NVVX']), 12))
    tris = list(unpack_from('<6HI', props['NVTR'], i) for i in range(0, len(props['NVTR']), 16))
    doors = [unpack_from('<IHH', props['NVDP'], i) for i in range(0, len(props['NVDP']), 8)]
    return props, verts, tris, doors


def check(blob):
    rows = {}

    def scan(pos, end):
        while pos < end:
            tag = blob[pos:pos + 4]
            size = unpack_from('<I', blob, pos + 4)[0]
            if tag == b'GRUP':
                scan(pos + 24, pos + size)
                pos += size
                continue
            fid = unpack_from('<I', blob, pos + 12)[0]
            rows[fid] = blob[pos + 24:pos + 24 + size]
            pos += 24 + size
        assert pos == end

    scan(0, len(blob))
    version, count, next_id = unpack_from('<fII', rows[0], 6)
    assert (count, next_id) == (BASE_NREC + 2, NEXT_ID)
    for nav_id, cell, doors, samples in (
        (GREEN_NAV, GREENHOUSE, GREEN_DOORS, ((0, 613.12), (96, 0), (96, 300), (-200, 0), (0, -613.12))),
        (SHED_NAV, SHED, (SHED_DOOR,), ((0, 164), (12, 0), (12, -80))),
    ):
        props, verts, tris, nvdp = _nav(rows[nav_id])
        data = unpack('<6I', props['DATA'])
        assert data == (cell, len(verts), len(tris), 0, 0, len(doors))
        assert [(door, tri) for door, tri, _ in nvdp] == [(door, tri) for door, point in doors
                                                         for tri in [next(i for i, t in enumerate(tris)
                                                                          if _inside(verts, t, point))]]
        reached = set()
        todo = [nvdp[0][1]]
        while todo:
            i = todo.pop()
            if i in reached:
                continue
            reached.add(i)
            tri = tris[i]
            assert _cross(*(verts[j] for j in tri[:3])) > 0
            assert bool(tri[6] & 0x400) == (i in {item[1] for item in nvdp})
            for edge, neighbor in zip(range(3), tri[3:6]):
                if neighbor == 65535:
                    continue
                a, b = tri[edge], tri[(edge + 1) % 3]
                other = tris[neighbor]
                assert i in other[3:6]
                todo.append(neighbor)
        assert len(reached) == len(tris)
        for point in samples:
            assert any(_inside(verts, tri, point) for tri in tris), point
        for door, point in doors:
            xndp = unpack('<IHH', dict(fields(rows[door]))['XNDP'])
            match = [tri for fid, tri, _ in nvdp if fid == door]
            assert xndp == (nav_id, match[0], 0)
            assert _inside(verts, tris[match[0]], point)
    for fid in (MOD | 0xB1B, MOD | 0xD80, MOD | 0x820, MOD | 0x821):
        assert fid in rows
    return True
