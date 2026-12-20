#!/usr/bin/env python3
"""Ashen Requiem: HALL POLISH (round 33; re-runnable). The nine town halls of round 32 were all the same GenericBuilding
room (cream wall, yellow floor, the same tables). Each now has its own look, built from another interior's art:

  DOCKERS' HALL (Saltgate)       shipyard (Stern's shipyard: wall machines, anchors, crates, barrels, robot arm)
  THE PUMP SHED (Brineworks)     the NIGHT SCHOOL (Rustboro school: blackboard, windows, rows of desks)
  THE VIGIL HOUSE (Old Quarter)  Mt Pyre's stone hall: memorial stones in two rows, candles burning on them
  GROWERS' HALL (Gardenshade)    the flower shop: shelves, potted trees, flower boxes, seed table
  STAFF CANTEEN (Halcyon Spire)  Halcyon's own office art (Spire tower, Devon pieces): two long tables, sofas
  RAILMEN'S HALL (Rustline)      a dining carriage (InsideShip panelling, life rings, red carpet, table sets)
  THE LAST LANTERN (Lanternrow)  a cafe (Seashore House: counters, coffee machine, tables)
  THE BATHHOUSE (the Kiln)       the foundry's old quench bath (Aqua Hideout art: railed hot-water pool, wall machines)
  PYLON 9 LODGE (Skyway)         unchanged (tree-house wood was already its own)

Run order: gen_hall_styles.py -> gen_crew.py -> gen_school.py -> gen_journal.py (the crew and ADAEZE are re-placed on
the new floors; a native object left on a cell the new plan blocks is dropped here and put back by its generator).
The people inside are re-placed by gen_halls.place_people on each kit's own plain floor (Kit.floor).
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid
import gen_halls as gh
import gen_districts as gd

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
def G(name, W, H): return grid(git_blob('data/layouts/%s/map.bin' % name), W, H)


class Kit:
    """A hall room: g = rows of raw cells, floor = plain-floor metatile ids people may stand on, matx = door mat x,
    extra = objects that come with the plan (candles), fixed = {local id: (x, y)}."""
    def __init__(self, W, H, prim, sec, border, fill):
        self.W, self.H, self.prim, self.sec, self.border = W, H, prim, sec, border
        self.g = [[fill] * W for _ in range(H)]
        self.floor, self.extra, self.fixed, self.matx = {fill & 0x3FF}, [], {}, None

    def put(self, x, y, v): self.g[y][x] = v

    def stamp(self, src, sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w): self.g[dy + j][dx + i] = raw(src[sy + j][sx + i])

    def mat(self, x, a, b):
        self.g[self.H - 1][x] = a; self.g[self.H - 1][x + 1] = b; self.matx = x

    def candle(self, x, y):
        self.extra.append({'graphics_id': 'OBJ_EVENT_GFX_ASHEN_CANDLE', 'x': x, 'y': y, 'elevation': 3,
                           'movement_type': 'MOVEMENT_TYPE_NONE', 'movement_range_x': 0, 'movement_range_y': 0,
                           'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                           'script': '0x0', 'flag': '0'})

    def save(self, name):
        lid = 'LAYOUT_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper()
        d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
        open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (self.W * self.H), *[v for r in self.g for v in r]))
        open(d + '/border.bin', 'wb').write(git_blob(self.border))
        LJ = json.load(open('data/layouts/layouts.json'))
        e = {'id': lid, 'name': name + '_Layout', 'width': self.W, 'height': self.H, 'primary_tileset': self.prim,
             'secondary_tileset': self.sec, 'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
             'layout_version': 'emerald'}
        for i, l in enumerate(LJ['layouts']):
            if l.get('id') == lid: LJ['layouts'][i] = e; break
        else: LJ['layouts'].append(e)
        open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
        return lid


# ---------------------------------------------------------------- the rooms
def night_school():
    S = G('RustboroCity_PokemonSchool', 12, 11)
    W, H = 15, 10
    k = Kit(W, H, 'gTileset_Building', 'gTileset_PokemonSchool', 'data/layouts/RustboroCity_PokemonSchool/border.bin',
            raw(S[4][2]))
    cols = [0, 1, 2, 3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]          # window bays either side of the blackboard
    for x, c in enumerate(cols):
        for y in range(4): k.put(x, y, raw(S[y][c]))
    for y in range(4, H): k.put(0, y, raw(S[4][0]))
    k.stamp(S, 5, 4, 2, 1, 8, 4)                                    # the teacher's desk under the board
    for (x, y) in ((2, 6), (4, 6), (10, 6), (12, 6)):
        k.stamp(S, 1, 5, 1, 2, x, y)                                 # pupils' desks (desk + chair)
    for (x, y) in ((3, 6), (11, 6)): k.stamp(S, 3, 5, 1, 2, x, y)    # a desk with an open book
    k.floor |= {S[4][0][0], S[3][0][0], S[3][3][0], S[3][5][0]}
    k.mat(7, raw(S[10][5]), raw(S[10][6]))
    k.fixed['LOCALID_SCHOOL_ADAEZE'] = (8, 3)                       # in front of the board, behind her desk
    return k


def cafe():
    S = G('Route109_SeashoreHouse', 15, 10)
    W, H = 15, 10
    k = Kit(W, H, 'gTileset_Building', 'gTileset_SeashoreHouse', 'data/layouts/Route109_SeashoreHouse/border.bin',
            raw(S[5][2]))
    for y in range(4):
        for x in range(W): k.put(x, y, raw(S[y][x]))
    for y in range(4, H): k.put(0, y, raw(S[5][0]))
    k.stamp(S, 3, 4, 3, 1, 2, 5); k.stamp(S, 3, 4, 3, 1, 10, 5)     # long tables
    k.stamp(S, 0, 4, 2, 1, 1, 7); k.stamp(S, 8, 4, 3, 1, 6, 7); k.stamp(S, 0, 4, 2, 1, 12, 7)
    k.floor |= {S[3][2][0], S[5][0][0]}
    k.mat(6, raw(S[9][6]), raw(S[9][7]))
    k.fixed['LOCALID_CAFE_MARGO'] = (8, 2)                           # at the coffee machine
    return k


def growers():
    S = G('Route104_PrettyPetalFlowerShop', 15, 9)
    W, H = 15, 9
    k = Kit(W, H, 'gTileset_Building', 'gTileset_PrettyPetalFlowerShop',
            'data/layouts/Route104_PrettyPetalFlowerShop/border.bin', raw(S[4][3]))
    for y in range(3):
        for x in range(W): k.put(x, y, raw(S[y][x]))
    k.stamp(S, 2, 2, 1, 1, 0, 2); k.stamp(S, 2, 2, 1, 1, 1, 2)       # no shop counter: plain wall foot there
    k.stamp(S, 11, 3, 2, 1, 11, 3)                                   # the seed table under the shelf
    k.stamp(S, 6, 5, 2, 3, 1, 4)                                     # potted trees
    k.stamp(S, 12, 5, 2, 3, 6, 5)                                    # flower boxes
    k.stamp(S, 6, 5, 2, 3, 12, 5)
    k.stamp(S, 5, 6, 1, 2, 9, 6)                                     # a single box
    for x in (4, 10): k.stamp(S, 6, 3, 1, 1, x, 3)                   # stools
    k.floor |= {S[3][3][0]}
    k.mat(7, raw(S[8][2]), raw(S[8][3]))
    return k


def vigil():
    S = G('MtPyre_1F', 22, 19)
    W, H = 16, 10
    k = Kit(W, H, 'gTileset_General', 'gTileset_Facility', 'data/layouts/MtPyre_1F/border.bin', raw(S[3][11]))
    for x in range(W):
        c = 9 if x == 0 else (16, 17, 18)[x % 3]
        k.put(x, 0, raw(S[0][c])); k.put(x, 1, raw(S[1][c])); k.put(x, 2, raw(S[2][11]))
    for y in range(2, H): k.put(0, y, raw(S[3][9]))
    for y, xs in ((4, (2, 4, 6, 9, 11, 13)), (6, (2, 4, 6, 9, 11, 13))):
        for x in xs: k.stamp(S, 16, 3, 1, 1, x, y)                   # memorial stones
    for (x, y) in ((2, 4), (6, 4), (9, 4), (13, 4), (4, 6), (11, 6)): k.candle(x, y)
    k.floor |= {S[2][11][0], S[3][9][0]}
    k.mat(7, raw(S[18][17]), raw(S[18][18]))
    return k


def shipyard():
    S = G('SlateportCity_SternsShipyard_1F', 21, 15)
    W, H = 16, 10
    k = Kit(W, H, 'gTileset_General', 'gTileset_Facility', 'data/layouts/SlateportCity_SternsShipyard_1F/border.bin',
            raw(S[7][7]))
    for x in range(W):
        c = 7 + x if x < 14 else 11
        for y in range(3): k.put(x, y, raw(S[y][c]))
    k.stamp(S, 7, 4, 1, 3, 1, 4); k.stamp(S, 7, 4, 1, 3, 2, 4)       # crate stacks
    k.stamp(S, 9, 5, 2, 3, 6, 3)                                     # the robot arm on its bench
    k.stamp(S, 19, 4, 1, 3, 13, 4); k.stamp(S, 19, 4, 1, 3, 14, 4)  # barrels
    k.stamp(S, 10, 9, 1, 4, 10, 5)                                   # tall crate
    k.floor |= {S[2][7][0]}
    k.mat(7, raw(S[14][2]), raw(S[14][3]))
    return k


def canteen():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_spire_floors.py')).read()
    ns = {'__file__': __file__}
    exec(src[:src.index('# ---------------- 1F')], ns)
    f = ns['Floor'](16, 10, 'devon')
    f.sofa(1); f.sofa(12)
    for x in (3, 10): f.table(x, 3, 4)                               # two long tables
    for y in (4,):
        f.chair_r(2, y); f.chair_l(7, y); f.chair_r(9, y); f.chair_l(14, y)
    f.bin(15, 2)
    f.mat(7)
    k = Kit(16, 10, 'gTileset_General', 'gTileset_Facility', 'data/layouts/RustboroCity_DevonCorp_2F/border.bin', cell(0x380))
    k.g = f.g; k.floor |= {0x381}; k.matx = 7
    return k


def carriage():
    S = G('SSTidalRooms', 36, 18)
    W, H = 16, 9
    k = Kit(W, H, 'gTileset_General', 'gTileset_InsideShip', 'data/layouts/SSTidalRooms/border.bin', raw(S[13][3]))
    for x in range(W):
        ring = x % 5 == 2
        k.put(x, 0, raw(S[9][4 if ring else 2])); k.put(x, 1, raw(S[10][4 if ring else 2])); k.put(x, 2, raw(S[11][3]))
    for y in range(3, H): k.put(0, y, raw(S[13][1]))
    for (x, y) in ((2, 4), (10, 4), (6, 6)):
        k.stamp(S, 13, 5, 2, 2, x + 1, y)                            # table set: chair, table (2x2), chair
        k.stamp(S, 12, 6, 1, 1, x, y + 1); k.stamp(S, 15, 6, 1, 1, x + 3, y + 1)
    for (x, y) in ((15, 3), (1, 3)): k.stamp(S, 7, 7, 1, 1, x, y)    # bins
    k.floor |= {S[11][3][0], S[13][1][0]}
    k.mat(7, raw(S[16][4]), raw(S[16][5]))
    return k


def bathhouse():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_purification.py')).read()
    ns = {'__file__': __file__}
    i = src.index('\n# ', src.index('def save'))
    exec(src[:i], ns)
    f = ns['Floor'](16, 10, door=True)
    f.cabinets(2, 3); f.cabinets(11, 3)
    f.tank(4, 4, 8)                                                  # the old quench bath, hot water now
    f.mat(7)
    k = Kit(16, 10, 'gTileset_General', 'gTileset_Facility', 'data/layouts/AquaHideout_B1F/border.bin', cell(0x228))
    k.g = f.g; k.floor |= {0x229}; k.matx = 7
    return k


KITS = {'SaltgateDocks_Hall': shipyard, 'Brineworks_Hall': night_school, 'OldQuarter_Hall': vigil,
        'Gardenshade_Hall': growers, 'HalcyonSpire_Hall': canteen, 'Rustline_Hall': carriage,
        'Lanternrow_Hall': cafe, 'TheKiln_Hall': bathhouse}


def main():
    moves = {}
    for halls, door_meta in ((gh.HALLS, True), (gd.HALLS, False)):
        for h in halls:
            if h['name'] in KITS:
                h = dict(h, kit=KITS[h['name']])
            mid, people, spots = gh.build_hall(h, town_door_meta=door_meta)
            for o in people: moves[o['local_id']] = mid
            print('%-20s %-18s %s' % (h['name'], h['title'], ', '.join('%s %d,%d' % (o['local_id'].replace('LOCALID_', ''), x, y)
                                                                    for o, (x, y) in zip(people, spots))))
    gh.quest_marks(moves)


if __name__ == '__main__':
    main()
