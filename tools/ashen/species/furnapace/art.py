"""FURNAPACE, the crucible tortoise (SLAGAPACE grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/furnapace/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the melt in the
cauldron shimmers and the drip over the lip runs a pixel further. The small pictures (menu icon, map sprite) are drawn
by hand below (SLAGAPACE's legs and head under a cauldron with ring handles): digits are palette numbers; the rows of
the south and north views are written without their side padding (centred), the west view's without the trailing one."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'furnapace'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 4 7 10 the iron cauldron, 3 6 9 12 14 the melt (dark crust -> bright), 5 8 11 13 15 the hide
    assert pal[11] == (248, 104, 16) and pal[13] == (248, 136, 48) and pal[8] == (176, 64, 24) and pal[14] == (192, 168, 128), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = swapped(f1, {12: 14, 14: 12}, rows=(11, 18))                 # the pool shimmers
    for y in range(29, 18, -1):                                       # the drip runs
        for x in range(33, 42):
            if f1[y][x] in (12, 14): f2[y + 1][x] = f1[y][x]
    return pal, f1, f2, back

def shiny(pal):
    """copper slag: the melt burns green, the hide is ash grey (SLAGAPACE's colours)"""
    s = list(pal)
    for i in (3, 6, 9, 12, 14): s[i - 1] = recolour(pal[i - 1], hue=0.40, sat=0.95, val=0.98)
    for i in (5, 8, 11, 13, 15): s[i - 1] = recolour(pal[i - 1], hue=0.60, set_sat=0.08, val=1.02)
    for i in (2, 4): s[i - 1] = recolour(pal[i - 1], hue=0.60, set_sat=0.10, val=1.0)
    return s

SOUTH = centred("""
11111111111
11ceeeeeeeeec11
17ccceeeeeeeccc71
1777ccccceccccc7771
.1117222227cec7222227111.
1a11722222229e222222711a1
1a11722222229c222222711a1
.111aaaaaaaaaaaaaaaaa111.
1722222222222222271
1244441111111444421
.11221bfffffffb12211.
18b11bf1fffff1fb11b81
18bb1bfffffffffb1bb81
18bb1bff22222ffb1bb81
188b11bfffffffb11b881
.1111..1111111..1111.
""", 25)
NORTH = centred("""
11111111111
11ceeeeeeeeec11
17ccceeeeeeeccc71
1777ccccccccccc7771
.1117222222222c222227111.
1a117222222222c22222711a1
1a117222222222222222711a1
.111aaaaaaaaaaaaaaaaa111.
1722222222222222271
1244444444444444421
.1122222222222222211.
18b1111111b1111111b81
188b1....1b1....1b881
.1111.....1.....1111.
""", 25)
WEST = padded("""
.........111111111111
.......11ceeeeeeeeeec11
......17cceeeeeeeeeecc71
......1777cccccccccc7771
......1c72222222222222271
......1ce2222211222222271
......17c2222122122222271
.1111.1722222122122222271
1fffb11722222211222222271
1f1ffb1aaaaaaaaaaaaaaaaa1
1ffffbb17222222222222271
12222bb11244444444444421
.1bbbb1.18b11111118b1b1
..1111..18b1.....18b1
........1111.....1111
""")

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, rise(s, 11, lift=(3, 6)), n, rise(n, 11, lift=(18, 21)), w, rise(w, 13, lift=(8, 11))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
....#.#..#.#....
...#######.###..
...###########..
....####.####...
................
................
................
....#.#..#.#....
...#######.###..
...###########..
....####.####...
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 5: battle palette number -> icon palette number"""
    m = {1: 15, 2: 14, 3: 14, 4: 14, 5: 14, 6: 10, 7: 1, 8: 6, 9: 10, 10: 1, 11: 6, 12: 10, 13: 7, 14: 13, 15: 7}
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
