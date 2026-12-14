#!/usr/bin/env python3
"""Ashen Requiem: weather overlays as soot, haze and embers (re-runnable from REV; run from the repo root).

  fog.pal (shared by fog, falling ash, rain and snow sprites): the greys get a warm brown cast (haze instead of mist),
    the falling-ash flake colour (14) turns pale ash, and the two spare entries (10, 11; vanilla magenta)
    become embers. Entry 9 is the SHADOW colour (soot brown): the blended overworld shadows (shadow_*.png, PALTAG_WEATHER) are drawn in it.
  ash.png: one flake in five is redrawn in the ember entries, so the ash fall glows here and there.
  sandstorm.png: gold sand -> a brown-grey soot storm.  cloud.png (sunny-day cloud reflections): sky blue -> smoke.
Run gen_field_fx.py first: it writes fog.pal's rain entries (1-3); this script keeps them.
"""
import colorsys, io, subprocess
from PIL import Image

REV = 'c54e470b'
W = 'graphics/weather/'


def git(p, text=False):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True, text=text).stdout


def hsv(c): return colorsys.rgb_to_hsv(*(x / 255 for x in c))
def rgb(h, s, v): return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def haze(c):
    h, s, v = hsv(c)
    if c == (0, 0, 0): return c
    return rgb(0.08, 0.1, v * 0.96)


def main():
    # fog.pal: keep the current rain entries 1-3 (gen_field_fx.py), warm the greys, flake + embers
    lines = open(W + 'fog.pal').read().replace('\r', '').split('\n')
    cols = [tuple(int(x) for x in lines[3 + i].split()) for i in range(16)]
    orig = git(W + 'fog.pal', True).replace('\r', '').split('\n')
    for i in (4, 5, 6, 7, 8, 12, 13, 15):                # from REV, so a re-run doesn't darken them again
        cols[i] = haze(tuple(int(x) for x in orig[3 + i].split()))
    cols[14] = (232, 224, 212)
    cols[9] = (38, 26, 20)   # shadow colour (vanilla black, now soot brown), never an ember
    cols[10], cols[11] = (255, 178, 92), (232, 112, 48)
    open(W + 'fog.pal', 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    im = Image.open(io.BytesIO(git(W + 'ash.png')))
    px = im.load(); n = 0
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y] == 14:
                n += 1
                if n % 5 == 0: px[x, y] = 10 if (n // 5) % 2 else 11
    p = im.getpalette()[:48]
    for i, c in enumerate(cols): p[i * 3:i * 3 + 3] = c
    im.putpalette(p); im.save(W + 'ash.png')
    for f, fn in (('sandstorm.png', lambda c: c if c == (0, 0, 0) else rgb(0.07, hsv(c)[1] * 0.35, hsv(c)[2] * 0.78)),
                  ('cloud.png', lambda c: c if c == (0, 0, 0) else rgb(0.07, hsv(c)[1] * 0.15, hsv(c)[2] * 0.85))):
        im = Image.open(io.BytesIO(git(W + f)))
        p = im.getpalette()[:48]
        for i in range(16): p[i * 3:i * 3 + 3] = fn(tuple(p[i * 3:i * 3 + 3]))
        im.putpalette(p); im.save(W + f)
    print('weather overlays written')


if __name__ == '__main__':
    main()
