"""CHARBROCK, the log-bearer badger (EMBADGER grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/charbrock/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the embers in the bark
flare and the sapling on the log sways. The small pictures (menu icon, map sprite) started from EMBADGER's hand-drawn
ones (it has outgrown the log and carries it; longer legs, white claws, a bigger sprout) and are kept here as digits =
palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'charbrock'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 outline, 2 3 4 7 charred bark and hoops, 5 8 10 12 14 fur (dark -> light), 15 white, 6 11 the sapling, 9 13 embers
    assert pal[12] == (200, 88, 40) and pal[8] == (152, 72, 40) and pal[10] == (96, 112, 56) and pal[14] == (216, 224, 224), pal
    f1, back = index(f, cmap), index(b, cmap)
    f1 = fill_holes(f1, 1, box=(9, 31, 9, 31))
    f2 = swapped(f1, {9: 13}, rows=(14, 36), cols=(20, 60))                     # the embers flare
    f2 = flare(f2, (13,), into=(2, 3, 4, 7), rows=(14, 36), cols=(20, 60))
    f2 = shifted(f2, dx=1, rows=(2, 10))                                        # the sapling sways
    return pal, f1, f2, back

def shiny(pal):
    """cold blue embers and a golden sprout (EMBADGER's colours)"""
    s = list(pal)
    for i in (9, 13): s[i - 1] = recolour(pal[i - 1], hue=0.56, sat=0.9)
    for i in (6, 11): s[i - 1] = recolour(pal[i - 1], hue=0.13, sat=1.0, val=1.35)
    return s

SOUTH = """
.......11.....11.......
......1bb1...1bb1......
......1b6b1.1b6b1......
.......11b6b6b11.......
.....1111111111111.....
...11777777777777711...
..1773333d3333d333771..
.177332222d22222233771.
17733222222222222233771
1d3321111111111111233d1
17331ff55fffff55ff13371
17331ff551fff155ff13371
17731fff55fff55fff13771
.1771ffff5fff5ffff1771.
..115c1fff555fff1c511..
..15c5.1ff111ff1.5c51..
..15c51.1111111.15c51..
..15e51.........15e51..
..1fff1.........1fff1..
..11111.........11111..
"""
NORTH = """
.......11.....11.......
......1bb1...1bb1......
......1b6b1.1b6b1......
.......11b6b6b11.......
.....1111111111111.....
...11777777777777711...
.177333333333333333771.
17733322222222222333771
17332222222222222223371
1d3222222222222222223d1
17322222222222222222371
17322222225552222222371
17732222555555522223771
.17733555e5e5e55533771.
..1777335555555337771..
...11177777777777111...
...155c511111115c551...
...155e51.....15e551...
...1fffe1.....1efff1...
...11111.......11111...
"""
WEST = """
..............1...1...
.............1b111b1..
.............1bbbbb1..
..............1bb11...
....111.....11111111..
...15551..117333333711
..1fff5511732822228d71
.1ffff55f17338333dd371
1fff5515f1732822228271
1fff5515f1732822228271
1ff5555ff17338333d8371
115fffffe17328ddd28271
.11fffeee1733833338371
...11111.117322222271.
..........1111111111..
..........15c1.115cc1.
..........15e1.115ec1.
..........1ff1.11ffc1.
..........1111.111111.
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, rise(s, len(s) - 3, lift=(16, 20)), n, rise(n, len(n) - 3, lift=(3, 7)), w, rise(w, len(w) - 3, lift=(10, 13))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
....#.#..#.#....
....#.#..#.#....
...#########....
...##########...
....########....
................
................
....#.#..#.#....
....#.#..#.#....
...#########....
...##########...
....########....
................
................
"""

def icon(ow):
    """the menu icon is the west view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 14, 6: 4, 7: 6, 8: 1, 9: 10, 10: 1, 11: 5, 12: 2, 13: 13, 14: 2, 15: 3}
    a = [[m[v] if v else 0 for v in row] for row in ow[4]]
    b = [[m[v] if v else 0 for v in row] for row in ow[5]]
    return place(a, bottom=27), place(b, bottom=27)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
