"""Experimental single-cell route from the lighthouse step to two west-entry chairs."""
from build_listener import pack, record, sub

NAV = 0xD80
CHAIRS = (0x9A8, 0x9A9)
DOOR_TRI = 4


def mesh(mod, cell, door, deck):
    # Two connected strips with matching edges at the turn. Stay west of both
    # chair pivots and the spool, south of the rail bench, east of the grill.
    xs = (854, 968, 1190, 1440, 1580)
    ys = (1624, 1698, 1810, 1930)
    points, faces = [], []

    def vertex(x, y):
        point = (x, y, deck)
        if point not in points:
            points.append(point)
        return points.index(point)

    for row, col in [(2,0),(2,1),(2,3),(2,2),(1,0),(0,0)]:
        x, u = xs[col:col+2]
        y, v = ys[row:row+2]
        a,b,c,d = vertex(x,y),vertex(u,y),vertex(u,v),vertex(x,v)
        faces.extend([(a,b,c),(a,c,d)])
    edges = {(a,b):i for i,t in enumerate(faces) for a,b in zip(t,t[1:]+t[:1])}
    triangles = b''
    for i,t in enumerate(faces):
        adj = [edges.get((b,a),65535) for a,b in zip(t,t[1:]+t[:1])]
        triangles += pack('6HI',*t,*adj,0xC00 if i==DOOR_TRI else 0x800)
    # A single grid bin lists all triangles, including the door triangle.
    grid = pack('I8fH',1,xs[-1]-xs[0],ys[-1]-ys[0],xs[0],ys[0],deck-1,
                xs[-1],ys[-1],deck+1,len(faces))
    grid += b''.join(pack('H',i) for i in range(len(faces)))
    return record(b'NAVM',mod|NAV,
                  sub(b'NVER',pack('I',11)) +
                  sub(b'DATA',pack('6I',cell,len(points),len(faces),0,0,1)) +
                  sub(b'NVVX',b''.join(pack('3f',*p) for p in points)) +
                  sub(b'NVTR',triangles) +
                  sub(b'NVDP',pack('II',door,DOOR_TRI)) + sub(b'NVGD',grid))
