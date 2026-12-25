"""SONANGLER, the recorder angler: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/sonangler/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 13 colours + two reds of its own for the beacon lamp (the drafts' lamp
reds sat among the body's oranges and came out brown). The second front frame is made here (the lamp pings: it lights
up and throws rays). The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'sonangler'
ICON_PAL = 0
RED, GLOW = (200, 40, 48), (248, 128, 104)
MERGE = {RED: (125, 48, 39), GLOW: (193, 110, 77)}     # kept out of the count: they get entries 14 and 15

def relamp(g, box, red, glow):
    """the lamp's own pixels, by place: its reds -> RED, its highlights -> GLOW"""
    x0, y0, x1, y1 = box
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if g[y][x] in red: g[y][x] = RED
            elif g[y][x] in glow: g[y][x] = GLOW
    return g

def battle():
    f = relamp(load_rgb(os.path.join(HERE, 'src', 'front.png')), (9, 10, 17, 18), ((196, 43, 44),), ((193, 110, 77), (219, 181, 155)))
    b = relamp(load_rgb(os.path.join(HERE, 'src', 'back.png')), (41, 9, 52, 18), ((190, 58, 62), (140, 28, 45)), ((223, 130, 99),))
    pal, cmap = quantize([f, b], 13, merge=MERGE)
    pal = pal + [RED, GLOW]; cmap[RED] = 14; cmap[GLOW] = 15
    # 1 outline, 2 the mouth, 3 5 7 8 9 11 12 the case (dark -> light), 4 6 10 fins and stalk, 13 stripes and teeth, 14 15 the lamp
    assert pal[10] == (240, 112, 40) and pal[12] == (224, 208, 192) and pal[3] == (64, 64, 64), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(10, 19):                        # the lamp pings: it lights up ...
        for x in range(9, 18):
            v = f1[y][x]
            if v == 15: f2[y][x] = 13
            elif v == 14: f2[y][x] = 15
            elif v in (5, 7, 9) and (x, y) != (12, 11): f2[y][x] = 14
    for x, y in ((7, 14), (8, 14), (18, 14), (19, 14), (13, 19), (13, 20), (8, 10), (9, 11), (8, 18), (9, 17)):   # ... and throws rays
        assert f1[y][x] == 0, (x, y, f1[y][x])
        f2[y][x] = 15
    return pal, f1, f2, back

def shiny(pal):
    """a real black box: a charcoal case with yellow stripes and a green lamp"""
    s = list(pal)
    for i, v in ((3, 28), (5, 40), (7, 52), (8, 64), (9, 72), (11, 88), (12, 120)): s[i - 1] = (v, v, v + 8)
    s[12] = (248, 216, 72)
    s[13] = (56, 200, 104); s[14] = (176, 248, 192)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
.......11
......1ef
......1ee
....11114
..11bbbbd
.1bbcbbbd
1bb1dbbbb
1bbbbbbbb
1b1111111
181d2d2d2
181222222
181222222
181d2d2d2
1b1111111
18bbbbbbb
.188bb8bb
..1188888
....11111
"""
NORTH = """
.......11
......146
......144
....11144
..11bbbd4
.1bbbbdb4
1bbbbdbb4
1bbbbdb14
1bbbdbb14
18bbdbb14
18bbdb146
18bbdb144
188bdb144
188b8b146
1888d8814
.18888811
..1188888
....11111
"""
WEST = """
....11111............
...14...141..........
..1ee1...141.11......
..1fe1....1411441....
...11..1111b114441...
......1bbbdbbbb1441..
.....1bd1bbdbbbbb11..
....1bbbbbbbdbbbbb1.1
...11111bbbbdbbbb8141
...1d2d21bbbdbbb81441
...122221bb8dbb881461
...1d2d21b88d88881441
...11111b888d88881.11
....1bb8888d88881....
.....11888858811.....
.......11111111......
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    s2 = shifted(s, dy=-1, rows=(0, 3)); n2 = shifted(n, dy=1, rows=(0, 2)); w2 = shifted(w, dy=-1, rows=(0, 3), cols=(0, 8))
    return [place(f, bottom=29) for f in (s, s2, n, n2, w, w2)]

FOOT = """
................
................
.......##.......
......####......
.....######.....
....########....
....########....
.....######.....
......####......
.....##..##.....
....##....##....
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 6, 6: 1, 7: 6, 8: 6, 9: 6, 10: 1, 11: 7, 12: 7, 13: 3, 14: 6, 15: 11}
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
