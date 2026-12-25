"""TREADNOUGHT, the tank armadillo (TREADILLO grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/treadnought/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the headlamp on its
brow flashes. The small pictures (menu icon, map sprite) started from TREADILLO's hand-drawn ones (stretched; steel
plates over the back, tracks down the sides, the lamp) and are kept here as digits = palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'treadnought'
ICON_PAL = 0

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 3 4 the tracks and seams, 5 7 8 10 12 14 steel plates (dark -> light), 6 9 11 13 the hide, 15 lamp and claws
    assert pal[14] == (232, 216, 160) and pal[9] == (128, 136, 136) and pal[10] == (176, 144, 144) and pal[5] == (112, 88, 88), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    cx, cy = 10, 28                                # the lamp flashes: a four-point star
    paint(f2, [(cx, cy - 3, 15), (cx, cy - 4, 13), (cx - 3, cy, 15), (cx - 4, cy, 13), (cx + 3, cy, 15), (cx + 4, cy, 13),
               (cx, cy + 3, 15), (cx - 2, cy - 2, 13), (cx + 2, cy - 2, 13), (cx - 2, cy + 2, 13), (cx + 2, cy + 2, 13)])
    return pal, f1, f2, back

def shiny(pal):
    """fire-engine red plates, a sand-coloured hide and a green lamp (TREADILLO's colours)"""
    s = list(pal)
    for i in (5, 7, 8, 10, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.02, set_sat=0.55, val=1.05)
    for i in (6, 9, 11, 13): s[i - 1] = recolour(pal[i - 1], hue=0.11, set_sat=0.28, val=1.04)
    s[14] = recolour(pal[14], hue=0.36, sat=1.6, val=1.0)
    return s

SOUTH = """
.....1111111111.....
...11888888888811...
..18aaaaaeeaaaaa81..
..18a4444444444a81..
.18a888888888888a81.
.1221b18888881b1221.
12221b51affa15b12221
14441899999999814441
122219bbbbbbbb912221
1222ab1bbbbbb1ba2221
1444abbbbbbbbbba4441
1444abbbbbbbbbba4441
122219bbbbbbbb912221
.122121bddddb121221.
.14411.111111.11441.
.1f4f1........1f4f1.
.11111........11111.
"""
NORTH = """
.....1........1.....
....1b11111111b1....
...118aaaaaaaa811...
..18aaaaeaaeaaaa81..
.18a444444444444a81.
.18aaaaaaaaaaaaaa81.
.188888888888888881.
12a44444444444444a21
14aaaaaaeaaeaaaaaa41
12a88888888888888a21
14a44444444444444a41
12aaaaaaaaaaaaaaaa21
14888888888888888841
.128888899998888821.
.1441111bbbb1111441.
.1f41..1bbbb1..14f1.
.1111...1111...1111.
"""
WEST = """
......11....11111111....
.....1b51111aa8aaa8a1...
....1b518aaa8aaa8aaa81..
..11f8818aaa8aaa8aaa8a1.
.1b88818aaa8aaa8aaa8aa1.
1bb1bb918aa8aaa8aaa8aa81
1dbbbb91444444444444441.
.11bb912222222222222221.
...11112242224222422221.
......124c424c424c4222b1
......12242224222422221.
......1551111111111551..
......1f51........1f51..
......1111........1111..
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, rise(s, 15, lift=(1, 5)), n, rise(n, 15, lift=(15, 18)), w, rise(w, 12, lift=(6, 9))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
...#.#....#.#...
..#.###..###.#..
...####..####...
...###....###...
................
................
................
................
...#.#....#.#...
..#.###..###.#..
...####..####...
...###....###...
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 14, 6: 14, 7: 14, 8: 1, 9: 1, 10: 1, 11: 2, 12: 2, 13: 3, 14: 3, 15: 5}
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
