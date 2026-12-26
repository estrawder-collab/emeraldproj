#!/usr/bin/env python3
"""Ashen Requiem: the COVENANT's battle pictures (Dec 2026), drawn from shapes.

A hooded figure in a long grey robe, three-quarter view facing left, one arm held out with a glowing coal, a mantle over
the shoulders, a cord belt with tassels, the hem flaring. Three pictures (64x64, 16 colours, index 0 transparent):
  acolyte    plain grey robe
  acolyte_f  the same with a lock of hair in the hood and a narrower build
  kindler    charcoal robe with ember trim (hood rim, cuffs, hem) and an ember stole
Writes graphics/trainers/front_pics/ashen_cov_<key>.png; `--preview out.png` writes a 4x sheet instead.
"""
import os
import sys
from PIL import Image, ImageDraw

PAL = [
    (115, 197, 164),  # 0 transparent
    (38, 32, 32),     # 1 outline
    (78, 72, 70),     # 2 robe dark
    (112, 106, 102),  # 3 robe mid
    (150, 144, 136),  # 4 robe light
    (192, 186, 176),  # 5 robe highlight
    (50, 44, 44),     # 6 inside the hood
    (224, 180, 144),  # 7 skin
    (172, 124, 98),   # 8 skin shade
    (30, 24, 26),     # 9 eyes
    (92, 58, 40),     # 10 hair
    (184, 152, 100),  # 11 cord
    (128, 98, 62),    # 12 cord shade
    (226, 110, 40),   # 13 ember
    (150, 58, 30),    # 14 ember shade
    (255, 214, 120),  # 15 glow
]
O, D, M, L, W, H, S, K, E, HAIR, C, C2, EM, ER, GL = range(1, 16)

# region ids
BACKARM, BACKHAND, ROBE, MANTLE, HOOD, HOODIN, FACE, FRONTARM, HAND, COAL, BELT = range(1, 12)
CLOTH = {BACKARM, ROBE, MANTLE, HOOD, FRONTARM}


FEET = 12


def regions(slim=False):
    im = Image.new('L', (64, 64), 0)
    d = ImageDraw.Draw(im)
    sx = (lambda x: 31 + (x - 31) * 0.9) if slim else (lambda x: x)
    P = lambda pts: [(sx(x), y) for x, y in pts]
    d.ellipse([sx(18), 57, sx(25), 62], fill=FEET)
    d.ellipse([sx(32), 57, sx(39), 62], fill=FEET)
    d.polygon(P([(37, 22), (43, 25), (46, 38), (42, 41), (38, 33)]), fill=BACKARM)
    d.polygon(P([(41, 40), (45, 39), (46, 43), (42, 44)]), fill=BACKHAND)
    d.polygon(P([(23, 22), (38, 22), (41, 32), (46, 46), (51, 59), (11, 59), (15, 46), (19, 32)]), fill=ROBE)
    d.polygon(P([(19, 19), (40, 19), (44, 26), (37, 29), (29, 30), (21, 28), (16, 25)]), fill=MANTLE)
    d.ellipse([sx(21), 2, sx(39), 20], fill=HOOD)
    d.polygon(P([(23, 12), (39, 10), (42, 22), (20, 22)]), fill=HOOD)
    d.ellipse([sx(19), 6, sx(31), 20], fill=HOODIN)
    d.ellipse([sx(20), 8, sx(30), 19], fill=FACE)
    d.polygon(P([(20, 21), (27, 25), (23, 32), (13, 35), (7, 33), (8, 27), (14, 24)]), fill=FRONTARM)
    d.polygon(P([(4, 28), (8, 27), (9, 32), (5, 33)]), fill=HAND)
    d.ellipse([sx(1), 21, sx(10), 30], fill=COAL)
    px = im.load()
    for y in range(32, 35):
        for x in range(64):
            if px[x, y] == ROBE:
                px[x, y] = BELT
    return im


def shade(reg, kind):
    rp = reg.load()
    out = Image.new('P', (64, 64), 0)
    out.putpalette([v for c in PAL for v in c])
    op = out.load()
    base = {ROBE: M, MANTLE: L, HOOD: L, BACKARM: D, FRONTARM: L}
    if kind == 'kindler':
        base = {ROBE: D, MANTLE: M, HOOD: M, BACKARM: D, FRONTARM: M}
    ramp = [D, M, L, W] if kind != 'kindler' else [O, D, M, L]

    def inside(x, y, r):
        return 0 <= x < 64 and 0 <= y < 64 and rp[x, y] == r

    for y in range(64):
        for x in range(64):
            r = rp[x, y]
            if not r:
                continue
            if r in CLOTH:
                i = ramp.index(base[r])
                if not inside(x - 1, y - 1, r) or not inside(x, y - 2, r):
                    i += 1                       # lit from the upper left
                if not inside(x + 2, y, r) or not inside(x + 1, y + 2, r):
                    i -= 1                       # shadowed on the lower right
                if r == ROBE and y > 35:
                    # folds fanning out from the belt to the hem
                    for fx in (25, 31, 37):
                        if round(fx + (fx - 31) * (y - 35) / 26.0) == x:
                            i -= 1
                op[x, y] = ramp[max(0, min(3, i))]
            elif r == HOODIN:
                op[x, y] = S if False else H
            elif r == FACE:
                op[x, y] = K if (x > 27 or y > 24) else S
            elif r in (HAND, BACKHAND):
                op[x, y] = K if not inside(x - 1, y - 1, r) is False and x % 4 == 3 else S
            elif r == COAL:
                cx, cy = 5.5, 25.5
                dd = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                op[x, y] = GL if dd < 2 else (EM if dd < 3.6 else ER)
            elif r == FEET:
                op[x, y] = D if y < 60 and x % 7 else O
            elif r == BELT:
                op[x, y] = C2 if y == 41 or x % 6 == 0 else C
    # hood shadow over the brow, eyes, mouth
    for y in range(8, 12):
        for x in range(64):
            if rp[x, y] == FACE:
                op[x, y] = H if y < 10 else (K if op[x, y] == S else op[x, y])
    for x, y in ((22, 13), (23, 13), (26, 13), (27, 13)):
        op[x, y] = E
    op[23, 14] = K
    op[24, 17] = K
    op[25, 17] = K
    # belt knot and tassels
    for x, y in ((23, 32), (24, 32), (23, 33), (24, 33), (23, 34), (24, 34)):
        if rp[x, y] in (BELT, ROBE):
            op[x, y] = C2
    for y in range(35, 45):
        for x in (22, 25):
            xx = x - (1 if y > 40 and x == 22 else 0)
            if rp[xx, y] == ROBE:
                op[xx, y] = C if y < 43 else C2
    # a small flame stitched on the mantle
    for x, y in ((31, 22), (30, 23), (31, 23), (32, 23), (30, 24), (31, 24), (32, 24), (31, 25)):
        if rp[x, y] == MANTLE:
            op[x, y] = GL if (x, y) == (31, 24) else EM
    if kind == 'acolyte_f':
        # a fringe under the hood and a lock of hair falling on the near side
        for y in range(9, 19):
            for x in range(64):
                if rp[x, y] in (FACE, HOODIN) and (y <= 10 or (x <= 21 and y <= 18) or (y == 11 and x % 2 == 0)):
                    op[x, y] = HAIR
    if kind == 'kindler':
        # ember trim: hood rim, cuffs, hem; and a stole down the front
        for y in range(64):
            for x in range(64):
                r = rp[x, y]
                if r == HOOD and any(inside(x + dx, y + dy, HOODIN) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                    op[x, y] = EM if (x + y) % 3 else ER
                if r == ROBE and y >= 56:
                    op[x, y] = EM if (x // 2 + y) % 3 else ER
                if r == FRONTARM and x <= 9:
                    op[x, y] = EM if y % 3 else ER
                if r == BACKARM and y >= 37:
                    op[x, y] = EM if x % 3 else ER
                if r in (ROBE, MANTLE, BELT) and (26 <= x <= 27 or 34 <= x <= 35) and y >= 20:
                    op[x, y] = EM if (y % 4) else ER
    # outline: figure edge, and the edge of a cloth part in front of another part
    order = [FEET, BACKARM, BACKHAND, ROBE, BELT, MANTLE, HOOD, HOODIN, FACE, FRONTARM, HAND, COAL]
    rank = {r: i for i, r in enumerate(order)}
    res = out.copy()
    rq = res.load()
    for y in range(64):
        for x in range(64):
            r = rp[x, y]
            if not r:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                nr = rp[nx, ny] if 0 <= nx < 64 and 0 <= ny < 64 else 0
                if nr == 0:
                    rq[x, y] = O
                    break
                if r in (FRONTARM, MANTLE, HOOD, HAND, COAL) and nr != r and rank.get(nr, 0) < rank[r] \
                        and not (r == HOOD and nr in (MANTLE,)) and nr not in (BELT,):
                    rq[x, y] = O
                    break
    return res


def build(kind):
    return shade(regions(slim=(kind == 'acolyte_f')), kind)


KINDS = ('acolyte', 'acolyte_f', 'kindler')


def main():
    if '--preview' in sys.argv:
        out = sys.argv[sys.argv.index('--preview') + 1]
        sheet = Image.new('RGB', (len(KINDS) * 272, 272), (200, 194, 180))
        for i, k in enumerate(KINDS):
            im = build(k)
            rgb = im.convert('RGB')
            p = im.load()
            bg = Image.new('RGB', (64, 64), (200, 194, 180))
            for y in range(64):
                for x in range(64):
                    if p[x, y]:
                        bg.putpixel((x, y), rgb.getpixel((x, y)))
            sheet.paste(bg.resize((256, 256), Image.NEAREST), (i * 272 + 8, 8))
        sheet.save(out)
        return
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
    for k in KINDS:
        build(k).save(os.path.join(root, 'graphics/trainers/front_pics/ashen_cov_%s.png' % k))
    print('wrote', len(KINDS), 'pictures')


if __name__ == '__main__':
    main()
