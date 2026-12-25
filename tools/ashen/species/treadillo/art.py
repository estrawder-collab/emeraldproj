"""TREADILLO, the tread armadillo: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/treadillo/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + the tail light's flash. The back draft came with
rust-brown feet and a long orange tail: clean_back() repaints them in the front's greys (grey feet, grey tail with an
orange tip). The second front frame is made here (the tail light flashes and it blinks).
The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'treadillo'
ICON_PAL = 0
MERGE = {(64, 67, 73): (75, 76, 81)}                    # the back draft's mid grey = the front's
GREY = {(123, 71, 60): (64, 67, 73), (128, 83, 49): (75, 76, 81), (158, 102, 72): (103, 104, 109),
        (188, 114, 62): (114, 115, 119), (194, 133, 68): (114, 115, 119)}

def clean_back(b):
    """the back draft's feet and the base of its tail were rust and orange: the front's greys"""
    b = [row[:] for row in b]
    for y in range(64):
        for x in range(64):
            c = b[y][x]
            if c not in GREY: continue
            feet = (y >= 44 and x >= 22) or (y == 39 and x >= 45)
            tail_base = 40 <= y <= 48 and 12 <= x <= 21
            if feet or tail_base: b[y][x] = GREY[c]
    return b

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = clean_back(load_rgb(os.path.join(HERE, 'src', 'back.png')))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 208, 96)]                   # 15: the tail light at full flash (second frame)
    # 1 outline, 2-6 tyre rubber, 7 inner ear, 8 rust, 9-10 hide, 11 the tail light, 12 warm grey, 13-14 pale hide / claws
    assert pal[2] == (32, 32, 40) and pal[10] == (192, 120, 64) and pal[13] == (208, 200, 192), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(36, 41):                        # the tail light flashes ...
        for x in range(58, 63):
            if f2[y][x] in (11, 14): f2[y][x] = 15
            elif f2[y][x] == 8: f2[y][x] = 11
    paint(f2, [(60, 37, 14), (60, 38, 14)])        # ... round a white-hot filament ...
    for x, y, v in ((60, 34, 11), (60, 33, 15), (58, 35, 15), (57, 34, 11), (62, 35, 15), (63, 34, 11), (63, 38, 15)):
        assert f1[y][x] == 0, (x, y, f1[y][x])
        f2[y][x] = v                               # ... and throws rays
    for x in (18, 19, 20):                         # it blinks: the lid comes down over the eye
        for y in (33, 34, 35, 36):
            if not (x == 18 and y == 33) and not (x == 20 and y == 36): f2[y][x] = 10
    for x in (18, 19, 20): f2[35][x] = 1
    return pal, f1, f2, back

def shiny(pal):
    """red rubber from an old fire engine, sand-coloured hide and a green light"""
    s = list(pal)
    for i in (2, 3, 4, 5, 6): s[i - 1] = recolour(pal[i - 1], hue=0.02, set_sat=0.55, val=1.15, add=0.06)
    for i in (9, 10, 12, 13, 14): s[i - 1] = recolour(pal[i - 1], hue=0.11, set_sat=0.28, val=1.04)
    for i in (11, 15): s[i - 1] = recolour(pal[i - 1], hue=0.36, sat=1.0, val=1.0)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
......11111111......
....113333333311....
...13555555555531...
..1353333333333531..
..1331c133331c1331..
.13331c511115c13331.
.155519aaaaaa915551.
.13331adddddda13331.
.1333ad1dddd1da3331.
.1555adddddddda5551.
.13331adddddda13331.
..133121deed121331..
..15511.1111.11551..
..1e5e1......1e5e1..
..11111......11111..
"""
NORTH = """
......1......1......
.....1c111111c1.....
....115333333511....
...13555555555531...
..1353333333333531..
..1333333333333331..
.135555555555555531.
.133333333333333331.
.133333333333333331.
.135555555555555531.
.133333333333333331.
..1333333553333331..
..1551111991111551..
..1551..1bb1..1551..
..1111...11...1111..
"""
WEST = """
......11...1111111....
.....1c511133533531...
....1c51353353353351..
..119a913353353353351.
.1addda13533533533531.
1ad1dda135335dd533531.
1edddda13533d33d33531.
.11dda135335d33d35331.
...1111335335dd5335351
.....13533533533533591
.....155111111111551b1
.....1e51.......1e511.
.....1111.......1111..
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(2, 6)), n, step(n, lift=(14, 17)), w, step(w, 11, lift=(5, 8))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
...#.#....#.#...
..#.#.#..#.#.#..
................
...###....###...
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
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 14, 6: 14, 7: 1, 8: 6, 9: 1, 10: 1, 11: 7, 12: 11, 13: 2, 14: 3, 15: 5}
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
