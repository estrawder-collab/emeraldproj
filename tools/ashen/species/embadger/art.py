"""EMBADGER, the hollow-log badger: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/embadger/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette (the back draft's purple outline strays folded into the blacks);
the second front frame is made here (the embers in the bark flare, the sprout leans). The small pictures (menu icon, map
sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'embadger'
ICON_PAL = 5
MERGE = {(13, 0, 19): (0, 0, 1), (22, 6, 29): (14, 14, 16), (38, 9, 59): (24, 24, 27), (78, 0, 142): (24, 24, 27),
         (1, 0, 2): (0, 0, 1), (5, 0, 7): (0, 0, 1)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 176, 72)]                   # 15: an ember at its hottest (second frame)
    # 1 outline, 2-4 charred wood, 5 dark grey fur, 6 wood, 7 hoop brown, 8 dim ember, 9 grey fur, 10 ember, 11 leaf,
    # 12 light grey, 13 bright leaf, 14 white, 15 flare
    assert pal[9] == (216, 96, 40) and pal[12] == (128, 208, 72), pal
    f1, back = index(f, cmap), index(b, cmap)
    flare = {8: 10, 10: 15}
    f2 = [[flare.get(v, v) for v in row] for row in f1]
    f2 = shifted(f2, dx=-1, rows=(0, 11))          # the sprout's leaves lean a pixel to the left
    return pal, f1, f2, back

def shiny(pal):
    """cold blue embers and a golden sprout"""
    s = list(pal)
    for i in (8, 10, 15): s[i - 1] = recolour(pal[i - 1], hue=0.56, sat=0.9)
    for i in (11, 13): s[i - 1] = recolour(pal[i - 1], hue=0.13, sat=1.0, val=1.08)
    return s

# map sprite, drawn with the battle palette. South and north are symmetric: the left half and the middle column.
SOUTH_H = """
......11...
.....1dd1..
.....1bbd1.
......11bbb
....1111111
..117777777
.1774444444
17744333333
17443113333
1a441511111
17441e555ee
17441e515ee
17741ee555e
.17711ee55e
..11591eee5
..1595.1e11
..15c51.111
..1111.....
"""
NORTH_H = """
......11...
.....1dd1..
.....1bbd1.
......11bbb
....1111111
..117777777
.1774444444
17744222222
17442222222
1a422222222
17422222222
17422222255
17742225555
.1774555c5c
..177445555
...11777777
...15951111
...15c51...
...1111....
"""
WEST = """
.............1..1...
............1d11b1..
............1bdbb1..
.............1b11...
....11.....1111111..
...1551..11744444711
..1ee551174333333a71
.1eee55e1744444aa471
1eee515e174333333371
1ee555ee1744444a4471
115eeeec17433aa33371
.11eeccc174444444471
...1111.11743333371.
.........111111111..
.........1591.15991.
.........15c1.15c91.
.........1111.11111.
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    frames = [s, step(s, lift=(14, 18)), n, step(n, lift=(3, 7)), w, step(w, 14, lift=(9, 12))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
....#..#..#.....
....#..#..#.....
..#..........#..
..#..######..#..
....########....
...##########...
...##########...
...##########...
....########....
.....######.....
................
................
................
................
"""

def icon(ow):
    """the menu icon is the west view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 15, 5: 14, 6: 6, 7: 6, 8: 10, 9: 1, 10: 13, 11: 4, 12: 2, 13: 5, 14: 3, 15: 9}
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
