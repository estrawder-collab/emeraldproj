"""SLAGAPACE, the slag tortoise: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/slagapace/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + the seams at full heat. The second front frame is made
here (the seams between its shell plates flare and sparks lift off).
The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'slagapace'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(248, 184, 80)]                   # 15: a seam at full heat (second frame)
    # 1 outline, 2 4 scorched brown, 3 5 7 slag plates, 6 8 10 12 14 hide, 9 11 13 the molten seams
    assert pal[6] == (56, 64, 64) and pal[12] == (232, 104, 40) and pal[13] == (184, 160, 120), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(1, 63):                         # the seams flare: their cores go to full heat ...
        for x in range(1, 63):
            v = f1[y][x]
            if v == 13 and sum(1 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if f1[y + dy][x + dx] == 13) >= 3: f2[y][x] = 15
            elif v == 11: f2[y][x] = 13            # ... and the glow spreads into the plates' edges
    for x, y, v in ((26, 4, 13), (33, 2, 15), (33, 3, 13), (41, 3, 13), (22, 6, 15), (46, 7, 13), (38, 1, 13)):
        assert f1[y][x] == 0, (x, y, f1[y][x])
        f2[y][x] = v                               # sparks lift off
    return pal, f1, f2, back

def shiny(pal):
    """copper slag: the seams burn green, the hide is ash grey"""
    s = list(pal)
    for i in (9, 11, 13, 15): s[i - 1] = recolour(pal[i - 1], hue=0.40, sat=0.95, val=0.98)
    for i in (6, 8, 10, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.60, set_sat=0.08, val=1.02)
    for i in (2, 4): s[i - 1] = recolour(pal[i - 1], hue=0.60, set_sat=0.10, val=1.0)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
......11111
....117d777
...1777d777
..1777d7777
.17757d7777
.1777dddddd
1777d77777d
1775d77577d
177d577777d
.1355551111
.11331ceeee
1ac11ce1eee
1acc1ceeeee
1aac11c2222
.1111.1cccc
.......1111
"""
NORTH = """
......11111
....117d777
...1777d777
..1777d7777
.17757d7777
.1777dddddd
1777d77777d
1775d77577d
177d577777d
.1355555555
.1133333333
1ac1111111c
1aac1....1c
.1111.....1
"""
WEST = """
.........11111111.....
.......117777d777711..
......1777777d7777771.
.....1777dddddddd7771.
....1777d777d7777d771.
....177d7777d77577d771
.11117d77777d777577d71
1eeec1d57777d777775771
1e1eec1555555555555531
1eeeecc133333333333311
12222cc11ac11111ac1c1.
.1cccc1.1ac1...1ac1...
..1111..1111...1111...
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    frames = [s, step(s, lift=(1, 4)), n, step(n, lift=(16, 19)), w, step(w, 10, lift=(8, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
...#.#....#.#...
..#.#.#..#.#.#..
................
..#####..#####..
..#####..#####..
..#####..#####..
...###....###...
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 15, 5: 15, 6: 14, 7: 14, 8: 6, 9: 10, 10: 6, 11: 10, 12: 6, 13: 13, 14: 7, 15: 9}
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
