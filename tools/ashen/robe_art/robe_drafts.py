#!/usr/bin/env python3
"""Ashen Requiem: the COVENANT's grey robes from the owner's AI-generator drafts (round 4, Dec 2026).

drafts/overworld_snapped.png = the 9-frame walking sheet (down, up, left, down steps, up steps, left steps), and
drafts/battle_snapped.png = four battle pictures (acolyte, kindler, acolyte F, bearded kindler; the owner kept the
bottom row), both already snapped
from the generator's JPEGs to one pixel per art pixel (grid ~7.06 px; see snap() in the round-4 notes).

Writes graphics/object_events/pics/people/ashen_robe.png (plain), ashen_robe_rank.png (derived here: charcoal robe,
ember hood rim, stole and hem), ashen_robe.pal, and graphics/trainers/front_pics/ashen_cov_{acolyte,acolyte_f,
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


# ---------------------------------------------------------------- overworld
STARTS = [5, 21, 37, 53, 69, 85, 101, 117, 133]   # left column of each 16-px frame in the snapped sheet
TOP, BOTTOM = 3, 25                                # rows the figures use; bottom row lands on frame row 31


def overworld():
    src = Image.open(os.path.join(HERE, 'drafts/overworld_snapped.png')).convert('RGB')
    W, H = src.size
    frames = []
    for s in STARTS:
        f = [[None] * 16 for _ in range(32)]
        for y in range(TOP, BOTTOM + 1):
            for x in range(16):
                sx = s + x
                if sx < W:
                    p = src.getpixel((sx, y))
                    if not is_bg(p, 215):
                        f[y + 31 - BOTTOM][x] = p
        frames.append(f)
    px = [p for f in frames for r in f for p in r if p]
    P = palette_of(px, 13, 28)
    idx = [[[None if p is None else nearest(p, P) for p in r] for r in f] for f in frames]
    # the generator's canvas cut the last frame's right column off: close it with the outline
    out = min(range(len(P)), key=lambda i: sum(P[i]))
    last = idx[8]
    for y in range(32):
        if last[y][14] is not None and last[y][14] != out and last[y][15] is None:
            last[y][15] = out
    return P, idx, out


def ranked(P, frames, out):
    """charcoal robe, ember rim round the face, ember stole and hem (the plain sheet's own shapes)"""
    greys = sorted([i for i, c in enumerate(P) if max(c) - min(c) < 16 and i != out], key=lambda i: -sum(P[i]))
    lum = {i: sum(P[i]) for i in greys}
    ember = max(range(len(P)), key=lambda i: P[i][0] - P[i][2])                 # the belt's orange
    skinish = {i for i, c in enumerate(P) if i not in greys and i != out and i != ember and c[0] > c[2] + 20}
    P = list(P)
    char = {}
    for g, col in zip(greys, [(98, 94, 104), (66, 62, 72), (46, 42, 52)]):
        P.append(col)
        char[g] = len(P) - 1
    res = []
    for k, f in enumerate(frames):
        g = [r[:] for r in f]
        face = {(x, y) for y in range(32) for x in range(16) if f[y][x] in skinish}
        border = {(x, y) for y in range(32) for x in range(16) if f[y][x] == out and
                  any((x + a, y + b) in face for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
        head_bottom = max((y for _, y in face), default=-1)
        rows = [y for y in range(32) if any(v is not None for v in f[y])]
        hem = max(rows) - 1
        for y in range(32):
            for x in range(16):
                v = f[y][x]
                if v not in char:
                    continue
                if y <= head_bottom + 1 and any((x + a, y + b) in border for a in (-1, 0, 1) for b in (-1, 0, 1)):
                    g[y][x] = ember
                elif y == hem:
                    g[y][x] = ember
                else:
                    g[y][x] = char[v]
        # stole down the front: two lines on front views, one on side views, from the shoulders to the hem
        body0 = head_bottom + 3
        cols = {0: (5, 10), 3: (5, 10), 4: (5, 10), 2: 'front', 7: 'front', 8: 'front'}.get(k, ())
        if head_bottom >= 0:
            for y in range(body0, hem):
                if cols == 'front':
                    xs = [x for x in range(16) if f[y][x] is not None and f[y][x] != out]
                    use = [min(xs) + 1] if xs else []
                else:
                    use = cols
                for x in use:
                    if f[y][x] in char:
                        g[y][x] = ember
        res.append(g)
    return P, res


def sheet(P, frames, path):
    im = Image.new('P', (16 * len(frames), 32))
    pal = [TRANS] + P
    im.putpalette([v for c in pal for v in c] + [0] * 3 * (16 - len(pal)))
    for k, f in enumerate(frames):
        for y in range(32):
            for x in range(16):
                im.putpixel((k * 16 + x, y), 0 if f[y][x] is None else f[y][x] + 1)
    if path:
        im.save(path)
    return im, pal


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
# about twice the detail a 64x64 picture holds. Cut at the knees like a Gen 3 leader picture (top 70% of the figure),
# shrunk by taking the most common draft colour in each cell (dark outline colours win from 30% of a cell, so lines
# stay unbroken), outlined, and the faces redrawn by hand (FACES: rows of letters over that output).
FULL = {'acolyte': 'drafts/acolyte_m_full.png', 'kindler_f': 'drafts/kindler_f_full.png'}
FACES = {
    'acolyte': ('ADEHKFC', [(18, 17, 16), (222, 158, 96), (252, 201, 141), (254, 254, 254), (77, 52, 31), (185, 97, 38),
                            (157, 157, 156)], {
        10: (27, '???C??????'), 11: (27, '??CCC?????'), 12: (27, 'EAAEEEEAAE'), 13: (27, 'EEEEEEEEEE'),
        14: (27, 'EAAAEEAAAE'), 15: (27, 'EHKAEEAKHE'), 16: (27, 'EEEEEEEEEE'), 17: (27, 'EEEEEDEEEE'),
        18: (27, 'EEEEEEEEEE'), 19: (27, 'EEEEFFEEEE'), 20: (31, 'E')}),
    'kindler_f': ('AFEJIKLBC', [(30, 29, 28), (252, 195, 132), (246, 189, 100), (234, 163, 96), (95, 45, 18),
                                (254, 254, 254), (197, 119, 67), (239, 97, 25), (249, 155, 12)], {
        12: (32, 'FFFFBBFF'), 13: (32, 'FFFBCCBF'), 14: (32, 'FFFFBBFF'), 15: (32, 'FFIIFFIIF'),
        16: (32, 'FAAAFFAAAJ'), 17: (32, 'FKIAFFAIKJ'), 18: (32, 'FFFFFFFFF'), 19: (32, 'FFFFFJFFF'),
        20: (32, 'FFFFFFFFF'), 21: (32, 'FFFFLLFFF')}),
}


def full_draft(name, frac=0.7, H=62, darkbias=0.3):
    src = Image.open(os.path.join(HERE, FULL[name])).convert('RGB')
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
    keys, cols, rows = FACES[name]
    for y, (fx, line) in rows.items():
        for i, ch in enumerate(line):
            if ch != '?':
                im.putpixel((fx + i, y), cols[keys.index(ch)])
    for y in range(26, 64):          # the drafts' white glints on the robes' folds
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
    P, plain, out = overworld()
    P2, rank = ranked(P, plain, out)
    pv = '--preview' in sys.argv
    a, pal = sheet(P2, plain, None if pv else os.path.join(ROOT, 'graphics/object_events/pics/people/ashen_robe.png'))
    b, _ = sheet(P2, rank, None if pv else os.path.join(ROOT, 'graphics/object_events/pics/people/ashen_robe_rank.png'))
    assert len(pal) <= 16, len(pal)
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
    with open(os.path.join(ROOT, 'graphics/object_events/palettes/ashen_robe.pal'), 'w') as f:
        cols = pal + [(0, 0, 0)] * (16 - len(pal))
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    for k, im in pics.items():
        im.save(os.path.join(ROOT, 'graphics/trainers/front_pics/ashen_cov_%s.png' % k))
    print('wrote the robe sheets and', len(pics), 'battle pictures')


if __name__ == '__main__':
    main()
