#!/usr/bin/env python3
"""GYM STATUES: the League statue in each gym's entrance hall (a grey globe on a plinth with the League emblem) becomes
a CINDERHALL brazier: an iron bowl with an ember flame on the same plinth, and a blank engraved plaque where the emblem
was. Drawn per gym in that gym tileset's own colours (nearest palette entry), as NEW metatiles (tsedit, free slots only),
and the layouts' statue cells point at them. Re-runnable: each run starts from the vanilla statue metatiles (STATUES lists
them; a layout cell already pointing at an earlier run's copy is mapped back through tools/ashen/gym_statues.json).

    python3 tools/ashen/gen_gym_statues.py [--preview out.png]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from mapedit import Layout
from tsedit import TilesetEditor, layouts_json
from gen_ruins import nearest

# layout -> (top metatile, bottom metatile) of the vanilla statue
STATUES = {
    'LAYOUT_BRINEWORKS_GYM':   (0x21e, 0x226),
    'LAYOUT_GARDENSHADE_GYM':  (0x227, 0x22f),
    'LAYOUT_LANTERNROW_GYM':   (0x204, 0x20c),
    'LAYOUT_OLD_QUARTER_GYM':  (0x21f, 0x227),
    'LAYOUT_RUSTLINE_GYM':     (0x216, 0x21e),
    'LAYOUT_SKYWAY_GYM':       (0x240, 0x248),
    'LAYOUT_THE_KILN_GYM_1F':  (0x215, 0x21f),
}
STATE = 'tools/ashen/gym_statues.json'

IRON, IRON_HI, EMBER, EMBER_DK, CORE = (44, 38, 38), (104, 92, 86), (230, 112, 40), (170, 60, 30), (252, 214, 96)
FLAME = [  # rows 1-8 of the top metatile, x 0-15: '.' keep/clear, 'e' ember, 'd' dark ember, 'c' core
    '.......e........',
    '......ee...e....',
    '....e.edc.ee....',
    '....eedcceed....',
    '...eedccccdee...',
    '...edccccccde...',
    '...edcccccccde..',
    '...eddcccccdde..',
]


def visible(ed, mid):
    b, bp = ed.layer_pixels(mid, 0)
    t, tp = ed.layer_pixels(mid, 1)
    out = [[None] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            q = (y // 8) * 2 + x // 8
            out[y][x] = (tp[q], t[y][x]) if t[y][x] else (bp[q], b[y][x])
    return out


def draw(ed, top, bot, floor_mid):
    """RGB 16x32 of the new statue, plus the palette chosen per quadrant (from the original's visible pixels)."""
    vis = visible(ed, top) + visible(ed, bot)
    rgb = [[ed.rgb(p, c) for (p, c) in row] for row in vis]
    fl = visible(ed, floor_mid)
    flrgb = [[ed.rgb(p, c) for (p, c) in row] for row in fl]
    for y in range(32):                 # the statue's own floor-coloured edge pixels: let the real floor show
        for x in range(16):
            if rgb[y][x] == flrgb[y % 16][x]:
                rgb[y][x] = None
    # globe -> brazier: clear the globe's upper half to the floor colour, then flame, then the bowl
    for y in range(0, 9):
        for x in range(1, 15):
            if (x - 7.5) ** 2 + (y - 8.5) ** 2 <= 7.6 ** 2:
                rgb[y][x] = None        # floor shows through
    for y, row in enumerate(FLAME):
        for x, ch in enumerate(row):
            if ch != '.':
                rgb[y + 1][x] = {'e': EMBER, 'd': EMBER_DK, 'c': CORE}[ch]
    for y in range(9, 14):
        w = 6 if y < 12 else 5 - (y - 12)
        for x in range(8 - w, 8 + w):
            rgb[y][x] = IRON_HI if y == 9 else IRON
    # emblem -> plain plaque with three engraved lines
    plinth = rgb[16 + 6][3]
    groove = tuple(int(c * 0.62) for c in plinth)
    for y in range(16 + 3, 16 + 11):
        for x in range(4, 12):
            rgb[y][x] = plinth
    for y in (16 + 5, 16 + 7, 16 + 9):
        for x in range(5, 11):
            rgb[y][x] = groove
    pals = []
    for half in (0, 1):
        for q in range(4):
            oy, ox = half * 16 + (q // 2) * 8, (q % 2) * 8
            from collections import Counter
            pals.append(Counter(vis[oy + y][ox + x][0] for y in range(8) for x in range(8)).most_common(1)[0][0])
    return rgb, pals


def best_pals(ed, rgb16, pals4):
    """Per quadrant: the palette (any of the 13 the map can use) that draws it with the least error; the original
    palette wins ties, so plain stone keeps its colours and the flame finds an ember palette if there is one."""
    out = []
    for q in range(4):
        oy, ox = (q // 2) * 8, (q % 2) * 8
        px = [rgb16[oy + y][ox + x] for y in range(8) for x in range(8) if rgb16[oy + y][ox + x] is not None]
        def err(pi):
            pal = ed.pals[pi]
            return sum(min(sum((a - b) ** 2 for a, b in zip(c, pal[i])) for i in range(1, 16)) for c in px)
        best = min(range(13), key=lambda pi: (err(pi) * (0.97 if pi == pals4[q] else 1.0), pi))
        out.append(best)
    return out


def quantize(ed, rgb16, pals4):
    pix = [[0] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            q = (y // 8) * 2 + x // 8
            pix[y][x] = 0 if rgb16[y][x] is None else nearest(ed.pals[pals4[q]], rgb16[y][x])
    return pix


def main():
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    lj = layouts_json()
    previews = []
    for lid, (top, bot) in STATUES.items():
        L = Layout(lid)
        back = {v: int(k) for k, v in state.get(lid, {}).items()}       # new id -> vanilla id
        for i, v in enumerate(L.a):
            m = v & 0x3FF
            if m in back:
                L.a[i] = (v & ~0x3FF) | back[m]
        L.save()
        meta = lj[lid]
        ed = TilesetEditor(meta['primary_tileset'], meta['secondary_tileset'])
        sx, sy = next((i % L.W, i // L.W) for i, v in enumerate(L.a) if (v & 0x3FF) == bot)
        floor_mid = L.get(sx, sy + 1)[0]
        rgb, pals = draw(ed, top, bot, floor_mid)
        new = {}
        for half, mid in enumerate((top, bot)):
            rows = rgb[half * 16:(half + 1) * 16]
            p4 = best_pals(ed, rows, pals[half * 4:(half + 1) * 4])
            pix = quantize(ed, rows, p4)
            entries = list(ed.meta(floor_mid)[:4]) + ed.put_layer(pix, p4)
            attr = ed.attr(mid) & ~0xF000       # layer type 0 (normal: bottom + top), behaviour kept
            new[mid] = ed.new_metatile(entries, attr)
        ed.save()
        L = Layout(lid)
        n = 0
        for i, v in enumerate(L.a):
            if (v & 0x3FF) in new:
                L.a[i] = (v & ~0x3FF) | new[v & 0x3FF]; n += 1
        L.save()
        state[lid] = {str(k): v for k, v in new.items()}
        previews.append(Image.new('RGB', (16, 32)))
        for y in range(32):
            for x in range(16):
                previews[-1].putpixel((x, y), rgb[y][x] or (255, 0, 255))
        print(lid, 'statue cells', n, '->', ['%03x' % v for v in new.values()])
    json.dump(state, open(STATE, 'w'), indent=1)
    if '--preview' in sys.argv:
        o = Image.new('RGB', (20 * len(previews), 32), (30, 30, 30))
        for i, p in enumerate(previews):
            o.paste(p, (i * 20, 0))
        o.resize((o.width * 6, o.height * 6), Image.NEAREST).save(sys.argv[sys.argv.index('--preview') + 1])


if __name__ == '__main__':
    main()
