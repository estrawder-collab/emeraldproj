"""STOKROAK, the bellows toad: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/stokroak/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette (the back draft's lighter leather and brass are folded into the
front's). The second front frame is made here (the bellows blow: the pipe's mouth glows and the sparks burst).
The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'stokroak'
ICON_PAL = 5
MERGE = {(129, 87, 60): (127, 93, 70), (155, 108, 71): (168, 118, 73), (238, 215, 193): (235, 194, 117)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 13, merge=MERGE)
    pal = pal + [(248, 168, 72), (248, 240, 184)]  # 14: a spark at full heat, 15: its white heart (second frame)
    # 1 outline, 2-3 soot, 4-6 dark leather, 7-9 leather, 10 light leather, 11 spark, 12 brass, 13 bright brass
    assert pal[8] == (128, 96, 72) and pal[10] == (208, 112, 56) and pal[12] == (232, 192, 120), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(30, 50):                        # the sparks in front of the pipe flare ...
        for x in range(0, 9):
            if f2[y][x] == 11: f2[y][x] = 14
            elif f2[y][x] == 12: f2[y][x] = 15
    paint(f2, [(1, 35, 11), (0, 38, 11), (2, 37, 14), (1, 43, 11), (0, 45, 11), (5, 45, 11), (3, 46, 14), (5, 34, 11),
               (8, 34, 14), (1, 48, 11), (5, 38, 15), (6, 44, 14)])               # ... and more fly out
    for x, y in ((12, 40), (13, 40), (14, 40), (12, 41), (13, 41), (14, 41), (15, 41), (13, 42), (14, 42), (15, 42), (14, 43), (15, 43)):
        assert f1[y][x] in (1, 2, 3), (x, y, f1[y][x])
        f2[y][x] = 11                              # the pipe's dark mouth glows
    paint(f2, [(13, 41, 14), (14, 41, 15), (14, 42, 14)])
    return pal, f1, f2, back

def shiny(pal):
    """moss-green leather, pewter fittings and a cold blue spark"""
    s = list(pal)
    for i in (4, 5, 6, 7, 8, 9, 10): s[i - 1] = recolour(pal[i - 1], hue=0.30, sat=0.85, val=1.0)
    for i in (12, 13): s[i - 1] = recolour(pal[i - 1], hue=0.6, set_sat=0.10, val=1.02)
    for i in (11, 14, 15): s[i - 1] = recolour(pal[i - 1], hue=0.57, sat=0.9, val=1.05)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
......111....111......
.....19d91..19d91.....
....19111911911191....
...1999999999999991...
...1911111111111191...
...19aaaaaaaaaaaa91...
..1711aaaaaaaaaa1171..
.17777777777777777771.
1755555555555555555571
1777777771cccc17777771
17555551c1111c15555571
17777771c1bb1c17777771
175555551dddd155555571
.17777777111177777771.
..155555555555555551..
.19911111111111111991.
.1111............1111.
"""
NORTH = """
......111....111......
.....19991..19991.....
....19999911999991....
...1999999999999991...
...1998999999998991...
...1999999999999991...
..17119999999999 1171..
.17777777777777777771.
1755555555cc5555555571
1777777777cc7777777771
17c5555555cc5555555c71
1777777777cc7777777771
1755555555cc5555555571
.177777777cc777777771.
..155555555555555551..
.19911111111111111991.
.1111............1111.
""".replace(' ', '')
WEST = """
......................
........111...........
.......19d91..........
.....11911191111111...
....1999999997c777c71.
...1911111119555555571
...19aaaaaaa9777777771
....1aaaaaa15555555571
b..1111111177777777771
..1ddcccc1555555555571
.b11ccccc1777777777771
..1cccccc1555555555571
b..111111177777777771.
.........15555555551..
........199111111991..
........1111....1111..
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(1, 4)), n, step(n, lift=(17, 20)), w, step(w, 14, lift=(8, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
....#.#..#.#....
...#.#.##.#.#...
................
....###..###....
...####..####...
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
    m = {1: 15, 2: 15, 3: 15, 4: 15, 5: 14, 6: 14, 7: 6, 8: 6, 9: 6, 10: 7, 11: 13, 12: 8, 13: 9, 14: 13, 15: 3}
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
