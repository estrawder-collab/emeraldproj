"""gen_window_lights.py: windows that light up at night in our towns.

How: expansion's day/night system blends every palette colour with bit 15 set (a '.pla' file next to the '.pal')
towards a warm light instead of darkening it, and a secondary palette q (6-12) can have a night version in palette
file (q + 9) % 16 (Tileset.swapPalettes), which is never loaded otherwise. Glass shares colour indices with water,
sky and trims, so the glass can't be lit in its own palette. Instead every window metatile of a town gets a copy:
its picture unchanged, plus an overlay layer that repaints only the glass pixels in palette q, using free entries of
q that hold the same colours by day. Those entries are light colours and turn amber in q's night palette.

The copy is COVERED (bottom + middle layer), so nothing of it is drawn over the player's head. A quadrant whose
second layer already holds art keeps its glass unlit.

Re-runnable: the cells it changed are stored in tools/ashen/window_lights.json and put back before each run.
Run after the town generators and art tools (gen_roof_colors, gen_house_weather...), before gen_seam_tiles.
    python3 tools/ashen/gen_window_lights.py [--preview DIR] [--only LAYOUT_A,LAYOUT_B]
--only redoes just those towns (and their tilesets) and leaves every other town's windows, lamps and state as they
are: a full run re-plans every town's lamps, which moves some of them.
"""
import colorsys, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout, _ts_dir
from tsedit import TilesetEditor, layouts_json, OutOfSlots
from gen_ruins import ingame_layouts, extra_metatiles

STATE = 'tools/ashen/window_lights.json'
COVERED = 1

# layout -> settings. glass(rgb) says which colours of a window metatile are glass; 'skip' = metatiles that look
# like windows but aren't (doors, signs, water); 'only' = restrict to these metatiles.
def sky_glass(rgb, smin=0.15, vmin=0.55):
    r, g, b = [v / 255 for v in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return 0.50 <= h <= 0.70 and s >= smin and v >= vmin

CLINIC = (0x41, 0x61)          # the clinic's and the mart's big front windows (General)
GYM = (0x1c1, 0x1c2, 0x1c3, 0x1c4, 0x1cd)   # the gym building's window bands (General): pale blue walls
STRICT = lambda c: sky_glass(c, 0.35, 0.55)   # their pale blue wall shades aren't glass
HOUSE = lambda c: sky_glass(c, 0.15, 0.55)
TOWNS = {
    # the HARBOR MASTER's office: only its two portholes (268/2bd left, 26d/269 right) and only their saturated blue;
    # its pale grey-blue wall panels are the house-window colours, so HOUSE lit the walls and the diamond band (Dec 2026)
    'LAYOUT_SALTGATE_DOCKS': dict(normal_ok=True, only=(0x13, 0x27c, 0x2d1, 0x268, 0x2bd, 0x26d, 0x269),
                                  strict=(0x268, 0x2bd, 0x26d, 0x269)),
    # (the wrecked cars 250-256 stay dark)
    'LAYOUT_RUSTLINE': dict(only=(0x226, 0x228, 0x229, 0x277, 0x279, 0x27a, 0x20c, 0x20d, 0x20e, 0x210, 0x211),
                            glass=lambda c: c in ((40, 56, 96), (136, 184, 224))),
    'LAYOUT_GARDENSHADE': dict(only=(0x38b, 0x393, 0x394, 0x3a0, 0x3a1)),
    'LAYOUT_THE_KILN': dict(only=(0x0b, 0x13, 0x1c1, 0x1c2, 0x1c3, 0x1cd)),
    'LAYOUT_LANTERNROW': dict(only=(0x29e, 0x2a6)),
    'LAYOUT_BRINEWORKS': dict(only=(0x1c1, 0x1c2, 0x1c3, 0x1cd, 0x23a, 0x242)),
    'LAYOUT_OLD_QUARTER': dict(only=(0x0b, 0x13, 0x1c1, 0x1c2, 0x1c3, 0x1c4, 0x1cd, 0x20b, 0x21c)),
    'LAYOUT_SKYWAY': dict(only=(0x1c1, 0x1c2, 0x1c3, 0x1c4, 0x1cd)),
    # Halcyon Spire (gTileset_Lilycove): room made by tools/ashen/dedupe_tiles.py; the tower grids first
    'LAYOUT_HALCYON_SPIRE': dict(normal_ok=True, lamps_first=True, only=(0x236, 0x235, 0x237, 0x266, 0x2ed, 0x2ee, 0x265, 0x267, 0x25d, 0x24a,
                                 0x2fb, 0x24d, 0x255, 0x2d6, 0x2d7, 0x307),   # + the plaza house windows, the tower top, the lobby
                                 glass=lambda c: c in ((172, 189, 246), (205, 213, 238), (115, 189, 246), (98, 172, 238))),
}


def glass_of(lid, m):
    if m in CLINIC or m in GYM or m in TOWNS[lid].get('strict', ()):
        return STRICT
    return TOWNS[lid].get('glass', HOUSE)


MIN_GLASS = 6   # glass pixels a metatile needs to count as a window


def night(rgb):
    """Amber of the same brightness band: bright panes glow pale gold, dark panes a deep orange."""
    r, g, b = rgb
    v = (r * 3 + g * 6 + b) / 10 / 255
    lo, hi = (176, 96, 40), (255, 222, 132)
    t = min(1.0, max(0.0, (v - 0.2) / 0.7))
    return tuple(int(lo[i] + (hi[i] - lo[i]) * t) for i in range(3))


def read_pal(path):
    v = open(path).read().split()[3:]
    return [tuple(int(x) for x in v[j * 3:j * 3 + 3]) for j in range(16)]


def write_pal(path, cols):
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))


def used_indices(ed, sec, q):
    """Colour indices of palette q used by any tile of any metatile an in-game layout of this tileset shows."""
    lj = layouts_json()
    used = {0}
    seen = set()
    for lid in ingame_layouts():
        if lj[lid]['secondary_tileset'] != sec:
            continue
        L = Layout(lid)
        mids = {v & 0x3FF for v in L.a} | set(extra_metatiles(lid))
        for m in mids - seen:
            seen.add(m)
            try:
                ent = ed.meta(m)
            except IndexError:
                continue
            for e in ent:
                if e >> 12 == q:
                    for row in ed.tile(e):
                        used.update(row)
    return used


# ---------------------------------------------------------------- street lamps
LAMPS_PER_TOWN = 6
LAMP_GAP = 7            # tiles between lamps
# 16x16 pictures: '.' clear, 'd' dark iron, 'm' iron highlight, 'g' lantern glass (a light colour)
LAMP_HEAD = [
    '................',
    '................',
    '.......dd.......',
    '.....dddddd.....',
    '....dmmmmmmd....',
    '.....dggggd.....',
    '.....dggggd.....',
    '.....dggggd.....',
    '.....dggggd.....',
    '.....dggggd.....',
    '....dddddddd....',
    '......dmmd......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
]
LAMP_POST = [
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '.......md.......',
    '......dmmd......',
    '.......md.......',
    '.......md.......',
    '......dmdd......',
    '.....dmmddd.....',
    '.....dddddd.....',
    '................',
]
IRON_DARK, IRON_MID, LAMP_GLASS = (40, 36, 40), (96, 88, 88), (232, 208, 136)


def map_of_layout(lid):
    import glob
    for f in glob.glob('data/maps/*/map.json'):
        j = json.load(open(f))
        if j.get('layout') == lid and j.get('name', '').find('_') != 0:
            return j
    return None


def lamp_spots(lid, ed):
    """Cells for lamp posts: open ground beside the town's walking routes, never on one, never cutting anything off."""
    from collections import deque
    L = Layout(lid)
    mp = map_of_layout(lid)
    W, H = L.W, L.H
    def walk(x, y):
        v = L.raw(x, y)
        return (v >> 10) & 3 == 0 and v >> 12 != 1
    busy = set()
    for o in mp.get('object_events', []):
        busy.add((o['x'], o['y']))
    ents = []
    for w in mp.get('warp_events', []):
        busy.add((w['x'], w['y']))
        ents.append((w['x'], w['y']))
    for e in mp.get('coord_events', []) + mp.get('bg_events', []):
        busy.add((e['x'], e['y']))
    for c in mp.get('connections') or []:
        d = c['direction']
        cells = [(x, 0) for x in range(W)] if d == 'up' else [(x, H - 1) for x in range(W)] if d == 'down' else \
            [(0, y) for y in range(H)] if d == 'left' else [(W - 1, y) for y in range(H)]
        ents += [cl for cl in cells if walk(*cl)]
    def bfs(src, blocked=frozenset()):
        prev = {src: None}
        dq = deque([src])
        while dq:
            x, y = dq.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                if 0 <= n[0] < W and 0 <= n[1] < H and n not in prev and n not in blocked and walk(*n):
                    prev[n] = (x, y)
                    dq.append(n)
        return prev
    # walking routes: shortest paths between every pair of entrances (warps and a sample of edge cells)
    sample = ents[::3] if len(ents) > 40 else ents
    route = set()
    for a in sample:
        if not walk(*a) and a not in busy:
            continue
        prev = bfs(a)
        for b in sample:
            n = b
            while n in prev and n is not None:
                route.add(n)
                n = prev[n]
    base = bfs(ents[0]) if ents else {}
    def plain(m):
        if ed.attr(m) & 0xFF not in (0, 7):
            return False                 # tall grass, water, doors... (plain ground and short grass are fine)
        pix1, _ = ed.layer_pixels(m, 1)
        return (ed.attr(m) >> 12) in (0, 1) and not any(c for r in pix1 for c in r)
    cands = []
    for y in range(1, H):
        for x in range(W):
            b, h = (x, y), (x, y - 1)
            if b in route or b in busy or h in busy or not walk(x, y) or b not in base:
                continue
            if any(abs(x - bx) + abs(y - by) <= 2 for bx, by in busy):
                continue
            if not any(n in route for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
                continue
            if not plain(L.raw(x, y) & 0x3FF) or not plain(L.raw(x, y - 1) & 0x3FF):
                continue
            cands.append(b)
    chosen = []
    while cands and len(chosen) < LAMPS_PER_TOWN:
        def score(c):
            return min([abs(c[0] - a) + abs(c[1] - b) for a, b in chosen] or [99])
        cands.sort(key=score, reverse=True)
        c = cands.pop(0)
        if score(c) < LAMP_GAP:
            break
        if len(bfs(ents[0], frozenset(chosen + [c]))) != len(base) - len(chosen) - 1:
            continue                     # it would cut something off
        chosen.append(c)
    return chosen


def map_const(lid):
    import glob
    for f in glob.glob('data/maps/*/map.json'):
        j = json.load(open(f))
        if j.get('layout') == lid:
            return j['id']
    raise KeyError(lid)


def lamp_pixels(pic, idx):
    return [[idx.get(ch, 0) for ch in row] for row in pic]


def main():
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    lj = layouts_json()
    only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else set(TOWNS)
    only_ts = {lj[lid]['secondary_tileset'] for lid in only}
    only |= {lid for lid in TOWNS if lj[lid]['secondary_tileset'] in only_ts}   # towns sharing a tileset go together
    # 1. put every cell back
    for lid, cells in state.get('cells', {}).items():
        if lid not in only:
            continue
        L = Layout(lid)
        for k, v in cells.items():
            x, y = map(int, k.split(','))
            L.set_raw(x, y, v)
        L.save()
    by_ts = {}
    for lid in TOWNS:
        if lid not in only:
            continue
        by_ts.setdefault(lj[lid]['secondary_tileset'], []).append(lid)
    new_state = {'cells': {k: v for k, v in state.get('cells', {}).items() if k not in only},
                 'palettes': {k: v for k, v in state.get('palettes', {}).items() if k not in only_ts}}
    headers = open('src/data/tilesets/headers.h').read()
    report = []
    lamp_table = []
    for sec, lids in by_ts.items():
        prim = lj[lids[0]]['primary_tileset']
        ed = TilesetEditor(prim, sec)
        pdir = os.path.join(_ts_dir(sec), 'palettes')
        # undo last run's palette entries (the metatiles that used them are gone from the layouts now)
        old = state.get('palettes', {}).get(sec)
        if old:
            q = old['q']
            day = read_pal(os.path.join(pdir, '%02d.pal' % q))
            for i, rgb in old.get('orig', {}).items():
                day[int(i)] = tuple(rgb)
            write_pal(os.path.join(pdir, '%02d.pal' % q), day)
            for p in ('%02d.pla' % q,):
                if os.path.exists(os.path.join(pdir, p)):
                    os.remove(os.path.join(pdir, p))
            ed = TilesetEditor(prim, sec)
        # windows of these towns
        wins = {}
        for lid in lids:
            present = {v & 0x3FF for v in Layout(lid).a}
            for m in tuple(TOWNS[lid]['only']) + CLINIC:
                if m in present and m not in wins:
                    wins[m] = lid
        # glass colours, and the palette with room for them
        def quads(m):
            """Per quadrant: layer-0 pixels + palette, layer-1 pixels + palette, and the visible (palette, index) grid."""
            pix0, pals0 = ed.layer_pixels(m, 0)
            pix1, pals1 = ed.layer_pixels(m, 1)
            out = []
            for qd in range(4):
                oy, ox = (qd // 2) * 8, (qd % 2) * 8
                p0 = [[pix0[oy + y][ox + x] for x in range(8)] for y in range(8)]
                p1 = [[pix1[oy + y][ox + x] for x in range(8)] for y in range(8)]
                vis = [[(pals1[qd], p1[y][x]) if p1[y][x] else (pals0[qd], p0[y][x]) for x in range(8)] for y in range(8)]
                out.append((p0, pals0[qd], p1, pals1[qd], vis))
            return out
        glass_rgb = []
        for m, lid in wins.items():
            g = glass_of(lid, m)
            for qv in quads(m):
                for r in qv[4]:
                    for pal, c in r:
                        if c and g(ed.rgb(pal, c)) and ed.rgb(pal, c) not in glass_rgb:
                            glass_rgb.append(ed.rgb(pal, c))
        best = None
        for q in range(6, 13):
            free = [i for i in range(1, 16) if i not in used_indices(ed, sec, q)]
            if best is None or len(free) > len(best[1]):
                best = (q, free)
        q, free = best
        # street lamps need iron (dark, mid) and a glass entry; iron reuses a close colour already in q when there is one
        qpal = read_pal(os.path.join(pdir, '%02d.pal' % q))
        qused = [i for i in range(1, 16) if i not in free]
        def near(c):
            best_i = min(qused, key=lambda i: sum((a - b) ** 2 for a, b in zip(qpal[i], c)), default=None)
            if best_i is not None and sum((a - b) ** 2 for a, b in zip(qpal[best_i], c)) < 40 ** 2:
                return best_i
            return None
        iron_reuse = {'d': near(IRON_DARK), 'm': near(IRON_MID)}
        lamp_need = 1 + sum(1 for v in iron_reuse.values() if v is None)
        # fold glass colours into as many shades as there are free entries (leaving the lamps theirs when glass would
        # otherwise take every one)
        glass_rgb.sort(key=lambda c: sum(c))
        room = len(free)
        if len(free) - len(glass_rgb) < lamp_need and len(free) - lamp_need >= 1:
            room = len(free) - lamp_need
        if len(glass_rgb) > room:
            k = room
            buckets = [glass_rgb[i * len(glass_rgb) // k:(i + 1) * len(glass_rgb) // k] for i in range(k)]
        else:
            buckets = [[c] for c in glass_rgb]
        slot_of = {}
        for i, b in enumerate(buckets):
            for c in b:
                slot_of[c] = free[i]
        day = read_pal(os.path.join(pdir, '%02d.pal' % q))
        orig = {}
        for i, b in enumerate(buckets):
            orig[free[i]] = day[free[i]]
            day[free[i]] = b[len(b) // 2]
        nightpal = list(day)
        for i, b in enumerate(buckets):
            nightpal[free[i]] = night(day[free[i]])
        # new metatiles
        spare = free[len(buckets):]        # for the colours of a merged bottom layer (not lights)
        # street lamps: their entries and tiles. A town with lamps_first takes them before the windows (the Spire's
        # tileset is nearly full); the others after, from what the windows leave.
        def reserve_lamps(pool):
            pool = list(pool)
            if len(pool) < lamp_need:
                return None, None
            di = iron_reuse['d'] if iron_reuse['d'] is not None else pool.pop()
            mi = iron_reuse['m'] if iron_reuse['m'] is not None else pool.pop()
            gi = pool.pop()
            idx = {'d': di, 'm': mi, 'g': gi}
            try:
                return (di, mi, gi, ed.put_layer(lamp_pixels(LAMP_HEAD, idx), [q] * 4),
                        ed.put_layer(lamp_pixels(LAMP_POST, idx), [q] * 4)), pool
            except OutOfSlots:
                report.append('%s: no tile slots for lamps' % sec)
                return None, None
        lamps_first = any(TOWNS[l].get('lamps_first') for l in lids)
        lamp_pre = None
        if lamps_first:
            lamp_pre, rest = reserve_lamps(spare)
            if lamp_pre:
                spare = rest
        plain = {}                          # rgb -> spare entry
        swap, skipped = {}, []
        count = {}
        for lid in lids:
            for v in Layout(lid).a:
                count[v & 0x3FF] = count.get(v & 0x3FF, 0) + 1
        for m, lid in sorted(wins.items(), key=lambda kv: (-count.get(kv[0], 0), kv[0])):
            ent = list(ed.meta(m))
            attr = ed.attr(m)
            ltype = attr >> 12
            qs = quads(m)
            has_top = any(c for qv in qs for r in qv[2] for c in r)
            keep_normal = ltype == 0 and has_top and TOWNS[lid].get('normal_ok')
            if ltype == 2 or (ltype == 0 and has_top and not keep_normal):
                continue          # split, or art drawn over the player: leave it alone (towers high above the
                                  # street may keep their top layer: 'normal_ok')
            g = glass_of(lid, m)
            new, lit = list(ent), 0
            plan = []
            for qd, (p0, pal0, p1, pal1, vis) in enumerate(qs):
                glass = [[slot_of.get(ed.rgb(pal, c)) if c and g(ed.rgb(pal, c)) else None for pal, c in r] for r in vis]
                n = sum(1 for r in glass for v in r if v)
                n1 = sum(1 for r in p1 for c in r if c)
                if n == 0:
                    continue
                over = [[v or 0 for v in r] for r in glass]
                if n1 == 0:
                    plan.append((qd, 'over', None, over))
                elif n1 == 64:
                    plan.append((qd, 'down', None, over))
                else:
                    # layer 1 is partly see-through: glass and the bottom layer's colours go into one q tile below,
                    # layer 1 loses its glass pixels
                    need = {ed.rgb(pal0, p0[y][x]) for y in range(8) for x in range(8) if p0[y][x] and not p1[y][x]
                            and glass[y][x] is None}
                    missing = [c for c in need if c not in plain]
                    if len(missing) > len(spare) - len(plain):
                        continue
                    for c in missing:
                        plain[c] = spare[len(plain)]
                    base = [[glass[y][x] or (plain[ed.rgb(pal0, p0[y][x])] if p0[y][x] and not p1[y][x] else 0)
                             for x in range(8)] for y in range(8)]
                    topcut = [[0 if glass[y][x] else p1[y][x] for x in range(8)] for y in range(8)]
                    plan.append((qd, 'merge', base, topcut))
                lit += n
            if os.environ.get('WL_DEBUG') and lid in os.environ['WL_DEBUG']:
                print('  dbg', lid, hex(m), 'lit', lit, 'plan', [(a, b) for a, b, _, _ in plan], 'spare', spare, 'plain', len(plain), 'free', free)
            if lit < 4:
                continue
            try:
                for qd, how, base, px in plan:
                    if how == 'over':
                        new[4 + qd] = ed.put_tile(q, px)
                    elif how == 'down':
                        new[qd] = ent[4 + qd]
                        new[4 + qd] = ed.put_tile(q, px)
                    else:
                        new[qd] = ed.put_tile(q, base)
                        new[4 + qd] = ed.put_tile(qs[qd][3], px)
                swap[m] = ed.new_metatile(new, attr if keep_normal else (attr & 0x0FFF) | (COVERED << 12))
            except OutOfSlots:
                skipped.append(m)
        for c, i in plain.items():
            orig[i] = day[i]
            day[i] = c
            nightpal[i] = c
        # street lamps: three more entries of q (iron x2, glass = a light)
        lamp_cells = {}
        if not lamps_first:
            lamp_pre, _ = reserve_lamps(spare[len(plain):])
        if lamp_pre:
            di, mi, gi, head, post = lamp_pre
            for i, c in ((di, IRON_DARK), (mi, IRON_MID), (gi, LAMP_GLASS)):
                if i in qused:
                    continue                 # an existing colour, kept as it is
                orig[i] = day[i]
                day[i] = c
                nightpal[i] = c
            nightpal[gi] = (255, 214, 120)
            lights = [free[i] for i in range(len(buckets))] + [gi]
            for lid in lids:
                L = Layout(lid)
                for (x, y) in lamp_spots(lid, ed):
                    try:
                        hm, bm = L.raw(x, y - 1) & 0x3FF, L.raw(x, y) & 0x3FF
                        he, be = list(ed.meta(hm)), list(ed.meta(bm))
                        # head over the player (NORMAL: layer 1 on top), post below him (COVERED)
                        if ed.attr(hm) >> 12 == 1:
                            hnew = ed.new_metatile(he[:4] + head, ed.attr(hm) & 0x0FFF)   # was COVERED: L0 stays, L1 top
                        else:
                            hnew = ed.new_metatile(he[:4] + head, ed.attr(hm))
                        bnew = ed.new_metatile(be[:4] + post, (ed.attr(bm) & 0x0FFF) | (COVERED << 12))
                    except OutOfSlots:
                        break
                    lamp_cells.setdefault(lid, []).append((x, y, hnew, bnew))
        else:
            lights = [free[i] for i in range(len(buckets))]
        if not swap and not lamp_cells:
            report.append('%s: no window could be lit' % sec)
            continue
        ed.save()
        write_pal(os.path.join(pdir, '%02d.pal' % q), day)
        write_pal(os.path.join(pdir, '%02d.pal' % ((q + 9) % 16)), nightpal)
        open(os.path.join(pdir, '%02d.pla' % q), 'w').write(
            '# lit window glass (gen_window_lights.py)\n' + ''.join('%d\n' % i for i in lights))
        new_state['palettes'][sec] = {'q': q, 'orig': {str(k): v for k, v in orig.items()}}
        # swapPalettes in the tileset header
        label = sec
        mpat = re.compile(r'(const struct Tileset %s =\n\{\n)(.*?)(\n\};)' % re.escape(label), re.S)
        mm = mpat.search(headers)
        body = re.sub(r'\n    \.swapPalettes = [^\n]*', '', mm.group(2))
        body += '\n    .swapPalettes = 1 << %d, // lit windows (gen_window_lights.py)' % (q - 6)
        headers = headers[:mm.start(2)] + body + headers[mm.end(2):]
        # layouts
        for lid in lids:
            L = Layout(lid)
            cells = {}
            for y in range(L.H):
                for x in range(L.W):
                    v = L.raw(x, y)
                    if (v & 0x3FF) in swap:
                        cells['%d,%d' % (x, y)] = v
                        L.set_raw(x, y, (v & ~0x3FF) | swap[v & 0x3FF])
            for (x, y, hnew, bnew) in lamp_cells.get(lid, []):
                for cx, cy, m, solid in ((x, y - 1, hnew, False), (x, y, bnew, True)):
                    v = L.raw(cx, cy)
                    cells.setdefault('%d,%d' % (cx, cy), v)
                    v = (v & ~0x3FF) | m
                    if solid:
                        v = (v & ~0xC00) | 0x400
                    L.set_raw(cx, cy, v)
                lamp_table.append((lid, x, y - 1))
            L.save()
            new_state['cells'][lid] = cells
            report.append('%s: %d lamps' % (lid, len(lamp_cells.get(lid, []))))
            report.append('%s: %d window metatiles, %d cells, palette %d entries %s, %d skipped (no tile slots)'
                          % (lid, sum(1 for m in swap if wins[m] == lid), len(cells), q, free[:len(buckets)],
                             sum(1 for m in skipped if wins[m] == lid)))
        if preview:
            from PIL import Image, ImageDraw
            ms = sorted(swap)
            img = Image.new('RGB', (len(ms) * 36 + 4, 88), (30, 30, 30))
            dr = ImageDraw.Draw(img)
            for k, m in enumerate(ms):
                dr.text((4 + k * 36, 76), '%x' % m, fill=(255, 255, 0))
            for k, m in enumerate(ms):
                for row, mid in ((0, m), (1, swap[m])):
                    t = Image.new('RGB', (16, 16))
                    for layer in (0, 1):
                        pix, pals = ed.layer_pixels(mid, layer)
                        for y in range(16):
                            for x in range(16):
                                c = pix[y][x]
                                if c:
                                    p = pals[(y // 8) * 2 + x // 8]
                                    rgb = nightpal[c] if (row == 1 and p == q) else ed.rgb(p, c)
                                    t.putpixel((x, y), rgb)
                    img.paste(t.resize((32, 32)), (4 + k * 36, 4 + row * 36))
            img.save(os.path.join(preview, 'win_%s.png' % sec))
    open('src/data/tilesets/headers.h', 'w').write(headers)
    # the lamp heads, for the night light sprites (AshenSpawnPorchLights, event_object_movement.c)
    lines = ['// Generated by tools/ashen/gen_window_lights.py: street lamp heads (map, x, y) that glow at night.',
             'static const struct AshenLamp sAshenLamps[] =', '{']
    kept = {}   # other towns' lamps, as the last run placed them
    if os.path.exists('src/data/ashen_lamps.h'):
        for mc, x, y in re.findall(r'\{MAP_NUM\((MAP_\w+)\), (\d+), (\d+)\}', open('src/data/ashen_lamps.h').read()):
            kept.setdefault(mc, []).append((int(x), int(y)))
    for lid in TOWNS:
        mc = map_const(lid)
        if lid in only:
            pts = [(x, y) for l2, x, y in lamp_table if l2 == lid]
        else:
            pts = kept.get(mc, [])
        for x, y in pts:
            lines.append('    {MAP_NUM(%s), %d, %d},' % (mc, x, y))
    lines += ['};', '']
    open('src/data/ashen_lamps.h', 'w').write('\n'.join(lines))
    json.dump(new_state, open(STATE, 'w'), indent=1, sort_keys=True)
    print('\n'.join(report))


if __name__ == '__main__':
    main()
