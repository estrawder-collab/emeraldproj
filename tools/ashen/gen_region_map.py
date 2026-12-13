#!/usr/bin/env python3
"""Ashen Requiem: the region map of CINDERHALL (re-runnable, run from the repo root).

Replaces Hoenn on the Town Map / Fly screen (graphics/pokenav/region_map/map.*) and the Pokedex AREA screen
(graphics/pokedex/region_map.*): one painting, cut into 8bpp tiles (merged down to the tile budget), written as the
affine 64x64 u8 tilemap the region map uses and the 32x32 u16 tilemap the area screen uses. Colours are palette
entries 112-159 (BG palettes 7-9), as in vanilla.

Also writes the map-section grid (src/data/region_map/region_map_layout.h), each section's x/y/size in
region_map_sections.json, and in src/region_map.c the fly destinations (our nine towns with a clinic; "visited"
reuses the nine Hoenn FLAG_VISITED_* flags, which Emerald's own towns would set and ours never reach) and
sMapHealLocations rows. The visited flags are set on every map load by AshenSetVisitedTownFlags (overworld.c).

The geography follows the map connections: the road climbs north from SALTGATE (south coast) through RUSTLINE and
GLASSFIELDS, runs west along the top to BRINEWORKS on the west coast, south down HOLLOW ROAD, back east through the
OLD QUARTER and the SKYWAY, and down SPIRE ROAD to HALCYON SPIRE on the south coast, so it rings THE CORE. HALCYON
BAY lies between the Spire and Saltgate.
"""
import json, re, math, random
import numpy as np
from PIL import Image

W, H = 32, 20            # tiles painted (the region map shows 30 x 18 of them)
OX, OY = 1, 2            # MAPCURSOR_X_MIN / _Y_MIN: grid cell (x, y) is tile (x + 1, y + 2)
GW, GH = 28, 15
BASE = 112               # palette index of local colour 0
LIMIT = 230              # tile budget (affine BG: 256; vanilla used 233)

PAL = [
    (0, 0, 0),
    (28, 44, 70), (40, 62, 94), (54, 80, 114), (74, 104, 132), (150, 170, 180),           # 1-5 sea, shallows, foam
    (50, 44, 42), (74, 64, 56), (98, 88, 74), (124, 112, 94), (150, 138, 114),            # 6-10 soot .. ash light
    (118, 116, 80), (62, 92, 58), (86, 118, 70), (112, 142, 86),                           # 11 dry olive, 12-14 green
    (78, 68, 62), (106, 92, 82), (146, 128, 108),                                          # 15-17 rock
    (150, 128, 92), (210, 188, 140), (236, 220, 176),                                      # 18-20 road
    (130, 30, 22), (214, 70, 38), (255, 168, 108), (248, 248, 240),                        # 21-24 town marker, white
    (54, 58, 78), (92, 100, 128), (156, 166, 196),                                         # 25-27 landmark marker
    (150, 30, 18), (250, 130, 36), (255, 222, 120), (34, 28, 28),                          # 28-31 the Core
    (232, 222, 200),                                                                       # 32 dashes
]
SEA_D, SEA, SEA_L, SHALLOW, FOAM = 1, 2, 3, 4, 5
SOOT, SCORCH, ASH_D, ASH, ASH_L, OLIVE, GRN_D, GRN, GRN_L = 6, 7, 8, 9, 10, 11, 12, 13, 14
ROCK_D, ROCK, ROCK_L, ROAD_E, ROAD, ROAD_L = 15, 16, 17, 18, 19, 20
TOWN_D, TOWN, TOWN_L, WHITE, MARK_D, MARK, MARK_L = 21, 22, 23, 24, 25, 26, 27
CORE_R, CORE_O, CORE_Y, CRATER, DASH = 28, 29, 30, 31, 32

# map sections on the grid: (MAPSEC, x, y, w, h); later rows win where they overlap
LAYOUT = [
    ('NORTH_REACH', 7, 0, 1, 3),
    ('BRINEWORKS', 7, 3, 1, 1),
    ('FLOODGATE_ROAD', 8, 3, 5, 1),
    ('LANTERNROW', 13, 3, 1, 1),
    ('OLD_HIGHWAY', 14, 3, 6, 1),
    ('GLASSFIELDS', 20, 3, 1, 7),
    ('GLASSFIELDS', 19, 6, 1, 1),
    ('THE_KILN', 18, 6, 1, 1),
    ('FURNACE_TUNNELS', 17, 6, 1, 1),
    ('THE_CORE', 13, 5, 3, 3),
    ('MIREWOOD', 15, 8, 2, 2),
    ('RUSTLINE', 20, 10, 1, 1),
    ('WITHERED_WALK', 17, 10, 3, 1),
    ('GARDENSHADE', 16, 10, 1, 1),
    ('OLD_RAIL_BRIDGE', 20, 11, 1, 2),
    ('SALTGATE_DOCKS', 20, 13, 1, 1),
    ('LAST_FERRY', 21, 14, 2, 1),
    ('HOLLOW_ROAD', 7, 4, 1, 5),
    ('OLD_QUARTER', 8, 8, 1, 1),
    ('PYLON_WALK', 9, 8, 2, 1),
    ('SKYWAY', 11, 8, 1, 1),
    ('SPIRE_ROAD', 12, 8, 1, 5),
    ('HALCYON_SPIRE', 13, 12, 2, 1),
    ('THE_MERIDIAN', 13, 11, 1, 1),
    ('OLD_CINDERHALL', 14, 11, 1, 1),
    ('HALCYON_RELAY', 13, 13, 1, 1),
    ('HALCYON_BAY', 16, 12, 3, 2),
    ('HALCYON_BAY', 15, 13, 1, 1),
    ('THE_UNDERTOW', 15, 12, 1, 1),
    ('SUNKEN_INTAKE', 17, 13, 1, 1),
    ('SPILLWAY', 19, 11, 1, 2),
]
TOWNS = ['SALTGATE_DOCKS', 'RUSTLINE', 'GARDENSHADE', 'THE_KILN', 'LANTERNROW', 'BRINEWORKS', 'OLD_QUARTER', 'SKYWAY',
         'HALCYON_SPIRE']
LANDMARKS = ['FURNACE_TUNNELS', 'OLD_CINDERHALL', 'THE_MERIDIAN', 'HALCYON_RELAY', 'THE_UNDERTOW', 'SUNKEN_INTAKE',
             'SPILLWAY', 'NORTH_REACH', 'MIREWOOD']
# fly: town -> (map constant, heal location, Hoenn visited flag reused, story value from which it counts as visited)
FLY = {
    'SALTGATE_DOCKS': ('MAP_SALTGATE_DOCKS', 'HEAL_LOCATION_SALTGATE_CLINIC', 'FLAG_VISITED_LITTLEROOT_TOWN', 1),
    'RUSTLINE': ('MAP_RUSTLINE', 'HEAL_LOCATION_RUSTLINE_CLINIC', 'FLAG_VISITED_OLDALE_TOWN', 5),
    'GARDENSHADE': ('MAP_GARDENSHADE', 'HEAL_LOCATION_GARDENSHADE_CLINIC', 'FLAG_VISITED_DEWFORD_TOWN', 9),
    'THE_KILN': ('MAP_THE_KILN', 'HEAL_LOCATION_THE_KILN_CLINIC', 'FLAG_VISITED_LAVARIDGE_TOWN', 13),
    'LANTERNROW': ('MAP_LANTERNROW', 'HEAL_LOCATION_LANTERNROW_CLINIC', 'FLAG_VISITED_FALLARBOR_TOWN', 16),
    'BRINEWORKS': ('MAP_BRINEWORKS', 'HEAL_LOCATION_BRINEWORKS_CLINIC', 'FLAG_VISITED_VERDANTURF_TOWN', 21),
    'OLD_QUARTER': ('MAP_OLD_QUARTER', 'HEAL_LOCATION_OLD_QUARTER_CLINIC', 'FLAG_VISITED_PACIFIDLOG_TOWN', 24),
    'SKYWAY': ('MAP_SKYWAY', 'HEAL_LOCATION_SKYWAY_CLINIC', 'FLAG_VISITED_PETALBURG_CITY', 27),
    'HALCYON_SPIRE': ('MAP_HALCYON_SPIRE', 'HEAL_LOCATION_HALCYON_SPIRE_CLINIC', 'FLAG_VISITED_SLATEPORT_CITY', 31),
}
# roads, as polylines of grid points (cell centres are x + .5)
ROADS = [
    [(7.5, 0), (7.5, 8.5), (12.5, 8.5), (12.5, 12.5), (13.5, 12.5)],   # North Reach, Hollow Road, Pylon Walk, Spire Road
    [(7.5, 3.5), (20.5, 3.5), (20.5, 13.5)],                             # Floodgate, Old Highway, Glassfields, Rail Bridge
    [(20.5, 6.5), (18.5, 6.5)],                                          # the Kiln branch
    [(20.5, 10.5), (16.5, 10.5)],                                        # Withered Walk
    [(14.5, 12.5), (14.5, 11.5)],                                        # the Spire's north gate to Old Cinderhall
]
DASHES = [
    [(14.0, 12.2), (14.0, 8.0)],          # the Core Lift
    [(20.6, 13.9), (22.0, 14.6), (23.6, 15.3)],   # the last ferry
    [(16.5, 10.3), (16.0, 9.6)],          # Gardenshade's tunnel to Mirewood
    [(18.3, 6.5), (17.6, 6.5)],           # the furnace tunnels
]
CORE = (14.5, 6.5)


def px(gx, gy):
    return (gx + OX) * 8, (gy + OY) * 8


def noise(shape, scale, seed):
    rng = np.random.default_rng(seed)
    gh, gw = shape[0] // scale + 2, shape[1] // scale + 2
    g = rng.random((gh, gw))
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]] / scale
    y0, x0 = yy.astype(int), xx.astype(int)
    fy, fx = yy - y0, xx - x0
    fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
    a, b, c, d = g[y0, x0], g[y0, x0 + 1], g[y0 + 1, x0], g[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def paint():
    Hp, Wp = H * 8, W * 8
    yy, xx = np.mgrid[0:Hp, 0:Wp]
    gx, gy = xx / 8 - OX, yy / 8 - OY                     # grid coordinates of every pixel
    # ---- land
    land = np.zeros((Hp, Wp))
    rects = [(6.0, -3, 25.0, 12.0), (8.6, 12.0, 15.0, 13.0), (12.6, 13.0, 14.4, 13.8), (19.6, 12.0, 25.0, 13.95),
             (26.0, 4.0, 26.9, 4.8), (25.6, 9.0, 26.3, 9.5), (2.6, 6.0, 3.6, 6.7), (3.5, 10.2, 4.6, 10.9),
             (10.0, 13.6, 11.2, 14.2)]
    for x0, y0, x1, y1 in rects:
        land[(gx >= x0) & (gx < x1) & (gy >= y0) & (gy < y1)] = 1
    # keep the bay open between the Spire and the Spillway
    land[(gx >= 15.0) & (gx < 19.6) & (gy >= 12.0)] = 0
    # soften + noisy coastline
    k = np.exp(-np.arange(-6, 7) ** 2 / 8.0); k /= k.sum()
    for ax in (0, 1):
        land = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), ax, land)
    land = land + (noise((Hp, Wp), 7, 1) - 0.5) * 0.45 + (noise((Hp, Wp), 3, 2) - 0.5) * 0.15
    landm = land > 0.5
    # the cells the roads, towns and the Core sit on are always land
    for sec, x, y, w, h in LAYOUT:
        if sec in ('LAST_FERRY', 'HALCYON_BAY', 'SUNKEN_INTAKE'): continue
        x0, y0 = px(x, y)
        landm[y0:y0 + h * 8, x0:x0 + w * 8] = True
    img = np.full((Hp, Wp), SEA, np.uint8)
    img[(yy % 4 == 1) & ~landm] = SEA_L
    img[(yy % 8 == 5) & ~landm] = SEA_D
    # shallows and foam around the coast
    def grow(m, r):
        p = np.pad(m, r, mode='edge')
        out = m.copy()
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    out |= p[r + dy:r + dy + m.shape[0], r + dx:r + dx + m.shape[1]]
        return out
    near1, near3 = grow(landm, 1), grow(landm, 3)
    img[near3 & ~landm] = SHALLOW
    img[near1 & ~landm] = FOAM
    # ---- terrain
    d = np.hypot(gx - CORE[0], (gy - CORE[1]) * 1.1)
    clean = np.zeros((Hp, Wp))
    for cx, cy, r in ((20.8, 12.6, 3.2), (7.4, 0.8, 3.2), (13.8, 12.4, 1.9), (23.5, 13.0, 3.0)):
        clean = np.maximum(clean, 1 - np.hypot(gx - cx, gy - cy) / r)
    n = noise((Hp, Wp), 5, 3) - 0.5
    burn = (d + n * 2.2)
    t = np.full((Hp, Wp), ASH, np.uint8)
    t[burn < 7.5] = ASH_D
    t[burn < 5.2] = SCORCH
    t[burn < 3.6] = SOOT
    t[(burn > 9.2)] = ASH_L
    t[(burn > 11.0)] = OLIVE
    c = clean + n * 0.3
    t[c > 0.15] = OLIVE
    t[c > 0.35] = GRN_D
    t[c > 0.55] = GRN
    # sparse tufts on a 4-pixel lattice keep the tile count down
    tuft = (noise((Hp, Wp), 2, 4) > 0.78) & (xx % 4 == 1) & (yy % 4 == 2)
    lighter = {SOOT: SCORCH, SCORCH: ASH_D, ASH_D: ASH, ASH: ASH_L, ASH_L: OLIVE, OLIVE: ASH_L, GRN_D: GRN, GRN: GRN_L}
    for a, b in lighter.items():
        t[tuft & (t == a)] = b
    # mountains: the east range and the northern ridge, drawn from one repeating 8x8 peak tile
    peak = ['........', '...#....', '..#=#...', '.#===#..', '#=====#.', '........', '.....#..', '....#=#.']
    mount = ((gx >= 21.6) & (gx < 25.2)) | ((gy < 1.0 + 0.6 * (noise((Hp, Wp), 6, 5) - 0.5)) & (gx >= 10.0) & (gx < 20.0))
    mount &= landm
    mount &= ~(((gx >= 7) & (gx < 9)) & (gy < 3))
    for y in range(Hp):
        for x in range(Wp):
            if mount[y, x]:
                ch = peak[y % 8][x % 8]
                t[y, x] = ROCK_L if ch == '#' else ROCK if ch == '=' else ROCK_D
    img[landm] = t[landm]
    # ---- the Core: crater, rim, glow
    cx, cy = px(CORE[0], CORE[1])
    r = np.hypot(xx - cx, yy - cy)
    img[(r < 12.5) & (r >= 10.5)] = ROCK_L
    img[(r < 10.5)] = CRATER
    img[(r < 10.5) & (r >= 9.5) & (yy > cy)] = ROCK_D
    img[(r < 14.5) & (r >= 12.5) & landm & ~mount] = SOOT
    img[r < 6.5] = CORE_R
    img[r < 4.5] = CORE_O
    img[r < 2.2] = CORE_Y
    # ---- roads: 4 wide with an edge
    def line(pts, width, col):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            a, b = px(x0, y0), px(x1, y1)
            steps = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
            for i in range(steps + 1):
                f = i / max(1, steps)
                X, Y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                for oy in range(-width, width):
                    for ox in range(-width, width):
                        u, v = int(round(X + ox)), int(round(Y + oy))
                        if 0 <= u < Wp and 0 <= v < Hp:
                            img[v, u] = col
    for pts in ROADS: line(pts, 3, ROAD_E)
    for pts in ROADS: line(pts, 2, ROAD)
    # ---- dashed lines
    for pts in DASHES:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            a, b = px(x0, y0), px(x1, y1)
            L = int(math.hypot(b[0] - a[0], b[1] - a[1]))
            for i in range(L + 1):
                if (i // 2) % 2: continue
                u, v = int(round(a[0] + (b[0] - a[0]) * i / max(1, L))), int(round(a[1] + (b[1] - a[1]) * i / max(1, L)))
                if 0 <= u < Wp and 0 <= v < Hp: img[v, u] = DASH
    # ---- markers
    sec = {s: (x, y, w, h) for s, x, y, w, h in reversed(LAYOUT)}
    for s in TOWNS:
        x, y, w, h = sec[s]
        x0, y0 = px(x, y)
        x1, y1 = x0 + w * 8 - 1, y0 + h * 8 - 1
        img[y0 + 1:y1, x0 + 1:x1] = TOWN_D
        img[y0 + 2:y1 - 1, x0 + 2:x1 - 1] = TOWN
        img[y0 + 2, x0 + 2:x1 - 2] = TOWN_L
        img[y0 + 2:y1 - 2, x0 + 2] = TOWN_L
        for (u, v) in ((x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x0 + 1, y1 - 1), (x1 - 1, y1 - 1)):
            img[v, u] = ROAD_E
        img[y0 + 3:y0 + 5, x0 + 3:x0 + 5] = WHITE
    for s in LANDMARKS:
        x, y, w, h = sec[s]
        x0, y0 = px(x, y)
        mx, my = x0 + w * 4 - 3, y0 + h * 4 - 3
        img[my:my + 6, mx:mx + 6] = MARK_D
        img[my + 1:my + 5, mx + 1:mx + 5] = MARK
        img[my + 1, mx + 1:mx + 4] = MARK_L
        img[my + 1:my + 4, mx + 1] = MARK_L
    return img


def tiles_of(img):
    out = []
    for ty in range(H):
        for tx in range(W):
            out.append(img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].copy())
    return out


def reduce(img):
    """Unique tiles, then merge the least used ones into their closest neighbour until the budget fits."""
    rgb = np.array(PAL, float)
    ts = tiles_of(img)
    uniq, use, idx = [], [], []
    seen = {}
    for t in ts:
        k = t.tobytes()
        if k not in seen:
            seen[k] = len(uniq); uniq.append(t); use.append(0)
        use[seen[k]] += 1; idx.append(seen[k])
    print('unique tiles', len(uniq))
    alive = set(range(len(uniq)))
    remap = list(range(len(uniq)))
    col = [rgb[u].reshape(-1, 3) for u in uniq]
    while len(alive) > LIMIT:
        v = min(alive, key=lambda i: use[i])
        best = min((i for i in alive if i != v), key=lambda i: np.abs(col[i] - col[v]).sum())
        alive.discard(v); use[best] += use[v]
        for j in range(len(remap)):
            if remap[j] == v: remap[j] = best
    order = sorted(alive)
    # tile 0 must be the plain sea tile used outside the painting
    pos = {o: i for i, o in enumerate(order)}
    return [uniq[o] for o in order], [pos[remap[i]] for i in idx]


def write_png(tiles, path):
    n = len(tiles)
    cols = 16
    rows = (n + cols - 1) // cols
    a = np.zeros((rows * 8, cols * 8), np.uint8)
    for i, t in enumerate(tiles):
        a[(i // cols) * 8:(i // cols) * 8 + 8, (i % cols) * 8:(i % cols) * 8 + 8] = t + BASE
    im = Image.fromarray(a, 'P')
    pal = [0] * 768
    for i, c in enumerate(PAL):
        pal[(BASE + i) * 3:(BASE + i) * 3 + 3] = c
    im.putpalette(pal)
    im.save(path)


def write_pal(path, n=48):
    cols = PAL + [(0, 0, 0)] * (n - len(PAL))
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))


def write_maps(tiles, tmap):
    write_png(tiles, 'graphics/pokenav/region_map/map.png')
    write_png(tiles, 'graphics/pokedex/region_map.png')
    write_pal('graphics/pokenav/region_map/map.pal')
    write_pal('graphics/pokedex/region_map.pal')
    sea = tmap[(H - 1) * W]                         # bottom-left corner: open sea
    aff = bytearray([sea]) * (64 * 64)
    for ty in range(H):
        for tx in range(W):
            aff[ty * 64 + tx] = tmap[ty * W + tx]
    open('graphics/pokenav/region_map/map.bin', 'wb').write(bytes(aff))
    txt = bytearray()
    for ty in range(32):
        for tx in range(32):
            v = tmap[ty * W + tx] if ty < H and tx < W else sea
            txt += v.to_bytes(2, 'little')
    open('graphics/pokedex/region_map.bin', 'wb').write(bytes(txt))
    n = len(tiles)
    p = 'src/region_map.c'; s = open(p).read()
    s = re.sub(r'(map\.png", "\.8bpp\.smol", "-num_tiles )\d+', r'\g<1>%d' % n, s, count=1)
    s = re.sub(r'(pokedex/region_map\.png", "\.8bpp\.smol", "-num_tiles )\d+', r'\g<1>%d' % n, s, count=1)
    open(p, 'w').write(s)


def write_layout():
    grid = [['MAPSEC_NONE'] * GW for _ in range(GH)]
    for sec, x, y, w, h in LAYOUT:
        for j in range(h):
            for i in range(w):
                if 0 <= y + j < GH and 0 <= x + i < GW:
                    grid[y + j][x + i] = 'MAPSEC_' + sec
    out = ['// Ashen Requiem: CINDERHALL (tools/ashen/gen_region_map.py)',
           'static const mapsec_u8_t sRegionMap_MapSectionLayout[MAP_HEIGHT][MAP_WIDTH] = {']
    out += ['    {' + ', '.join(r) + '},' for r in grid]
    out.append('};')
    open('src/data/region_map/region_map_layout.h', 'w').write('\n'.join(out) + '\n')
    p = 'src/data/region_map/region_map_sections.json'; j = json.load(open(p))
    first = {}
    for sec, x, y, w, h in LAYOUT:
        first.setdefault('MAPSEC_' + sec, (x, y, w, h))
    for e in j['map_sections']:
        if e['id'] in first:
            x, y, w, h = first[e['id']]
            e.update({'x': x, 'y': y, 'width': w, 'height': h})
    open(p, 'w').write(json.dumps(j, indent=2) + '\n')


def write_fly():
    p = 'src/region_map.c'; s = open(p).read()
    # fly destinations: ours instead of Hoenn's
    m = re.search(r'static const struct FlyLocation sFlyLocations\[\] =\n\{\n(.*?)\n\};', s, re.S)
    body = m.group(1)
    blocks = re.findall(r'    \{\n        \.regionMapType = (\w+),\n.*?\n    \},?', body, re.S)
    keep = [b for b in re.findall(r'(    \{\n        \.regionMapType = \w+,\n.*?\n    \},?)', body, re.S)
            if 'REGION_MAP_HOENN' not in b]
    ours = ['    {\n        .regionMapType = REGION_MAP_HOENN,\n        .mapsec = MAPSEC_%s,\n        .flag = %s,\n    },'
            % (t, FLY[t][2]) for t in TOWNS]
    new = '    // Ashen Requiem: our towns (tools/ashen/gen_region_map.py)\n' + '\n'.join(ours) + '\n' + \
          '\n'.join(k.rstrip(',') + ',' for k in keep)
    s = s[:m.start(1)] + new.rstrip(',') + s[m.end(1):]
    # map section types
    s = re.sub(r'    // Ashen Requiem: town flags \(gen_region_map\.py\)\n(    case MAPSEC_\w+:\n        return FlagGet\(\w+\) \? MAPSECTYPE_CITY_CANFLY : MAPSECTYPE_CITY_CANTFLY;\n)+', '', s)
    cases = '    // Ashen Requiem: town flags (gen_region_map.py)\n' + ''.join(
        '    case MAPSEC_%s:\n        return FlagGet(%s) ? MAPSECTYPE_CITY_CANFLY : MAPSECTYPE_CITY_CANTFLY;\n' % (t, FLY[t][2]) for t in TOWNS)
    a = '    case MAPSEC_LITTLEROOT_TOWN:\n        return FlagGet(FLAG_VISITED_LITTLEROOT_TOWN)'
    assert s.count(a) == 1
    s = s.replace(a, cases + a)
    # heal locations for the fly warp
    s = re.sub(r'    // Ashen Requiem: fly targets \(gen_region_map\.py\)\n(    \[MAPSEC_\w+\] = \{.*\},\n)+', '', s)
    rows = '    // Ashen Requiem: fly targets (gen_region_map.py)\n' + ''.join(
        '    [MAPSEC_%s] = {MAP_GROUP(%s), MAP_NUM(%s), %s},\n' % (t, FLY[t][0], FLY[t][0], FLY[t][1]) for t in TOWNS)
    a = '    [MAPSEC_LITTLEROOT_TOWN] = {MAP_GROUP(MAP_LITTLEROOT_TOWN)'
    assert s.count(a) == 1
    s = s.replace(a, rows + a)
    open(p, 'w').write(s)
    # the visited flags, set on map load (and from the story, for saves made before this)
    tbl = ''.join('    {MAPSEC_%s, %s, %d},\n' % (t, FLY[t][2], FLY[t][3]) for t in TOWNS)
    open('src/data/ashen_visited_towns.h', 'w').write(
        '// Ashen Requiem: town -> FLAG_VISITED_* reused as its fly flag, story value it counts as visited from.\n'
        '// Written by tools/ashen/gen_region_map.py.\n'
        'static const struct { u16 mapsec; u16 flag; u8 story; } sAshenVisitedTowns[] = {\n' + tbl + '};\n')


if __name__ == '__main__':
    img = paint()
    Image.fromarray(np.array(PAL, np.uint8)[img]).resize((W * 8 * 3, H * 8 * 3), Image.NEAREST).save(
        '/tmp/claude-0/s/638899214794/scratchpad/rmap/cinderhall.png' if __import__('os').path.isdir(
            '/tmp/claude-0/s/638899214794/scratchpad/rmap') else 'cinderhall_preview.png')
    tiles, tmap = reduce(img)
    print('tiles after merge', len(tiles))
    write_maps(tiles, tmap)
    write_layout()
    write_fly()
    print('ok')
