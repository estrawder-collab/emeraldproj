"""NOCTALLY, the chalk bat: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/noctally/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one 15-colour palette (the back draft's greys are folded into the front's). The second
front frame is made here (it chalks a fresh stroke on each wing and its eyes light up). The small pictures (menu icon,
map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'noctally'
ICON_PAL = 0
MERGE = {(46, 47, 58): (40, 42, 53), (56, 59, 70): (51, 53, 65), (189, 189, 189): (169, 167, 166),
         (99, 105, 114): (94, 99, 109), (232, 230, 228): (221, 217, 211), (81, 86, 96): (79, 86, 97),
         (3, 2, 4): (0, 0, 0), (3, 3, 5): (0, 0, 0), (8, 6, 7): (0, 0, 0), (0, 0, 1): (0, 0, 0), (1, 0, 2): (0, 0, 0),
         (1, 1, 2): (0, 0, 0), (32, 32, 41): (31, 32, 43), (67, 71, 81): (65, 69, 79)}

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 12, merge=MERGE)
    pal = pal + [(248, 248, 248), (176, 208, 240), (120, 152, 208)]   # 13: fresh chalk, 14-15: the light in its eyes
    # 1 outline, 2-5 dark fur, 6-8 fur and wing skin, 9-10 pale fur, 11 old chalk, 12 chalk and the whites of its eyes
    assert pal[5] == (48, 56, 64) and pal[7] == (80, 88, 96) and pal[11] == (224, 216, 208), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = [row[:] for row in f1]
    for x, y in ((21, 30), (19, 31), (20, 31), (21, 31), (19, 32), (20, 32),
                 (28, 30), (29, 30), (28, 31), (29, 31), (30, 31), (31, 31), (32, 31), (29, 32), (30, 32), (31, 32)):
        assert f1[y][x] == 12, (x, y, f1[y][x])
        f2[y][x] = 14                              # the whites of its eyes light up
    paint(f2, [(20, 32, 15), (31, 32, 15)])
    for x in (12, 47):                             # one more stroke of the tally on each wing
        for y in (28, 29, 30, 31):
            assert f1[y][x] in (6, 7, 8, 9), (x, y, f1[y][x])
            f2[y][x] = 13
    paint(f2, [(27, 44, 13), (26, 43, 13)])        # the chalk's tip
    return pal, f1, f2, back

def shiny(pal):
    """the negative: a chalk-white bat that keeps its tally in charcoal, with ember eyes"""
    s = list(pal)
    pale = [(120, 108, 100), (136, 124, 116), (152, 140, 132), (168, 158, 150), (186, 176, 168), (204, 194, 186),
            (220, 212, 204), (232, 224, 216), (240, 234, 226)]
    s[0] = (32, 20, 20)
    for i, c in enumerate(pale): s[1 + i] = gba(c)
    s[10] = (96, 88, 88); s[11] = (48, 40, 48); s[12] = (16, 16, 24); s[13] = (248, 128, 88); s[14] = (200, 64, 40)
    return s

# map sprite, drawn with the battle palette: left half and the middle column
SOUTH = mirror("""
.......11...
......1771..
......17871.
..11..178711
.1771.188888
177771188888
17c7771c1888
1777777188aa
17c77c718888
177777716666
171717116666
.1.1.1..1666
.........166
.........171
.........111
""")
NORTH = mirror("""
.......11...
......1771..
......17771.
..11..177711
.1771.177777
177771177777
17c777177777
177777717777
17c77c717777
177777716666
171717116666
.1.1.1..1666
.........166
.........171
.........111
""")
WEST = """
......................
....11................
...1771...............
...17871.....111......
..11887111..17771.....
.1888888811777771.....
1c18888881777c771.....
18888888817777771.....
1aa88888817c77771.....
.118888667777771......
...1666667171711......
...16666611.1.1.......
....166661............
.....1171.............
.....111..............
"""
def wings_down(g, cols):
    """the other beat of the wings: the wing columns drop a pixel"""
    out = [row[:] for row in g]
    for x in cols:
        col = [g[y][x] for y in range(len(g))]
        for y in range(len(g)): out[y][x] = col[y - 1] if y else 0
    return out

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, wings_down(s, list(range(0, 7)) + list(range(16, 23))), n, wings_down(n, list(range(0, 7)) + list(range(16, 23))),
              w, wings_down(w, range(11, 17))]
    return [place(f, bottom=27) for f in frames]      # it hovers: two pixels of air under its feet

FOOT = """
................
................
................
................
.....#....#.....
....#.#..#.#....
.....#....#.....
................
.....#....#.....
................
................
................
................
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 0: battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 15, 4: 15, 5: 14, 6: 14, 7: 1, 8: 1, 9: 2, 10: 2, 11: 2, 12: 3, 13: 3, 14: 12, 15: 12}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=26), place(b, bottom=26)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
