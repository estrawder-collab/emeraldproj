"""check_edges.py — sweep every map connection for seams a player would trip on:
  WALL    a walkable edge cell faces a solid neighbour cell that is DRAWN as walkable ground from this side (after the
          border substitution), i.e. an invisible wall;
  ELEV    both cells walkable but the elevations don't let you cross (and neither is 0/15);
  ROAD    a road/path cell at the edge faces a neighbour cell that isn't road (the road just stops at the seam).
Prints map, direction, edge cell, neighbour cell. Run from the repo root after gen_border_subst."""
import json, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, 'tools/ashen')
from mapedit import _ts_dir
from gen_ruins import ingame_layouts
from reach import reachable

LJ = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
SRC = open('include/constants/metatile_behaviors.h').read()
NAMES = re.findall(r'^\s*(MB_\w+),', SRC, re.M)
_a = {}
def attrs(ts):
    if ts not in _a:
        r = open(_ts_dir(ts) + '/metatile_attributes.bin', 'rb').read(); _a[ts] = struct.unpack('<%dH' % (len(r) // 2), r)
    return _a[ts]
def grid(lid):
    L = LJ[lid]; W, H = L['width'], L['height']
    a = struct.unpack('<%dH' % (W * H), open(L['blockdata_filepath'], 'rb').read()[:W * H * 2])
    return W, H, a
def beh(lid, m):
    L = LJ[lid]; pa, sa = attrs(L['primary_tileset']), attrs(L['secondary_tileset'])
    at = (pa[m] if m < 512 else (sa[m - 512] if m - 512 < len(sa) else 0)) & 0xFF
    return NAMES[at] if at < len(NAMES) else ''

# border substitution tables: (cur secondary, nbr secondary) -> {nbr id: shown id}
SUBST = {}
h = open('src/data/ashen_border_subst.h').read()
for name, body in re.findall(r'static const u16 (sBorder_\w+)\[\]\[2\] = \{(.*?)\};', h, re.S):
    SUBST[name] = {int(a): int(b) for a, b in re.findall(r'\{(\d+), (\d+)\}', body)}
TAB = {}
for cs, ns, name in re.findall(r'\{&(gTileset_\w+), &(gTileset_\w+), (sBorder_\w+),', h):
    TAB[(cs, ns)] = SUBST[name]

ROADS = set(range(256, 275)) | set(range(280, 299))   # General primary: pale road 256-274, sand path 280-298 (decimal)

def walk_stats(lid):
    """metatile -> share of its cells that are walkable, in this layout"""
    W, H, a = grid(lid); c = defaultdict(Counter)
    for v in a: c[v & 0x3FF][(v >> 10) & 3 == 0] += 1
    return {m: k[True] / (k[True] + k[False]) for m, k in c.items()}

groups = json.load(open('data/maps/map_groups.json'))
name_of = {}
for g in groups['group_order']:
    for m in groups[g]:
        name_of[json.load(open('data/maps/%s/map.json' % m))['id']] = m
ing = ingame_layouts()
found = 0
for m in groups['gMapGroup_AshenRequiem']:
    j = json.load(open('data/maps/%s/map.json' % m)); A = j['layout']
    if A not in ing: continue
    W, H, a = grid(A); ws = walk_stats(A)
    # only cells a player can stand on: reachable from the map's warps
    starts = [(w['x'], w['y']) for w in j.get('warp_events') or []]
    R = reachable(A, starts) if starts else None
    for c in j.get('connections') or []:
        d = c['direction']
        if d not in ('up', 'down', 'left', 'right') or c['map'] not in name_of: continue
        nb = json.load(open('data/maps/%s/map.json' % name_of[c['map']])); B = nb['layout']
        BW, BH, b = grid(B); off = c['offset']
        tab = TAB.get((LJ[A]['secondary_tileset'], LJ[B]['secondary_tileset']), {})
        same = LJ[A]['secondary_tileset'] == LJ[B]['secondary_tileset']
        if d in ('up', 'down'):
            pairs = [((x, 0 if d == 'up' else H - 1), (x - off, BH - 1 if d == 'up' else 0)) for x in range(W)]
        else:
            pairs = [((0 if d == 'left' else W - 1, y), (BW - 1 if d == 'left' else 0, y - off)) for y in range(H)]
        for (ax, ay), (bx, by) in pairs:
            if not (0 <= bx < BW and 0 <= by < BH): continue
            va, vb = a[ay * W + ax], b[by * BW + bx]
            ma, mb = va & 0x3FF, vb & 0x3FF
            wa, wb = (va >> 10) & 3 == 0, (vb >> 10) & 3 == 0
            ea, eb = va >> 12, vb >> 12
            if not wa or ea == 1: continue
            if R is not None and (ax, ay) not in R: continue
            if 'JUMP' in beh(A, ma): continue
            shown = mb if (same or mb < 512) else tab.get(mb, mb)
            if not wb:
                if 'JUMP' in beh(B, mb): continue
                if ws.get(shown, 0) > 0.8 and 'WATER' not in beh(A, shown):
                    print('%-16s %-5s WALL  edge %s -> %s (%s %03x shown as %03x)' % (m, d, (ax, ay), (bx, by), c['map'], mb, shown)); found += 1
            elif eb != 1 and ea not in (0, 15) and eb not in (0, 15) and ea != eb:
                print('%-16s %-5s ELEV  edge %s z%d -> %s z%d' % (m, d, (ax, ay), ea, (bx, by), eb)); found += 1
            if ma in ROADS and mb not in ROADS and (not wb or (vb >> 12) == 1):
                print('%-16s %-5s ROAD  edge %s %03x -> %s %03x' % (m, d, (ax, ay), ma, (bx, by), mb)); found += 1
print(found, 'finding(s)')
