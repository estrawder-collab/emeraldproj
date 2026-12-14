#!/usr/bin/env python3
"""SALTGATE COLOURS: Saltgate Docks draws with gTileset_Slateport (its other users are vanilla maps we never reach), and its
lavender-white cobbles and blue market canvas read as Emerald's Slateport. The secondary palettes 6-11 are remapped from
vanilla (git REV): pale blues / lavenders (the cobbles, curbs, stall frames) become warm weathered stone, saturated blues
(the stall canvas, awnings) rust and ochre canvas, sky-blue glass a grey teal; every other colour loses a little
saturation (sun-faded). The town also takes ASHEN_TINT_SALT (fieldmap.c). Re-runnable. Then run gen_dome_gyms (the ruined
dome by the north gate draws on slot 12), gen_seam_tiles and gen_border_subst (the seam with the Old Rail Bridge).
"""
import colorsys, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REV = 'fdb68c19'
D = 'data/tilesets/secondary/slateport/palettes/%02d.pal'


def remap(c, i):
    if i == 0:
        return c
    r, g, b = (x / 255 for x in c)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    deg = h * 360
    if 180 <= deg <= 300:
        if s < 0.25:                                  # cobbles, curbs, pale stone: warm weathered stone
            h, s, v = 32 / 360, min(0.24, s + 0.10), v * 0.95
        elif 190 <= deg <= 215 and v > 0.85:          # sky-blue glass: grey teal
            h, s, v = 185 / 360, s * 0.45, v * 0.86
        else:                                         # canvas, awnings: rust / ochre
            h = (14 + (deg - 180) / 120 * 20) / 360
            s, v = min(0.62, s * 0.85 + 0.10), v * 0.90
    else:
        s *= 0.85
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h, s, v))


def main():
    for n in range(6, 12):
        p = D % n
        raw = subprocess.check_output(['git', 'show', '%s:%s' % (REV, p)], cwd=ROOT).decode()
        nl = '\r\n' if '\r\n' in raw else '\n'
        lines = raw.split(nl)
        cnt = int(lines[2])
        for i in range(cnt):
            c = tuple(int(x) for x in lines[3 + i].split())
            lines[3 + i] = '%d %d %d' % remap(c, i)
        open(os.path.join(ROOT, p), 'w', newline='').write(nl.join(lines))
    print('saltgate palettes 6-11 written')


if __name__ == '__main__':
    main()
