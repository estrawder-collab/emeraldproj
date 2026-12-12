"""Small houses, redrawn (interior redesign). Run from repo root. Re-runnable.

Old: the Lanternrow Press and Mirewood's pump house were LAYOUT_HOUSE1, the black-market tutor LAYOUT_HOUSE2, Skye's
hangar and the Skyway house the Fortree tree-houses, all as-is. New: each gets its own layout on the same tilesets
(Building + GenericBuilding), built by rule (top wall, wall face, shadowed first row and left column, floor) with
furniture pieces stamped from the vanilla houses:
  LANTERNROW PRESS (14x9): a wall of filing drawers and cabinets, two editor's desks with chairs, plants; mat 6-7,8.
  LANTERNROW TUTOR (10x8): a TV, drawers, a glass cabinet, the rug and table set; mat 4-5,7.
  MIREWOOD PUMP HOUSE (12x8): control cabinets (the outfall log on the drawers at 2,1), a work table; mat 5-6,7.
  SKYWAY HANGAR (12x7, tree-house wood): wide hall, the trunk pushed east, Skye's cabinet (sign 1,2) and set (6,1);
     mat 3-4,6. Skyway_Car's warpsilent into it moves with it.
  SKYWAY HOUSE (10x6, tree-house wood): the trunk on the east side; mat 3-4,5.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
H1 = grid(git_blob('data/layouts/House1/map.bin'), 10, 9)
H2 = grid(git_blob('data/layouts/House2/map.bin'), 11, 8)
F1 = grid(git_blob('data/layouts/FortreeCity_House1/map.bin'), 8, 6)
F2 = grid(git_blob('data/layouts/FortreeCity_House2/map.bin'), 8, 6)


class Room:
    def __init__(self, W, H, style):
        self.W, self.H, self.style = W, H, style
        if style == 'gb':
            g = [[cell(0x223)] * W for _ in range(H)]
            for x in range(W):
                g[0][x] = cell(0x205, 1, 0); g[1][x] = cell(0x20D, 1, 0); g[2][x] = cell(0x224)
            for y in range(3, H): g[y][0] = cell(0x239)
        else:   # Fortree wood
            g = [[cell(0x3D9)] * W for _ in range(H)]
            for x in range(W):
                L, R = x == 0, x == W - 1
                g[0][x] = cell(0x3C8 if L else 0x3CA if R else 0x3C9, 1, 0)
                g[1][x] = cell(0x3D0 if L else 0x3D2 if R else 0x3D1, 1, 0)
                g[2][x] = cell(0x3D8 if L else 0x3DA if R else 0x3D9)
            g[H - 1][0] = cell(0x3CC, 1, 0); g[H - 1][W - 1] = cell(0x3CD, 1, 0)
        self.g = g

    def stamp(self, src, sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w): self.g[dy + j][dx + i] = raw(src[sy + j][sx + i])
    # ---- generic building pieces ----
    def cabinet(self, x): self.stamp(H1, 0, 0, 2, 3, x, 0)
    def drawers(self, x): self.stamp(H1, 2, 0, 2, 3, x, 0)
    def tv(self, x): self.stamp(H2, 2, 0, 1, 3, x, 0)
    def fridge(self, x): self.stamp(H2, 10, 0, 1, 3, x, 0)
    def sink(self, x): self.stamp(H2, 7, 1, 3, 2, x, 1)
    def poster(self, x): self.stamp(H2, 5, 0, 1, 2, x, 0)
    def window(self, x): self.stamp(H1, 6, 0, 1, 2, x, 0)
    def wallplant(self, x): self.stamp(H1, 8, 1, 1, 2, x, 1)
    def plant(self, x, y): self.stamp(H2, 0, 6, 1, 2, x, y)
    def table(self, x, y): self.stamp(H2, 4, 4, 4, 2, x, y)          # chairs either side
    def rugset(self, x, y): self.stamp(H1, 1, 3, 7, 4, x, y)         # rug with table and chairs
    def mat(self, x):
        self.g[self.H - 1][x] = cell(0x208); self.g[self.H - 1][x + 1] = cell(0x209)
    # ---- tree-house pieces ----
    def trunk(self, x):
        self.stamp(F1, 3, 0, 2, 4, x, 0)
        self.g[2][x - 1] = cell(0x3DC); self.g[3][x - 1] = cell(0x3DC)
        self.g[2][x + 2] = cell(0x3DB); self.g[3][x + 2] = cell(0x3DB)
    def wcab(self, x): self.stamp(F2, 1, 1, 2, 2, x, 1)
    def dresser(self, x): self.stamp(F1, 1, 1, 1, 2, x, 1)
    def wtv(self, x): self.stamp(F2, 6, 1, 1, 2, x, 1)
    def wmat(self, x):
        self.g[self.H - 1][x] = cell(0x3D4); self.g[self.H - 1][x + 1] = cell(0x3D5)

    def save(self, name):
        lid = 'LAYOUT_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper()
        d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
        open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (self.W * self.H), *[v for r in self.g for v in r]))
        open(d + '/border.bin', 'wb').write(git_blob('data/layouts/House1/border.bin'))
        LJ = json.load(open('data/layouts/layouts.json'))
        e = {'id': lid, 'name': name + '_Layout', 'width': self.W, 'height': self.H,
             'primary_tileset': 'gTileset_Building', 'secondary_tileset': 'gTileset_GenericBuilding',
             'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
        for i, l in enumerate(LJ['layouts']):
            if l.get('id') == lid: LJ['layouts'][i] = e; break
        else: LJ['layouts'].append(e)
        open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
        return lid


def edit_map(name, lid, pos, warps, signs=None):
    p = 'data/maps/%s/map.json' % name; m = json.load(open(p)); m['layout'] = lid
    for o in m['object_events']:
        if o['local_id'] in pos: o['x'], o['y'] = pos[o['local_id']]
    for w, (x, y) in zip(m['warp_events'], warps): w['x'], w['y'] = x, y
    if signs:
        for b, (x, y) in zip([b for b in m['bg_events'] if b['type'] == 'sign'], signs): b['x'], b['y'] = x, y
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---------------- the Lanternrow Press ----------------
r = Room(14, 9, 'gb')
r.cabinet(0); r.drawers(2); r.drawers(4); r.window(6); r.poster(7); r.drawers(8); r.drawers(10); r.wallplant(12)
r.wallplant(13)
r.table(1, 4); r.table(7, 4); r.plant(12, 6); r.plant(1, 7)
r.mat(6)
lid = r.save('LanternrowPress')
edit_map('Lanternrow_Press', lid, {'LOCALID_PRESS_EDITOR': (3, 3), 'LOCALID_PRESS_TYPESETTER': (9, 3),
                                   'LOCALID_STATIC_LANTERNROW_PRESS': (11, 7)}, [(6, 8), (7, 8)])

# ---------------- the black-market tutor ----------------
r = Room(10, 8, 'gb')
r.tv(1); r.drawers(2); r.poster(5); r.cabinet(8)
r.rugset(1, 3)
r.plant(9, 3)
r.mat(4)
lid = r.save('LanternrowTutor')
edit_map('Lanternrow_Tutor', lid, {'LOCALID_LANTERN_TUTOR': (8, 5)}, [(4, 7), (5, 7)])

# ---------------- Mirewood's pump house ----------------
r = Room(12, 8, 'gb')
r.cabinet(0); r.drawers(2); r.sink(4); r.drawers(8); r.fridge(10); r.wallplant(11)
r.table(4, 4)
r.plant(10, 5)
r.mat(5)
lid = r.save('MirewoodPumpHouse')
edit_map('Mirewood_PumpHouse', lid, {'LOCALID_PUMP_MEDIC': (8, 3), 'LOCALID_PUMP_FERN_AIDE': (2, 5)},
         [(5, 7), (6, 7)], signs=[(2, 1)])

# ---------------- Skye's hangar (tree-house wood) ----------------
r = Room(12, 7, 'wood')
r.wcab(1); r.wtv(6); r.dresser(4); r.trunk(9)
r.wmat(3)
lid = r.save('SkywayHangar')
edit_map('Skyway_Hangar', lid, {'LOCALID_HANGAR_SKYE': (6, 3)}, [(3, 6), (4, 6)], signs=[(1, 2), (6, 1)])
p = 'data/maps/Skyway_Car/scripts.inc'; s = open(p).read()
s = re.sub(r'warpsilent MAP_SKYWAY_HANGAR, \d+, \d+', 'warpsilent MAP_SKYWAY_HANGAR, 2, 4', s)
open(p, 'w').write(s)

# ---------------- the Skyway house (tree-house wood) ----------------
r = Room(10, 6, 'wood')
r.dresser(1); r.wtv(5); r.trunk(7)
r.wmat(3)
lid = r.save('SkywayHouse')
edit_map('Skyway_House', lid, {'LOCALID_SKYWAY_HOUSE_LINEMAN': (1, 3), 'LOCALID_SKYWAY_HOUSE_GRANDSON': (4, 3)},
         [(3, 5), (4, 5)])
for n, old in (('Lanternrow_Press', 'House1'), ('Lanternrow_Tutor', 'House2'), ('Skyway_Hangar', 'Fortree house 2')):
    p = 'data/maps/%s/scripts.inc' % n
    if os.path.exists(p):
        s = open(p).read(); open(p, 'w').write(s.replace('(%s layout)' % old, '(own layout, gen_houses.py)'))
print('ok')
