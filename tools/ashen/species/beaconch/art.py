"""BEACONCH, the lighthouse snail: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/beaconch/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette. The back draft drew a spiral shell where the head is (the front
view has none: the lighthouse IS its shell), so the spiral is painted out here. The second front frame is made here too
(the lamp flashes, two beams, the snail blinks). The small pictures (menu icon, map sprite) are drawn by hand below:
digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'beaconch'
ICON_PAL = 3

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(255, 248, 200)]                  # 15: the lamp at full flash (second frame)
    # 1-2 outlines, 3 lantern-room iron, 4 slate line, 5-7 reds, 8 window bars, 9-10 blue shades, 11 cream shade,
    # 12 light blue, 13 lamp yellow, 14 white, 15 flash
    assert pal[12] == (248, 200, 120) and pal[11] == (160, 192, 208), pal
    f1, back = index(f, cmap), index(b, cmap)
    # ---- back: no spiral. Its lines (9, 4) and the shade inside the curl (10) take the head's own blues
    for y in range(33, 49):
        for x in range(17, 37):
            v = back[y][x]
            if v in (9, 4): back[y][x] = 10 if (y >= 46 or x >= 35) else 12
            elif v == 10 and 26 <= x <= 34 and y <= 45: back[y][x] = 12
    # ---- front, second frame
    f2 = [row[:] for row in f1]
    for y in range(8, 13):                         # the lamp room flashes
        for x in range(39, 50):
            if f2[y][x] == 13: f2[y][x] = 15
    for side in (-1, 1):                           # two dithered beams out of the lamp room
        for d in range(1, 10):
            x = (38 - d) if side < 0 else (50 + d)
            h = 0 if d <= 2 else 1 if d <= 5 else 2
            for y in range(10 - h, 10 + h + 1):
                if y == 10 or (x + y) % 2 == 0:      # a solid core, dithered edges
                    assert f2[y][x] == 0, (x, y)
                    f2[y][x] = 13
    for x0, x1 in ((8, 14), (21, 28)):             # it blinks: the whites and pupils close to a lid
        for y in range(41, 44):
            for x in range(x0, x1 + 1):
                if f2[y][x] in (14, 11) or (y == 41 and f2[y][x] == 1 and x not in (x0 - 1, x1 + 1)): f2[y][x] = 12
    return pal, f1, f2, back

def shiny(pal):
    """a sea-green lighthouse (green bands, a pale green lamp) on a sand-pink snail"""
    s = list(pal)
    for i in (5, 6, 7): s[i - 1] = recolour(pal[i - 1], hue=0.44, sat=0.9)          # red bands -> sea green
    for i in (9, 10, 12): s[i - 1] = recolour(pal[i - 1], hue=0.03, sat=1.1, val=1.04)   # blue body -> sand pink
    for i in (13, 15): s[i - 1] = recolour(pal[i - 1], hue=0.30, sat=0.8)           # lamp -> pale green
    return s

# map sprite, drawn with the battle palette. South and north are symmetric: the left half and the middle column.
SOUTH_H = """
.........1
........17
.......177
.......1de
.......1de
......1333
.......1ee
.11....177
1ca1...177
1aa1..1111
.1a1.1cccc
..1a1ccccc
....1c11cc
....1ce1cc
....1acc99
..111aaccc
.1ccaaaaaa
1ccccccccc
1eeccccccc
.111111111
"""
NORTH_H = """
.........1
........17
.......177
.......1dd
.......1dd
......1333
.......1ee
.11....177
1ca1...177
1aa1..11ee
.1a1.1c1ee
..1a1cc177
....1cc177
....1cc1ee
....1cc1ee
..111ac177
.1ccaa1333
1ccccccccc
1accccccca
.111111111
"""
WEST = """
.............1.....
............171....
...........17771...
...........1ded1...
...........1ded1...
..........1333331..
..11..11...1eeb1...
.1ca1.1ca1.17761...
.1aa1.1aa1.17761...
..1a1111a1.1eeb1...
..1cccccca11eeb1...
.1cccccccca177761..
.1c11cc11ca177761..
.1ce1cce1caa1eeb1..
.1acccccccaaaeeb11.
..1aacccaaaa9777a91
..1cccaaaaaaa9aaa91
.1cccccccccaaaaaa1.
.1eeccccccccccca1..
..11111111111111...
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    def crawl(g):
        """second frame: the snail stretches up a pixel and the lamp flashes"""
        return [[15 if v == 13 else v for v in row] for row in step(g, len(g) - 3)]
    frames = [s, crawl(s), n, crawl(n), w, crawl(w)]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.....######.....
...##########...
..############..
..############..
..############..
...##########...
....########....
.....######.....
......####......
................
................
................
................
"""     # a snail leaves one wide smear

def icon(ow):
    """the menu icon is the west view on shared icon palette 3: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 4, 5: 8, 6: 8, 7: 8, 8: 9, 9: 4, 10: 5, 11: 2, 12: 6, 13: 10, 14: 3, 15: 11}
    a = [[m[v] if v else 0 for v in row] for row in ow[4]]
    b = [[m[v] if v else 0 for v in row] for row in ow[5]]
    return place(a, bottom=28), place(b, bottom=28)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
