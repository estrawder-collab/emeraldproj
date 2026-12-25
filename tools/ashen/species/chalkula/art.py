"""CHALKULA, the tally-keeper bat (NOCTALLY grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/chalkula/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: its eyes and the
chalk tallies on its cape catch the light. The small pictures (menu icon, map sprite) are drawn by hand below
(NOCTALLY's head on a body that now stands wrapped in its wings, the tally chalked down the cape): digits are palette
numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'chalkula'
ICON_PAL = 0

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1-8 charcoal fur and cape (dark -> mid), 9 10 11 12 chalk-dusted greys, 13 14 15 chalk
    assert pal[14] == (232, 232, 232) and pal[12] == (208, 208, 208) and pal[8] == (88, 96, 104) and pal[4] == (40, 48, 56), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = swapped(f1, {13: 15, 14: 15, 12: 14})                                  # eyes and tallies catch the light
    return pal, f1, f2, back

def shiny(pal):
    """the negative: a chalk-white bat that keeps its tally in charcoal (NOCTALLY's colours)"""
    s = list(pal)
    pale = [(120, 108, 100), (136, 124, 116), (152, 140, 132), (168, 158, 150), (186, 176, 168), (204, 194, 186),
            (220, 212, 204), (232, 224, 216), (240, 234, 226)]
    s[0] = (32, 20, 20)
    for i, c in enumerate(pale): s[1 + i] = gba(c)
    s[10] = (112, 104, 104); s[11] = (88, 80, 84); s[12] = (56, 48, 56); s[13] = (40, 32, 40); s[14] = (16, 16, 24)
    return s

SOUTH = """
...11.......11...
..1881.....1881..
..18981...18981..
..1898111118981..
..1999999999991..
..19e1999991e91..
..1999999999991..
..1999e999e9991..
.166199999991661.
.166611111116661.
.166666666666661.
.16e6e66666e6e61.
166e6e66566e6e661
16666666566666661
166e6e66566e6e661
166e6e66566e6e661
16666666566666661
16616616561661661
11.1.1a1.1a1.1.11
.....111.111.....
"""
NORTH = """
...11.......11...
..1881.....1881..
..18981...18981..
..1898111118981..
..1999999999991..
..1999999999991..
..1999999999991..
..1999999999991..
.166199999991661.
.166611111116661.
.166666666666661.
.16e6e6e6e6e6e61.
166e6e6e6e6e6e661
16666666666666661
166e6e6e6e6e6e661
166e6e6e6e6e6e661
16666666666666661
16616616616616611
11.1.1a1.1a1.1.11
.....111.111.....
"""
WEST = """
....11.......
...1881......
...18981.....
..11998111...
.199999991...
1e19999991...
1999999991...
1e9999991661.
.119999166661
..11116666661
..16e6e666661
..16e6e66e661
f.1666666e661
f116666666661
..16e6e666661
..16e6e66e661
..1666666e661
..16666666661
..1616161661.
...1a1..1a1..
...111..111..
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, rise(s, len(s) - 2, lift=(5, 7)), n, rise(n, len(n) - 2, lift=(9, 11)), w, rise(w, len(w) - 2, lift=(3, 5))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
.....#....#.....
....#.#..#.#....
....#.#..#.#....
.....#....#.....
................
................
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 15, 5: 14, 6: 14, 7: 14, 8: 14, 9: 1, 10: 1, 11: 2, 12: 2, 13: 3, 14: 3, 15: 3}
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
