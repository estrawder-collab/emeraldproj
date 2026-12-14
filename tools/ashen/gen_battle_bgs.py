#!/usr/bin/env python3
"""Ashen Requiem: battle backgrounds for CINDERHALL (re-runnable; reads the vanilla palettes from git REV).

Emerald's battle scenes are flat: a striped sky and the two ground ellipses, so their look is their palettes. Each
environment's palette is remapped in HSV: the sky turns to a hazy amber-grey, living green to dry straw, clear blue
water to murky teal, sand to pale ash glass, rock and cave darker and warmer. battle_bg.c then puts the map's own
withered/ash tint on top (AshenTintBgPalettes on BG palettes 2-4), so a battle in the burn zone matches the map you
were standing on and one in a clean town (Saltgate, the Spire) only carries the base remap.
Round 11: the gym/leader and League (stadium) scenes get their own looks too (SCENES below): each colour keeps its
brightness and takes the scene's hue/saturation, one pair for the pale backdrop and one for the ring.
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


# file -> (backdrop (hue, sat, brightness scale), ring (hue, sat, brightness scale))
SCENES = {
    'building/gym.pal':              ((0.08, 0.10, 0.88), (0.07, 0.42, 0.80)),   # warm ash hall, soot-brown ring
    'building/leader.pal':           ((0.08, 0.12, 0.86), (0.07, 0.72, 0.95)),   # ember ring for the leaders
    'stadium/sidney.pal':            ((0.62, 0.18, 0.62), (0.98, 0.55, 0.78)),   # SABLE: night-steel, siren red
    'stadium/phoebe.pal':            ((0.40, 0.08, 0.70), (0.75, 0.18, 0.80)),   # MOIRA: morgue grey, pale lilac
    'stadium/glacia.pal':            ((0.52, 0.10, 0.86), (0.53, 0.38, 0.86)),   # VERA: frosted glass
    'stadium/drake.pal':             ((0.60, 0.12, 0.72), (0.50, 0.40, 0.70)),   # VARRICK: slate air base
    'stadium/wallace.pal':           ((0.08, 0.06, 0.50), (0.48, 0.55, 0.78)),   # AUREL: charcoal, Halcyon teal
    'stadium/aqua.pal':              ((0.58, 0.10, 0.70), (0.52, 0.45, 0.75)),   # Halcyon teal
    'stadium/magma.pal':             ((0.06, 0.12, 0.62), (0.05, 0.80, 0.92)),   # Covenant embers
    'stadium/battle_frontier.pal':   ((0.08, 0.08, 0.80), (0.09, 0.22, 0.75)),   # the Circuit / link: plain ash
}


def scene(c, bg, ring):
    if c == (0, 0, 0): return c
    h, s, v = hsv(c)
    if s < 0.08 and v < 0.25: return c                    # near-black marks stay
    hh, ss, vs = bg if s < 0.25 else ring
    return rgb(hh, min(1, ss * (0.6 + s)), v * vs)


def run():
    for f, (bg, ring) in SCENES.items():
        src = subprocess.run(['git', 'show', '%s:%s%s' % (REV, ROOT, f)], capture_output=True, text=True, check=True).stdout
        lines = src.replace('\r', '').split('\n')
        n = int(lines[2])
        cols = [tuple(int(x) for x in lines[3 + i].split()) for i in range(n)]
        out = [scene(c, bg, ring) for c in cols]
        open(ROOT + f, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in out))
        print('wrote', f)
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
