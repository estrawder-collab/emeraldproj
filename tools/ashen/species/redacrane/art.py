"""REDACRANE, the shred crane: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/redacrane/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 9 colours + a bright red (the stamp when it flashes). The back draft came
without an outline and in warmer whites: its colours fold into the front's and its rim is inked here. The second front
frame is made here (the stamp flashes and the loose strips lift). The small pictures (menu icon, map sprite) are drawn
by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'redacrane'
ICON_PAL = 0
MERGE = {(27, 25, 24): (14, 13, 13), (52, 35, 18): (14, 13, 13), (100, 65, 42): (76, 74, 72),      # the back's soft rim
         (177, 175, 168): (165, 164, 159), (207, 201, 186): (199, 195, 186), (229, 223, 204): (230, 226, 213),   # its warmer whites
         (203, 131, 124): (157, 47, 49), (227, 199, 183): (199, 195, 186)}                          # the stamp's blurred edge

def ink_rim(g):
    """every pixel on the edge of the picture goes to the outline colour"""
    out = [row[:] for row in g]
    for y in range(64):
        for x in range(64):
            if g[y][x] and any(not (0 <= x + dx < 64 and 0 <= y + dy < 64) or g[y + dy][x + dx] == 0
                               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): out[y][x] = 1
    return out

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 9, merge=MERGE)
    pal = pal + [(232, 64, 56)]                    # 10: the stamp, flashing
    # 1 outline, 2 3 5 6 7 folds (dark -> light), 4 the stamp, 8 9 paper
    assert pal[3] == (152, 48, 48) and pal[8][0] >= 224, pal
    f1, back = index(f, cmap), ink_rim(index(b, cmap))
    f2 = shifted(f1, dy=-1, rows=(12, 24), cols=(58, 63))      # the loose strips of the wing lift ...
    f2 = shifted(f2, dy=-1, rows=(26, 34), cols=(52, 57))      # ... and the ones under it
    for y in range(64):                            # ... and the stamp flashes
        for x in range(64):
            if f2[y][x] == 4: f2[y][x] = 10
    return pal, f1, f2, back

def shiny(pal):
    """blacked-out pages: charcoal paper with pale creases, the stamp still red"""
    s = list(pal)
    for i, v in ((2, 136), (3, 112), (5, 96), (6, 80), (7, 64), (8, 48), (9, 36)): s[i - 1] = (v, v, v + 8)
    s[3] = (216, 48, 48); s[9] = (248, 136, 120)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
111........
1991.......
19991.....1
.19991...18
.199991.111
..199991199
...19999119
....1999189
....1666619
.....188819
......18881
.......1888
.......1611
.......161.
.......161.
.......161.
......1661.
......1111.
"""
NORTH = """
111........
1991.......
19991.....1
.19991...18
.199991..18
..199991.18
...19999118
....1999188
....1666188
.....188188
......18818
.......1881
.......1611
.......161.
.......161.
.......161.
......1661.
......1111.
"""
WEST = """
...........1..........
..........191.......1.
...111....1991.....11.
..19991...19991...191.
.191991..1994491.1981.
111.1991.19944991981..
.....199199999991881..
......19199999999181..
......1916666666611...
.....1988888888871....
......18888888771.....
.......188888771......
........1111111.......
........161.161.......
........161.161.......
........161.161.......
........161.161.......
........111.111.......
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST.replace(' ', '1'))
    frames = [s, step(s, 12, lift=(7, 9)), n, step(n, 12, lift=(11, 13)), w, step(w, 12, lift=(8, 10))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.......#........
.......#........
.......#........
....#..#..#.....
.....#.#.#......
......###.......
.......#........
.......#........
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 14, 3: 14, 4: 6, 5: 1, 6: 1, 7: 2, 8: 2, 9: 3, 10: 6}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=27), place(b, bottom=27)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    pal = pal + [(255, 0, 255)] * (15 - len(pal)); sh = shiny(pal)
    return dict(folder=FOLDER, pal=pal, shiny=sh, front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
