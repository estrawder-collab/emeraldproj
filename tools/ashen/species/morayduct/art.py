"""MORAYDUCT, the pipe-junction moray (GASKEEL grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/morayduct/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: a slow blink. The
small pictures (menu icon, map sprite) are drawn by hand below (GASKEEL's head grown and risen out of a length of pipe,
its tail out of the far end): digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'morayduct'
ICON_PAL = 3

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 outline, 3 4 7 10 the pipes, 5 8 11 12 the eel, 6 9 the gasket, 13 14 the belly, 15 eye and teeth
    assert pal[11] == (88, 168, 144) and pal[8] == (192, 72, 64) and pal[9] == (160, 96, 72) and pal[13] == (232, 208, 128), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(22, 27):                                                     # a slow blink
        for x in range(19, 23):
            if f1[y][x] in (15, 3, 1): f2[y][x] = 12
    for x in range(19, 23): f2[24][x] = 2
    return pal, f1, f2, back

def shiny(pal):
    """a salmon-pink eel in pipes green with verdigris, with a navy gasket (GASKEEL's colours)"""
    s = list(pal)
    for i in (5, 8, 11, 12): s[i - 1] = recolour(pal[i - 1], hue=0.98, sat=0.95, val=1.25, add=0.08)
    for i in (3, 4, 7, 10): s[i - 1] = recolour(pal[i - 1], hue=0.44, sat=0.75, val=0.95)
    for i in (6, 9): s[i - 1] = recolour(pal[i - 1], hue=0.62, sat=0.9, val=0.75)
    return s

SOUTH = """
........1111111........
......11ccccccc11......
.....1ccccccccccc1.....
....1ccf1ccccc1fcc1....
....1ccffcccccffcc1....
....1ccccccccccccc1....
....1c1fffffffff1c1....
....1cc111111111cc1.11.
.....1ddddddddddd1.1cb1
.....1699999999961..1b1
.....1666666666661..1b1
....1a77777777777a1.1b1
.1111aaaaaaaaaaaaa1111.
1a7177777777777777717a1
1a7177774777777747717a1
1a7177777777777777717a1
17714444444444444441771
.111111111111111111111.
"""
NORTH = """
........1111111........
......11ccccccc11......
.....1ccccccccccc1.....
....1ccccccccccccc1....
....1ccbbbbbbbbbcc1....
....1ccccccccccccc1....
....1ccbbbbbbbbbcc1....
.11.1ccccccccccccc1....
1bc1.1ccccccccccc1.....
1b1..1699999999961.....
1b1..1666666666661.....
1b1.1a77777777777a1....
.1111aaaaaaaaaaaaa1111.
1a7177777777777777717a1
1a7177774777777747717a1
1a7177777777777777717a1
17714444444444444441771
.111111111111111111111.
"""
WEST = """
...........11111111....
..11111.111aaaaaaaa11..
.1ccccc1961aaa77777771.
1ccccccc961a7777777771.
1cf1cccc961a7774477771.
1cffcccb961a7774477771.
1ccccccb961a7777777771.
11fffffc9617747777777c1
1c11111c9617777777477c1
1ddddddb9617777777477c1
111111db961477777774bc1
.111111d6614444444441c1
..1111111111111111111c1
...................1bc1
..................1bc1.
...............1118c1..
..............1ccb811..
..............111111...
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    s2 = rise(s, 12); n2 = rise(n, 12)                 # it rears a pixel higher out of the pipe
    w2 = shifted(w, dx=-1, rows=(13, 17))              # the tail flicks
    return [place(f, bottom=29) for f in (s, s2, n, n2, w, w2)]

FOOT = """
................
................
................
................
....########....
...##########...
...##......##...
...##......##...
...##......##...
...##########...
....########....
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 3: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 4, 6: 8, 7: 9, 8: 4, 9: 8, 10: 9, 11: 5, 12: 5, 13: 12, 14: 11, 15: 3}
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
