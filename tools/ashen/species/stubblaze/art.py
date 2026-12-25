"""STUBBLAZE, the stubble-fire fox (STRAWISP grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/stubblaze/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 15 colours. The second front frame is made here: the torch of
its tail and the embers in its ruff flare. The small pictures started from STRAWISP's hand-drawn ones (taller, the
ruff of burnt stubble, a bigger flame) and are kept here as digits = palette numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'stubblaze'
ICON_PAL = 5

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 15)
    # 6 8 9 12 14 15 straw, 2 3 4 5 twine and burnt stubble, 7 10 11 13 fire
    assert pal[10] == (216, 88, 24) and pal[12] == (240, 112, 40) and pal[14] == (240, 200, 128), pal
    f1, back = index(f, cmap), index(b, cmap)
    f2 = flare(f1, (11, 13), into=(0, 7, 10))
    return pal, f1, f2, back

def shiny(pal):
    """green hay that has not dried, and a violet flame"""
    s = list(pal)
    for i in (6, 8, 9, 12, 14, 15): s[i - 1] = recolour(pal[i - 1], hue=0.21, sat=0.85)
    for i in (7, 10, 11, 13): s[i - 1] = recolour(pal[i - 1], hue=0.78, sat=0.80, val=1.05)
    return s

SOUTH = """
.1..........1.......
1f1........1f1......
1fe1......1ef1......
1f9e1....1e9f1......
1f9e1....1e9f1......
1f9ee1111ee9f1...d..
1feeffffffeef1..db..
1ffffffffffff1..bdb.
1ff9ffffff9ff1.bdfdb
1ff1ffffff1ff1.abdba
1efffff1ffffe1.1dba1
.1eeffffffee1.1feba1
.144d4444d4411fecb1.
.1d44444444d1fec11..
.1cefeffefec1ec1....
.1cefeffefec1c1.....
.1cefeffefec1c1.....
.1c9efeefe9c11......
..1c911119c1........
..1c911119c1........
..1e91..19e1........
..111....111........
"""

NORTH = """
.......1..........1.
......1f1........1f1
......1fe1......1ef1
......1fee1....1eef1
......1fee1....1eef1
..d...1feee1111eeef1
..bd..1feeeffffeeef1
.bdb..1ffeffffffeff1
bdfdb.1ffefeffefeff1
abdba.1efefeffefefe1
1abd1.1eefefeefefee1
1abef1.1eeeeeeeeee1.
.1bcef1144d4444d441.
..11cef1d44444444d1.
....1ce1cefeffefec1.
.....1c1cefeffefec1.
.....1c1cefeffefec1.
......11c9efeefe9c1.
........1c911119c1..
........1c911119c1..
........1e91..19e1..
........111....111..
"""

WEST = """
.....................
....1...11...........
...1f1.1ff1..........
...1fe11eef1......d..
...1fe11eef1.....db..
...1f9e1ee9f1....bdb.
..1ff9efff9f1...bdfdb
.1ffffffffff1...abdba
1ff1ffffffff1...1dba1
1ffffffffffe1..1feba1
.11fffffeee1..1fecb1.
...11114d4411.1fec1..
......1d444441fec1...
.....1ceffefefec1....
.....1ceffefefec1....
.....1ceffefefec1....
.....1c9eefefe9c1....
.....1c911111c91.....
.....1c911111c91.....
.....1e911..1e91.....
.....11111..1111.....
"""

def small():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    frames = [s, step(s, lift=(8, 11)), n, step(n, lift=(8, 11)), w, step(w, 18, lift=(5, 8))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
................
.....##..##.....
.....##..##.....
...#........#...
..##........##..
..##..####..##..
.....######.....
....########....
....########....
.....######.....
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
