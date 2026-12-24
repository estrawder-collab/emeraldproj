"""PAPYRE, the lantern moth: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/papyre/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette; the second front frame is made here (wings two pixels down, the
lantern flaring). The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'papyre'
ICON_PAL = 5

# ------------------------------------------------------------------ battle pictures
def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(248, 232, 168)]                  # 15: the lantern's core when it flares (second frame)
    # 1 outline, 2-4 dark greys, 5 lantern rim, 6 newsprint lines, 7 body grey, 8 orange, 9 light grey, 10 bright orange,
    # 11 beige, 12-13 lantern yellows, 14 cream, 15 flare
    assert pal[4] == (160, 96, 72) and pal[13] == (224, 200, 160), pal
    f1, back = index(f, cmap), index(b, cmap)
    flare = {5: 8, 8: 10, 10: 12, 12: 13, 13: 15}
    f2 = [[flare.get(v, v) for v in row] for row in f1]
    # the right upper wing (everything right of the head, above the line between the two right wings) drops two
    # pixels behind the lower wing; the left wing drops two pixels behind the head
    f2 = move_under(f2, lambda x, y: x >= 36 and 5 <= y <= 26, 0, 2, clip=(36, 0, 63, 26))
    edge = {8: 8, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15, 15: 16, 16: 17, 17: 17, 18: 16, 19: 15, 20: 14, 21: 13}
    f2 = move_under(f2, lambda x, y: 8 <= y <= 29 and x <= edge.get(y, 12), 0, 2)
    return pal, f1, f2, back

def shiny(pal):
    """a moth of blank paper with a cold blue lantern"""
    s = list(pal)
    for i in (5, 8, 10, 12, 13, 15):               # the lantern: orange -> blue-green
        s[i - 1] = recolour(pal[i - 1], hue=0.52, sat=0.85)
    for i in (11, 14):                             # wings: cream -> cold white
        s[i - 1] = recolour(pal[i - 1], sat=0.25, val=1.06)
    s[6 - 1] = recolour(pal[6 - 1], hue=0.6, sat=0.45, val=1.1)   # newsprint lines: faded blue-grey ink
    return s

# ------------------------------------------------------------------ small pictures (hand-drawn)
# map sprite, drawn with the battle palette. South and north are symmetric: the left half and the middle column.
SOUTH_H = """
......1......
......31.....
.111...31....
1eee1.....111
1e6ee1...1777
1eeeee1.17e17
1e666e1.17117
.1eeee1117799
.1e66eb1.1999
..1eeb1144111
...111..158ac
.......158acd
......15a5cdd
......15a5cdd
......15a5cdd
.......158acd
........158ac
.........1111
"""
NORTH_H = """
......1......
......31.....
.111...31....
1eee1.....111
1e6ee1...1777
1eeeee1.17777
1e666ee117744
.1eeeeb1.1744
.1e666b1.1444
..1eeb1144111
...111..158aa
.......158aac
......15a5acc
......15a5acc
......15a5acc
.......158aac
........158aa
.........1111
"""
WEST = """
.............1111.....
...1.1.....11eeee1....
...3131...1eee66ee1...
..1131311.1eeeeeeee1..
.177777771e66666eee1..
17e1777771eeeeeeeeb1..
1711797741e6666eeb1...
1779977441eeeeebb1....
.1499974411bbbb11.....
..144444b61111........
...1158acc851.........
...158acddca51........
...15a5cddc5a1........
...15a5cddc5a1........
...15a5cddc5a1........
...158acddca51........
....158acc851.........
.....1111111..........
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    glow = {12: 13, 13: 15, 10: 12}
    def flap(g, wings):
        """second frame: the wings one pixel down, the lantern's core brighter"""
        out = [row[:] for row in g]
        for x0, x1, y0, y1 in wings:
            out = move_under(out, lambda x, y: x0 <= x <= x1 and y0 <= y <= y1, 0, 1)
        return [[glow.get(v, v) if y >= 10 else v for v in row] for y, row in enumerate(out)]
    frames = [s, flap(s, ((0, 6, 2, 10), (18, 24, 2, 10))), n, flap(n, ((0, 7, 2, 10), (17, 24, 2, 10))), w, flap(w, ((10, 19, 0, 8),))]
    return [place(f, bottom=27) for f in frames]       # it hovers: two rows clear of the ground

FOOT = """
................
................
................
................
................
................
................
................
................
................
................
................
................
................
................
................
"""     # it never lands: no footprint (like the other moths)

def icon(ow, pal):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 10, 6: 6, 7: 1, 8: 10, 9: 2, 10: 13, 11: 6, 12: 13, 13: 9, 14: 7, 15: 3}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=26), place(b, bottom=27)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow, pal)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
