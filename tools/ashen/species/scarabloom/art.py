"""SCARABLOOM, the dome beetle: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/scarabloom/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + a true white (the glints on the glass and in its eyes: the
front draft came with see-through holes where the eyes shine, filled here). The second front frame is made here (it
blinks and a second glint runs over the dome). The small pictures (menu icon, map sprite) are drawn by hand below:
digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'scarabloom'
ICON_PAL = 4
GLASS = (191, 222, 232)
WHITE = ((240, 251, 252), (241, 249, 251), (255, 255, 255))
# the back's two dark pinks fold into the flower's pink; the whites are kept out of the count and get entry 15
MERGE = {(105, 64, 93): (181, 100, 146), (138, 84, 107): (181, 100, 146)}
MERGE.update({w: GLASS for w in WHITE})

def clean_front(f):
    """the shine of both eyes came out see-through: white"""
    for x, y in ((11, 35), (11, 36), (12, 36), (23, 36), (24, 36), (23, 37), (24, 37)):
        assert f[y][x] is None, (x, y, f[y][x])
        f[y][x] = (255, 255, 255)
    return f

def battle():
    f = clean_front(load_rgb(os.path.join(HERE, 'src', 'front.png'))); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14, merge=MERGE)
    pal = pal + [(248, 248, 248)]
    for w in WHITE: cmap[w] = 15
    # 1 outline, 2 3 6 shell (navy -> blue), 4 5 shadows, 7 9 13 leaves, 8 soil, 10 flower, 11 brass, 12 14 glass, 15 white
    assert pal[5] == (64, 88, 128) and pal[9] == (208, 128, 168) and pal[11] == (144, 184, 208) and pal[13] == (184, 216, 232), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for y in range(34, 42):                        # a blink: both eyes shut to a curved line
        for x in range(21, 28): f2[y][x] = 6
    for y in range(35, 41):
        for x in range(10, 14): f2[y][x] = 6
    for x, y in ((22, 37), (23, 38), (24, 38), (25, 38), (26, 37), (10, 38), (11, 38), (12, 38), (13, 37)): f2[y][x] = 1
    for x, y in ((43, 11), (42, 12), (43, 12), (44, 12), (43, 13)):      # a second glint on the dome
        assert f1[y][x] in (12, 14), (x, y, f1[y][x])
        f2[y][x] = 15
    return pal, f1, f2, back

def shiny(pal):
    """a golden scarab under silver, with a sky-blue flower"""
    s = list(pal)
    for i in (2, 3, 6): s[i - 1] = recolour(pal[i - 1], hue=0.115, set_sat=0.70, val=1.55, add=0.08)
    s[0] = (40, 24, 8)
    s[9] = (112, 168, 240)
    s[10] = (200, 200, 216)
    return s

# map sprite, drawn with the battle palette
SOUTH = """
.....1111111.....
...11ceeeeec11...
..1cefeeeeeeec1..
.1ceffeee9aeeec1.
.1cefe9e9aaaeec1.
1ceeee99e9a9eeec1
1cee7e7997997eec1
1c8888888888888c1
1bbb111111111bbb1
.111666666666111.
...16f16661f61...
...16116661161...
...16663336661...
..1136666666311..
.121133333331121.
.121.1111111.121.
.111.12...21.111.
.....111.111.....
"""
NORTH = """
.....1111111.....
...11ceeeeec11...
..1cefeeeeeeec1..
.1ceffeeeaeeeec1.
.1cefe9eaaa9eec1.
1ceee99e9a99eeec1
1cee79979977eeec1
1c8888888888888c1
1bbbbbbbbbbbbbbb1
.112333333333211.
.123333313333321.
.123366313663321.
.122333313333221.
..1223331333221..
.121122222221121.
.121.1111111.121.
.111.12...21.111.
.....111.111.....
"""
WEST = """
..........1111111....
........11ceeeeec11..
.1.....1cefeeeeeeec1.
.21...1ceffeee9aeeec1
..21.1cefe9e9aaaeeec1
..1211ceee99e9a9eeec1
.111111ee7e79979eec1.
166666618888888888c1.
1f166661bbbbbbbbbbbb1
111666612333333333321
163366313366663333221
.166631123333333222 1
..11111.12222222221..
.........121.121.121.
.........121.121.121.
.........111.111.111.
"""
def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST.replace(' ', '2'))
    frames = [s, step(s, 15, lift=(1, 3)), n, step(n, 15, lift=(13, 15)), w, step(w, 13, lift=(9, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
....#......#....
...#........#...
................
..#..........#..
.#............#.
................
..#..........#..
...#........#...
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 4: battle palette number -> icon palette number"""
    m = {1: 15, 2: 14, 3: 6, 4: 14, 5: 12, 6: 12, 7: 4, 8: 9, 9: 5, 10: 7, 11: 9, 12: 11, 13: 5, 14: 11, 15: 3}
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
