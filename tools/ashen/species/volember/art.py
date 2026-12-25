"""VOLEMBER, the soot vole: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/volember/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette; the back draft's coat was warmer than the front's, so both views
share the front's coat. The second front frame is made here (the tail's flame flares and spits sparks). The small
pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'volember'
ICON_PAL = 5
MERGE = {(163, 119, 91): (171, 140, 122), (131, 89, 74): (128, 92, 85), (113, 70, 67): (101, 64, 67), (94, 54, 55): (76, 40, 44),
         (223, 199, 155): (218, 198, 160), (175, 142, 117): (198, 158, 133), (217, 159, 129): (198, 158, 133),
         (219, 113, 32): (218, 129, 47), (194, 83, 27): (184, 55, 20), (185, 107, 64): (194, 95, 47)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 232, 160)]                  # 15: the flame's white-hot heart (second frame)
    # 1 outline, 2 maroon, 3 soot grey, 4-5 dark coat, 6 flame red, 7-8 coat shades, 9 hot tail, 10 coat, 11 flame
    # orange, 12 pale coat, 13 flame yellow, 14 cream, 15 flare
    assert pal[5] == (184, 56, 16) and pal[10] == (216, 128, 48) and pal[12] == (240, 184, 104), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    flare = {6: 11, 11: 13, 13: 15}
    for y in range(0, 28):                         # the flame at the tail's tip
        for x in range(44, 64):
            v = f2[y][x]
            if v in flare: f2[y][x] = flare[v]
            elif v == 9 and y <= 16: f2[y][x] = 11
    paint(f2, [(53, 3, 11), (52, 4, 6), (49, 7, 6), (58, 7, 11), (60, 12, 6), (46, 9, 11), (62, 15, 6), (56, 4, 6)])
    return pal, f1, f2, back

def shiny(pal):
    """an ash-grey coat and a cold blue flame"""
    s = list(pal)
    for i in (4, 5, 7, 8, 10, 12): s[i - 1] = recolour(pal[i - 1], hue=0.6, set_sat=0.07, val=1.06)
    for i in (6, 9, 11, 13, 15): s[i - 1] = recolour(pal[i - 1], hue=0.57, sat=0.85, val=1.05)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
.11.......11.........
1331.....1331........
1371111111731........
.1aaaaaaaaaa1....b...
1aaaaaaaaaaaa1...6b..
1ae1aaaaaae1a1..6b6..
1ae1aaaaaae1a1.16db61
1aaaaa11aaaaa1..1961.
17aaeeeeeeaa71...171.
.17eeeeeeee71...171..
.1aeeeeeeeea1..171...
1a7eeeeeeee7a1171....
1a7eeeeeeee7a171.....
.17aeeeeeea7111......
..1aa1111aa1.........
..1771..1771.........
..111....111.........
"""
NORTH = """
.........11.......11.
........1331.....1331
........1371111111731
...b.....1aaaaaaaaaa1
..b6....1aaaaaaaaaaaa
..6b6...1aaaaaaaaaaaa
16bd61..1aaaaaaaaaaaa
.1691...1aaaaaaaaaaaa
.171....17aaaaaaaaa71
..171....17aaaaaaa71.
...171...1aaaaaaaaa1.
....1711a7aaaaaaaa7a1
.....171a7aaaaaaaa7a1
......1117aaaaaaa71..
.........1aa1111aa1..
.........1771..1771..
.........111....111..
"""
WEST = """
.....................
....11...............
...1331..........b...
..11731111.......6b..
.1aaaaaaaa11....6b6..
1aaaaaaaaaaa1..16db61
1e1aaaaaaaaaa1..1961.
1e1aaaaaaaaaa1...171.
11aaaaaaaaaaaa1.171..
.1eeaaaaaaaaaa1171...
.1eeeaaaaaaaaa171....
.1eeeaaaaaa7aa11.....
..1eeaa7aaa7a1.......
..1a11111a1171.......
..1771..17711........
..111...1111.........
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(8, 11)), n, step(n, lift=(9, 12)), w, step(w, 14, lift=(2, 5))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
......#..#......
....#......#....
................
.....######.....
....########....
....########....
.....######.....
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 14, 6: 10, 7: 6, 8: 6, 9: 13, 10: 6, 11: 13, 12: 7, 13: 9, 14: 7, 15: 3}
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
