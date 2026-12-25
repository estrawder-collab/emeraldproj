"""VITRIARCH, the rose-window stag (VITRELK grown up): every game graphic from the two drafts in src/ (re-runnable).
    python3 tools/ashen/species/vitriarch/art.py [REPO] [--preview=sheet.png]
Battle pictures = the drafts on one palette of 14 colours + white for the glint. The second front frame is made here:
the antlers and the window between them catch the light. The small pictures (menu icon, map sprite) started from
VITRELK's hand-drawn ones (a wider crown with the round window in it, a cream ruff, longer legs) and are kept here as
digits = palette numbers. South and north are symmetric: the left half and the middle column."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = 'vitriarch'
ICON_PAL = 2

def battle():
    f = load_rgb(os.path.join(HERE, 'src', 'front.png')); b = load_rgb(os.path.join(HERE, 'src', 'back.png'))
    pal, cmap = quantize([f, b], 14)
    pal = pal + [(248, 248, 248)]                  # 15: the glint's core (second frame)
    # 1 2 outline, 3 6 9 11 14 coat (dark -> cream), 4 5 7 the lead of the window and antler rims, 8 10 12 13 glass
    assert pal[7] == (64, 144, 136) and pal[11] == (112, 192, 184) and pal[12] == (160, 224, 216) and pal[10] == (208, 152, 96), pal
    f1, back = index(f, cmap), index(b, cmap)
    glint = {8: 10, 10: 12, 12: 13}
    f2 = [[glint.get(v, v) if y <= 22 else v for v in row] for y, row in enumerate(f1)]     # the crown lights up
    for cx, cy in ((11, 6), (50, 7), (31, 12)):    # four-point stars: two antler tips and the window's hub
        paint(f2, [(cx, cy, 15), (cx - 1, cy, 13), (cx + 1, cy, 13), (cx, cy - 1, 13), (cx, cy + 1, 13),
                   (cx - 2, cy, 12), (cx + 2, cy, 12), (cx, cy - 2, 12), (cx, cy + 2, 12)])
    return pal, f1, f2, back

def shiny(pal):
    """an ash-grey coat under amber glass"""
    s = list(pal)
    for i in (3, 6, 9, 11, 14): s[i - 1] = recolour(pal[i - 1], set_sat=0.10, val=1.0)
    for i in (4, 5, 7, 8, 10, 12, 13): s[i - 1] = recolour(pal[i - 1], hue=0.10, sat=1.7, val=1.08)
    return s

# map sprite, drawn with the battle palette
SOUTH_H = """
5....5...55
5d5..5d55ad
5dd5.5d55d5
.5dd55d55ad
..5dddd5.55
....5dddd5.
.....5dd5..
...11.5d511
..1bb115bbb
..1b9b1bbbb
...11bbbbbb
.....1b1bbb
.....1bbbbe
.....1bbee1
......1eeee
......11111
.....1eeeee
....1ebeeee
.....1bbeeb
.....1bbeeb
.....1b9bbb
.....1b9111
.....1b91..
.....1b91..
.....15d1..
.....1111..
"""
NORTH_H = """
5....5...55
5d5..5d55ad
5dd5.5d55d5
.5dd55d55ad
..5dddd5.55
....5dddd5.
.....5dd5..
...11.5d511
..1bb115bbb
..1b9b1bbbb
...11bbbbbb
.....1bbbbb
.....1bbbbb
......1bbbb
......1111b
.....1ebbbb
....1eebbbb
.....1bbbbb
.....1bbbbb
.....1b9bbe
.....1b91ee
.....1b9111
.....1b91..
.....15d1..
.....1111..
"""
WEST = """
...5..5..555............
..5d55d55ada5.5.........
..5dd5d55d5d55d5........
...5ddd55ada5d5.........
....5dddd555d5..........
.....5dddddd5...........
......5ddd55............
...111.5d5..............
..1bbb115d11............
.1b1bbbbbbb1............
1ebbbbbbbbb1............
11ebbbbbbb91............
.11eebbbb9b11111111.....
...11ebbbbbbbbbbbbbb1...
....1eebbbbbbbbbbbb9b1..
....1eeebbbbbbbbbbb9be1.
.....1eebbbbbbbbbb99b1..
......1b9b111111b9b91...
......1b91.....1b91.....
......1b91.....1b91.....
......1b91.....1b91.....
......15d1.....15d1.....
......1111.....1111.....
"""
def small():
    s, n, w = parse(mirror(SOUTH_H)), parse(mirror(NORTH_H)), parse(WEST)
    frames = [s, step(s, lift=(12, 15)), n, step(n, lift=(5, 8)), w, step(w, 20, lift=(6, 9))]
    return [place(f, bottom=29) for f in frames]

FOOT = """
................
................
.....##..##.....
....###..###....
....###..###....
....###..###....
....###..###....
....###..###....
....###..###....
.....##..##.....
.....#....#.....
................
...##......##...
................
................
................
"""

def icon(ow):
    """the menu icon is the south view on shared icon palette 2 (VITRELK's): battle palette number -> icon palette number"""
    m = {1: 15, 2: 15, 3: 14, 4: 4, 5: 4, 6: 6, 7: 1, 8: 4, 9: 6, 10: 4, 11: 7, 12: 5, 13: 5, 14: 3, 15: 3}
    a = [[m[v] if v else 0 for v in row] for row in ow[0]]
    b = [[m[v] if v else 0 for v in row] for row in ow[1]]
    return place(a, bottom=28), place(b, bottom=28)

def build():
    pal, f1, f2, back = battle()
    ow = small()
    i1, i2 = icon(ow)
    return dict(folder=FOLDER, pal=pal, shiny=shiny(pal), front1=f1, front2=f2, back=back, icon1=i1, icon2=i2,
                icon_pal=icon_palette(ICON_PAL), foot=footprint(FOOT), ow_frames=ow)

if __name__ == '__main__':
    run(build())
