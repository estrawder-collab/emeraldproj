"""HEARTHULK, the Core warden: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/hearthulk/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here (the furnace in its
chest flares and its eyes heat up). The small pictures (menu icon, map sprite) are drawn by hand below: digits are
palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'hearthulk'
ICON_PAL = 0

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 outline, 2 3 5 6 8 10 12 13 stone (dark -> light), 4 9 soot, 7 11 14 15 the furnace (ember -> white heat)
    assert pal[6] == (120, 48, 32) and pal[10] == (184, 72, 32) and pal[13] == (232, 112, 48) and pal[14] == (248, 200, 88), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(24, 40):                        # the furnace flares: every colour of the heart goes a step hotter
        for x in range(20, 32):
            v = f1[y][x]
            if v == 14 and ((x - 25.5) ** 2 + (y - 31.5) ** 2 <= 20
                            or any(f1[y + dy][x + dx] == 15 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))): f2[y][x] = 15
            elif v == 11: f2[y][x] = 14
            elif v == 7: f2[y][x] = 11
    for x, y in ((18, 15), (20, 15), (25, 14), (27, 15)):    # and the sockets round its eyes glow
        assert f1[y][x] in (4, 9), (x, y, f1[y][x])
        f2[y][x] = 14
    return pal, f1, f2, back

def shiny(pal):
    """pale limestone with a violet furnace"""
    s = list(pal)
    for i in (2, 3, 5, 6, 8, 10, 12, 13): s[i - 1] = recolour(pal[i - 1], hue=0.10, set_sat=0.20, val=1.22, add=0.06)
    for i in (4, 9): s[i - 1] = recolour(pal[i - 1], hue=0.08, set_sat=0.30, val=1.2, add=0.05)
    for i in (7, 11, 14): s[i - 1] = recolour(pal[i - 1], hue=0.77, sat=0.85)
    s[14] = (240, 208, 248)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
........111
...111.1ddd
..1ddd1188a
.1dddaa1f8a
1dddaa81aa8
1ddaa886111
1daa8865222
1aa88652bee
1a88612beff
1a86612beff
1886512beef
18865152bbe
1a865165222
1da86186655
1da861a8651
1dda1.1a81.
1dda1.1a81.
1daa1.1a81.
1aa81.1d81.
.111..111..
"""
NORTH = """
........111
...111.1ddd
..1ddd11dda
.1dddaa1daa
1dddaa81aa8
1ddaa886111
1daa886adda
1aa8865a222
1a8861a235b
1a866182555
1886518235b
18865168222
1a865186a88
1da86186655
1da861a8651
1dda1.1a81.
1dda1.1a81.
1daa1.1a81.
1aa81.1d81.
.111..111..
"""
WEST = """
........11111.......
......11ddddd11.....
..1111ddddddaaa1....
.1ddda1dddddaaaa1...
1dfaa81ddddaaaa881..
1daa881dddaaaa88661.
.188811daaaa8886651.
..12221daaa88866651.
.12bee1daa888666551.
.12eff1da8886665551.
.12bee1da881a866551.
..12221da881a866551.
...1111da8811a86651.
.....1dda881.1a8651.
.....1dda881.1a8651.
....1ddda881.1a8651.
....1ddaa881.1da861.
....1daa8861.1da861.
....1aa88661.1aa861.
.....111111...1111..
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    frames = [s, step(s, 15, lift=(6, 8)), n, step(n, 15, lift=(12, 14)), w, step(w, 13, lift=(5, 10))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
...###....###...
..#####..#####..
..#####..#####..
..#####..#####..
...###....###...
................
................
...###....###...
..#####..#####..
..#####..#####..
...###....###...
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 14, 6: 14, 7: 6, 8: 1, 9: 1, 10: 1, 11: 6, 12: 2, 13: 2, 14: 7, 15: 5}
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
