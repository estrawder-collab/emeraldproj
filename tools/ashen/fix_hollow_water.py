#!/usr/bin/env python3
"""Hollow Road's sea shore and dead lake, redrawn (playtest, Dec 2026). gen_hollowroad's autotiler, learned from Route 104 + the
Route 102 / 120 ponds, gave the west sea a patchwork rim (a rock ledge ending on bare sand, a loose sand strip down the
east side, mixed corners at the step). This draws it the way vanilla Route 104's north coast meets the grass: water edge
pieces on the water side (123 land right, 12c land above, 145 corner, 12b inner corner) and a rock cliff on the land side
(079 water below, 088 water left, 090 / 089 the two corners). Cell values (elevation, collision) are copied from Route
104.
THE DEAD LAKE had the same mix (sea water 170 inside, rock ledge scraps, broken tree halves and a sand strip round it): it
is drawn with Petalburg's pond set (0b0 / 0b1 / 0b2 top, 0b8 / 0ba sides, 0c0 / 0c2 inner corners, 0a1 water, the 002
lip on the grass row below) and plain grass round it. Re-runnable (writes fixed cells). Run gen_seam_tiles / gen_border_subst / gen_edge_extend after it.
"""
import struct
W, H = 40, 80
P = 'data/layouts/HollowRoad/map.bin'
R104 = open('data/layouts/Route104/map.bin', 'rb').read()
rv = lambda x, y: struct.unpack_from('<H', R104, (y * 40 + x) * 2)[0]
# a representative Route 104 cell for each piece (same metatile + elevation + collision)
PIECE = {'123': rv(5, 43), '12c': rv(7, 47), '145': rv(4, 41), '12b': rv(3, 41),
         '079': rv(8, 46), '088': rv(6, 42), '090': rv(5, 41), '089': rv(6, 41), '170': rv(0, 43)}
for k, v in PIECE.items():
    assert '%03x' % (v & 0x3FF) == k, (k, hex(v))

# the sea: x 0-6 from row 46, x 7 from row 56 (as gen_hollowroad drew it)
def water(x, y): return 0 <= x < W and 0 <= y < H and ((y >= 46 and x <= 6) or (y >= 56 and x == 7))

cells = {}
for y in range(45, H):
    for x in range(0, 10):
        if water(x, y):
            up, right, ur = not water(x, y - 1), not water(x + 1, y), not water(x + 1, y - 1)
            if up and right: k = '145'
            elif up: k = '12c'
            elif right: k = '123'
            elif ur: k = '12b'
            else: k = '170'
            cells[(x, y)] = k
        else:
            left, down, dl = water(x - 1, y), water(x, y + 1), water(x - 1, y + 1)
            if x <= 1 and y <= 45: continue                     # the forest's tree line stays
            if left and down: k = '090'
            elif down: k = '079'
            elif left: k = '088'
            elif dl: k = '089'
            else: continue
            cells[(x, y)] = k

PET = open('data/layouts/PetalburgCity/map.bin', 'rb').read()
pv = lambda x, y: struct.unpack_from('<H', PET, (y * 30 + x) * 2)[0]
POND = {'0b0': pv(22, 2), '0b1': pv(23, 2), '0b2': pv(25, 2), '0b8': pv(19, 4), '0ba': pv(25, 3), '0c0': pv(22, 3),
        '0a1': pv(20, 4), '002': pv(20, 9), '001': 0x3001}
R102 = open('data/layouts/Route102/map.bin', 'rb').read()
POND['0c2'] = struct.unpack_from('<H', R102, (4 * 50 + 43) * 2)[0]
for k, v in POND.items():
    assert '%03x' % (v & 0x3FF) == k, (k, hex(v))

def lake(x, y): return (26 <= x <= 36 and 8 <= y <= 20) or (28 <= x <= 34 and 6 <= y <= 7)
lake_cells = {}
for y in range(5, 22):
    for x in range(25, 38):
        if lake(x, y):
            up, dn, lf, rt = not lake(x, y - 1), not lake(x, y + 1), not lake(x - 1, y), not lake(x + 1, y)
            if up and lf: k = '0b0'
            elif up and rt: k = '0b2'
            elif up: k = '0b1'
            elif lf: k = '0b8'
            elif rt: k = '0ba'
            elif not lake(x - 1, y - 1): k = '0c0'
            elif not lake(x + 1, y - 1): k = '0c2'
            else: k = '0a1'
        elif lake(x, y - 1): k = '002'
        elif struct.unpack_from('<H', open(P, 'rb').read(), (y * W + x) * 2)[0] & 0x3FF == 0x00D: continue   # tall grass stays
        else: k = '001'
        lake_cells[(x, y)] = k

if __name__ == '__main__':
    b = bytearray(open(P, 'rb').read())
    for (x, y), k in sorted(cells.items(), key=lambda t: (t[0][1], t[0][0])):
        struct.pack_into('<H', b, (y * W + x) * 2, PIECE[k])
    struct.pack_into('<H', b, (45 * W + 0) * 2, 0x05E6)     # the forest's last tree keeps its bottom half
    struct.pack_into('<H', b, (45 * W + 1) * 2, 0x05E7)
    for (x, y), k in lake_cells.items():
        struct.pack_into('<H', b, (y * W + x) * 2, POND[k])
    open(P, 'wb').write(b)
    print('hollow road sea: %d cells, dead lake: %d cells' % (len(cells), len(lake_cells)))
