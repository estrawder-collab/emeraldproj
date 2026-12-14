#!/usr/bin/env python3
"""Ashen Requiem: type tags and status labels, ash-dusted (re-runnable from git REV).

Type colours are how players read a move, so the hues stay; every colour loses a fifth of its saturation and a little
brightness, and pure white turns parchment. Covered: the summary/battle type tags (move_types_1-3.pal), the battle
type indicators (battle_icons1/2.pal) and the PSN/PAR/SLP/BRN/FRZ labels of the party and summary screens
(graphics/interface/status_icons.png).
"""
import colorsys, io, subprocess
from PIL import Image

REV = 'c54e470b'
PALS = ['graphics/types/move_types_1.pal', 'graphics/types/move_types_2.pal', 'graphics/types/move_types_3.pal',
        'graphics/types/battle_icons1.pal', 'graphics/types/battle_icons2.pal']


def git(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout


def dust(c):
    r, g, b = (x / 255 for x in c)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    if v > 0.92 and s < 0.08: return (238, 228, 206)
    if v < 0.08: return c
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h, s * 0.8, v * 0.94))


def main():
    for p in PALS:
        l = git(p).decode().replace('\r', '').split('\n'); n = int(l[2])
        cols = [tuple(int(v) for v in l[3 + i].split()) for i in range(n)]
        cols = [cols[0]] + [dust(c) for c in cols[1:]]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    p = 'graphics/interface/status_icons.png'
    im = Image.open(io.BytesIO(git(p)))
    pal = im.getpalette()[:48]
    new = pal[:3]
    for i in range(1, 16): new += list(dust(tuple(pal[i * 3:i * 3 + 3])))
    im.putpalette(new); im.save(p)
    print('type and status icons written')


if __name__ == '__main__':
    main()
