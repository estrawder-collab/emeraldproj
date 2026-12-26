#!/usr/bin/env python3
"""Ashen Requiem: the COVENANT robe walkers, drawn by hand (round 6, Dec 2026).

Nine 16x32 frames (down, up, left, down steps x2, up steps x2, left steps x2; right = the left frames flipped), one
letter per pixel in DOWN / UP / LEFT, the step frames made from them (walk_front / walk_side), the hem by hem().
PLAIN = grey robe, RANK = charcoal robe with an ember stole and belt; both share one 15-colour palette
(OBJ_EVENT_PAL_TAG_ASHEN_ROBE), checked by colours(). Ember edges the hood round the face (T), the sleeve cuffs (C)
and the hem (Y; two rows on the ranked robe). robe_drafts.py calls write(); `python3 robe_walkers.py out.png` previews.
"""
from PIL import Image
import sys
PLAIN = {
 '.': None, 'O': (40, 36, 46), 'D': (84, 82, 94), 'M': (122, 120, 132), 'L': (160, 158, 168), 'H': (196, 194, 202),
 'S': (248, 204, 160), 's': (206, 150, 112), 'E': (40, 36, 46), 'B': (88, 60, 44),
 'T': (196, 194, 202), 'Z': (122, 120, 132), 'R': (198, 178, 134), 'r': (140, 118, 86), 'K': (92, 66, 48),
}
PLAIN.update({'Y': (232, 106, 40), 'y': (122, 120, 132), 'C': (232, 106, 40), 'T': (232, 106, 40)})
RANK = dict(PLAIN)
RANK.update({'D': (44, 41, 52), 'M': (62, 59, 70), 'L': (96, 93, 104), 'H': (84, 82, 94),
             'T': (232, 106, 40), 'Z': (232, 106, 40), 'R': (232, 106, 40), 'r': (88, 60, 44), 'y': (232, 106, 40)})
DOWN = """
......OOOO......
.....OLLMDO.....
....OLHLMMDO....
...OLHLLMMMDO...
...OLTTTTTTDO...
..OLTBBBBBBTDO..
..OLTBSSSSBTDO..
..OLTSESSESTDO..
..OMTSSSSSSTDO..
..OMTsSSSSsTDO..
..ODMTssssTMDO..
...ODMTTTTMDO...
..OLLZMMMMZMDO..
.OLHLZMMMMZMMDO.
.OLLOZMMMMZODDO.
.OCCORRRRRROCCO.
.OSsOMZrMZMOsSO.
..OOLZMrMZMDOO..
..OLLZMrMZMMDO..
..OLMZMRMZMMDO..
.OLLMZMMMZMMDDO.
.OTTTTTTTTTTTTO.
..OKKO....OKKO..
"""
UP = """
......OOOO......
.....OLLMDO.....
....OLHLMMDO....
....OLHLMMDO....
...OLHLMMMMDO...
...OLLMMMMMDO...
...OLLMMMMMDO...
...OLMMMMMMDO...
...OLMMMMMDDO...
...OMMMMMMDDO...
....OMMMMDDO....
..OOOODMMDOOOO..
.OLHLLODDOMMMDO.
.OLHLMMOOMMMMDO.
.OLLOMMMMMMODDO.
.OLMORRRRRROMDO.
.OCCOMMrMMMOCCO.
..OOLMMrMMMDOO..
..OLLMMMMMMMDO..
..OLMMMMMMMMDO..
.OLLMMMMMMMMDDO.
.OTTTTTTTTTTTTO.
..OKKO....OKKO..
"""
LEFT = """
.......OOOO.....
......OLLLMO....
.....OLHLLMMO...
....OTTLLMMMDO..
...OTBBTLMMMDO..
...OBSSBTMMMDO..
..OSESSBTMMMDO..
..OSSSSSTMMDDO..
...OSSSTMMMDDO..
...OsSTMMMMDDO..
....OTTMMMMDO...
....OLLZMMMDO...
...OLHLZMMMMDO..
...OLHLZMMMMDO..
...OLLLZMMMMDO..
...OCCCZRRRRDO..
...OSsLZMMMMDO..
...OOMZMMMMMDO..
..OLMMZMMMMMDO..
..OLMMZMMMMMDO..
..OLMMZMMMMMDDO.
..OTTTTTTTTTTTO.
...OKKO..OKKO...
"""
def walk_front(art, step):
    rows = art.strip('\n').split('\n')
    rows = rows[:]
    if step == 0:   # left foot (screen left) forward: hem dips on that side, other boot hidden
        rows[-3] = rows[-3][:1] + 'O' + rows[-3][2:]
        rows[-2] = '.OTTTTTTTTTTTTO.'
        rows[-1] = '.OKKO......OO...'
    else:
        rows[-2] = '.OTTTTTTTTTTTTO.'
        rows[-1] = '...OO......OKKO.'
    return '\n'.join(rows)
def walk_side(art, step):
    rows = art.strip('\n').split('\n')
    if step == 0:
        rows[-3] = '.OLMMZMMMMMMDDO.'
        rows[-2] = '.OTTTTTTTTTTTTO.'
        rows[-1] = '.OKKO.....OKKO..'
    else:
        rows[-2] = '..OTTTTTTTTTTO..'
        rows[-1] = '....OKKKKO......'
    return '\n'.join(rows)
def frame(art, pal, top=9):
    rows = art.strip('\n').split('\n')
    assert all(len(r) == 16 for r in rows), [len(r) for r in rows]
    im = Image.new('RGBA', (16, 32), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            c = pal[ch]
            if c:
                im.putpixel((x, top + y), c + (255,))
    return im
def hem(art):
    rows = art.strip('\n').split('\n')
    rows[-2] = rows[-2].replace('T', 'Y')
    r = rows[-3]
    first, last = r.index('O'), r.rindex('O')
    rows[-3] = r[:first + 1] + ''.join('y' if ch != 'O' else ch for ch in r[first + 1:last]) + r[last:]
    return '\n'.join(rows)
FRAMES = [DOWN, UP, LEFT, walk_front(DOWN, 0), walk_front(DOWN, 1), walk_front(UP, 0), walk_front(UP, 1),
          walk_side(LEFT, 0), walk_side(LEFT, 1)]
FRAMES = [hem(a) for a in FRAMES]
def sheet(pal):
    s = Image.new('RGBA', (144, 32), (0, 0, 0, 0))
    for i, a in enumerate(FRAMES):
        s.alpha_composite(frame(a, pal), (i * 16, 0))
    return s
if __name__ == '__main__':
    bg = (112, 168, 96, 255)
    a, b = sheet(PLAIN), sheet(RANK)
    out = Image.new('RGBA', (144, 66), bg)
    out.alpha_composite(a, (0, 0)); out.alpha_composite(b, (0, 34))
    out.resize((144 * 5, 66 * 5), Image.NEAREST).save(sys.argv[1] if len(sys.argv) > 1 else 'prev.png')

def colours():
    return sorted({c for p in (PLAIN, RANK) for c in p.values() if c})

TRANS = (115, 197, 164)
def write(root):
    import os
    cols = colours()
    pal = [TRANS] + cols
    for name, p in (('ashen_robe', PLAIN), ('ashen_robe_rank', RANK)):
        im = Image.new('P', (144, 32), 0)
        im.putpalette([v for c in pal for v in c])
        for i, a in enumerate(FRAMES):
            rows = a.strip('\n').split('\n')
            for y, r in enumerate(rows):
                for x, ch in enumerate(r):
                    if p[ch]:
                        im.putpixel((i * 16 + x, 9 + y), pal.index(p[ch]))
        im.save(os.path.join(root, 'graphics/object_events/pics/people/%s.png' % name))
    with open(os.path.join(root, 'graphics/object_events/palettes/ashen_robe.pal'), 'w') as f:
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in pal))
