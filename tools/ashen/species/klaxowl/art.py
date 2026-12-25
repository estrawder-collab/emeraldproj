"""KLAXOWL, the siren owl: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/klaxowl/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + the pale yellow of its sound marks. The back draft came
out blue: MERGE folds its blues into the front's slate greys. The second front frame is made here (the sirens sound:
marks fly off both horns and the pupils go wide).
The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'klaxowl'
ICON_PAL = 2
MERGE = {(0x65, 0x81, 0x9c): (0x7f, 0x88, 0x91), (0x52, 0x6d, 0x89): (0x68, 0x73, 0x82), (0x44, 0x59, 0x74): (0x56, 0x5c, 0x6b),
         (0x27, 0x35, 0x4d): (0x3e, 0x41, 0x4f), (0x15, 0x21, 0x35): (0x27, 0x1e, 0x22), (0x0d, 0x10, 0x1c): (0x11, 0x0a, 0x0b)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 240, 160)]                  # 15: the sound marks (second frame)
    # 1 outline, 2 soot, 3 the horns' dark mouths, 4 6 7 10 slate plumage, 5 9 11 brass, 8 rust / beak / feet,
    # 12 14 the face disc, 13 the eyes
    assert pal[9] == (128, 136, 144) and pal[10] == (184, 144, 96) and pal[12] == (224, 200, 112), pal
    f1, back = index(f, cmap), index(b, cmap)
    back = [[11 if v == 13 else v for v in row] for row in back]     # the back draft's horn rims shone in the eyes' yellow
    f2 = [row[:] for row in f1]
    marks = [(3, 4, 13), (2, 3, 15), (1, 2, 15), (9, 3, 13), (9, 2, 15), (9, 1, 15), (15, 4, 13), (16, 3, 15), (17, 2, 15),
             (46, 4, 13), (45, 3, 15), (44, 2, 15), (52, 3, 13), (52, 2, 15), (52, 1, 15), (58, 4, 13), (59, 3, 15), (60, 2, 15)]
    for x, y, v in marks:
        assert f1[y][x] == 0, (x, y, f1[y][x])
        f2[y][x] = v                               # the sirens sound
    for x in (20, 21, 31, 32, 33):                 # the pupils go wide
        for y in (25, 26, 27, 28):
            assert f1[y][x] in (1, 11, 13, 14), (x, y, f1[y][x])
            f2[y][x] = 1
    return pal, f1, f2, back

def shiny(pal):
    """fire-engine red feathers and chromed horns"""
    s = list(pal)
    for i in (4, 6, 7, 10): s[i - 1] = recolour(pal[i - 1], hue=0.995, set_sat=0.66, val=1.18, add=0.04)
    for i in (3, 5, 9, 11): s[i - 1] = recolour(pal[i - 1], hue=0.58, set_sat=0.10, val=1.12, add=0.05)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
.111.......
1b9b1..1111
19391.1aaaa
1b9b11aaaaa
.1111aeeeee
...1aedddee
...1aed1dee
...1aeddde8
...1aaeeeee
..1aaaaaaaa
.167aaaaaaa
.167aaaaaaa
.1667aaaaaa
..166777777
...11666666
.....118811
......1881.
......1111.
"""
NORTH = """
.111.......
19b91..1111
1b9b1.1aaaa
19b911aaaaa
.11117aaaaa
...17aaaaaa
...17aaaaaa
...17aaaaaa
...167aaaaa
..1667aaaaa
.1667aaaaa7
.1667aaaa76
.1667aaaa76
..16677a766
...11666666
.....111141
........141
.........11
"""
WEST = """
........111.........
...11111b9b1........
..1eeea19391aa1.....
.1eddde1b9b1aaa1....
.1ed1dea1111aaaa1...
18edddeaaaaaaaaaa1..
.11eeeeaaaaaaaaaa1..
..1aaaaaaaaaaaaaaa1.
..1aaaaa7777777aaa1.
..1aaaa766666667aa1.
..1aaaa7666666667a11
..17aaaa766666667641
...17aaaa77777776441
....1677aaaaaa66111.
.....11666666611....
.......18811881.....
......1881.1881.....
......1111.1111.....
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    frames = [s, step(s, 15, lift=(6, 9)), n, step(n, 15), w, step(w, 15, lift=(6, 9))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
....#.#..#.#....
....#.#..#.#....
.....#....#.....
.....#....#.....
....###..###....
.....#....#.....
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 2: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 6, 6: 14, 7: 14, 8: 10, 9: 6, 10: 1, 11: 7, 12: 7, 13: 9, 14: 3, 15: 3}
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
