"""MARMOLDER, the stoker marmot (VOLEMBER grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/marmolder/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours, with two repairs to the back view (its soot-black
cap becomes soot-dusted brown fur, and the pale patch low on its back is painted over). The second front frame is made
here: the coal's flame licks up and the smoke drifts. The small pictures started from VOLEMBER's hand-drawn ones
(stretched; the soot mask, the bib, folded arms, a thick tail holding a coal) and are kept here as digits."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'marmolder'
ICON_PAL = 5

def clean_back(g):
    for y in range(5, 15):                          # the cap: black -> dark fur
        for x in range(18, 40):
            if g[y][x] == 4: g[y][x] = 7
            elif g[y][x] == 2: g[y][x] = 5
    for y in range(38, 54):                         # the pale patch low on the back -> fur
        for x in range(10, 34):
            if g[y][x] in (14, 9): g[y][x] = 8
    return g

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 5 7 8 9 11 fur, 13 15 belly, 2 3 4 soot (mask, bib, paws, the coal), 6 12 14 fire, 10 smoke
    assert pal[5] == (160, 56, 24) and pal[11] == (224, 104, 16) and pal[9] == (128, 120, 120), pal
    f1, back = index(f, cmap), clean_back(index(b, cmap))
    f2 = flare(f1, (12, 14), into=(0, 6), rows=(14, 24), cols=(44, 60))
    f2 = move_under(f2, lambda x, y: f1[y][x] == 10 and x >= 44 and y <= 20, 1, -1)      # the smoke drifts up and away
    return pal, f1, f2, back

def shiny(pal):
    """ash-grey fur, and a coal that burns blue"""
    s = list(pal)
    for i in (5, 7, 8, 9, 11): s[i - 1] = recolour(pal[i - 1], set_sat=0.10, val=1.05)
    s[5] = (24, 72, 168); s[11] = (40, 136, 232)
    return s

SOUTH = """
......................
.11........11.........
1221......1221.....a..
12711111111721....a...
.1999999999991....c...
199999999999991...cc..
122222222222221..1221.
122f2222222f221.12c221
199999111999991..1221.
179922222229971...1791
.17f2222222f71...1791.
.1799229922971...1791.
.19fffffffff91..1791..
197fffffffff7911791...
197fffffffff7911791...
197fffffffff791791....
.179fffffff971111.....
..19911111991.........
..1771...1771.........
..111.....111.........
"""

NORTH = """
......................
.........11........11.
..a.....1221......1221
...a....12711111111721
...c.....1999999999991
..cc....19999999999999
.1221...19999999999999
122c21..19999999999999
.1221...19999999999999
1971....17999999999971
.1971....179999999971.
.1971....179999999971.
..1971...199999999991.
...1971197999999999791
...1971197999999999791
....197197999999999791
.....111179999999971..
.........19911111991..
.........1771...1771..
.........111.....111..
"""

WEST = """
...................a..
....11............a...
...1221...........c...
..117211111.......cc..
.199999999911....1221.
19999999999991..12c221
122229999999991..1221.
1f2229999999991...1791
1199999999999991.1791.
1199999999999991.1791.
.1229999999999911791..
.199299999999991791...
.1fff99999999991791...
.1fff999999979911.....
..1ff9977999791.......
..1911111191171.......
..1771...17711........
..111....1111.........
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(9, 12)), n, step(n, lift=(9, 12)), w, step(w, 16, lift=(2, 5))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
................
.....#....#.....
...#.#....#.#...
................
....######......
...########.....
...########.....
....######......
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
