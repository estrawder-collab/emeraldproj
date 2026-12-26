"""WEIRGEON, the spillway sturgeon: every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/weirgeon/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: a slow blink and a
flick of the tail. The small pictures (menu icon, map sprite) are drawn by hand below: digits are palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'weirgeon'

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 1 2 outline, 3 4 5 7 8 the slate body, 11 14 the lead plates' light, 6 9 10 13 the ember fins, 12 15 the belly
    assert pal[8] == (192, 104, 48) and pal[10] == (136, 152, 160) and pal[14] == (216, 200, 168), pal
    f1, back = index(f, cmap), index(b, cmap)
    assert f1[27][20] == 15 and f1[28][19] == 15 and f1[26][20] == 2, 'the eye is not where the blink expects it'
    f2 = [row[:] for row in f1]
    for x in (19, 20, 21): f2[27][x] = 7           # a slow blink: the heavy lid comes down ...
    f2[28][19] = 2                                 # ... to a slit
    f2 = shifted(f2, dx=1, rows=(53, 60))          # and the tail fin flicks
    return pal, f1, f2, back

def shiny(pal):
    """an old gold sturgeon with bronze plates and teal fins"""
    s = list(pal)
    for i in (3, 4, 5, 7, 8, 11, 14): s[i - 1] = recolour(pal[i - 1], hue=0.11, set_sat=0.52, val=1.12)
    for i in (6, 9, 10, 13): s[i - 1] = recolour(pal[i - 1], hue=0.50, sat=0.85, val=0.95)
    return s

# map sprite, drawn with the battle palette: it swims at the surface, so each view is the fish from above the waterline
WEST = padded("""
..........2..2..2..2
.........2b22b22b22b2
......2228bb8bb8bb8bb822
...22277888888888888887522
.2277777777777777777755552a
277f177777777777777555552aa
.22ffff7777777777555522299a
.2.2fffffffffff55522..2999
.2.2.222ffffff222....299
......9a22222299a....22
......299...2992
.......22....22
""")
SOUTH = padded("""
.....22
....2bb2
...2b88b2
..27888872
.2777777772
.2f177771f2
.2777777772
92ff7777ff29
a92ffffff29a
.2.2f22f2.2
....2..2
""")
NORTH = padded("""
.....22
....2772
...277772
..27b88b72
.27b8bb8b72
92.b8bb8b.29
a927b88b729a
.227b88b722
..27b88b72
...277772
....2992
...299992
...29..92
""")

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    s2 = shifted(s, dy=1, rows=(0, 8))                 # it bobs: the head dips a pixel
    n2 = shifted(n, dx=1, rows=(10, 12))               # the tail sweeps
    w2 = shifted(w, dy=1, cols=(21, 26))               # the tail sweeps
    return [place(f, bottom=29) for f in (s, s2, n, n2, w, w2)]

# no feet: the ring it leaves on the water
FOOT = """
................
................
................
................
.....######.....
...##......##...
..#..........#..
..#...####...#..
..#..#....#..#..
..#...####...#..
...##......##...
.....######.....
................
................
................
................
"""

def icon(ow):
    """the menu icon is the side view on whichever shared icon palette draws it best"""
    k, a = best_icon(ow[4], PAL)
    b = fit(ow[5], PAL, icon_palette(k), force={1: min(range(1, 16), key=lambda i: lab(icon_palette(k)[i])[0])})
    return k, place(a, bottom=22), place(b, bottom=22)

def build():
    global PAL
    pal, f1, f2, back = battle(); PAL = pal
    ow = small()
    k, i1, i2 = icon(ow)
    print('  menu icon on shared palette', k)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(k), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
