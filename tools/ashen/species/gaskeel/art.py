"""GASKEEL, the pipe eel: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/gaskeel/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here (a slow blink: both
eyes shut to a slit). The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'gaskeel'
ICON_PAL = 3

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 outline, 2 4 6 8 11 the pipe (rust, dark -> light), 3 soot, 5 7 10 13 14 the eel, 9 12 the gasket, 15 belly and eyes
    assert pal[8] == (168, 48, 56) and pal[12] == (88, 144, 136) and pal[14] == (216, 200, 168), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(22, 29):                        # a slow blink: the near eye ...
        for x in range(18, 25):
            if f1[y][x] == 15 or (x, y) in ((22, 24), (21, 25), (22, 25), (23, 25), (21, 26), (22, 26), (23, 26), (22, 27), (21, 27)): f2[y][x] = 13
    for x in range(18, 25): f2[25][x] = 1
    for y in range(22, 28):                        # ... and the far one
        for x in range(5, 10):
            if f1[y][x] in (15, 10, 3, 5) or (x in (7, 8) and f1[y][x] == 1): f2[y][x] = 13
    for x in range(5, 9): f2[25][x] = 1
    return pal, f1, f2, back

def shiny(pal):
    """a salmon-pink eel in a pipe green with verdigris, with a navy gasket"""
    s = list(pal)
    for i in (5, 7, 10, 13, 14): s[i - 1] = recolour(pal[i - 1], hue=0.98, sat=0.95, val=1.25, add=0.08)
    for i in (2, 4, 6, 8, 11): s[i - 1] = recolour(pal[i - 1], hue=0.44, sat=0.75, val=0.95)
    for i in (9, 12): s[i - 1] = recolour(pal[i - 1], hue=0.62, sat=0.9, val=0.75)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
.....1111
...11bbbb
..1bb8888
.1b811111
1b81ddddd
1b1fffddd
1b1f1fddd
1b1fffddd
1b1dddddd
181111111
181ffffff
181aaafff
.19cccccc
.18999999
..1b88888
...114444
.....1111
"""
NORTH = """
.....1111
...11bbbb
..1bb8888
.1b888688
1b8888888
1b8868888
1b8888888
188888868
188688888
188888888
184888888
184488688
.14448888
.11444444
..11444dd
....111dd
......1ad
.......1d
.......11
"""
WEST = """
..........1111111....
..1111.111bbbbbbb11..
.1dddd1c91bbb8888881.
1ddddddc91b888888881.
1ffddddc91b888688881.
11fddddc91b888888881.
1ffddddc91886888888d1
1ddddddc91888888688d1
11111ddc9148888884dd1
.1fffad991444444441d1
..11111111111111111d1
.................1dd1
................1dd1.
..............11ad1..
.............1dda11..
.............11111...
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    s2 = shifted(s, dy=-1, rows=(0, 15)); n2 = shifted(n, dy=-1, rows=(0, 14)); w2 = shifted(w, dy=-1, rows=(0, 10))
    return [place(f, bottom=29) for f in (s, s2, n, n2, w, w2)]

FOOT = """
................
................
................
......####......
.....#....#.....
....#......#....
....#......#....
....#......#....
....#......#....
.....#....#.....
......####......
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 3: battle palette number -> icon palette number"""
    m = {1: 15, 2: 14, 3: 14, 4: 14, 5: 4, 6: 8, 7: 4, 8: 9, 9: 8, 10: 4, 11: 9, 12: 7, 13: 5, 14: 5, 15: 11}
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
