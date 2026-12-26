#!/usr/bin/env python3
"""Ashen Requiem: the COVENANT's grey robes from the owner's AI-generator drafts (round 4, Dec 2026).

The map sprites (ashen_robe.png, ashen_robe_rank.png, ashen_robe.pal) are hand-drawn in robe_walkers.py (round 6),
which this script calls. drafts/battle_snapped.png = four battle pictures (acolyte, kindler, acolyte F, bearded kindler; the owner kept the
bottom row), already snapped
from the generator's JPEG to one pixel per art pixel (grid ~7.06 px; see snap() in the round-4 notes).

Writes the map sprites (through robe_walkers.write) and graphics/trainers/front_pics/ashen_cov_{acolyte,acolyte_f,
kindler,kindler_f}.png. The male acolyte and MAGDA's kindler come from drafts/acolyte_m_full.png and
kindler_f_full.png (round 5, see full_draft). `--preview out.png` writes a preview instead. Then run gen_covenant_robes.py.
"""
import os, sys
from collections import Counter
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
TRANS = (115, 197, 164)


def palette_of(pixels, k, thresh):
    c = Counter(pixels)
    seeds = []
    for col, _ in c.most_common():
        if all(sum((a - b) ** 2 for a, b in zip(col, s)) > thresh ** 2 for s in seeds):
            seeds.append(col)
        if len(seeds) == k:
            break
    P = [list(map(float, s)) for s in seeds]
    items = list(c.items())
    for _ in range(20):
        acc = [[0.0, 0.0, 0.0, 0.0] for _ in P]
        for col, w in items:
            i = nearest(col, P)
            for j in range(3):
                acc[i][j] += col[j] * w
            acc[i][3] += w
        for i, a in enumerate(acc):
            if a[3]:
                P[i] = [a[j] / a[3] for j in range(3)]
    return [tuple(int(round(v)) for v in p) for p in P]


def nearest(col, P):
    return min(range(len(P)), key=lambda i: sum((a - b) ** 2 for a, b in zip(col, P[i])))


def is_bg(p, limit):
    return min(p[:3]) > limit


def outside(src, box, limit):
    """light pixels joined to the box's edge = background (eye whites inside the figure stay)"""
    y0, y1, x0, x1 = box
    seen = set()
    stack = [(x, y) for x in range(x0, x1) for y in (y0, y1 - 1)] + [(x, y) for y in range(y0, y1) for x in (x0, x1 - 1)]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen or not (x0 <= x < x1 and y0 <= y < y1) or not is_bg(src.getpixel((x, y)), limit):
            continue
        seen.add((x, y))
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return seen


# ---------------------------------------------------------------- battle pictures
QUAD = {'acolyte': (2, 66, 0, 56), 'kindler_f': (2, 66, 56, 119), 'acolyte_f': (66, 129, 0, 56), 'kindler': (66, 129, 56, 119)}


def battle(name):
    src = Image.open(os.path.join(HERE, 'drafts/battle_snapped.png')).convert('RGB')
    y0, y1, x0, x1 = QUAD[name]
    bg = outside(src, QUAD[name], 225)
    pts = [(x, y) for y in range(y0, y1) for x in range(x0, x1) if (x, y) not in bg]
    bx0 = min(x for x, _ in pts); bx1 = max(x for x, _ in pts)
    by0 = min(y for _, y in pts); by1 = max(y for _, y in pts)
    w, h = bx1 - bx0 + 1, by1 - by0 + 1
    assert w <= 64 and h <= 64, (name, w, h)
    ox, oy = (64 - w) // 2, 63 - h
    px = [src.getpixel(p) for p in pts]
    P = palette_of(px, 15, 18)
    im = Image.new('P', (64, 64), 0)
    pal = [TRANS] + P
    im.putpalette([v for c in pal for v in c] + [0] * 3 * (16 - len(pal)))
    for (x, y), c in zip(pts, px):
        im.putpixel((ox + x - bx0, oy + y - by0), nearest(c, P) + 1)
    return im


# Round 5: the male acolyte and the female kindler (MAGDA) from the owner's second set of drafts, 512x512 pictures of
# about twice the detail a 64x64 picture holds. Cut at the WAIST (top half of the figure; the owner picked this over a
# knee cut with hand-redrawn faces, so the faces stay his), shrunk by taking the most common draft colour in each cell
# (dark outline colours win from 30% of a cell, so lines stay unbroken) and outlined. name -> (draft, fraction, height).
FULL = {'acolyte': ('drafts/acolyte_m_full.png', 0.5, 62), 'kindler_f': ('drafts/kindler_f_full.png', 0.5, 54)}


def full_draft(name, darkbias=0.3):
    path, frac, H = FULL[name]
    src = Image.open(os.path.join(HERE, path)).convert('RGB')
    W0, H0 = src.size
    bg = outside(src, (0, H0, 0, W0), 225)
    fig = [(x, y) for y in range(H0) for x in range(W0) if (x, y) not in bg]
    y0 = min(y for _, y in fig); y1 = max(y for _, y in fig) + 1
    y1 = y0 + int((y1 - y0) * frac)
    fig = [(x, y) for x, y in fig if y < y1]
    x0 = min(x for x, _ in fig); x1 = max(x for x, _ in fig) + 1
    figset = set(fig)
    pal = [c for c, _ in Counter(src.getpixel(p) for p in fig).most_common(15)]
    lum = sorted(range(len(pal)), key=lambda i: sum(pal[i]))
    dark = set(lum[:2])
    cache = {}
    def idx(p):
        c = src.getpixel(p)
        if c not in cache:
            cache[c] = nearest(c, pal)
        return cache[c]
    s = (y1 - y0) / H
    W = int(round((x1 - x0) / s))
    res = [[-1] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            cell = [(cx, cy) for cy in range(int(y0 + y * s), int(y0 + (y + 1) * s))
                    for cx in range(int(x0 + x * s), int(x0 + (x + 1) * s))]
            inside = [p for p in cell if p in figset]
            if len(inside) < 0.45 * len(cell):
                continue
            c = Counter(idx(p) for p in inside)
            dk = sum(v for k, v in c.items() if k in dark)
            res[y][x] = max((k for k in c if k in dark), key=lambda k: c[k]) if dk >= darkbias * len(inside) \
                else c.most_common(1)[0][0]
    im = Image.new('RGB', (64, 64), TRANS)
    oy, ox = 64 - H, (64 - W) // 2
    for y in range(H):
        for x in range(W):
            if res[y][x] < 0:
                continue
            edge = any(y + dy < H and not (0 <= y + dy < H and 0 <= x + dx < W and res[y + dy][x + dx] >= 0)
                       for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            im.putpixel((ox + x, oy + y), pal[lum[0]] if edge else pal[res[y][x]])
    for y in range(40, 64):          # the drafts' white glints on the robes' folds (below the faces)
        for x in range(1, 64):
            if min(im.getpixel((x, y))) > 235:
                im.putpixel((x, y), im.getpixel((x - 1, y)))
    used = sorted({im.getpixel((x, y)) for y in range(64) for x in range(64)} - {TRANS})
    assert len(used) <= 15, (name, len(used))
    out = Image.new('P', (64, 64), 0)
    out.putpalette([v for c in [TRANS] + used for v in c] + [0] * 3 * (15 - len(used)))
    for y in range(64):
        for x in range(64):
            c = im.getpixel((x, y))
            out.putpixel((x, y), 0 if c == TRANS else used.index(c) + 1)
    return out


def main():
    import robe_walkers                      # the map sprites are hand-drawn there (round 6)
    pv = '--preview' in sys.argv
    a, b = robe_walkers.sheet(robe_walkers.PLAIN), robe_walkers.sheet(robe_walkers.RANK)
    pics = {k: battle(k) for k in QUAD}
    # the owner kept the first grid's bottom row (acolyte F, bearded kindler); the other two come from his second drafts
    for k in FULL:
        pics[k] = full_draft(k)
    if pv:
        outp = sys.argv[sys.argv.index('--preview') + 1]
        S = 6
        prev = Image.new('RGB', (max(a.width * S, 64 * 4 * S + 30), 64 * S * 2 + 64 * S + 20), (60, 60, 60))
        prev.paste(a.convert('RGB').resize((a.width * S, 32 * S), 0), (0, 0))
        prev.paste(b.convert('RGB').resize((b.width * S, 32 * S), 0), (0, 32 * S + 10))
        for i, k in enumerate(['acolyte', 'acolyte_f', 'kindler_f', 'kindler']):
            prev.paste(pics[k].convert('RGB').resize((64 * S, 64 * S), 0), (i * (64 * S + 10), 64 * S + 20))
        prev.save(outp)
        return
    robe_walkers.write(ROOT)
    for k, im in pics.items():
        im.save(os.path.join(ROOT, 'graphics/trainers/front_pics/ashen_cov_%s.png' % k))
    print('wrote the robe sheets and', len(pics), 'battle pictures')


if __name__ == '__main__':
    main()
