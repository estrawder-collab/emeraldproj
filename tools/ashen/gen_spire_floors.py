"""The Halcyon Spire tower, redrawn (interior redesign). Run from repo root. Re-runnable.

Old: Lilycove Department Store 1F-5F as-is (shelves, counters, escalators). New: Halcyon's head office, own layouts
LAYOUT_HALCYON_SPIRE_TOWER_1F..5F on General + Facility (20 wide). 1F, 2F, 3F and 5F are corporate floors in Devon's
art (wallpaper with windows, red carpet; sofa, tables, armchairs, glass cases, desks with computers); 4F, security,
is in the Space Center's art (grey stone floor, a window wall, a bank of monitors). Every floor is one hall drawn by
rule (top row, wall face, shadowed first row, shadowed left column); the pieces are stamped from vanilla Devon Corp
2F/3F and Space Center 1F. The stairs zig-zag (up on one side, down on the other), so every floor is crossed.

  1F lobby (20x11): door mat (9-10,10); waiting area (sofa, table, armchairs), reception desk, display cases, the
     executive elevator (sign), stairs up (17,1) behind the guard (who runs off down column 17, story 31).
  2F public relations (20x10): stairs down (17,1) / up (2,1); three rows of desks, the elevator (sign 9,1).
  3F archives (20x10): stairs down (2,1) / up (17,1); rows of glass archive cases (signs 8,4 / 9,4).
  4F security (20x10): stairs down (17,1) / up (2,1); monitor bank on the north wall (sign 9,1), desks.
  5F the Director's office (20x10): stairs down (2,1); the Director's desk (signs 8-10,4), sofa, armchairs; roof stairs
     (17,1) behind CALLOWAY on the phone (17,2).
After it: check_maps, check_reach (no connections).
"""
import json, os, struct

LAYOUTS = 'data/layouts/layouts.json'
def load(name, W):
    b = open('data/layouts/%s/map.bin' % name, 'rb').read()
    return lambda x, y: struct.unpack_from('<H', b, (y * W + x) * 2)[0]
D3 = load('RustboroCity_DevonCorp_3F', 19)
D2 = load('RustboroCity_DevonCorp_2F', 19)
SC = load('MossdeepCity_SpaceCenter_1F', 16)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def solid(m): return cell(m, 1, 0)


class Floor:
    def __init__(self, W, H, style):
        self.W, self.H, self.style = W, H, style
        g = [[0] * W for _ in range(H)]
        for y in range(H):
            for x in range(W):
                if style == 'devon':
                    if y == 0: v = solid(0x39A if x == 0 else 0x39B if x == W - 1 else (0x388, 0x389)[x % 2])
                    elif y == 1: v = solid(0x3A0 if x == 0 else 0x3A1 if x == W - 1 else (0x390, 0x391)[x % 2])
                    elif y == 2: v = solid(0x390) if x in (0, W - 1) else cell(0x381)
                    else: v = cell(0x381 if x == 0 else 0x380)
                else:   # space center
                    if y == 0: v = solid(0x2F8)
                    elif y == 1: v = solid(0x300)
                    elif y == 2: v = cell(0x377 if x == 0 else 0x366)
                    else: v = cell(0x2F1 if x == 0 else 0x2F0)
                g[y][x] = v
        self.g = g

    def put(self, x, y, v): self.g[y][x] = v
    def stamp(self, src, sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w):
                self.g[dy + j][dx + i] = src(sx + i, sy + j)

    # ---- doors in the north wall (3 wide; the warp is the middle face cell) ----
    def stairs(self, x, up):
        if self.style == 'devon':
            self.stamp(D2, 1 if up else 13, 0, 3, 2, x, 0)
        else:
            self.stamp(SC, 12, 0, 3, 3, x, 0)
            self.put(x + 1, 1, cell(0x2BC))      # Space Center's own cell there is plain floor art; 2BC is the stair door
    def elevator(self, x):                   # the executive elevator: a doorway that never opens
        if self.style == 'devon':
            self.stamp(D2, 13, 0, 3, 2, x, 0)
            self.put(x + 1, 1, solid(0x396))
        else:
            self.stamp(SC, 12, 0, 3, 3, x, 0)
            self.put(x + 1, 1, solid(0x203))

    # ---- Devon pieces ----
    def desk(self, x, y, stool=True, bin_=False):          # 2x2 desk with a computer (top row walkable)
        self.stamp(D2, 6, 3, 2, 2, x, y)
        if stool: self.put(x, y + 2, cell(0x3A7))
        if bin_: self.put(x + 1, y + 2, solid(0x39D))
    def whiteboard(self, x, y): self.stamp(D2, 2, 4, 2, 2, x, y)
    def glass(self, x, y): self.stamp(D3, 1, 4, 1, 2, x, y)
    def sofa(self, x): self.stamp(D3, 8, 1, 3, 2, x, 1)       # against the north wall
    def chair_r(self, x, y): self.stamp(D3, 5, 4, 1, 3, x, y)  # faces right (+ shadow below)
    def chair_l(self, x, y): self.stamp(D3, 17, 4, 1, 3, x, y)
    def table(self, x, y, w):
        """Rim row (walkable), three body rows, shadow row: 5 rows, w wide (w >= 2)."""
        rows = [(0x3B8, 0x3B9, 0x3BA, 0), (0x3C0, 0x3C1, 0x3C2, 1), (0x3BB, 0x3BC, 0x3BD, 1), (0x3C3, 0x3C4, 0x3C5, 1),
                (0x3BE, 0x3C6, 0x3BF, 0)]
        for j, (l, m, r, col) in enumerate(rows):
            for i in range(w):
                t = l if i == 0 else r if i == w - 1 else m
                self.put(x + i, y + j, cell(t, col, 0 if col else 3))
    def bin(self, x, y): self.put(x, y, solid(0x39D))

    # ---- Space Center pieces ----
    def monitors(self, x, n):                 # console bank in the window wall
        ids = (0x2BA, 0x2B8, 0x2B9)
        for i in range(n):
            self.put(x + i, 0, solid(0x219)); self.put(x + i, 1, solid(ids[i % 3]))
    def sc_desk(self, x, y, stool=True):
        self.stamp(SC, 10, 4, 2, 2, x, y)
        if stool: self.put(x, y + 2, cell(0x361))
    def sc_table(self, x, y): self.stamp(SC, 2, 5, 2, 2, x, y)  # blueprint table
    def stool(self, x, y): self.put(x, y, cell(0x361))

    def mat(self, x):
        self.put(x, self.H - 1, cell(0x206)); self.put(x + 1, self.H - 1, cell(0x207))

    def save(self, name, lid):
        d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
        open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (self.W * self.H), *[v for r in self.g for v in r]))
        open(d + '/border.bin', 'wb').write(open('data/layouts/RustboroCity_DevonCorp_2F/border.bin', 'rb').read())
        LJ = json.load(open(LAYOUTS))
        e = {'id': lid, 'name': name + '_Layout', 'width': self.W, 'height': self.H, 'primary_tileset': 'gTileset_General',
             'secondary_tileset': 'gTileset_Facility', 'border_filepath': d + '/border.bin',
             'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
        for i, l in enumerate(LJ['layouts']):
            if l.get('id') == lid: LJ['layouts'][i] = e; break
        else: LJ['layouts'].append(e)
        open(LAYOUTS, 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')


def edit_map(name, lid, pos, warps, signs):
    p = 'data/maps/%s/map.json' % name; m = json.load(open(p)); m['layout'] = lid
    for o in m['object_events']:
        v = pos[o['local_id']]; o['x'], o['y'] = v[0], v[1]
        if len(v) > 2 and v[2]: o['movement_type'] = v[2]
        if len(v) > 3 and v[3]: o['trainer_sight_or_berry_tree_id'] = v[3]
    for w, (x, y) in zip(m['warp_events'], warps): w['x'], w['y'] = x, y
    signs = list(signs)
    keep = []
    for b in m['bg_events']:
        if b['type'] == 'sign':
            if b['script'] == 'HalcyonSpire_1F_EventScript_Elevator' and name == 'HalcyonSpire_4F': continue
            b['x'], b['y'], face = signs.pop(0)
            b['player_facing_dir'] = face
        keep.append(b)
    m['bg_events'] = keep
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
N, ANY = 'BG_EVENT_PLAYER_FACING_NORTH', 'BG_EVENT_PLAYER_FACING_ANY'

# ---------------- 1F: lobby ----------------
f = Floor(20, 11, 'devon')
f.elevator(1)                       # sign (2,1)
f.stairs(16, up=True)               # warp (17,1)
f.sofa(5)                           # waiting area
f.table(5, 3, 3); f.chair_r(4, 4); f.chair_l(8, 4)
f.desk(11, 3, stool=False); f.desk(13, 3, stool=False)   # reception desk
f.glass(1, 4); f.glass(1, 7); f.glass(18, 7)
f.bin(10, 2)
f.mat(9)
f.save('HalcyonSpireTower1F', 'LAYOUT_HALCYON_SPIRE_TOWER_1F')
edit_map('HalcyonSpire_1F', 'LAYOUT_HALCYON_SPIRE_TOWER_1F',
         {'LOCALID_SPIRE_RECEPTIONIST': (12, 5, 'MOVEMENT_TYPE_FACE_DOWN'),
          'LOCALID_SPIRE_LOBBY_GUARD': (17, 2, 'MOVEMENT_TYPE_FACE_DOWN'),
          'LOCALID_SPIRE_LOBBY_VISITOR': (6, 9, 'MOVEMENT_TYPE_WANDER_AROUND'),
          'LOCALID_SPIRE_LOBBY_CLERK': (2, 6, 'MOVEMENT_TYPE_FACE_RIGHT')},
         [(9, 10), (10, 10), (17, 1)], [(2, 1, N)])

# ---------------- 2F: public relations ----------------
f = Floor(20, 10, 'devon')
f.stairs(1, up=True)                # warp (2,1) -> 3F
f.elevator(8)                       # sign (9,1)
f.stairs(16, up=False)              # warp (17,1) -> 1F
for x in (5, 9, 13):
    f.desk(x, 3); f.desk(x, 6)
f.whiteboard(2, 6); f.bin(18, 3); f.bin(17, 6)
f.save('HalcyonSpireTower2F', 'LAYOUT_HALCYON_SPIRE_TOWER_2F')
edit_map('HalcyonSpire_2F', 'LAYOUT_HALCYON_SPIRE_TOWER_2F',
         {'LOCALID_SPIRE_2F_LENA': (16, 5, 'MOVEMENT_TYPE_FACE_LEFT', '2'),
          'LOCALID_SPIRE_2F_ORSON': (3, 3, 'MOVEMENT_TYPE_FACE_RIGHT', '4'),
          'LOCALID_SPIRE_2F_INTERN': (10, 9, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT')},
         [(17, 1), (2, 1)], [(9, 1, N)])

# ---------------- 3F: archives ----------------
f = Floor(20, 10, 'devon')
f.stairs(1, up=False)               # warp (2,1) -> 2F
f.elevator(8)                       # sign (9,1)
f.stairs(16, up=True)               # warp (17,1) -> 4F
for x in range(5, 13): f.glass(x, 3)        # archive cases, signs on (8,4) / (9,4)
for x in range(2, 9): f.glass(x, 6)
for x in range(11, 18): f.glass(x, 6)
f.desk(14, 3, stool=False)
f.save('HalcyonSpireTower3F', 'LAYOUT_HALCYON_SPIRE_TOWER_3F')
edit_map('HalcyonSpire_3F', 'LAYOUT_HALCYON_SPIRE_TOWER_3F',
         {'LOCALID_SPIRE_3F_IVES': (10, 9, 'MOVEMENT_TYPE_FACE_UP', '2'),
          'LOCALID_SPIRE_3F_PRUITT': (2, 5, 'MOVEMENT_TYPE_FACE_RIGHT', '4'),
          'LOCALID_SPIRE_3F_ITEM': (1, 9, None)},
         [(2, 1), (17, 1)], [(9, 1, N), (8, 4, N), (9, 4, N)])

# ---------------- 4F: security ----------------
f = Floor(20, 10, 'sc')
f.stairs(1, up=True)                # warp (2,1) -> 5F
f.monitors(5, 9)                    # sign (9,1); no elevator door on this floor (its sign is dropped)
f.stairs(16, up=False)              # warp (17,1) -> 3F
for x in (5, 9, 13): f.sc_desk(x, 3)
f.sc_table(5, 7); f.sc_table(12, 7); f.stool(8, 7); f.stool(11, 8)
f.save('HalcyonSpireTower4F', 'LAYOUT_HALCYON_SPIRE_TOWER_4F')
edit_map('HalcyonSpire_4F', 'LAYOUT_HALCYON_SPIRE_TOWER_4F',
         {'LOCALID_SPIRE_4F_KAGE': (15, 6, 'MOVEMENT_TYPE_FACE_LEFT', '2'),
          'LOCALID_SPIRE_4F_SASHA': (3, 8, 'MOVEMENT_TYPE_FACE_UP', '3'),
          'LOCALID_SPIRE_4F_ITEM': (19, 9, None)},
         [(17, 1), (2, 1)], [(9, 1, N)])

# ---------------- 5F: the Director's office ----------------
f = Floor(20, 10, 'devon')
f.stairs(1, up=False)               # warp (2,1) -> 4F
f.elevator(11)                      # sign (12,1)
f.stairs(16, up=True)               # warp (17,1) -> roof
f.table(7, 3, 5)                    # the Director's desk: signs (8-10,4)
f.sofa(5); f.chair_r(5, 4); f.chair_l(13, 4)
f.glass(1, 5); f.glass(1, 7); f.glass(18, 5); f.glass(18, 7)
f.save('HalcyonSpireTower5F', 'LAYOUT_HALCYON_SPIRE_TOWER_5F')
edit_map('HalcyonSpire_5F', 'LAYOUT_HALCYON_SPIRE_TOWER_5F',
         {'LOCALID_SPIRE_CALLOWAY': (17, 2, 'MOVEMENT_TYPE_FACE_UP'),
          'LOCALID_SPIRE_5F_SECRETARY': (3, 8, 'MOVEMENT_TYPE_FACE_RIGHT')},
         [(2, 1), (17, 1)], [(12, 1, N), (9, 4, ANY), (8, 4, ANY), (10, 4, ANY)])

# ---------------- the roof garden (Shop tileset, the department store roof's pieces on a new plan) ----------------
RT = load('LilycoveCity_DepartmentStoreRooftop', 18)
RW, RH = 22, 15
r = [[cell(0x24A)] * RW for _ in range(RH)]
for y in range(RH):
    for x in range(RW):
        L, R = x == 0, x == RW - 1
        if y == 0: v = solid(0x226 if L else 0x227 if R else 0x281)
        elif y <= 8:
            if L: v = solid(0x22E if y == 1 else 0x236)
            elif R: v = solid(0x22F if y == 1 else 0x237)
            elif y == 1: v = cell(0x253)
            else: v = cell(0x24A)
        elif y == 9: v = solid(0x23E if L else 0x23F if R else 0x25B) if (L or R) else cell(0x255 if x == 1 else 0x25B)
        elif y == 10: v = solid(0x246 if L else 0x247 if R else 0x263)
        elif y == 11: v = solid(0x2E4 if L else 0x2E6 if R else 0x2E5)
        else:
            win = (x % 7) in (1, 2) and y in (12, 13)
            v = solid(0x2EC if L else 0x2EE if R else
                      ((0x2F0, 0x2F1) if y == 12 else (0x2F8, 0x2F9))[(x % 7) - 1] if win else 0x2ED)
        r[y][x] = v
def rstamp(sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w):
            r[dy + j][dx + i] = RT(sx + i, sy + j)
rstamp(12, 1, 3, 3, 3, 1)                     # the stair hut: door (4,3)
for x in (3, 4, 5): r[4][x] = cell(0x24D)
rstamp(9, 0, 2, 2, 18, 0)                     # vending machines in the north railing
for x in (18, 19): r[2][x] = cell(0x24D)
for (x, y) in ((8, 3), (11, 3), (14, 3), (8, 6), (11, 6), (14, 6)):    # garden beds
    rstamp(1, 2, 2, 2, x, y)
for (x, y) in ((2, 7), (18, 5), (18, 8)):     # benches
    rstamp(5, 5, 2, 1, x, y)
d = 'data/layouts/HalcyonSpireRoof'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (RW * RH), *[v for row in r for v in row]))
open(d + '/border.bin', 'wb').write(open('data/layouts/LilycoveCity_DepartmentStoreRooftop/border.bin', 'rb').read())
LJ = json.load(open(LAYOUTS))
e = {'id': 'LAYOUT_HALCYON_SPIRE_ROOF', 'name': 'HalcyonSpireRoof_Layout', 'width': RW, 'height': RH,
     'primary_tileset': 'gTileset_Building', 'secondary_tileset': 'gTileset_Shop', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
open(LAYOUTS, 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
edit_map('HalcyonSpire_Roof', 'LAYOUT_HALCYON_SPIRE_ROOF',
         {'LOCALID_SPIRE_MARA': (12, 5, 'MOVEMENT_TYPE_FACE_LEFT')},
         [(4, 3)], [(11, 7, N), (12, 7, N)])

# the scripts' header comments
for fl in ('1F', '5F'):
    p = 'data/maps/HalcyonSpire_%s/scripts.inc' % fl; s = open(p).read()
    s = s.replace('(Lilycove department store 1F layout)', '(own layout, gen_spire_floors.py)')
    s = s.replace('(department store 5F layout)', '(own layout, gen_spire_floors.py)')
    open(p, 'w').write(s)
print('ok')
