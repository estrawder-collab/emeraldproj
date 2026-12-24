"""The Purification Tower, redrawn (interior redesign). Run from repo root. Re-runnable.

Old: Devon Corp 1F-3F as-is (an office block: pink carpet, desks, the president's sofa). New: three floors of a water
works, own layouts LAYOUT_PURIFICATION_TOWER_1F/2F/3F on General + Facility (Aqua Hideout's art: white frame walls,
grey wall faces, green plant-floor tiles, railed tanks, wall machines). Each floor is one rectangular hall drawn by rule
(frame row, wall face row, shadowed first floor row/column; 0x2DF is a warp pad, not floor), with pieces stamped
from vanilla Aqua Hideout B1F / 1F.

1F INTAKE LOBBY (19x11): door mat (9-10,10) from the Brineworks; reception desk, settling basin, wall machines; stairs up
   (16,1). Covenant grunt by the stairs.
2F FILTER HALL (19x14): arrive by the dark stairwell (16,1); two long filter beds with walkways round and between them;
   two Covenant grunts, the plant tech at the control bank; stairs up (2,1).
3F MAIN TANK (19x12): arrive (2,1); the main tank intake (reactor stamp) on the east wall, CORIN beside it; gauges
   on the north wall; SISTER MAELIS walks in from the stairwell along row 3 (PurificationTower_3F_Movement_MaelisEnters).
After it: check_maps, check_reach (no connections, so no seam/border/edge tools).
"""
import json, os, re, struct

LAYOUTS = 'data/layouts/layouts.json'
B1 = open('data/layouts/AquaHideout_B1F/map.bin', 'rb').read()
A1 = open('data/layouts/AquaHideout_1F/map.bin', 'rb').read()
b1 = lambda x, y: struct.unpack_from('<H', B1, (y * 51 + x) * 2)[0]
a1 = lambda x, y: struct.unpack_from('<H', A1, (y * 28 + x) * 2)[0]
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)


class Floor:
    def __init__(self, W, H, door=False):
        self.W, self.H, self.door = W, H, door
        last = H - 1 if door else H - 3          # last floor row
        self.last = last
        g = [[cell(0x201, 1, 0)] * W for _ in range(H)]
        for x in range(W):
            side = x in (0, W - 1)
            g[0][x] = cell(0x211 if side else 0x2E0, 1, 0)
            g[1][x] = cell(0x20A if side else 0x221, 1, 0)
        for y in range(2, last + 1):
            for x in range(W):
                if x in (0, W - 1):
                    g[y][x] = cell(0x209 if (y == last and not door) else 0x20A, 1, 0)
                elif y == 2 or x == 1:
                    g[y][x] = cell(0x20B if (y == last and not door) else 0x229)
                elif y == last and not door:
                    g[y][x] = cell(0x259)
                else:
                    g[y][x] = cell(0x228)
        if not door:
            for x in range(W):
                side = x in (0, W - 1)
                g[H - 2][x] = cell(0x210 if side else 0x2E0, 1, 0)
                g[H - 1][x] = cell(0x220 if side else 0x221, 1, 0)
        self.g = g

    def put(self, x, y, v): self.g[y][x] = v
    def stamp(self, src, sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w):
                self.g[dy + j][dx + i] = src(sx + i, sy + j)

    # ---- pieces ----
    def stairs(self, x, up):
        """A stairwell door in the north wall, 3 wide; the warp is its middle face cell (x + 1, 1)."""
        top = (0x2B3, 0x2B4, 0x2B5) if up else (0x2C3, 0x2C4, 0x2C5)
        mid = (0x2BB, 0x2BC, 0x2BD) if up else (0x2CB, 0x2CC, 0x2CD)
        for i in range(3):
            self.put(x + i, 0, cell(top[i], 1, 0))
            self.put(x + i, 1, cell(mid[i], 0 if i == 1 else 1, 3 if i == 1 else 0))
        self.put(x, 2, cell(0x2C6)); self.put(x + 1, 2, cell(0x229)); self.put(x + 2, 2, cell(0x2C7))

    def generator(self, x):                  # 2 wide, frame row to the second floor row
        self.stamp(b1, 5, 2, 2, 4, x, 0)

    def cabinets(self, x, n):                # wall machines in the face row, pipes in the frame row above
        ids = (0x232, 0x231, 0x230)
        below = {0x232: 0x23A, 0x231: 0x239, 0x230: 0x238}
        for i in range(n):
            m = ids[i % 3]
            self.put(x + i, 0, cell(0x219, 1, 0))
            self.put(x + i, 1, cell(m, 1, 0))
            self.put(x + i, 2, cell(below[m]))

    def reactor(self, x):                    # the main tank: 4 wide, frame row to the third floor row, + its outlet
        self.stamp(b1, 29, 6, 4, 5, x, 0)
        self.stamp(b1, 30, 11, 2, 1, x + 1, 5)

    def crates(self, x, y):                  # 2x3 crate stack
        self.stamp(b1, 21, 1, 2, 3, x, y)

    def tank(self, x, y, w):                 # railed tank, 3 high, w wide (water made solid)
        cols = [(0x286, 0x260, 0x268), (0x269, 0x2AE, 0x269)] + [(0x269, 0x2A7, 0x269)] * (w - 3) + [(0x25E, 0x2A6, 0x2AC)]
        for i, c in enumerate(cols):
            for j in range(3):
                self.put(x + i, y + j, cell(c[j], 1))

    def desk(self, x, y):                    # 2x2 desk with a computer, on hex carpet
        self.stamp(b1, 6, 6, 2, 2, x, y)

    def mat(self, x):                        # exit mat in the last row
        self.put(x, self.H - 1, cell(0x206)); self.put(x + 1, self.H - 1, cell(0x207))

    def carpet(self, x0, y0, x1, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, cell(0x202))

    def save(self, name, lid):
        d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
        open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (self.W * self.H), *[v for r in self.g for v in r]))
        open(d + '/border.bin', 'wb').write(open('data/layouts/AquaHideout_B1F/border.bin', 'rb').read())
        LJ = json.load(open(LAYOUTS))
        e = {'id': lid, 'name': name + '_Layout', 'width': self.W, 'height': self.H, 'primary_tileset': 'gTileset_General',
             'secondary_tileset': 'gTileset_Facility', 'border_filepath': d + '/border.bin',
             'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
        for i, l in enumerate(LJ['layouts']):
            if l.get('id') == lid: LJ['layouts'][i] = e; break
        else: LJ['layouts'].append(e)
        open(LAYOUTS, 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')


def edit_map(name, lid, pos, warps, signs=None):
    p = 'data/maps/%s/map.json' % name; m = json.load(open(p)); m['layout'] = lid
    for o in m['object_events']:
        if o['local_id'] in pos:
            v = pos[o['local_id']]; o['x'], o['y'] = v[0], v[1]
            if len(v) > 2 and v[2]: o['movement_type'] = v[2]
            if len(v) > 3 and v[3]: o['trainer_sight_or_berry_tree_id'] = v[3]
    for w, (x, y) in zip(m['warp_events'], warps): w['x'], w['y'] = x, y
    if signs is not None:
        bg = [b for b in m['bg_events'] if b['type'] != 'sign']
        old = [b for b in m['bg_events'] if b['type'] == 'sign']
        for b, (x, y) in zip(old, signs):
            b['x'], b['y'] = x, y; b['player_facing_dir'] = 'BG_EVENT_PLAYER_FACING_NORTH'; bg.append(b)
        m['bg_events'] = bg
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')


# ---------------- 1F: intake lobby ----------------
f = Floor(19, 11, door=True)
f.generator(2)
f.cabinets(4, 3)                 # displays (signs at 5,1 and 12,1)
f.cabinets(11, 3)
f.stairs(15, up=True)            # warp (16,1)
f.carpet(4, 3, 9, 5); f.desk(6, 3)
f.tank(2, 7, 7)                  # settling basin
f.crates(16, 6)
f.mat(9)
f.save('PurificationTower1F', 'LAYOUT_PURIFICATION_TOWER_1F')
edit_map('PurificationTower_1F', 'LAYOUT_PURIFICATION_TOWER_1F',
         {'LOCALID_PURIFY_RECEPTIONIST': (8, 4, 'MOVEMENT_TYPE_FACE_DOWN'),
          'LOCALID_TOWER_GRUNT_1': (14, 4, 'MOVEMENT_TYPE_FACE_LEFT', '4')},
         [(9, 10), (10, 10), (16, 1)], signs=[(5, 1), (12, 1)])

# ---------------- 2F: filter hall ----------------
f = Floor(19, 14)
f.stairs(15, up=False)           # warp (16,1): back down
f.stairs(1, up=True)             # warp (2,1): up to the main tank
f.cabinets(8, 4)                 # control bank (the tech)
f.generator(5)
f.generator(12)
f.tank(4, 4, 10)                 # filter bed A
f.tank(4, 8, 10)                 # filter bed B
f.crates(16, 8)
f.save('PurificationTower2F', 'LAYOUT_PURIFICATION_TOWER_2F')
edit_map('PurificationTower_2F', 'LAYOUT_PURIFICATION_TOWER_2F',
         {'LOCALID_TOWER_GRUNT_2': (14, 7, 'MOVEMENT_TYPE_FACE_LEFT', '3'),
          'LOCALID_TOWER_GRUNT_3': (2, 9, 'MOVEMENT_TYPE_FACE_UP', '3'),
          'LOCALID_TOWER_TECH': (9, 3, 'MOVEMENT_TYPE_FACE_UP')},
         [(16, 1), (2, 1)])

# ---------------- 3F: main tank ----------------
f = Floor(19, 12)
f.stairs(1, up=False)            # warp (2,1)
f.cabinets(5, 4)                 # gauges (signs at 5,1 and 7,1)
f.reactor(13)                    # the main tank intake
f.generator(10)
f.tank(3, 6, 7)
f.crates(16, 6)
f.save('PurificationTower3F', 'LAYOUT_PURIFICATION_TOWER_3F')
edit_map('PurificationTower_3F', 'LAYOUT_PURIFICATION_TOWER_3F',
         {'LOCALID_TOWER_CORIN': (12, 4, 'MOVEMENT_TYPE_FACE_RIGHT'),
          'LOCALID_TOWER_MAELIS': (2, 2, 'MOVEMENT_TYPE_FACE_RIGHT')},
         [(2, 1)], signs=[(5, 1), (7, 1)])
# Maelis steps down off the stairwell and walks in along row 3 to (10,3), clear of Corin (12,4) and the player beside him
# (row 2 has the machine at x 10-11: she used to end on top of it)
p = 'data/maps/PurificationTower_3F/scripts.inc'; s = open(p).read()
s = re.sub(r'(PurificationTower_3F_Movement_MaelisEnters:\n)(\t(walk_right|walk_down|face_right)\n)+',
           r'\1' + '\twalk_down\n' + '\twalk_right\n' * 8 + '\tface_right\n', s)
s = s.replace('@ Ashen Requiem: Purification Tower 3F (Devon Corp 3F layout).',
              '@ Ashen Requiem: Purification Tower 3F (own layout, gen_purification.py).')
open(p, 'w').write(s)
print('ok')
