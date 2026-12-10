"""Blast scars on the reused vanilla maps (run from repo root after gen_ruins.py and gen_boards.py; edits tilesets IN
PLACE, so re-run only from a clean checkout of the files it touches, together with those two).

Each map gets a few burn zones. Inside a zone: trees and bushes are charred (foliage recoloured to dead browns and
greys), the ground is scorched (darker, burn spots, ash flecks), and on open ground there are craters (2x2, solid),
rubble piles (solid) and loose debris (walkable). Nothing solid goes near an event, on a trainer's sight line, or
anywhere that would cut off a cell the player could reach before (reach.py).

    python3 tools/ashen/gen_scars.py [--preview DIR]
"""
import json, math, random, re, sys
from collections import Counter

sys.path.insert(0, 'tools/ashen')
from mapedit import Layout
from tsedit import TilesetEditor, OutOfSlots, layouts_json
from gen_ruins import ingame_layouts, nearest, lum, shade, darkest
from reach import reachable

# map: severity (zones per area and how hard they burn)
MAPS = {
    'WitheredWalk': 0.8, 'Gardenshade': 0.8, 'Glassfields': 0.9, 'OldHighway': 0.8, 'Lanternrow': 0.8,
    'FloodgateRoad': 0.7, 'Brineworks': 0.45, 'HollowRoad': 0.7, 'HollowWood': 0.6, 'OldQuarter': 0.55,
    'PylonWalk': 0.9, 'Skyway': 0.6, 'SpireRoad': 0.9, 'TheKiln': 0.6, 'TheCore': 0.6, 'OldRailBridge': 0.2,
}
TINTED = set(MAPS) - {'OldRailBridge'}
GROUND_MB = ('MB_NORMAL', 'MB_TALL_GRASS', 'MB_SHORT_GRASS', 'MB_SAND')
CRATER_MB = ('MB_NORMAL', 'MB_SHORT_GRASS', 'MB_SAND')   # craters and rubble only on plain ground, not tall grass


def mb_table():
    names = re.findall(r'^\s+(MB_\w+)', open('include/constants/metatile_behaviors.h').read(), re.M)
    return {n: i for i, n in enumerate(names)}


def is_green(rgb):
    r, g, b = rgb
    return g > r + 12 and g > b + 12


def char_target(rgb):
    l = lum(rgb)
    return (l * 0.55 + 10, l * 0.48 + 8, l * 0.42 + 6)


def vnoise(rnd, n=4):
    g = [[rnd.random() for _ in range(n + 1)] for _ in range(n + 1)]

    def f(x, y):   # x, y in 0..16
        fx, fy = x / 16 * n, y / 16 * n
        ix, iy = min(int(fx), n - 1), min(int(fy), n - 1)
        tx, ty = fx - ix, fy - iy
        a = g[iy][ix] * (1 - tx) + g[iy][ix + 1] * tx
        b = g[iy + 1][ix] * (1 - tx) + g[iy + 1][ix + 1] * tx
        return a * (1 - ty) + b * ty
    return f


class Painter:
    """Edits the visible 16xN pixels of one or more metatiles of a tileset, keeping each pixel in its own palette."""

    def __init__(self, ed):
        self.ed = ed

    def load(self, mid):
        layers = []
        for layer in (0, 1):
            pix, pals = self.ed.layer_pixels(mid, layer)
            layers.append([pix, pals])
        return layers

    @staticmethod
    def top_of(layers, x, y):
        q = (y // 8) * 2 + x // 8
        if layers[1][0][y][x]:
            return 1, layers[1][1][q]
        return 0, layers[0][1][q]

    def pal_rgb(self, pal, ci):
        return self.ed.pals[pal][ci]


def connection_starts(m, L):
    groups = json.load(open('data/maps/map_groups.json'))
    name_of = {}
    for g in groups['group_order']:
        for n in groups[g]:
            name_of[json.load(open(f'data/maps/{n}/map.json'))['id']] = n
    out = []
    for c in json.load(open(f'data/maps/{m}/map.json')).get('connections') or []:
        n = name_of.get(c['map'])
        if not n or c['direction'] not in ('up', 'down', 'left', 'right'):
            continue
        N = Layout(json.load(open(f'data/maps/{n}/map.json'))['layout'])
        off, d = c['offset'], c['direction']
        for i in range(max(L.W, L.H)):
            if d in ('up', 'down'):
                x, nx = i, i - off
                if not (0 <= x < L.W and 0 <= nx < N.W):
                    continue
                y, ny = (0, N.H - 1) if d == 'up' else (L.H - 1, 0)
            else:
                y, ny = i, i - off
                if not (0 <= y < L.H and 0 <= ny < N.H):
                    continue
                x, nx = (0, N.W - 1) if d == 'left' else (L.W - 1, 0)
            if N.get(nx, ny)[1] == 0:
                out.append((x, y))
    return out


def main():
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    MB = mb_table()
    ground_mbs = {MB[n] for n in GROUND_MB}
    crater_mbs = {MB[n] for n in CRATER_MB}
    lj = layouts_json()
    ingame = ingame_layouts()

    by_ts = {}
    for m in MAPS:
        lid = json.load(open(f'data/maps/{m}/map.json'))['layout']
        by_ts.setdefault((lj[lid]['primary_tileset'], lj[lid]['secondary_tileset']), []).append(m)

    for (prim, sec), maps in sorted(by_ts.items()):
        ed = TilesetEditor(prim, sec, ingame)
        P = Painter(ed)
        grass_cols = set()
        for y in range(16):
            for x in range(16):
                pix, pals = ed.layer_pixels(0x001, 0)
                grass_cols.add((pals[(y // 8) * 2 + x // 8], pix[y][x]))
        cache = {}
        stats = Counter()
        burnt_cache = {}
        NK = 3 if len(ed.free_tiles) >= 150 else 2      # designs per scorch level
        RESERVE = 40

        def burnt_map(pal):
            """Green colour index -> charred colour index, keeping the greens' light-to-dark order."""
            if pal not in burnt_cache:
                cols = ed.pals[pal]
                greens = sorted((i for i in range(1, 16) if is_green(cols[i])), key=lambda i: lum(cols[i]))
                cands = [i for i in range(1, 16) if not is_green(cols[i]) and max(cols[i]) - min(cols[i]) < 80
                         and 25 <= lum(cols[i]) <= 175]
                mp = {}
                for r, gi in enumerate(greens):
                    t = 38 + (r / max(1, len(greens) - 1)) * 118
                    if cands:
                        mp[gi] = min(cands, key=lambda i: abs(lum(cols[i]) - t) + 0.25 * (max(cols[i]) - min(cols[i])))
                burnt_cache[pal] = mp
            return burnt_cache[pal]

        def variant(mid, kind, level, k):
            """Metatile id of a scarred copy of mid, or mid itself when out of slots."""
            key = (mid, kind, level, k)
            if key in cache:
                return cache[key]
            if k and len(ed.free_tiles) < RESERVE:     # keep room for craters and rubble
                cache[key] = variant(mid, kind, level, 0) if kind != 'debris' else mid
                return cache[key]
            rnd = random.Random('%s|%d|%s|%d|%d' % (sec, -1 if kind == 'debris' else mid, kind, level, k))
            layers = P.load(mid)
            changed = False

            def setpix(layer, x, y, ci):
                nonlocal changed
                if layers[layer][0][y][x] != ci:
                    layers[layer][0][y][x] = ci
                    changed = True

            def shade_at(x, y, f):
                lay, pal = Painter.top_of(layers, x, y)
                ci = layers[lay][0][y][x]
                if ci:
                    setpix(lay, x, y, shade(ed.pals[pal], ci, f))

            def scorch_at(x, y, f):
                lay, pal = Painter.top_of(layers, x, y)
                ci = layers[lay][0][y][x]
                if ci:
                    # a near-neutral dark of this palette (soot), never a saturated red or brown: those read as bugs
                    t = lum(ed.pals[pal][ci]) * f
                    cols = ed.pals[pal]
                    best = min(range(1, 16), key=lambda i: abs(lum(cols[i]) - t) + 1.6 * (max(cols[i]) - min(cols[i])))
                    setpix(lay, x, y, best)

            if kind == 'tree':
                for lay in (0, 1):
                    pix, pals = layers[lay]
                    for y in range(16):
                        for x in range(16):
                            ci = pix[y][x]
                            if not ci:
                                continue
                            pal = pals[(y // 8) * 2 + x // 8]
                            rgb = ed.pals[pal][ci]
                            if (pal, ci) in grass_cols and lay == 0:
                                continue
                            if is_green(rgb):
                                nc = burnt_map(pal).get(ci, ci)
                                if rnd.random() < 0.06:
                                    nc = shade(ed.pals[pal], nc, 0.6)
                                setpix(lay, x, y, nc)
                            elif lum(rgb) < 150:
                                setpix(lay, x, y, shade(ed.pals[pal], ci, 0.75))     # scorched trunk
            elif kind == 'ground':
                spots = rnd.randrange(2, 4) if level == 1 else rnd.randrange(3, 5)
                for _ in range(spots):
                    cx, cy = rnd.uniform(3, 12), rnd.uniform(3, 12)
                    r = rnd.uniform(2.4, 3.6) if level == 1 else rnd.uniform(3, 4.8)
                    for y in range(1, 15):
                        for x in range(1, 15):
                            d = math.hypot(x - cx, (y - cy) * 1.2) / r
                            if d < 1 and (d < 0.75 or rnd.random() < 0.6):
                                scorch_at(x, y, 0.45 if d < 0.5 else 0.68)
                for _ in range(rnd.randrange(3, 6) if level == 1 else rnd.randrange(5, 9)):
                    x, y = rnd.randrange(1, 15), rnd.randrange(1, 15)
                    lay, pal = Painter.top_of(layers, x, y)
                    if layers[lay][0][y][x]:
                        c = nearest(ed.pals[pal], (176, 170, 160))
                        if sum((a - b) ** 2 for a, b in zip(ed.pals[pal][c], (176, 170, 160))) < 45 ** 2:
                            setpix(lay, x, y, c)
                        else:
                            shade_at(x, y, 1.3)
                # burnt tall-grass blades
                for lay in (0, 1):
                    pix, pals = layers[lay]
                    for y in range(16):
                        for x in range(16):
                            ci = pix[y][x]
                            if ci and (pals[(y // 8) * 2 + x // 8], ci) not in grass_cols:
                                rgb = ed.pals[pals[(y // 8) * 2 + x // 8]][ci]
                                if is_green(rgb) and rnd.random() < (0.5 if level == 1 else 0.9):
                                    setpix(lay, x, y, burnt_map(pals[(y // 8) * 2 + x // 8]).get(ci, ci))
            elif kind == 'debris':
                pal_g, gidx = stone_pal
                for _ in range(rnd.randrange(2, 5)):
                    x, y = rnd.randrange(2, 13), rnd.randrange(3, 13)
                    w = rnd.choice((1, 2, 2, 3))
                    for dx in range(w):
                        if layers[1][0][y][x + dx] == 0:
                            layers[1][0][y][x + dx] = gidx['M']
                            layers[1][0][y + 1][x + dx] = gidx['O']
                            changed = True
                    layers[1][1] = [pal_g] * 4
            if not changed:
                cache[key] = mid
                return mid
            a = ed.attr(mid)
            try:
                if kind == 'debris':
                    if any(v for row in P.load(mid)[1][0] for v in row):
                        cache[key] = mid      # already has a top layer: leave it
                        return mid
                    ents = list(ed.meta(mid)[:4]) + ed.put_layer(layers[1][0], layers[1][1])
                    a = (a & 0x0FFF) | (1 << 12)
                else:
                    ents = ed.put_layer_like(mid, 0, layers[0][0], layers[0][1]) + ed.put_layer_like(mid, 1, layers[1][0], layers[1][1])
                nm = ed.new_metatile(ents, a)
            except OutOfSlots:
                stats['out of slots'] += 1
                nm = variant(mid, kind, level, 0) if k else mid     # fall back to the first design
            cache[key] = nm
            return nm

        # a palette with a clean grey ramp for stones
        best = None
        for p in range(13):
            pal = ed.pals[p]
            greys = sorted((i for i in range(1, 16) if max(pal[i]) - min(pal[i]) < 28), key=lambda i: lum(pal[i]))
            if len(greys) < 4:
                continue
            pick = lambda t: min(greys, key=lambda i: abs(lum(pal[i]) - t))
            idx = {'O': pick(50), 'D': pick(100), 'M': pick(140), 'L': pick(185)}
            err = sum(abs(lum(pal[idx[k]]) - t) for k, t in (('O', 50), ('D', 100), ('M', 140), ('L', 185)))
            if len(set(idx.values())) < 4:
                err += 300
            if best is None or err < best[0]:
                best = (err, p, idx)
        stone_pal = (best[1], best[2]) if best else (0, {'O': 7, 'D': 6, 'M': 5, 'L': 3})

        def stamp(mids, kind, rnd_key):
            """Crater (2x2, mids = 4 ground metatiles) or rubble (1x1): new metatiles, or None when out of slots."""
            rnd = random.Random(rnd_key)
            n = 2 if kind == 'crater' else 1
            canv = [P.load(m) for m in mids]

            def cell(x, y):
                return canv[(y // 16) * n + x // 16], x % 16, y % 16

            def shade_px(x, y, f):
                c, lx, ly = cell(x, y)
                lay, pal = Painter.top_of(c, lx, ly)
                ci = c[lay][0][ly][lx]
                if ci:
                    c[lay][0][ly][lx] = shade(ed.pals[pal], ci, f)

            def dark_px(x, y):
                c, lx, ly = cell(x, y)
                lay, pal = Painter.top_of(c, lx, ly)
                if c[lay][0][ly][lx]:
                    c[lay][0][ly][lx] = darkest(ed.pals[pal])

            S = 16 * n
            if kind == 'crater':
                cx, cy, rx, ry = 16 + rnd.uniform(-1, 1), 16.5, rnd.uniform(10.5, 11.5), rnd.uniform(7.5, 8.5)
                for y in range(S):
                    for x in range(S):
                        d = math.hypot((x - cx) / rx, (y - cy) / ry)
                        jit = rnd.uniform(-0.06, 0.06)
                        d += jit
                        if d < 0.5:
                            dark_px(x, y)
                        elif d < 0.78:
                            shade_px(x, y, 0.3 if y < cy else 0.55)
                        elif d < 1.0:
                            shade_px(x, y, 0.5 if y < cy else 1.25)
                        elif d < 1.18:
                            shade_px(x, y, 1.3 if y < cy else 0.7)
                        elif d < 1.42 and rnd.random() < (1.42 - d) * 1.4:
                            shade_px(x, y, 0.55)
            else:   # rubble: stones in the top layer, grey palette
                pal_g, g = stone_pal
                top = [[0] * 16 for _ in range(16)]
                stones = [(rnd.uniform(4, 12), rnd.uniform(6, 12), rnd.uniform(2.2, 3.8), rnd.uniform(1.8, 3))
                          for _ in range(rnd.randrange(4, 7))]
                stones.sort(key=lambda s: s[1])
                for (sx, sy, rx, ry) in stones:
                    for y in range(16):
                        for x in range(16):
                            d = math.hypot((x - sx) / rx, (y - sy) / ry)
                            if d < 1:
                                if d > 0.78:
                                    top[y][x] = g['O']
                                elif (x - sx) + (y - sy) < -0.8:
                                    top[y][x] = g['L']
                                elif (x - sx) + (y - sy) > 1.2:
                                    top[y][x] = g['D']
                                else:
                                    top[y][x] = g['M']
                for (sx, sy, rx, ry) in stones:       # shadow on the ground
                    for x in range(int(sx - rx) + 1, int(sx + rx) + 1):
                        y = int(sy + ry) + 1
                        if 0 <= x < 16 and 0 <= y < 16 and not top[y][x]:
                            top[y][x] = g['O']
                canv[0][1] = [top, [pal_g] * 4]
            out = []
            try:
                for i, m in enumerate(mids):
                    c = canv[i]
                    a = ed.attr(m)
                    if kind == 'rubble':
                        ents = ed.put_layer_like(m, 0, c[0][0], c[0][1]) + ed.put_layer_like(m, 1, c[1][0], c[1][1])
                        a = (a & 0x0F00) | (1 << 12)   # COVERED, normal
                    else:
                        ents = ed.put_layer_like(m, 0, c[0][0], c[0][1]) + ed.put_layer_like(m, 1, c[1][0], c[1][1])
                        a = (a & 0xF000)
                    out.append(ed.new_metatile(ents, a))
            except OutOfSlots:
                stats['out of slots'] += 1
                return None
            return out

        # craters only on the two most common plain grounds of this tileset (each crater design costs 16+ tiles)
        gcount = Counter()
        for m in maps:
            Lm = Layout(json.load(open(f'data/maps/{m}/map.json'))['layout'])
            for v in Lm.a:
                if (v >> 10) & 3 == 0 and (ed.attr(v & 0x3FF) & 0xFF) in crater_mbs:
                    gcount[v & 0x3FF] += 1
        crater_ground = {mid for mid, _ in gcount.most_common(2)}
        plans = []
        for m in maps:
            sev = MAPS[m]
            j = json.load(open(f'data/maps/{m}/map.json'))
            lid = j['layout']
            L = Layout(lid)
            rnd = random.Random('scars|' + m)
            freq = Counter(L.get(x, y)[0] for y in range(L.H) for x in range(L.W))

            def mb(mid):
                return ed.attr(mid) & 0xFF

            def green_frac(mid):
                ly = P.load(mid)
                tot = g = 0
                for y in range(16):
                    for x in range(16):
                        lay, pal = Painter.top_of(ly, x, y)
                        ci = ly[lay][0][y][x]
                        if ci:
                            tot += 1
                            if is_green(ed.pals[pal][ci]) and not (lay == 0 and (pal, ci) in grass_cols):
                                g += 1
                return g / max(1, tot)

            def paired(mid):
                """Not a flower bed: no patch of bright flower colours (burnt, those turn into brown squares)."""
                ly = P.load(mid)
                bright = 0
                for y in range(16):
                    for x in range(16):
                        lay, pal = Painter.top_of(ly, x, y)
                        ci = ly[lay][0][y][x]
                        if ci:
                            r, g, b = ed.pals[pal][ci]
                            if lum((r, g, b)) > 120 and (r > g + 40 or (r > 200 and g > 180 and b < 140)):
                                bright += 1
                return bright < 10

            klass = {}
            for mid, n in freq.items():
                b = mb(mid)
                ly = P.load(mid)
                top_px = [(x, y) for y in range(16) for x in range(16) if ly[1][0][y][x]]
                top_green = sum(1 for (x, y) in top_px
                                if is_green(ed.pals[ly[1][1][(y // 8) * 2 + x // 8]][ly[1][0][y][x]]))
                gf = green_frac(mid)
                cols = {L.get(x, y)[1] for y in range(L.H) for x in range(L.W) if L.get(x, y)[0] == mid}
                if b in ground_mbs and cols == {0} and n >= 6 and not top_px and gf < 0.3:
                    klass[mid] = 'ground'
                elif b in (MB['MB_NORMAL'], MB['MB_TALL_GRASS']) and paired(mid) and (
                        (cols == {1} and gf >= 0.3) or (len(top_px) >= 40 and top_green >= 0.3 * len(top_px))):
                    klass[mid] = 'tree'
            # events to keep clear of
            keep = set()
            ev = [(w['x'], w['y']) for w in j.get('warp_events') or []] + \
                 [(o['x'], o['y']) for o in j.get('object_events') or []] + \
                 [(b['x'], b['y']) for b in j.get('bg_events') or []] + \
                 [(c['x'], c['y']) for c in j.get('coord_events') or []]
            for (x, y) in ev:
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        keep.add((x + dx, y + dy))
            for o in j.get('object_events') or []:
                if o.get('trainer_type', 'TRAINER_TYPE_NONE') != 'TRAINER_TYPE_NONE':
                    r = int(str(o.get('trainer_sight_or_berry_tree_id', 0)) or 0) or 0
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        for k in range(1, max(r, 1) + 2):
                            keep.add((o['x'] + dx * k, o['y'] + dy * k))
            # where the player can really come in: edge cells facing a walkable cell of the connected map (every edge
            # cell used to count, so a pocket next to a tree line looked reachable and a crater could wall it off:
            # Gardenshade's lab and Floodgate Road were cut in two). Warps only for maps without connections.
            starts = connection_starts(m, L)
            if not starts:
                starts = [(x, y) for (x, y) in ev if 0 <= x < L.W and 0 <= y < L.H]
            starts = [(x, y) for (x, y) in starts if L.get(x, y)[1] == 0]
            base = reachable(lid, starts)
            blocked = set()

            def safe_to_block(cells):
                if any(c in keep or c in blocked for c in cells):
                    return False
                nb = blocked | set(cells)
                after = reachable(lid, [s for s in starts if s not in nb], blocked=nb)
                return after == base - nb

            def tree_unit(x, y):
                """The cells of the tree this cell belongs to (trees are ids b, b+1 over b+8, b+9)."""
                mid = L.get(x, y)[0]
                ax, ay = (x - 1, y) if mid % 2 and x > 0 and L.get(x - 1, y)[0] == mid - 1 else (x, y)
                b0 = L.get(ax, ay)[0]
                if ay > 0 and L.get(ax, ay - 1)[0] == b0 - 8 and klass.get(b0 - 8) == 'tree':
                    ay -= 1
                    b0 -= 8
                out = [(ax, ay)]
                for (dx, dy, dm) in ((1, 0, 1), (0, 1, 8), (1, 1, 9)):
                    cx, cy = ax + dx, ay + dy
                    if cx < L.W and cy < L.H and L.get(cx, cy)[0] == b0 + dm and klass.get(b0 + dm) == 'tree':
                        out.append((cx, cy))
                return out

            nz = max(1, round(sev * L.W * L.H / 160))
            changes, stamps = {}, []
            for zi in range(nz):
                for _ in range(40):
                    zx, zy = rnd.randrange(L.W), rnd.randrange(L.H)
                    if klass.get(L.get(zx, zy)[0]):
                        break
                R = rnd.uniform(3, 6) * (0.8 + 0.4 * sev)
                for y in range(max(0, int(zy - R * 1.3)), min(L.H, int(zy + R * 1.3) + 1)):
                    for x in range(max(0, int(zx - R * 1.3)), min(L.W, int(zx + R * 1.3) + 1)):
                        d = math.hypot(x - zx, (y - zy) * 1.1) / R + rnd.uniform(-0.15, 0.15)
                        mid = L.get(x, y)[0]
                        k = klass.get(mid)
                        if not k or d >= 1.15:
                            continue
                        if k == 'tree':
                            if (x, y) not in changes and rnd.random() < 1.2 - d * 0.6:
                                for c in tree_unit(x, y):
                                    changes[c] = ('tree', 1, 0)
                        else:
                            lvl = 2 if d < 0.55 else 1
                            if lvl == 1 and rnd.random() > (1.2 - d) * 1.1:
                                continue
                            prev = changes.get((x, y))
                            if not prev or prev[1] < lvl:
                                changes[(x, y)] = ('ground', lvl, rnd.randrange(NK))
                # crater near the centre
                for _ in range(1 + (R > 4.5) if rnd.random() < 0.6 + 0.4 * sev else 0):
                    for _ in range(40):
                        x, y = int(zx + rnd.uniform(-R * 0.8, R * 0.8)), int(zy + rnd.uniform(-R * 0.8, R * 0.8))
                        cells = [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
                        if not all(0 <= cx < L.W and 0 <= cy < L.H for cx, cy in cells):
                            continue
                        mids = [L.get(cx, cy)[0] for cx, cy in cells]
                        if len(set(mids)) != 1 or mids[0] not in crater_ground:
                            continue
                        if len({L.get(cx, cy)[2] for cx, cy in cells}) != 1:
                            continue
                        if not safe_to_block(cells):
                            continue
                        stamps.append(('crater', cells, mids, 'crater|%s|%s' % (sec, mids[0])))
                        blocked.update(cells)
                        break
                # rubble and debris
                for _ in range(rnd.randrange(2, 5)):
                    for _ in range(15):
                        x, y = int(zx + rnd.uniform(-R, R)), int(zy + rnd.uniform(-R, R))
                        if not (0 <= x < L.W and 0 <= y < L.H) or (x, y) in blocked:
                            continue
                        mid = L.get(x, y)[0]
                        if klass.get(mid) != 'ground' or mb(mid) not in crater_mbs:
                            continue
                        if not safe_to_block([(x, y)]):
                            continue
                        stamps.append(('rubble', [(x, y)], [mid], 'rubble|%s|%d' % (sec, rnd.randrange(2))))
                        blocked.add((x, y))
                        break
                for _ in range(rnd.randrange(2, 6)):
                    x, y = int(zx + rnd.uniform(-R, R)), int(zy + rnd.uniform(-R, R))
                    if not (0 <= x < L.W and 0 <= y < L.H) or (x, y) in blocked:
                        continue
                    mid = L.get(x, y)[0]
                    if klass.get(mid) == 'ground' and mb(mid) in crater_mbs and (x, y) not in keep:
                        changes[(x, y)] = ('debris', 0, rnd.randrange(3))
            for st in stamps:
                for c in st[1]:
                    changes.pop(c, None)
            plans.append((L, changes, stamps))
            stats['zones'] += nz

        # scorch and charred trees first (cheap, everywhere), then the stamps while slots last
        def apply_stamps(which):
            for L, changes, stamps in plans:
                for kind, cells, mids, key in stamps:
                    if kind != which:
                        continue
                    new = stamp(mids, kind, key)
                    for i, c in enumerate(cells):
                        _, col, elev = L.get(*c)
                        if new:
                            L.set(c[0], c[1], new[i], 1, elev)
                        else:
                            L.set(c[0], c[1], variant(mids[i], 'ground', 2, 0), col, elev)
                    stats[kind if new else kind + ' skipped'] += 1

        # rubble and craters first (a few shared designs), then charred trees and scorch while slots last
        apply_stamps('rubble')
        apply_stamps('crater')
        order = {'tree': 0, 'ground': 1, 'debris': 2}
        for L, changes, stamps in plans:
            for (x, y), (kind, a1, a2) in sorted(changes.items(), key=lambda kv: (order[kv[1][0]], kv[1][2], -kv[1][1], kv[0])):
                mid, col, elev = L.get(x, y)
                nm = variant(mid, kind, a1, a2)
                L.set(x, y, nm, col, elev)
                stats[kind] += nm != mid
        for L, changes, stamps in plans:
            L.save()
        ed.save()
        print('%s (%s): %s; %d tile slots left, %d metatile slots left'
              % (sec, ', '.join(maps), dict(stats), len(ed.free_tiles), len(ed.free_meta)))

    if preview:
        import os
        os.makedirs(preview, exist_ok=True)
        for m in MAPS:
            lid = json.load(open(f'data/maps/{m}/map.json'))['layout']
            Layout(lid).render(os.path.join(preview, m + '.png'), scale=1, tint='withered' if m in TINTED else None)


if __name__ == '__main__':
    main()
