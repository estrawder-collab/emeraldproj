"""VITRELK, the glass stag: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/vitrelk/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette. The back draft outlined the antlers in purple, left purple specks
on the cut-out's edge and painted the coat more orange than the front's: the rims are folded into the antlers' own dark
colours (specks: into the outline) and both views share the front's coat.
The second front frame is made here (the antlers catch the light). The small pictures (menu icon, map sprite) are drawn
by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'vitrelk'
ICON_PAL = 2
RIM_DARK = [(50, 9, 57), (41, 5, 39), (73, 0, 56), (66, 28, 84), (57, 50, 94), (93, 10, 92), (86, 41, 120), (30, 27, 39)]
RIM_MID = [(133, 4, 135), (131, 59, 175), (205, 39, 207), (86, 85, 128)]
RIM_LIGHT = [(184, 157, 225)]
MERGE = {(195, 125, 68): (188, 138, 94), (154, 95, 61): (152, 98, 69), (214, 158, 102): (212, 164, 112),
         (232, 203, 154): (239, 214, 165), (124, 188, 189): (121, 191, 185), (176, 230, 233): (172, 222, 222),
         (38, 1, 10): (39, 19, 8), (20, 0, 6): (4, 4, 8), (47, 14, 11): (39, 19, 8), (83, 18, 29): (66, 34, 20)}

def clean_back(b):
    for y, row in enumerate(b):
        for x, c in enumerate(row):
            if c in RIM_DARK: row[x] = (47, 67, 84) if y <= 16 else (20, 0, 6)
            elif c in RIM_MID: row[x] = (58, 94, 108) if y <= 16 else (20, 0, 6)
            elif c in RIM_LIGHT: row[x] = (176, 230, 233) if y <= 16 else (20, 0, 6)
    return b

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = clean_back(load_rgb(os.path.join(HERE, 'src', 'back.png')))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(255, 255, 255)]                  # 15: the glint's core (second frame)
    # 1 black, 2 dark brown outline, 3 brown, 4-5 antler rims, 6 coat shade, 7 grey, 8 coat, 9 glass shade, 10 light
    # coat, 11 glass, 12 pale glass, 13 cream, 14 white, 15 glint
    assert pal[10] == (120, 192, 184) and pal[11] == (176, 224, 224) and pal[9] == (208, 160, 112), pal
    f1, back = index(f, cmap), index(b, cmap)
    glint = {9: 11, 11: 12, 12: 14}
    f2 = [[glint.get(v, v) for v in row] for row in f1]
    for cx, cy in ((9, 7), (53, 4)):               # two four-point stars beside the antler tips
        paint(f2, [(cx, cy, 15), (cx - 1, cy, 12), (cx + 1, cy, 12), (cx, cy - 1, 12), (cx, cy + 1, 12),
                   (cx - 2, cy, 11), (cx + 2, cy, 11), (cx, cy - 2, 11), (cx, cy + 2, 11)])
    paint(f2, [(27, 11, 14), (33, 5, 12)])
    return pal, f1, f2, back

def shiny(pal):
    """an ash-grey coat under amber glass"""
    s = list(pal)
    for i in (3, 6, 8, 10, 13): s[i - 1] = recolour(pal[i - 1], set_sat=0.10, val=1.0)
    for i in (4, 5, 9, 11, 12): s[i - 1] = recolour(pal[i - 1], hue=0.10, sat=1.9, val=1.08)
    return s

# map sprite, drawn with the battle palette. South and north are symmetric: the left half and the middle column.
SOUTH_H = """
5.....5..
5c5..5c5.
5cc5.5c5.
.5cc55c5.
..5cccc5.
...5cc5..
.22.5c522
2aa225aaa
2a8a2aaaa
.22aaaaaa
...2a1aaa
...2aaaad
...2aadd1
....2dddd
....22222
...2aadda
...2aadda
...2a8aaa
...2a8222
...2a82..
...25c2..
...2222..
"""
NORTH_H = """
5.....5..
5c5..5c5.
5cc5.5c5.
.5cc55c5.
..5cccc5.
...5cc5..
.22.5c522
2aa225aaa
2a8a2aaaa
.22aaaaaa
...2aaaaa
...2aaaaa
....2aaaa
....2222a
...2aaaaa
...2aaaaa
...2a8aad
...2a82dd
...2a8222
...25c2..
...2222..
"""
WEST = """
......................
....5..5..............
...5c55c5.............
...5cc5c5.5...........
....5ccc55c5..........
.....5cccc5...........
......5cc5............
...222.5c5............
..2aaa225c22..........
.2a1aaaaaaa2..........
2daaaaaaaaa2..........
21daaaaaaa82..........
.22ddaaaa8a22222222...
...222aaaaaaaaaaaaa2..
.....2aaaaaaaaaaaa8a2.
.....2daaaaaaaaaaa8ad2
.....2ddaaaaaaaaa88a2.
......2a8a22222a8a82..
......2a82....2a82....
......2a82....2a82....
......25c2....25c2....
......2222....2222....
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    frames = [s, step(s, lift=(10, 13)), n, step(n, lift=(3, 6)), w, step(w, 18, lift=(6, 9))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.....##..##.....
....###..###....
....###..###....
....###..###....
....###..###....
....###..###....
.....##..##.....
.....#....#.....
................
....#......#....
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 2: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 4, 5: 4, 6: 6, 7: 1, 8: 6, 9: 4, 10: 7, 11: 5, 12: 5, 13: 3, 14: 3, 15: 3}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=28), place(b, bottom=28)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
