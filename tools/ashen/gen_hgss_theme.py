#!/usr/bin/env python3
"""Ashen Requiem: the HGSS-style Pokedex (POKEDEX_PLUS_HGSS) in the ash-and-ember look (re-runnable from git REV).

Same colour rule as gen_dex_screens.py (the classic dex): every HGSS dex palette is remapped (green / blue / purple
-> warm ash and charcoal, yellow -> parchment, reds ember; whites and blacks kept, near-whites parchment), and the
'HOENN' label in the interface sprite sheet is redrawn as 'LOCAL' in the same pixel font (ink 15, shadow 4).
"""
import io, os, subprocess, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from gen_dex_screens import remap, paper, GLYPHS

REV = 'd91c3460'
D = 'graphics/pokedex/hgss/'
PALS = ['palette_default', 'palette_national', 'palette_search_menu', 'palette_search_results',
        'palette_default_dark', 'palette_national_dark', 'palette_search_menu_dark', 'palette_search_results_dark']
IFACES = ['tileset_interface.png', 'tileset_interface_DECA.png']


def git_bytes(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout


def label(im, y0):
    o = im.load()
    for y in range(y0, y0 + 8):
        for x in range(32): o[x, y] = 0
    ink = set()
    for k, ch in enumerate('LOCAL'):
        for r, row in enumerate(GLYPHS[ch]):
            for c, bit in enumerate(row):
                if bit == '1': ink.add((k * 6 + c, y0 + r))
    for p in ink: o[p] = 15
    for (x, y) in ink:
        for dx, dy in ((1, 0), (0, 1), (1, 1)):
            q = (x + dx, y + dy)
            if q not in ink and q[0] < 32: o[q] = 4


def main():
    for name in PALS:
        p = D + name + '.pal'
        l = git_bytes(p).decode().replace('\r', '').split('\n'); n = int(l[2])
        cols = [remap(tuple(int(x) for x in l[3 + i].split())) for i in range(n)]
        cols = [paper(c) if i % 16 else c for i, c in enumerate(cols)]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    for f in IFACES:
        im = Image.open(io.BytesIO(git_bytes(D + f)))
        o = im.load()
        # the HOENN word sits on rows 324-331 of the 32-px-wide strip (row 332 is its underline)
        y0 = next(y for y in range(300, 340) if any(o[x, y] == 15 for x in range(26)) and o[0, y] == 15)
        label(im, y0)
        im.save(D + f)
    print('HGSS dex restyled')


if __name__ == '__main__':
    main()
