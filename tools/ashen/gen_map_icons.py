#!/usr/bin/env python3
"""Ashen Requiem: Town Map / Fly map icons and frame in the ash style (re-runnable from REV; run from the repo root).

  cursor.pal: the white/blue cursor ramp -> pale gold / ember.
  brendan_icon / may_icon: the head icons follow the player look (gen_player_look.py): white/green cap -> ash, blue -> charcoal,
    red -> ember.
  fly_target_icons: the pink town markers -> ember; frame.png (the map's border and title plate): blues -> warm ash,
    orange stays ember.
"""
import colorsys, io, subprocess
from PIL import Image

REV = 'c54e470b'
D = 'graphics/pokenav/region_map/'


def git(path, text=False):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True, text=text).stdout


def rgb(h, s, v):
    return tuple(max(0, min(255, round(x * 255))) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def recolor(c, skin_keep=True):
    r, g, b = c
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if s < 0.08 or v < 0.1:
        return c
    if 0.2 < h < 0.45:                       # greens -> ash
        return rgb(0.08, 0.1, v * 0.8)
    if 0.45 <= h < 0.75:                     # blues -> charcoal / warm ash
        return rgb(0.07, s * 0.25, v * 0.75)
    if h >= 0.75 or h < 0.02:                # pinks / reds -> ember
        return rgb(0.04, max(0.55, s), max(0.55, v))
    return c                                  # skin, browns, oranges


def png_recolor(name, keep=(0,), fixed={}):
    im = Image.open(io.BytesIO(git(D + name)))
    p = im.getpalette()[:48]
    for i in range(16):
        if i in keep:
            continue
        p[i * 3:i * 3 + 3] = fixed.get(i) or recolor(tuple(p[i * 3:i * 3 + 3]))
    im.putpalette(p)
    im.save(D + name)


def main():
    for n in ('brendan_icon.png', 'may_icon.png'):
        png_recolor(n, fixed={9: (178, 170, 160)})     # the white cap / bandana -> ash, like the overworld look
    for n in ('fly_target_icons.png', 'frame.png'):
        png_recolor(n)
    lines = git(D + 'cursor.pal', True).replace('\r', '').split('\n')
    cols = [tuple(int(x) for x in lines[3 + i].split()) for i in range(16)]
    ramp = [(255, 236, 196), (255, 236, 196), (255, 224, 170), (252, 206, 140), (246, 184, 112), (238, 160, 88),
            (226, 134, 66), (210, 108, 48), (188, 84, 36), (164, 64, 28)]
    for i, c in enumerate(ramp, 1):
        cols[i] = c
    open(D + 'cursor.pal', 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    print('map icons written')


if __name__ == '__main__':
    main()
