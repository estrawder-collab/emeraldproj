"""TOPIARCHIN, the hedge hog: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/topiarchin/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 13 colours + two greens for the new shoots, which are painted here on
top of the burnt hedge (three on each picture). The second front frame is made here (it blinks and the embers in
the hedge flare). The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'topiarchin'
ICON_PAL = 5
# two browns that only one of the drafts uses, and the back's fur grey, fold into their neighbours
MERGE = {(97, 57, 47): (82, 54, 45), (88, 68, 70): (74, 44, 37), (188, 177, 161): (177, 159, 141)}

def clean_back(b):
    """two stray cream pixels at twig tips go to bark"""
    for x, y in ((18, 9), (49, 12)):
        assert b[y][x] is not None and sum(b[y][x]) > 600, (x, y, b[y][x])
        b[y][x] = (63, 40, 35)
    return b

def sprout(g, x):
    """a green shoot on top of the hedge in column x: two leaves on a stem, outlined"""
    y = min(yy for yy in range(64) if g[yy][x])
    assert all(g[yy][xx] == 0 for yy in range(y - 4, y) for xx in range(x - 2, x + 3)), ('no room for a shoot at', x, y)
    for dx, dy, v in ((-1, -4, 1), (1, -4, 1),
                      (-2, -3, 1), (-1, -3, 15), (0, -3, 1), (1, -3, 15), (2, -3, 1),
                      (-2, -2, 1), (-1, -2, 15), (0, -2, 14), (1, -2, 15), (2, -2, 1),
                      (-1, -1, 1), (0, -1, 14), (1, -1, 1)):
        g[y + dy][x + dx] = v

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = clean_back(load_rgb(os.path.join(HERE, 'src', 'back.png')))
    pal, cmap = quantize([f, b], 13, merge=MERGE)
    pal = pal + [(64, 120, 56), (128, 184, 80)]    # 14, 15: the new shoots
    # 1 outline, 2-6 the burnt hedge, 7 9 11 12 fur, 8 tan, 10 embers, 13 the white of the eye
    assert pal[9] == (224, 112, 56) and pal[11] == (224, 208, 184) and pal[12] == (248, 248, 248), pal
    f1, back = index(f, cmap), index(b, cmap)
    for x in (21, 31, 43): sprout(f1, x)
    for x in (19, 30, 42): sprout(back, x)
    f2 = [row[:] for row in f1]
    for y in range(5, 33):                         # the embers in the hedge flare: each one grows a pixel upwards
        for x in range(64):
            if f1[y][x] == 10 and 2 <= f1[y - 1][x] <= 6: f2[y - 1][x] = 10
    for y in range(34, 39):                        # a blink: the near eye shuts to a line ...
        for x in range(21, 27):
            f2[y][x] = 12
    for x in range(21, 27): f2[37][x] = 1
    f2[36][21] = 1; f2[36][26] = 1
    for x, y in ((11, 34), (12, 34), (11, 35), (12, 35), (13, 35), (12, 37)):   # ... and the far one too
        f2[y][x] = 11
    return pal, f1, f2, back

def shiny(pal):
    """the hedge as it was before the ASHFALL: clipped green, with red berries where the embers are"""
    s = list(pal)
    s[1] = (32, 32, 24); s[2] = (48, 64, 40)       # 2, 3: the darkest lines stay near black (the body uses them too)
    s[3] = (56, 104, 56); s[4] = (72, 136, 64)     # 4, 5: leaves
    s[5] = (120, 176, 80)                          # 6: the light twigs are fresh leaves
    s[9] = (224, 56, 72)                           # 10: berries
    for i in (7, 9, 11): s[i - 1] = recolour(pal[i - 1], hue=0.10, set_sat=0.30, val=1.06)
    s[13] = (176, 96, 136); s[14] = (240, 160, 192)   # 14, 15: the shoots are in flower
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
....f....
.111e1111
153454354
134a53635
153635453
135343a43
153435345
135111111
151bccccc
151ccd1cc
151cc11cc
.1bccccc1
.19bcccc7
1979bcccc
1979bbccc
1799bbbcc
.1799bbbb
..1711111
..111....
"""
NORTH = """
....f....
.111e1111
153454354
134a53635
153635453
135343543
153435a45
135363534
153435343
135343635
111111111
.19999999
197999999
197999999
17999999b
.1799999b
..1711111
..111....
"""
WEST = """
.........f.....f....
......111e11111e111.
.....153454354353651
.....1354363a5343531
.....153a43535436531
.....135435343543531
..11.15343653435a451
.1b91153534353543531
1cccb135363534353431
1c1cb911111111111111
1cccb999999999999771
.1ccbb99999999999771
..1cbb99999999997771
...1cbbb999999977771
....1ccbbbb99999771.
.....1bb1111119b1...
.....1111....1111...
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    frames = [s, step(s, 17, lift=(2, 4)), n, step(n, 16, lift=(12, 14)), w, step(w, 15, lift=(5, 8))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
....#.#..#.#....
...#.#.##.#.#...
................
....##....##....
...####..####...
....##....##....
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 6, 6: 6, 7: 1, 8: 6, 9: 1, 10: 13, 11: 2, 12: 7, 13: 3, 14: 4, 15: 5}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=27), place(b, bottom=27)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
