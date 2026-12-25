"""PYRIGAMI, the folded-paper moth (PAPYRE grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/pyrigami/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the lantern glows
brighter and its tassel swings. The small pictures (menu icon, map sprite) started from PAPYRE's hand-drawn ones (four
creased wings, a tall lantern with a tassel) and are kept here as digits = palette numbers. South and north are
symmetric: the left half and the middle column."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'pyrigami'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 outline, 3 5 7 9 11 fluff and newsprint, 4 6 8 10 12 14 the lantern (dark -> bright), 13 15 paper
    assert pal[11] == (240, 144, 64) and pal[13] == (248, 184, 96) and pal[14] == (232, 216, 176) and pal[7] == (192, 104, 64), pal
    f1, back = index(f, cmap), index(b, cmap)
    f1 = fill_holes(f1, 9, box=(19, 23, 19, 23))
    f2 = swapped(f1, {8: 12, 12: 14}, rows=(36, 52), cols=(22, 45))             # the lantern glows
    f2 = shifted(f2, dx=1, rows=(57, 61))                                       # the tassel swings
    return pal, f1, f2, back

def shiny(pal):
    """blank paper and a cold blue lantern (PAPYRE's colours)"""
    s = list(pal)
    for i in (4, 6, 8, 10, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.52, sat=0.85)
    for i in (13, 15): s[i - 1] = recolour(pal[i - 1], sat=0.25, val=1.06)
    return s

SOUTH_H = """
.......1......
.11....61.....
1ff11...61....
1fdff1.....111
1ffdff1...1999
.1ffdff1.19f19
.1fffdf1.19119
..1ffffd1199bb
.1dfffd1.1bbbb
1ffdfd1.177111
1fdff1..1688cc
.1ff1..168ccee
..11...16c6cee
.......16c6cee
.......16c6cee
.......16c6cee
.......168ccee
........168ccc
.........16666
..........1111
............1a
............1c
.............1
"""
NORTH_H = """
.......1......
.11....61.....
1ff11...61....
1fdff1.....111
1ffdff1...1999
.1ffdff1.19999
.1fffdf1.19977
..1ffffd119777
.1dfffd1.17777
1ffdfd1.177111
1fdff1..1688cc
.1ff1..168cccc
..11...16c6ccc
.......16c6ccc
.......16c6ccc
.......16c6ccc
.......168cccc
........168ccc
.........16666
..........1111
............1a
............1c
.............1
"""
WEST = """
.............1111...
...1.1.....11ffff1..
...5151...1fdf99ff1.
..1151511.1ffdfffff1
.199999991f999d9fff1
19f1999991ffffffffd1
19119b9971f9999ffd1.
199bb99771fffffdd1..
.17bbb97711dddd11...
..177777d911dfffd1..
...1168ccc8611ffdf1.
...168cceecc611111..
...16c6ceec6c1......
...16c6ceec6c1......
...16c6ceec6c1......
...16c6ceec6c1......
...16c6ceec6c1......
...168cceecc61......
....168ccc861.......
.....1111111........
.......1a1..........
.......1c1..........
........1...........
"""

def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    glow = {12: 14, 8: 12}
    def flap(g, wing):
        """second frame: the wings one pixel down, the lantern brighter"""
        out = move_under(g, wing, 0, 1)
        return [[glow.get(v, v) if y >= 10 else v for v in row] for y, row in enumerate(out)]
    side = lambda x, y: ((x <= 6 or x >= 20) and 1 <= y <= 2) or ((x <= 7 or x >= 19) and 3 <= y <= 12)
    west = lambda x, y: (x >= 10 and y <= 9) or (x >= 13 and y == 10) or (x >= 14 and y == 11)
    frames = [s, flap(s, side), n, flap(n, side), w, flap(w, west)]
    return [place(f, bottom=28) for f in frames]       # it hovers: a row clear of the ground

FOOT = """
................
................
................
................
................
................
................
.......##.......
......####......
.......##.......
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 14, 6: 10, 7: 1, 8: 10, 9: 1, 10: 13, 11: 2, 12: 13, 13: 7, 14: 9, 15: 3}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=27), place(b, bottom=28)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
