"""NETTLEBUOY, the float jelly: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/nettlebuoy/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + a true white (the glint on the glass). The back draft came
with a black outline, the front with a navy one: both are navy here. The second front frame is made here (its eyes
close and the rope tentacles sway). The small pictures (menu icon, map sprite) are drawn by hand below: digits are
palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'nettlebuoy'
ICON_PAL = 5
NAVY, GLINT = (18, 27, 43), (244, 253, 242)
MERGE = {(0, 0, 0): NAVY, (2, 0, 0): NAVY, (4, 1, 1): NAVY, (10, 5, 3): NAVY,      # the back's black outline
         GLINT: (190, 214, 171)}                                                   # kept out of the count: it gets entry 15

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 248, 248)]; cmap[GLINT] = 15
    # 1 outline, 2 5 6 8 9 12 14 rope (dark -> light), 3 4 7 10 11 13 the glass float, 15 its glint
    assert pal[0] == (16, 32, 48) and pal[10] == (80, 168, 128) and pal[12] == (136, 192, 152) and pal[13] == (224, 200, 152), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = shifted(f1, dx=1, rows=(44, 60))          # the rope tentacles sway ...
    for x, y in ((22, 22), (23, 22), (24, 22), (34, 22), (35, 22), (36, 22), (37, 22)):      # ... and its eyes close
        assert f1[y][x] in (1, 3, 7), (x, y, f1[y][x])
        f2[y][x] = 11
    return pal, f1, f2, back

def shiny(pal):
    """an amber glass float in a tarred black net"""
    s = list(pal)
    for i in (3, 4, 7, 10, 11, 13): s[i - 1] = recolour(pal[i - 1], hue=0.09, sat=1.25, val=1.12)
    for i in (2, 5, 6, 8, 9, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.62, set_sat=0.18, val=0.42, add=0.04)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
.....1111111.....
...11bcbbbcb11...
..1bdbbbcbbbcb1..
.1cbbbcbbbcbbbc1.
1ddbbbbbbbbbbbbb1
1bcb11bbbbb11bcb1
1bbbb3bbbbb3bbbb1
1bcbbbbbbbbbbbcb1
1bbbbbb777bbbbbb1
1bcbbbcbbbcbbbcb1
.1ccc9ccc9ccc9c1.
..1111111111111..
1c11c1.1c1.1c11c1
1c11c1.1c1.1c11c1
1c1.1c11c11c1.1c1
151.1c11c11c1.151
111.1c11c11c1.111
....1511c1151....
....1111511111...
.......111.......
"""
NORTH = """
.....1111111.....
...11bcbbbcb11...
..1bdbbbcbbbcb1..
.1cbbbcbbbcbbbc1.
1ddbcbbbcbbbcbbb1
1bcbbbcbbbcbbbcb1
1bbbcbbbcbbbcbbb1
1bcbbbcbbbcbbbcb1
1bbbcbbbcbbbcbbb1
1bcbbbcbbbcbbbcb1
.1ccc9ccc9ccc9c1.
..1111111111111..
1c11c1.1c1.1c11c1
1c11c1.1c1.1c11c1
1c1.1c11c11c1.1c1
151.1c11c11c1.151
111.1c11c11c1.111
....1511c1151....
....1111511111...
.......111.......
"""
WEST = """
.....1111111.....
...11bcbbbcb11...
..1bdbbbcbbbcb1..
.1cbbbcbbbcbbbc1.
1ddbbbbbcbbbcbbb1
1b11bbcbbbcbbbcb1
1bb3bbbbcbbbcbbb1
1bbbbbcbbbcbbbcb1
177bbbbbcbbbcbbb1
1bcbbbcbbbcbbbcb1
.1ccc9ccc9ccc9c1.
..1111111111111..
..1c11c1.1c1.1c1.
..1c11c1.1c1.1c1.
...1c1.1c11c1.1c1
...151.1c11c1.151
...111.1c11c1.111
.......1511c1....
.......11115.....
..........11.....
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    s2 = shifted(s, dy=-1, rows=(0, 11)); n2 = shifted(n, dy=-1, rows=(0, 11)); w2 = shifted(w, dy=-1, rows=(0, 11))    # the float bobs
    return [place(f, bottom=29) for f in (s, s2, n, n2, w, w2)]

FOOT = """
................
................
................
.....######.....
....#......#....
...#........#...
...#........#...
....#......#....
.....######.....
....#..#..#.....
....#..#..#.....
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 14, 3: 14, 4: 4, 5: 6, 6: 6, 7: 4, 8: 6, 9: 7, 10: 5, 11: 5, 12: 7, 13: 5, 14: 7, 15: 3}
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
