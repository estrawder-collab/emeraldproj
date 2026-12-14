#!/usr/bin/env python3
"""Ashen Requiem: weather and field effects in Cinderhall's colours (re-runnable from git REV).

- Tall grass rustle, cut grass and the green parts of the general field-effect palettes (general_0/1, cut_grass) turn
  dry straw, so a rustle in withered grass doesn't flash Emerald green.
- Water ripples, splashes and puddles (the blues of general_0/1) turn the murky teal of our water.
- Rain (the light blues of weather/fog.pal, shared by the rain sprites) turns sooty grey.
- The ash pile effect (field_effects/palettes/ash.pal: olive and mint) turns grey ash with a pale highlight.
Footprints, sand and white stay as they are.
"""
import colorsys, subprocess

REV = 'c54e470b'


def git(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout.decode()


def hsv(c): return colorsys.rgb_to_hsv(*(x / 255 for x in c))
def rgb(h, s, v): return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def straw_teal(c):
    h, s, v = hsv(c)
    if s < 0.12: return c
    if 0.17 < h < 0.45: return rgb(0.12, s * 0.6, v * 0.82)       # greens -> dry straw
    if 0.47 < h < 0.72: return rgb(0.50, s * 0.55, v * 0.72)      # blues -> murky teal
    return c


def soot(c):
    h, s, v = hsv(c)
    if 0.47 < h < 0.72 and s > 0.2: return rgb(0.08, 0.08, v * 0.86)   # rain blues -> sooty grey
    return c


def ash(c):
    h, s, v = hsv(c)
    if c == (0, 0, 0) or s < 0.05: return c
    return rgb(0.07, 0.1, v * 0.9)                                   # olive / mint -> warm grey ash


JOBS = {'graphics/field_effects/palettes/general_0.pal': straw_teal,
        'graphics/field_effects/palettes/general_1.pal': straw_teal,
        'graphics/field_effects/palettes/cut_grass.pal': straw_teal,
        'graphics/weather/fog.pal': soot,
        'graphics/field_effects/palettes/ash.pal': ash}


def main():
    for p, fn in JOBS.items():
        l = git(p).replace('\r', '').split('\n'); n = int(l[2])
        cols = [tuple(int(v) for v in l[3 + i].split()) for i in range(n)]
        cols = [fn(c) for c in cols]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    print('field effects written')


if __name__ == '__main__':
    main()
