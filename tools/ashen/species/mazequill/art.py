"""MAZEQUILL, the hedge-maze hog (TOPIARCHIN grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/mazequill/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the embers
left in the hedge flare and the new shoots sway. The small pictures started from TOPIARCHIN's hand-drawn ones
(stretched; the hedge is green again and clipped into a maze, one corner still burnt) and are kept here as digits."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'mazequill'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 3 4 5 7 10 11 the hedge, 14 new shoots, 8 the burnt corner, 12 embers, 6 9 13 15 fur
    assert pal[11] == (216, 112, 64) and pal[13] == (112, 216, 88) and pal[14] == (224, 208, 176), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = flare(f1, (12,), into=(3, 4, 5, 7, 8, 10, 11))
    f2 = move_under(f2, lambda x, y: f1[y][x] == 14 and y <= 24, 1, 0)                   # the shoots sway
    return pal, f1, f2, back

def shiny(pal):
    """an autumn hedge: the leaves gone red, the new shoots gold"""
    s = list(pal)
    for i in (3, 4, 5, 7, 10, 11): s[i - 1] = recolour(pal[i - 1], hue=0.03, sat=1.05, val=1.15)
    s[13] = (248, 208, 72)
    return s

SOUTH = """
....e........e....
.111a11111111a111.
17aaaa7a3aa7888881
1a33333a333a2c2821
1a3a7a3aa73a388821
1a3c33333333373331
1a3aaaa7aaaa3a3aa1
1733333333333a3371
135111111111111531
151dffffffffffd151
151fff1ffff1fff151
151ff11ffff11ff151
.1dfffff11fffffd1.
.19dffff66ffffd91.
1969dffffffffd9691
1969dffffffffd9691
1969ddffffffdd9691
1699dddffffddd9961
.1699dddddddd9961.
..16111111111161..
..111........111..
"""

NORTH = """
....e........e....
.111a11111111a111.
1888887a3aa7aaaa71
18c2223a333a333731
18288a3aa73a3a7a31
1a3733333333373331
1a3aaaa7aaaaca3aa1
1733333333333a3371
1aaaa73aaa7aaa37a1
1a3333333733333a31
1aa7aaaa3aaaa7aaa1
111111111111111111
.1999999999999991.
196999999999999691
196999999999999691
196999999999999691
16999999dd99999961
.1699999dd9999961.
..16111111111161..
..111........111..
"""

WEST = """
.........e......e....
......111a111111a111.
.....17aaaa7a3a888881
.....1a33333a3328c221
.....1a3a7a3aa7382881
.....1a37333333333731
.....1a3caaa7aaaa3a31
..11.1733333333333a31
.1d911aaaa73aaa7aaa31
1fffd1a33333337333331
1f1fd9111111111111111
1fffd9999999999999661
.1ffdd999999999999661
..1fdd999999999996661
..1fdd999999999996661
...1fddd9999999966661
....1ffdddd999999661.
.....1dd11111119d1...
.....1111.....1111...
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, 19, lift=(2, 4)), n, step(n, 18, lift=(13, 15)), w, step(w, 17, lift=(5, 8))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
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
"""

def icon(ow):
    """the menu icon is the south view on whichever shared icon palette draws it best"""
    k, a = best_icon(ow[0], PAL)
    b = fit(ow[1], PAL, icon_palette(k), force={1: min(range(1, 16), key=lambda i: lab(icon_palette(k)[i])[0])})
    return k, place(a, bottom=27), place(b, bottom=27)

def build():
    global PAL
    pal, f1, f2, back = battle(); PAL = pal
    ow = small()
    k, i1, i2 = icon(ow)
    assert k == ICON_PAL, ('species.py must say icon_pal=%d' % k)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(k), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
