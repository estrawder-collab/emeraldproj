#!/usr/bin/env python3
"""Ashen Requiem: the Pokedex and trainer card in the ash-and-ember look (re-runnable from git REV).

POKEDEX: every palette of the dex screens (list, info, search, cry, size, area) is remapped: the green stripes and
blue buttons become warm ash and charcoal, the yellow list a pale parchment, saturated accents ember; whites and
blacks stay. The "HOENN" label beside SEEN / OWN (drawn into interface.png) is redrawn as "LOCAL" in the same
two-colour pixel font.
TRAINER CARD: the card palettes (the plain card, the female card and the star tiers) get the same remap, the metal
tiers keep their metal but warmed.
"""
import colorsys, io, subprocess
from PIL import Image

REV = '716f1639'
PNGS = ['graphics/pokedex/menu.png', 'graphics/pokedex/interface.png', 'graphics/pokedex/search_menu.png',
        'graphics/pokedex/cry_screen_bg.png', 'graphics/trainer_card/tiles.png']
PALS = ['graphics/pokedex/bg_hoenn.pal', 'graphics/pokedex/bg_national.pal', 'graphics/pokedex/search_menu.pal',
        'graphics/pokedex/search_results_bg.pal', 'graphics/trainer_card/green.pal', 'graphics/trainer_card/female_bg.pal',
        'graphics/trainer_card/bronze.pal', 'graphics/trainer_card/copper.pal', 'graphics/trainer_card/silver.pal',
        'graphics/trainer_card/gold.pal', 'graphics/trainer_card/star.pal']


def git_bytes(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout


def remap(c):
    h, s, v = colorsys.rgb_to_hsv(*(x / 255 for x in c))
    if s < 0.1 or v < 0.1 or (v > 0.96 and s < 0.15):
        return c
    deg = h * 360
    if 40 <= deg < 75 and s > 0.35:                     # yellow list -> parchment
        nh, ns, nv = 38 / 360, s * 0.32, min(1, v * 1.0)
    elif 75 <= deg < 300:                               # greens, blues, purples -> ash / charcoal, accents ember
        if s > 0.55 and v > 0.55:
            nh, ns, nv = 20 / 360, min(1, s * 0.85), v
        else:
            nh, ns, nv = 24 / 360, s * 0.22, v * 0.9
    else:                                               # reds, pinks, oranges -> ember
        nh, ns, nv = 18 / 360, min(1, s), v
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(nh, ns, nv))


def paper(c):
    """Dex files only (round 13): white panels -> parchment, light neutral greys warmed, like the menus."""
    r, g, b = c
    if max(c) - min(c) < 18:
        if min(c) >= 235:
            return (246, 238, 218)
        if min(c) >= 180:
            return (r, int(g * 0.96), int(b * 0.88))
    return c


GLYPHS = {
    'L': ['1...', '1...', '1...', '1...', '1...', '1...', '1111'],
    'O': ['.11.', '1..1', '1..1', '1..1', '1..1', '1..1', '.11.'],
    'C': ['.111', '1...', '1...', '1...', '1...', '1...', '.111'],
    'A': ['.11.', '1..1', '1..1', '1111', '1..1', '1..1', '1..1'],
}


def redraw_label(im):
    """interface.png: the 32x8 'HOENN' label at y 324-331 becomes 'LOCAL' (light = 1, shadow = 15)."""
    o = im.load()
    for y in range(322, 334):
        for x in range(32): o[x, y] = 0
    light = set()
    for k, ch in enumerate('LOCAL'):
        for r, row in enumerate(GLYPHS[ch]):
            for c, bit in enumerate(row):
                if bit == '1': light.add((k * 6 + c, 324 + r))
    for (x, y) in light: o[x, y] = 1
    for (x, y) in light:
        for (dx, dy) in ((1, 0), (0, 1), (1, 1)):
            if (x + dx, y + dy) not in light and x + dx < 32: o[x + dx, y + dy] = 15


def main():
    for p in PNGS:
        im = Image.open(io.BytesIO(git_bytes(p)))
        pal = im.getpalette(); n = len(pal) // 3
        new = []
        for i in range(n):
            c = remap(tuple(pal[i * 3:i * 3 + 3]))
            new += list(paper(c) if 'pokedex' in p and i % 16 else c)
        im.putpalette(new)
        if p.endswith('interface.png'): redraw_label(im)
        im.save(p)
    for p in PALS:
        l = git_bytes(p).decode().replace('\r', '').split('\n'); n = int(l[2])
        cols = [remap(tuple(int(x) for x in l[3 + i].split())) for i in range(n)]
        if 'pokedex' in p:
            cols = [paper(c) if i % 16 else c for i, c in enumerate(cols)]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    print('dex + trainer card restyled')


if __name__ == '__main__':
    main()
