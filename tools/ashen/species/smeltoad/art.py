"""SMELTOAD, the smith toad (STOKROAK grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/smeltoad/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: sparks fly from the
brass funnel and its throat glows hotter. The small pictures (menu icon, map sprite) started from STOKROAK's hand-drawn
ones (taller, the glowing throat, the funnel at its mouth, a smith's apron and belt) and are kept here as digits =
palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'smeltoad'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 3 outline, 4 6 7 8 9 the hide, 5 the apron, 10 12 14 leather and brass, 11 13 the glow and the sparks, 15 pale
    assert pal[10] == (216, 104, 56) and pal[12] == (224, 144, 72) and pal[13] == (224, 184, 104) and pal[8] == (136, 96, 72), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = move_under(f1, lambda x, y: x <= 6 and f1[y][x] == 13, -1, -1)          # the sparks fly
    f2 = swapped(f2, {11: 13, 13: 14}, rows=(22, 31), cols=(19, 41))             # the throat glows hotter
    return pal, f1, f2, back

def shiny(pal):
    """moss-green hide, pewter fittings and a cold blue glow (STOKROAK's colours)"""
    s = list(pal)
    for i in (4, 6, 7, 8, 9): s[i - 1] = recolour(pal[i - 1], hue=0.30, sat=0.85, val=1.0)
    for i in (10, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.6, set_sat=0.10, val=1.02)
    for i in (11, 13, 15): s[i - 1] = recolour(pal[i - 1], hue=0.57, sat=0.9, val=1.05)
    return s

SOUTH = """
......111....111......
.....19e91..19e91.....
....19111911911191....
...1999999999999991...
...1911111111111191...
...19bddddddddddb91...
..1619bddccccddb9161..
.16661bbc1111cbb16661.
.16441bbc1dd1cbb14461.
1644441ac1111ca1444461
16666615a5555a51666661
164444155a55a551444461
16cceccccccccccccecc61
1666661555555551666661
.16444155555555144461.
..166661111111166661..
..144444444444444441..
.19911111111111111991.
.1111............1111.
"""
NORTH = """
......111....111......
.....19991..19991.....
....19999911999991....
...1999999999999991...
...1997999999997991...
...1999999999999991...
..161199999999991161..
.1666a6666666666a6661.
164444a44444444a444461
1666666a666666a6666661
16444444a4444a44444461
166666666a66a666666661
16cceccccccccccccecc61
1644444444aa4444444461
1666666666aa6666666661
..144444444444444441..
.19911111111111111991.
.1111............1111.
"""
WEST = """
........111...........
.......19e91..........
.....11911191111111...
....1999999996c666c61.
...1911111119444444461
...19ddddddd9666666661
...19ddddddd9666666661
....1dddddd14444444461
b..1111111166666666661
..1eecccc1444444444461
..1eecccc1444444444461
.b11ccccc1666666666661
..1cccccc1444444444461
..1cccccc1444444444461
b..111111166666666661.
.........14444444441..
........199111111991..
........1111....1111..
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, rise(s, 17, lift=(1, 4)), n, rise(n, 16, lift=(17, 20)), w, rise(w, 16, lift=(8, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
..#.#......#.#..
.#.###....###.#.
..####....####..
..###......###..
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
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 15, 6: 6, 7: 6, 8: 6, 9: 7, 10: 7, 11: 10, 12: 8, 13: 13, 14: 9, 15: 3}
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
