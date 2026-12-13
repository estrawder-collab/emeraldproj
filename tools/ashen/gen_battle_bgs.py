#!/usr/bin/env python3
"""Ashen Requiem: battle backgrounds for CINDERHALL (re-runnable; reads the vanilla palettes from git REV).

Emerald's battle scenes are flat: a striped sky and the two ground ellipses, so their look is their palettes. Each
environment's palette is remapped in HSV: the sky turns to a hazy amber-grey, living green to dry straw, clear blue
water to murky teal, sand to pale ash glass, rock and cave darker and warmer. battle_bg.c then puts the map's own
withered/ash tint on top (AshenTintBgPalettes on BG palettes 2-4), so a battle in the burn zone matches the map you
were standing on and one in a clean town (Saltgate, the Spire) only carries the base remap.
The gym/leader and the League (stadium) palettes are left alone.
"""
import colorsys, subprocess

REV = '0314b67f'
ROOT = 'graphics/battle_environment/'
# env file -> rule
FILES = {
    'tall_grass/palette.pal': 'grass', 'long_grass/palette.pal': 'grass_dark', 'plain/palette.pal': 'grass',
    'sand/palette.pal': 'sand', 'pond_water/palette.pal': 'water', 'water/palette.pal': 'water',
    'underwater/palette.pal': 'underwater', 'rock/palette.pal': 'rock', 'cave/palette.pal': 'cave',
    'building/palette.pal': 'building', 'sky/palette.pal': 'sky',
}


def hsv(c): return colorsys.rgb_to_hsv(*(x / 255 for x in c))


def rgb(h, s, v): return tuple(max(0, min(255, int(round(x * 255)))) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def haze(h, s, v):
    """pale sky: warm smoke"""
    return rgb(0.08, min(0.16, s * 0.9 + 0.06), v * 0.93)


def remap(c, rule):
    if c == (0, 0, 0): return c
    h, s, v = hsv(c)
    sky = s < 0.3 and v > 0.84
    if rule in ('grass', 'grass_dark'):
        if sky: return haze(h, s, v)
        if 0.14 < h < 0.5:                       # green -> straw / dead grass
            return rgb(0.13 + (h - 0.3) * 0.12, s * (0.66 if rule == 'grass' else 0.7), v * (0.82 if rule == 'grass' else 0.72))
        return rgb(h * 0.8, s * 0.6, v * 0.9)
    if rule == 'sand':
        if sky: return haze(h, s, v)
        return rgb(0.1, s * 0.42, v * 0.92)        # pale glassy ash
    if rule == 'water':
        if sky or (s < 0.12): return haze(h, s, v)
        if 0.45 < h < 0.75: return rgb(0.5, s * 0.55, v * 0.8)
        if 0.14 < h < 0.45: return rgb(0.105, s * 0.5, v * 0.84)   # the grass rim of a pond
        return rgb(h, s * 0.6, v * 0.85)
    if rule == 'underwater':
        return rgb(0.47 + (h - 0.6) * 0.3, s * 0.6, v * 0.72)
    if rule == 'rock':
        if sky: return haze(h, s, v)
        return rgb(0.07, s * 0.6, v * 0.82)
    if rule == 'cave':
        return rgb(0.05, s * 0.65, v * 0.66)
    if rule == 'building':
        return rgb(h, s * 0.7, v * 0.96)
    if rule == 'sky':
        return rgb(0.06 + (h - 0.6) * 0.05, s * 0.8 + 0.08, v * 0.95)
    return c


def run():
    for f, rule in FILES.items():
        src = subprocess.run(['git', 'show', '%s:%s%s' % (REV, ROOT, f)], capture_output=True, text=True, check=True).stdout
        lines = src.replace('\r', '').split('\n')
        n = int(lines[2])
        cols = [tuple(int(x) for x in lines[3 + i].split()) for i in range(n)]
        out = [remap(c, rule) for c in cols]
        open(ROOT + f, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in out))
        print('wrote', f)
    p = 'src/battle_bg.c'; s = open(p).read()
    if 'AshenTintBgPalettes' not in s:
        a = '    LoadPalette(gBattleEnvironmentInfo[environment].palette, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);\n'
        assert s.count(a) == 1
        s = s.replace(a, a + '    AshenTintBgPalettes(2, 3, TRUE); // Ashen Requiem: the map\'s tint (tools/ashen/gen_battle_bgs.py)\n')
        a = '        LoadPalette(gBattleEnvironmentInfo[GetBattleEnvironmentOverride()].palette, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);\n'
        assert s.count(a) == 1
        s = s.replace(a, a + '        AshenTintBgPalettes(2, 3, TRUE); // Ashen Requiem\n')
        if '#include "fieldmap.h"' not in s:
            s = s.replace('#include "global.h"\n', '#include "global.h"\n#include "fieldmap.h"\n', 1)
        open(p, 'w').write(s)


if __name__ == '__main__':
    run()
