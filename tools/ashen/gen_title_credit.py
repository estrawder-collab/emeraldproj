#!/usr/bin/env python3
"""Ashen Requiem: the title screen's bottom line. Vanilla printed "(c)2005 GAMEFREAK inc." from the second row of
graphics/title_screen/press_start.png (five 32x8 sprite frames under PRESS START); this redraws that row as
"2026 DEMON_QUINGAR91" in a small outlined pixel font shaded like PRESS START (white -> grey, black outline).
Re-runnable: PRESS START (row 0-7) comes from git REV, the credit row is drawn from scratch.
"""
import io, os, subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REV = 'c54e470b'
PATH = 'graphics/title_screen/press_start.png'
TEXT = '2026 DEMON_QUINGAR91'
SHADE = [5, 5, 4, 4, 3, 2]          # interior rows top to bottom, like PRESS START's bevel
G = {  # 5x6 glyphs ('#' = ink)
    '2': ['#### ', '    #', ' ### ', '#    ', '#    ', '#####'],
    '0': [' ### ', '#  ##', '# # #', '##  #', '#   #', ' ### '],
    '6': [' ### ', '#    ', '#### ', '#   #', '#   #', ' ### '],
    '9': [' ### ', '#   #', '#   #', ' ####', '    #', ' ### '],
    '1': ['  #  ', ' ##  ', '  #  ', '  #  ', '  #  ', ' ### '],
    'D': ['#### ', '#   #', '#   #', '#   #', '#   #', '#### '],
    'E': ['#####', '#    ', '#### ', '#    ', '#    ', '#####'],
    'M': ['#   #', '## ##', '# # #', '#   #', '#   #', '#   #'],
    'O': [' ### ', '#   #', '#   #', '#   #', '#   #', ' ### '],
    'N': ['#   #', '##  #', '# # #', '#  ##', '#   #', '#   #'],
    'Q': [' ### ', '#   #', '#   #', '# # #', '#  # ', ' ## #'],
    'U': ['#   #', '#   #', '#   #', '#   #', '#   #', ' ### '],
    'I': ['#####', '  #  ', '  #  ', '  #  ', '  #  ', '#####'],
    'G': [' ####', '#    ', '# ###', '#   #', '#   #', ' ### '],
    'A': [' ### ', '#   #', '#   #', '#####', '#   #', '#   #'],
    'R': ['#### ', '#   #', '#### ', '# #  ', '#  # ', '#   #'],
    '_': ['     ', '     ', '     ', '     ', '     ', '#####'],
    ' ': ['   ', '   ', '   ', '   ', '   ', '   '],
}


def main():
    im = Image.open(io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'show', '%s:%s' % (REV, PATH)])))
    px = im.load()
    W = im.size[0]
    for y in range(8, 16):
        for x in range(W):
            px[x, y] = 0
    ink = set()
    x = 0
    cols = []
    for ch in TEXT:
        g = G[ch]
        for gy, row in enumerate(g):
            for gx, c in enumerate(row):
                if c == '#': ink.add((x + gx, gy))
        x += len(g[0]) + 1
    width = x - 1
    ox = (W - width) // 2
    for (gx, gy) in ink:
        px[ox + gx, 9 + gy] = SHADE[gy]
    # outline: transparent pixels touching ink (8 neighbours), inside the row
    for y in range(8, 16):
        for xx in range(W):
            if px[xx, y] == 0 and any((xx - ox + dx, y - 9 + dy) in ink for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                px[xx, y] = 1
    im.save(os.path.join(ROOT, PATH))
    print('title credit:', TEXT, width, 'px')


if __name__ == '__main__':
    main()
