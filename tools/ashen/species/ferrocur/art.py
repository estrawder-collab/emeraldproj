"""FERROCUR, the rail hound: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/ferrocur/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 13 colours + two for its lens eye, which is painted here (the drafts'
few eye pixels fold into the rust). The second front frame is made here (the lens flares like a signal lamp).
The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'ferrocur'
ICON_PAL = 0
MERGE = {(168, 66, 20): (146, 74, 44), (196, 104, 55): (146, 74, 44), (219, 217, 217): (161, 159, 157)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 13, merge=MERGE)
    pal = pal + [(240, 128, 48), (248, 240, 216)]  # 14: the lens, lit; 15: its white glint
    # 1 outline, 2 4 6 9 11 12 13 iron, 3 5 7 8 10 rust
    assert pal[5] == (80, 72, 80) and pal[6] == (144, 72, 48) and pal[12] == (160, 160, 160), pal
    f1, back = index(f, cmap), index(b, cmap)
    for x, y in ((16, 16), (18, 16), (15, 17), (18, 17)):
        assert f1[y][x] == 7, (x, y, f1[y][x])
        f1[y][x] = 14                              # the lens: an orange ring ...
    for x, y in ((16, 17), (17, 17), (16, 18), (17, 18)):
        assert f1[y][x] == 13, (x, y, f1[y][x])
        f1[y][x] = 15                              # ... round a white glint
    f2 = [row[:] for row in f1]
    for x in range(15, 19):                        # the lens flares like a signal lamp: a white heart ...
        for y in range(16, 20): f2[y][x] = 15
    for x, y in ((15, 16), (18, 16), (15, 19), (18, 19)): f2[y][x] = 14
    for x, y in ((14, 17), (13, 17), (12, 17), (11, 17), (19, 18), (20, 18), (21, 18), (22, 18),
                 (16, 15), (16, 14), (16, 13), (17, 20), (17, 21), (17, 22)): f2[y][x] = 14     # ... and four rays
    return pal, f1, f2, back

def shiny(pal):
    """burnished brass under verdigris, with a green lens"""
    s = list(pal)
    for i in (2, 4, 6, 9, 11, 12, 13): s[i - 1] = recolour(pal[i - 1], hue=0.115, set_sat=0.52, val=1.12, add=0.03)
    for i in (3, 5, 7, 8, 10): s[i - 1] = recolour(pal[i - 1], hue=0.46, set_sat=0.50, val=1.05)
    s[13] = (104, 232, 160)
    return s

# map sprite, drawn with the battle palette (south and north: left half and the middle column)
SOUTH = """
.11.....
1b91....
1b911111
19bbbbbc
1befbbbc
19bb9bbb
.1966ccc
.1966c11
.1146666
..112bbb
..1b92b9
..19962b
..164199
..146111
..1461..
..1691..
.16991..
.11111..
"""
NORTH = """
.11.....
1b91....
1b911111
19bbbbbb
1b9bbbbb
199b9bbb
.1966666
.11b92bb
..1ba92b
..1b9222
..1b9a2b
..199624
..164114
..146114
..1461.1
..1691..
.16991..
.11111..
"""
WEST = """
.....11...............
....1b91..............
..111bb91.............
.1cbbbb991............
1ccbefb9961111111111..
1bb99996642bb92bb92b91
.1116664442ba92b992a91
....111446299629962961
......1446696626662961
......1466411111146641
......1461......146141
......1461......14611.
......1691......1691..
.....16991.....16991..
.....11111.....11111..
"""
def small():
    s, n, w = parse(mirror(SOUTH)), parse(mirror(NORTH)), parse(WEST)
    frames = [s, step(s, 12, lift=(1, 5)), n, step(n, 12, lift=(9, 13)), w, step(w, 9, lift=(5, 9))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
....#.#..#.#....
...#.#.##.#.#...
................
....##....##....
...####..####...
...####..####...
....##....##....
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 14, 5: 6, 6: 14, 7: 6, 8: 6, 9: 1, 10: 6, 11: 1, 12: 2, 13: 2, 14: 7, 15: 3}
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
