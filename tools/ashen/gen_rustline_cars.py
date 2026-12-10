"""Rustline: every building becomes a rail car (run from repo root; re-runnable).

Makes a Rustline-only copy of the Mauville secondary tileset (data/tilesets/secondary/rustline), draws each car as
pixel art in palette 6, cuts it into tiles placed in tile slots the town no longer uses (the flower animation slots
96-159 stay reserved), builds COVERED metatiles (grass underneath, car on top, both below sprites) and stamps them
over each building's footprint in LAYOUT_RUSTLINE (a copy of the Mauville city layout). Doors become step-in doors
(MB_NON_ANIMATED_DOOR, walkable), like the old casino's.

    python3 tools/ashen/gen_rustline_cars.py [--preview out.png]
"""
import json, os, random, shutil, struct, sys
from PIL import Image, ImageDraw

sys.path.insert(0, 'tools/ashen')
from mapedit import Layout

SRC_TS = 'data/tilesets/secondary/mauville'
DST_TS = 'data/tilesets/secondary/rustline'
SRC_LAYOUT = 'LAYOUT_MAUVILLE_CITY'
LAYOUT_ID = 'LAYOUT_RUSTLINE'
PAL_SLOT = 6
MB_NON_ANIMATED_DOOR = 0x60
LAYER_COVERED = 1
ANIM_TILES = range(96, 160)          # Mauville flower animation frames are copied here (tileset_anims.c)
GRASS_BOTTOM = (0x2002, 0x2003, 0x2003, 0x2002)

# ---------------------------------------------------------------- palette (index: RGB)
PAL = [
    (255, 0, 255),    # 0 transparent
    (40, 32, 32),     # 1 OUT   outline
    (74, 148, 123),   # 2 SHAD  shadow on grass
    (80, 88, 104),    # 3 STD   steel dark
    (128, 136, 152),  # 4 STM   steel mid
    (192, 200, 208),  # 5 STL   steel light
    (104, 48, 32),    # 6 RUD   rust dark
    (160, 80, 48),    # 7 RUM   rust mid
    (208, 128, 72),   # 8 RUL   rust light
    (40, 56, 96),     # 9 GLD   glass / interior dark
    (136, 184, 224),  # 10 GLL  glass light
    (40, 112, 112),   # 11 TED  teal dark
    (72, 168, 152),   # 12 TEL  teal light
    (232, 224, 192),  # 13 CRM  cream
    (200, 48, 48),    # 14 RED
    (56, 96, 200),    # 15 BLU
]
OUT, SHAD, STD, STM, STL, RUD, RUM, RUL, GLD, GLL, TED, TEL, CRM, RED, BLU = range(1, 16)
BODY = {
    'rust':   (RUD, RUM, RUL),
    'teal':   (TED, TEL, STL),
    'cream':  (STM, CRM, CRM),
    'silver': (STD, STM, STL),
    'blue':   (GLD, BLU, GLL),
    'red':    (RUD, RED, RUL),
}

FONT = {  # 3x5
    'A': ['010', '101', '111', '101', '101'], 'C': ['011', '100', '100', '100', '011'],
    'E': ['111', '100', '110', '100', '111'], 'G': ['011', '100', '101', '101', '011'],
    'M': ['101', '111', '111', '101', '101'], 'O': ['010', '101', '101', '101', '010'],
    'P': ['110', '101', '110', '100', '100'], 'R': ['110', '101', '110', '101', '101'],
    'T': ['111', '010', '010', '010', '010'], 'Y': ['101', '101', '010', '010', '010'],
    'L': ['100', '100', '100', '100', '111'], 'I': ['111', '010', '010', '010', '111'],
    'N': ['101', '111', '111', '111', '101'], 'K': ['101', '110', '100', '110', '101'],
    '+': ['000', '010', '111', '010', '000'],
}

# ---------------------------------------------------------------- the cars
# x0, y0, w, h in metatiles; door = map x of the door tile (bottom row) or None; signs = map xs on the bottom row
CARS = [
    dict(name='gym',      x0=5,  y0=1,  w=6, h=5, door=8,  style='loco',      body='red',    roof='silver', plate='GYM',  plate_at=9),
    dict(name='clinic',   x0=21, y0=2,  w=4, h=4, door=22, style='passenger', body='cream',  roof='silver', plate='+',    plate_at=23, stripe=RED),
    dict(name='workshop', x0=34, y0=2,  w=5, h=4, door=35, style='boxcar',    body='teal',   roof='rust',   chimney=True),
    dict(name='shuttle',  x0=5,  y0=10, w=7, h=4, door=8,  style='passenger', body='silver', roof='silver', stripe=BLU, plate='CORE', plate_at=10, damage=0.35),
    dict(name='wreck1',   x0=18, y0=11, w=4, h=4, door=None, boarded=19, style='boxcar', body='rust', roof='rust', damage=0.8),
    dict(name='mart',     x0=22, y0=11, w=4, h=4, door=23, style='passenger', body='blue',   roof='silver', plate='MART', plate_at=24, stripe=CRM),
    dict(name='wreck2',   x0=31, y0=11, w=5, h=4, door=None, boarded=32, style='boxcar', body='rust', roof='rust', damage=0.6),
    dict(name='caboose',  x0=36, y0=11, w=4, h=5, door=None, boarded=38, style='caboose', body='red', roof='rust', damage=0.7),
]


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.p = [[0] * w for _ in range(h)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.p[y][x] = c

    def get(self, x, y):
        return self.p[y][x] if 0 <= x < self.w and 0 <= y < self.h else 0

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)

    def hline(self, x0, x1, y, c):
        self.rect(x0, y, x1, y, c)

    def vline(self, x, y0, y1, c):
        self.rect(x, y0, x, y1, c)

    def text(self, s, x, y, c):
        for ch in s:
            g = FONT[ch]
            for j, row in enumerate(g):
                for i, b in enumerate(row):
                    if b == '1':
                        self.px(x + i, y + j, c)
            x += 4

    def outline(self, c=OUT):
        """1px outline around every opaque area (outside only)."""
        add = []
        for y in range(self.h):
            for x in range(self.w):
                if self.p[y][x] == 0 and any(self.get(x + dx, y + dy) not in (0, c) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    add.append((x, y))
        for x, y in add:
            self.p[y][x] = c


def draw_car(car):
    W, H = car['w'] * 16, car['h'] * 16
    cv = Canvas(W, H)
    rnd = random.Random(car['name'])
    dk, md, lt = BODY[car['body']]
    rdk, rmd, rlt = BODY[car['roof']]
    under = 9
    body_h = 20 if car['h'] == 4 else 26
    if car['style'] == 'loco':
        body_h = 30
    top = 2
    if car['style'] == 'caboose':
        top = 10                                   # room for the cupola
    yb = H - under - body_h                        # body top
    yu = H - under                                 # undercarriage top
    mx = 2
    door_px = (car['door'] - car['x0']) * 16 if car.get('door') is not None else None
    board_px = (car['boarded'] - car['x0']) * 16 if car.get('boarded') is not None else None

    # ground shadow, track (sleepers + rail) and wheels
    cv.rect(mx + 1, H - 3, W - mx - 2, H - 1, SHAD)
    for x in range(1, W - 1, 4):
        cv.rect(x, H - 4, x + 1, H - 1, RUD)
    cv.hline(0, W - 1, H - 3, STL)
    cv.hline(0, W - 1, H - 2, STD)
    cv.rect(mx + 3, yu, W - mx - 4, yu + 2, STD)
    cv.hline(mx + 3, W - mx - 4, yu + 3, OUT)
    blocked = set()
    for p in (door_px,):
        if p is not None:
            blocked.update(range(p, p + 16))
    for cx in (mx + 7, mx + 15, W - mx - 16, W - mx - 8):
        if any(x in blocked for x in range(cx - 4, cx + 5)):
            continue
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                d = dx * dx + dy * dy
                if d <= 10:
                    cv.px(cx + dx, H - 5 + dy, OUT if d >= 6 else (STM if d <= 1 else STD))

    # couplers at both ends
    cv.rect(0, yu - 5, mx, yu - 3, OUT)
    cv.rect(W - mx - 1, yu - 5, W - 1, yu - 3, OUT)
    # roof (seen from above)
    cv.rect(mx, top, W - mx - 1, yb - 1, rmd)
    cv.hline(mx + 1, W - mx - 2, top, rlt)
    cv.hline(mx, W - mx - 1, top + 1, rlt)
    cv.hline(mx, W - mx - 1, yb - 2, rdk)
    cv.hline(mx, W - mx - 1, yb - 1, OUT)
    if car['style'] in ('boxcar', 'caboose'):
        for x in range(mx + 5, W - mx - 3, 6):          # roof ribs
            cv.vline(x, top + 2, yb - 3, rdk)
        cv.rect(mx + 2, (top + yb) // 2 - 1, W - mx - 3, (top + yb) // 2, rlt)   # running board
    else:
        for x in range(mx + 7, W - mx - 6, 12):          # vents
            cv.rect(x, top + 4, x + 3, top + 6, rdk)
            cv.hline(x, x + 3, top + 4, OUT)
    if car['style'] == 'loco':
        cv.rect(W - mx - 22, top + 3, W - mx - 6, yb - 5, rdk)        # cab roof
        cv.rect(mx + 10, top + 2, mx + 14, top + 6, OUT)               # exhaust stack
        cv.rect(mx + 11, top + 3, mx + 13, top + 5, STD)
    if car.get('chimney'):
        cv.rect(W - mx - 12, top - 1, W - mx - 9, top + 5, STD)
        cv.hline(W - mx - 13, W - mx - 8, top - 1, OUT)
    if car['style'] == 'caboose':
        cx0, cx1 = W // 2 - 10, W // 2 + 9                            # cupola
        cv.rect(cx0, 1, cx1, top + 3, md)
        cv.hline(cx0, cx1, 1, lt)
        for x in range(cx0 + 3, cx1 - 2, 6):
            cv.rect(x, 4, x + 3, 7, GLD)
            cv.px(x, 4, GLL)
        cv.hline(cx0 - 1, cx1 + 1, 0, OUT)

    # body side
    cv.rect(mx, yb, W - mx - 1, yu - 1, md)
    cv.hline(mx, W - mx - 1, yb, lt)
    cv.hline(mx, W - mx - 1, yu - 2, dk)
    cv.hline(mx, W - mx - 1, yu - 1, OUT)
    for x in range(mx + 15, W - mx - 2, 16):             # panel seams
        cv.vline(x, yb + 1, yu - 3, dk)
    if car.get('stripe'):
        cv.rect(mx, yu - 6, W - mx - 1, yu - 5, car['stripe'])
    if car['style'] in ('passenger', 'loco', 'caboose'):
        wy = yb + 4
        wh = 7 if car['style'] != 'loco' else 9
        for t in range(car['w']):
            x = t * 16 + 4
            if door_px is not None and t * 16 == door_px:
                continue
            if car['style'] == 'loco' and t < car['w'] - 2 and t != 0:
                continue                                 # engine hood: windows only in the cab and the nose
            if x + 8 >= W - mx:
                continue
            cv.rect(x, wy, x + 8, wy + wh - 1, GLD)
            cv.hline(x, x + 8, wy - 1, dk)
            cv.px(x + 1, wy + 1, GLL); cv.px(x + 2, wy + 1, GLL); cv.px(x + 1, wy + 2, GLL)
    if car['style'] == 'loco':
        for x in range(mx + 18, W - mx - 34, 4):        # engine louvres
            cv.vline(x, yb + 5, yb + 12, dk)
        cv.rect(mx, yb + 16, W - mx - 1, yb + 17, CRM)  # safety stripe
    if car['style'] == 'boxcar':
        for x in range(mx + 3, W - mx - 2, 4):          # rivets
            cv.px(x, yb + 3, dk)
            cv.px(x, yu - 4, dk)

    # door: a dark doorway with steps (walk-in)
    if door_px is not None:
        x0, x1 = door_px + 3, door_px + 12
        cv.rect(x0 - 1, yb + 2, x1 + 1, H - 2, STL if car['body'] != 'cream' else STM)
        cv.rect(x0, yb + 3, x1, H - 2, GLD)
        cv.rect(x0 + 1, yb + 4, x1 - 1, yu - 1, OUT)
        cv.hline(x0, x1, yu + 1, STM)
        cv.hline(x0, x1, yu + 4, STM)
        cv.hline(x0, x1, H - 2, STL)
    # boarded-up door on wrecks
    if board_px is not None:
        x0, x1 = board_px + 2, board_px + 13
        cv.rect(x0, yb + 2, x1, yu - 1, OUT)
        for k, y in enumerate(range(yb + 3, yu - 1, 4)):
            cv.rect(x0 - 1, y, x1 + 1, y + 2, RUL if k % 2 else RUM)
            cv.hline(x0 - 1, x1 + 1, y + 2, RUD)
            cv.px(x0 + 1, y + 1, OUT); cv.px(x1 - 1, y + 1, OUT)    # nails

    # sign plate
    if car.get('plate'):
        s = car['plate']
        pw = len(s) * 4 + 3
        px0 = (car['plate_at'] - car['x0']) * 16 + 8 - pw // 2
        py0 = yb + 3 if car['style'] != 'passenger' else yu - 13
        if car['style'] == 'loco':
            py0 = yb + 19
        cv.rect(px0, py0, px0 + pw - 1, py0 + 6, CRM if car['body'] != 'cream' else STL)
        cv.hline(px0, px0 + pw - 1, py0 + 7, OUT)
        cv.text(s, px0 + 2, py0 + 1, RED if s in ('+', 'GYM') else (BLU if s == 'MART' else STD))

    # damage: rust blotches, scorch, holes, broken windows
    dmg = car.get('damage', 0)
    if dmg:
        for _ in range(int(W * H * dmg / 40)):
            x, y = rnd.randrange(mx, W - mx), rnd.randrange(top, yu - 1)
            r = rnd.choice((1, 1, 2, 2, 3))
            col = rnd.choice((RUD, RUM, RUD, OUT) if car['body'] != 'rust' else (RUD, OUT, RUL))
            for dy in range(-r, r + 1):
                for dx in range(-r, r + 1):
                    if dx * dx + dy * dy <= r * r and rnd.random() < 0.7 and cv.get(x + dx, y + dy) not in (0, GLD, OUT):
                        cv.px(x + dx, y + dy, col)
        for _ in range(max(1, int(car['w'] * dmg))):    # holes in the roof
            x, y = rnd.randrange(mx + 6, W - mx - 8), rnd.randrange(top + 3, yb - 6)
            cv.rect(x, y, x + rnd.randrange(3, 6), y + rnd.randrange(2, 4), OUT)
            cv.px(x - 1, y, RUL); cv.px(x + 2, y - 1, RUL)
        for y in range(yb + 2, yu - 2):                 # broken glass: knock out light glints, add shards
            for x in range(mx, W - mx):
                if cv.get(x, y) == GLL and rnd.random() < dmg:
                    cv.px(x, y, GLD)
                elif cv.get(x, y) == GLD and rnd.random() < dmg * 0.15:
                    cv.px(x, y, GLL)

    # rounded roof corners
    for x, y in ((mx, top), (W - mx - 1, top), (mx, top + 1), (W - mx - 1, top + 1), (mx + 1, top), (W - mx - 2, top)):
        if (x, y) in ((mx, top + 1), (W - mx - 1, top + 1)):
            cv.px(x, y, OUT)
        else:
            cv.px(x, y, 0)
    cv.outline(OUT)
    return cv


def tiles_of(cv):
    out = []
    for ty in range(cv.h // 8):
        row = []
        for tx in range(cv.w // 8):
            row.append(tuple(tuple(cv.p[ty * 8 + y][tx * 8:tx * 8 + 8]) for y in range(8)))
        out.append(row)
    return out


def write_pal(path, cols):
    with open(path, 'w') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n')
        for c in cols:
            f.write('%d %d %d\r\n' % c)


def main():
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None

    # 1. tileset copy
    if os.path.isdir(DST_TS):
        shutil.rmtree(DST_TS)
    os.makedirs(DST_TS + '/palettes')
    for f in ('tiles.png', 'metatiles.bin', 'metatile_attributes.bin'):
        shutil.copy(os.path.join(SRC_TS, f), os.path.join(DST_TS, f))
    for f in os.listdir(SRC_TS + '/palettes'):
        shutil.copy(os.path.join(SRC_TS, 'palettes', f), os.path.join(DST_TS, 'palettes', f))
    write_pal(os.path.join(DST_TS, 'palettes', '%02d.pal' % PAL_SLOT), PAL)

    # 2. layout copy
    lj = json.load(open('data/layouts/layouts.json'))
    src = next(l for l in lj['layouts'] if l.get('id') == SRC_LAYOUT)
    os.makedirs('data/layouts/Rustline', exist_ok=True)
    shutil.copy(src['blockdata_filepath'], 'data/layouts/Rustline/map.bin')
    shutil.copy(src['border_filepath'], 'data/layouts/Rustline/border.bin')
    if not any(l.get('id') == LAYOUT_ID for l in lj['layouts']):
        lj['layouts'].append({'id': LAYOUT_ID, 'name': 'Rustline_Layout', 'width': src['width'], 'height': src['height'],
                              'primary_tileset': src['primary_tileset'], 'secondary_tileset': 'gTileset_Rustline',
                              'border_filepath': 'data/layouts/Rustline/border.bin',
                              'blockdata_filepath': 'data/layouts/Rustline/map.bin', 'layout_version': 'emerald'})
        open('data/layouts/layouts.json', 'w').write(json.dumps(lj, indent=2) + '\n')
    L = Layout(LAYOUT_ID)

    # 3. what stays in use (everything outside the cars)
    car_cells = set()
    for c in CARS:
        for y in range(c['y0'], c['y0'] + c['h']):
            for x in range(c['x0'], c['x0'] + c['w']):
                car_cells.add((x, y))
    # the casino's roof row above the car (y=10) becomes path
    metas = open(os.path.join(DST_TS, 'metatiles.bin'), 'rb').read()
    nmeta = len(metas) // 16
    meta = [list(struct.unpack_from('<8H', metas, i * 16)) for i in range(nmeta)]
    attrs = list(struct.unpack('<%dH' % nmeta, open(os.path.join(DST_TS, 'metatile_attributes.bin'), 'rb').read()))
    used_meta = {L.get(x, y)[0] - 512 for y in range(L.H) for x in range(L.W)
                 if (x, y) not in car_cells and L.get(x, y)[0] >= 512}
    used_tiles = set(ANIM_TILES)
    for m in used_meta:
        for e in meta[m]:
            t = e & 0x3FF
            if t >= 512:
                used_tiles.add(t - 512)
    free_tiles = [t for t in range(1, 512) if t not in used_tiles]
    free_meta = [m for m in range(512) if m not in used_meta]

    # 4. draw, cut, place
    tile_img = Image.open(os.path.join(DST_TS, 'tiles.png'))
    if tile_img.size != (128, 256):
        tile_img = tile_img.crop((0, 0, 128, 256))
    tpx = tile_img.load()
    tile_slot = {}
    blank = tuple(tuple([0] * 8) for _ in range(8))
    sheet = []
    for car in CARS:
        cv = draw_car(car)
        sheet.append((car, cv))
        grid = tiles_of(cv)
        for my in range(car['h']):
            for mxx in range(car['w']):
                entries = list(GRASS_BOTTOM)
                for k in range(4):
                    t = grid[my * 2 + k // 2][mxx * 2 + k % 2]
                    if t == blank:
                        entries.append(0)
                        continue
                    if t not in tile_slot:
                        if not free_tiles:
                            raise SystemExit('out of tile slots')
                        s = free_tiles.pop(0)
                        tile_slot[t] = s
                        for y in range(8):
                            for x in range(8):
                                tpx[(s % 16) * 8 + x, (s // 16) * 8 + y] = t[y][x]
                    entries.append((512 + tile_slot[t]) | (PAL_SLOT << 12))
                if not free_meta:
                    raise SystemExit('out of metatile slots')
                mid = free_meta.pop(0)
                while mid >= len(meta):
                    meta.append([0] * 8); attrs.append(0)
                meta[mid] = entries
                x, y = car['x0'] + mxx, car['y0'] + my
                is_door = car.get('door') == x and my == car['h'] - 1
                attrs[mid] = (MB_NON_ANIMATED_DOOR if is_door else 0) | (LAYER_COVERED << 12)
                L.set(x, y, 512 + mid, 0 if is_door else 1, 3 if is_door else 0)
    # casino roof row above the shuttle and the casino's door lamps (7,14), (9,14): plain ground
    for x in range(5, 12):
        L.set(x, 10, 0x001, 0, 3)
    for x in (7, 9):
        L.set_raw(x, 14, L.raw(8, 14))
    tile_img.save(os.path.join(DST_TS, 'tiles.png'))
    open(os.path.join(DST_TS, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *m) for m in meta))
    open(os.path.join(DST_TS, 'metatile_attributes.bin'), 'wb').write(struct.pack('<%dH' % len(attrs), *attrs))
    L.save()
    print('cars:', len(CARS), 'new tiles:', len(tile_slot), 'free tiles left:', len(free_tiles),
          'free metatiles left:', len(free_meta))

    if preview:
        L.render(preview, scale=2)


if __name__ == '__main__':
    main()
