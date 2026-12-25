"""LAMENTALON, the mourning raven (MOURNAVEN grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/lamentalon/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The front draft's veil came out see-through (the white the
cut-out removed): it is painted in as grey gauze. The second front frame is made here: the lantern at its chest flares.
The small pictures (menu icon, map sprite) are drawn by hand below (MOURNAVEN grown tall under a black cloak, the
lantern in place of the ember): digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'lamentalon'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 outline, 2 3 4 5 6 the cloak, 8 9 feathers, 10 13 15 beak and eye, 7 12 the lantern's frame, 11 14 its flame
    assert pal[10] == (208, 96, 56) and pal[13] == (240, 152, 72) and pal[8] == (88, 96, 104) and pal[14] == (200, 192, 176), pal
    f1, back = index(f, cmap), index(b, cmap)
    f1 = fill_holes(f1, 9, box=(36, 9, 56, 40))                                 # the veil
    f2 = swapped(f1, {11: 14, 7: 11}, rows=(31, 40), cols=(20, 32))             # the lantern flares
    return pal, f1, f2, back

def shiny(pal):
    """an ash-white cloak and a cold teal flame (MOURNAVEN's colours)"""
    s = list(pal)
    for i, c in zip((2, 3, 4, 5, 6), ((120, 120, 128), (152, 152, 160), (168, 168, 168), (192, 192, 184), (216, 216, 200))): s[i - 1] = c
    for i in (8, 9): s[i - 1] = recolour(pal[i - 1], set_sat=0.10, val=1.15)
    for i in (11, 14): s[i - 1] = recolour(pal[i - 1], hue=0.50, sat=0.8, val=1.0)
    for i in (7, 12): s[i - 1] = recolour(pal[i - 1], hue=0.10, sat=0.9, val=1.1)
    return s

SOUTH = """
.......22222.......
.....225555522.....
....25555555552....
...2555555555552...
...2553333333552...
..255322222223552..
..2532ff222ff2352..
..2532f12a21f2352..
.2553222ada2223552.
.2553222ada2223552.
255332222a222233552
2535352777772535352
25353527eee72535352
25353527ebe72535352
25353527eee72535352
2535352777772535352
2535353898983535352
.25353389898335352.
.2.2532899982352.2.
....23228982232....
......2a2.2a2......
.....22a2.2a22.....
.....2222.2222.....
"""
NORTH = """
.......22222.......
.....225555522.....
....25555555552....
...2555555555552...
...2555555555552...
..255555555555552..
..255355555553552..
..255555555555552..
.25555555555555552.
.25355555355555352.
2555555555555555552
2535353535353535352
2535353535353535352
2535353535353535352
2535353535353535352
2535353535353535352
2535353535353535352
.25353535353535352.
.2.2535353535352.2.
....23228982232....
......2a2.2a2......
.....22a2.2a22.....
.....2222.2222.....
"""
WEST = """
......222222......
....2255555522....
...255555555552...
..25555555555532..
.2555555555553332.
.2555555555553332.
.25522222255333332
2552f1ff3233533532
252dd32f3233533532
.2dd53332333533532
.2da53277773533532
.2d53227ee73533532
.2d32.27be73533532
..22..27ee73533532
......277773533532
.......22355533532
........2355535532
........2355535532
........2322352552
.........232.2322.
.........232.232..
........22322232..
........22222222..
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    flare_ = {11: 14}
    def hop(g, lift):
        return [[flare_.get(v, v) for v in row] for row in rise(g, len(g) - 3, lift=lift)]
    frames = [s, hop(s, (5, 8)), n, hop(n, (10, 13)), w, hop(w, (8, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.......#........
...#...#...#....
....#..#..#.....
.....#.#.#......
......###.......
.......#........
.......#........
......#.#.......
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 14, 6: 14, 7: 6, 8: 1, 9: 1, 10: 2, 11: 10, 12: 6, 13: 2, 14: 13, 15: 3}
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
