"""OHMERON, the pylon heron: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/ohmeron/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette. The second front frame is made here (the spark on its wire
bursts and a charge runs down the cable). The small pictures (menu icon, map sprite) are drawn by hand below: digits
are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'ohmeron'
ICON_PAL = 3

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(255, 255, 255)]                  # 15: the spark's core (second frame)
    # 1-2 black, 3 dark grey, 4-5 slate shades, 6 grey, 7 slate blue, 8 steel, 9 light grey, 10 orange spark,
    # 11 beak, 12 yellow spark, 13 porcelain, 14 pale yellow, 15 flash
    assert pal[6] == (112, 136, 160) and pal[11] == (248, 208, 64) and pal[12] == (240, 232, 216), pal
    f1, back = index(f, cmap), index(b, cmap)
    burst = {10: 12, 12: 14, 14: 15}
    f2 = [row[:] for row in f1]
    for y in range(36, 52):                        # the spark at the wire's end
        for x in range(3, 21): f2[y][x] = burst.get(f2[y][x], f2[y][x])
    paint(f2, [(6, 37, 12), (5, 36, 10), (4, 44, 12), (3, 44, 10), (7, 51, 12), (6, 52, 10), (19, 50, 12), (20, 51, 10),
               (20, 42, 12), (21, 41, 10), (12, 52, 12), (12, 53, 10)])
    paint(f2, [(15, 29, 12), (15, 33, 14), (15, 37, 12)])    # the charge on its way down the cable
    return pal, f1, f2, back

def shiny(pal):
    """rust-red paint, like an old pylon, and a cold blue spark"""
    s = list(pal)
    for i in (4, 5, 7): s[i - 1] = recolour(pal[i - 1], hue=0.035, sat=1.9, val=1.05)
    for i in (10, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.53, sat=0.85)
    return s

# map sprite, drawn with the battle palette. South and north are symmetric: the left half and the middle column.
SOUTH_H = """
....11111
..1177777
.17777777
.17777777
1771d7777
17711777b
1777777bb
1577777b9
15577777b
15557777c
.15557777
.11555555
...111111
...363...
...3963..
...363...
...3963..
...363...
...3963..
..33633..
"""
NORTH_H = """
....11111
..1177777
.17777777
.17777777
177777777
1777771dd
177771d99
1577771dd
155777711
155577777
.15557777
.11555555
...111111
...363...
...3963..
...363...
...3963..
...363...
...3963..
..33633..
"""
WEST = """
....................
........1111111.....
......1177777771199.
.....1777777777719d1
....17777777777771d1
...171d7777777777151
...1711777777777755.
..1bb777777777777551
.1bb97777777777755..
1b9115777777777555..
c1...1557777755551..
......155555555551..
.......1111111111...
.......363....363...
.......3963...3963..
.......363....363...
.......3963...3963..
.......363....363...
.......3963...3963..
......33633..33633..
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    frames = [s, step(s, lift=(9, 14)), n, step(n, lift=(2, 7)), w, step(w, 13, lift=(6, 10))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
....########....
....##....##....
....#.#..#.#....
....#..##..#....
....#..##..#....
....#.#..#.#....
....##....##....
....########....
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the west view on shared icon palette 3: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 4, 5: 4, 6: 1, 7: 5, 8: 1, 9: 2, 10: 13, 11: 11, 12: 10, 13: 3, 14: 11, 15: 3}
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
