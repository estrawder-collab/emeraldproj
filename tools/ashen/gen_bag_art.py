#!/usr/bin/env python3
"""Ashen Requiem: the bag screen's bag as a scorched leather satchel (re-runnable from git REV).

graphics/bag/bag.pal (shared by bag_male.png and bag_female.png): the green ramp 1-9 becomes worn leather, the
highlight 10 pale tan, the metal 11-13 old brass. Both sprite sheets get soot: blotches (a smooth noise field, more of it towards the bottom) darken the
leather by one or two steps of the ramp, so the bag looks like it came through the fire.
"""
import io, math, subprocess
from PIL import Image

REV = '716f1639'
LEATHER = [(214, 156, 104), (190, 132, 84), (166, 110, 68), (142, 90, 54), (118, 72, 42), (94, 56, 34),
           (70, 42, 26), (48, 28, 18), (26, 14, 10)]      # indices 1..9, light to dark


def git_bytes(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout


def main():
    l = git_bytes('graphics/bag/bag.pal').decode().replace('\r', '').split('\n')
    cols = [tuple(int(x) for x in l[3 + i].split()) for i in range(16)]
    for i, c in enumerate(LEATHER): cols[1 + i] = c
    cols[10] = (244, 214, 160)
    cols[11], cols[12], cols[13] = (226, 196, 120), (188, 150, 80), (116, 86, 44)
    open('graphics/bag/bag.pal', 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    for f in ('bag_male', 'bag_female'):
        p = 'graphics/bag/%s.png' % f
        im = Image.open(io.BytesIO(git_bytes(p))); o = im.load()
        W, H = im.size
        for fy in range(0, H, 64):
            for y in range(64):
                depth = y / 63
                for x in range(W):
                    v = o[x, fy + y]
                    if not 2 <= v <= 6: continue
                    n = (math.sin(x * 0.55 + fy * 0.1) + math.sin(y * 0.47 + x * 0.21) + math.sin((x + y) * 0.33)) / 3
                    if n + depth * 0.9 > 0.95:
                        o[x, fy + y] = min(9, v + 2)            # soot blotch
                    elif n + depth * 0.9 > 0.8:
                        o[x, fy + y] = min(9, v + 1)            # its edge
        im.save(p)
    print('bag art written')


if __name__ == '__main__':
    main()
