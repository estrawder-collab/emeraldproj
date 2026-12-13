#!/usr/bin/env python3
"""Ashen Requiem: the evolution scene in embers (re-runnable).

The scene's rings pulse through bg_anim.pal entries 0-13 (black up to vanilla's bright ice blue) and 17-31 (a second,
lighter run); bg_anim_intro.pal fades them in through greys. Here the runs go black -> maroon -> ember -> orange -> pale
gold, the intro greys are warm ash, and the sparkles (graphics/misc/evo_sparkle.png) burn gold instead of steel.
"""
import colorsys
from PIL import Image

E = 'graphics/evolution_scene/'


def lerp(stops, n):
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(stops) - 1)
        k = min(int(t), len(stops) - 2)
        f = t - k
        a, b = stops[k], stops[k + 1]
        out.append(tuple(int(round(a[j] + (b[j] - a[j]) * f)) for j in range(3)))
    return out


def read(path):
    l = open(path).read().replace('\r', '').split('\n')
    return [tuple(int(v) for v in l[3 + i].split()) for i in range(int(l[2]))]


def write(path, cols):
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def warm(c):
    r, g, b = c
    if r == g == b == 0: return c
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(0.07, 0.16, v))


def main():
    cols = read(E + 'bg_anim.pal')
    ramp1 = lerp([(0, 0, 0), (40, 12, 10), (110, 30, 18), (190, 70, 30), (238, 130, 54), (255, 214, 150)], 14)
    ramp2 = lerp([(80, 30, 20), (150, 58, 28), (214, 100, 42), (246, 156, 74), (255, 214, 150)], 15)
    cols[0:14] = ramp1
    cols[17:32] = ramp2
    write(E + 'bg_anim.pal', cols)
    write(E + 'bg_anim_intro.pal', [warm(c) for c in read(E + 'bg_anim_intro.pal')])
    im = Image.open('graphics/misc/evo_sparkle.png')
    p = im.getpalette()
    gold = lerp([(96, 40, 20), (190, 92, 36), (246, 170, 70), (255, 236, 180), (255, 255, 240)], 8)
    for i in range(8, 16):
        p[i * 3:i * 3 + 3] = gold[i - 8]
    im.putpalette(p); im.save('graphics/misc/evo_sparkle.png')
    print('evolution scene written')


if __name__ == '__main__':
    main()
