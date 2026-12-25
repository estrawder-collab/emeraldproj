"""STRAWISP, the chaff fox: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/strawisp/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette. The back draft drew part of the tail's embers in purple and left
purple specks on the cut-out's edge: the embers are folded into the ember colours, the specks into the outline.
The second front frame is made here (the embers flare and throw sparks). The small pictures (menu icon, map sprite)
are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'strawisp'
ICON_PAL = 5
EMBER = {(175, 14, 133): (218, 118, 50), (156, 23, 179): (218, 118, 50), (176, 27, 99): (210, 80, 12),
         (119, 14, 63): (163, 54, 8), (82, 0, 123): (163, 54, 8)}

def clean_back(b):
    for y, row in enumerate(b):
        for x, c in enumerate(row):
            if c in EMBER: row[x] = EMBER[c] if (x <= 18 and y <= 27) else (8, 0, 3)
    return b

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = clean_back(load_rgb(os.path.join(HERE, 'src', 'back.png')))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(248, 216, 120)]                  # 15: an ember at its hottest (second frame)
    # 1 outline, 2-3 dark brown, 4 twine, 5-6 shaded straw, 7 dim ember, 8 straw shade, 9 ember, 10 straw, 11 bright
    # ember, 12 pale straw, 13 lightest straw, 14 eye glint, 15 flare
    assert pal[6] == (176, 72, 24) and pal[10] == (216, 120, 48) and pal[12] == (232, 200, 128), pal
    f1, back = index(f, cmap), index(b, cmap)
    flare = {7: 9, 9: 11, 11: 15}
    f2 = [[flare.get(v, v) for v in row] for row in f1]
    # sparks leave the tail's tip
    paint(f2, [(52, 11, 11), (53, 12, 15), (50, 9, 9), (57, 14, 15), (58, 15, 11), (60, 16, 9), (61, 22, 11),
               (62, 24, 9), (47, 17, 11), (46, 18, 9)])
    return pal, f1, f2, back

def shiny(pal):
    """fresh green hay and cold blue embers"""
    s = list(pal)
    for i in (5, 6, 8, 10, 12, 13): s[i - 1] = recolour(pal[i - 1], hue=0.22, sat=0.85)
    for i in (2, 3): s[i - 1] = recolour(pal[i - 1], hue=0.25, sat=0.8)
    for i in (7, 9, 11): s[i - 1] = recolour(pal[i - 1], hue=0.56, sat=0.9, val=1.05)
    s[14] = (200, 240, 248)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
.1..........1.......
1d1........1d1......
1dc1......1cd1......
1d8c1....1c8d1......
1d8cc1111cc8d1......
1dccddddddccd1......
1dddddddddddd1...b..
1dd1dddddd1dd1..b9..
1dd1dddddd1dd1..9b9.
1cddddd1ddddc1.1b971
.1ccddddddcc1.1dc971
..11cccccc11.1dca91.
..1a444444a11dca11..
.1acdcddcdca1ca1....
.1acdcddcdca1a1.....
.1a8cdccdc8a11......
..1a811118a1........
..1c81..18c1........
..111....111........
"""
NORTH = """
.......1..........1.
......1d1........1d1
......1dc1......1cd1
......1dcc1....1ccd1
......1dccc1111cccd1
......1dcccddddcccd1
..b...1ddcddddddcdd1
..9b..1ddcdcddcdcdd1
.9b9..1cdcdcddcdcdc1
179b1.1ccdcdccdcdcc1
179cd1.1cccccccccc1.
.19acd1.11cccccc11..
..11acd11a444444a1..
....1ac1acdcddcdca1.
.....1a1acdcddcdca1.
......11a8cdccdc8a1.
........1a811118a1..
........1c81..18c1..
........111....111..
"""
WEST = """
....................
....1...1...........
...1d1.1d1..........
...1dc11cd1.........
...1d8c1c8d1.....b..
..1dd8cdd8d1....b9..
.1ddddddddd1....9b9.
1dd1ddddddd1...1b971
1dddddddddc1..1dc971
.11dddddcc1..1dca91.
...1111cc111.1dca1..
......1a4a441dca1...
.....1acdcdcdca1....
.....1acdcdcdca1....
.....1a8cdcdc8a1....
.....1a81111a81.....
.....1c81..1c81.....
.....1111..1111.....
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(8, 11)), n, step(n, lift=(8, 11)), w, step(w, 15, lift=(5, 8))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.....##..##.....
.....##..##.....
...#........#...
..##........##..
..##..####..##..
.....######.....
....########....
....########....
.....######.....
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 14, 5: 6, 6: 6, 7: 10, 8: 6, 9: 10, 10: 6, 11: 13, 12: 6, 13: 7, 14: 3, 15: 9}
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
