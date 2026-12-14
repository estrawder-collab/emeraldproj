#!/usr/bin/env python3
"""Ashen Requiem: clinic and mart rooms in ash and sage (re-runnable from REV; run from the repo root).

Our clinics (LAYOUT_ASHEN_CLINIC, also the League lobby) use gTileset_PokemonCenter and our marts (LAYOUT_ASHEN_MART, the
Wellness Office, the Spire roof...) use gTileset_Shop; both still had the Pokemon Center's orange walls / cream floor and the
Mart's mint floor. Their secondary palettes (6-11) are remapped in HSV:
  CLINIC: orange walls -> muted brick, cream/yellow floor -> pale sage, blues -> grey teal, purples -> ash.
  MART:   mint/green floor -> warm ash stone with a sage tint, teal walls -> grey teal, oranges -> rust.
Greys, black and white are kept, and the red Poke Ball tops on the counter go a darker ember.
"""
import colorsys, subprocess

REV = 'c54e470b'


def pal(path):
    t = subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True, text=True).stdout
    lines = t.replace('\r', '').split('\n')
    return [tuple(int(x) for x in lines[3 + i].split()) for i in range(int(lines[2]))]


def hsv(c):
    return colorsys.rgb_to_hsv(*(x / 255 for x in c))


def rgb(h, s, v):
    return tuple(max(0, min(255, round(x * 255))) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def clinic(c):
    h, s, v = hsv(c)
    if s < 0.1 or v < 0.1:
        return c
    if h < 0.13 or h > 0.95:                   # oranges / reds
        if s > 0.75 and v > 0.9:               # pure reds (ball tops, signs): ember
            return rgb(0.03, 0.8, 0.78)
        if v > 0.85 and s < 0.35:              # pale peach -> parchment
            return rgb(0.09, s * 0.6, v * 0.94)
        return rgb(0.04, s * 0.55, v * 0.82)   # walls: muted brick
    if h < 0.2 and s > 0.5:                     # strong yellows (stools) -> ochre
        return rgb(0.1, s * 0.6, v * 0.82)
    if h < 0.2:                                 # creams / yellows: the floor -> pale sage
        return rgb(0.24, max(0.1, s * 0.55), v * 0.9)
    if h < 0.45:                                # greens (plants)
        return rgb(h, s * 0.7, v * 0.92)
    if h < 0.72:                                # blues -> grey teal
        return rgb(0.5, s * 0.45, v * 0.88)
    return rgb(0.08, s * 0.25, v * 0.85)        # purples -> ash


def mart(c):
    h, s, v = hsv(c)
    if s < 0.1 or v < 0.1:
        return c
    if 0.2 <= h < 0.47:                         # mint / green floor -> warm ash stone, faint sage
        return rgb(0.16, s * 0.35, v * 0.86)
    if 0.47 <= h < 0.72:                        # teal / blue walls and glass -> grey teal
        return rgb(0.5, s * 0.45, v * 0.88)
    if h < 0.13 or h > 0.95:
        if s > 0.75 and v > 0.9:
            return rgb(0.03, 0.8, 0.78)
        return rgb(0.05, s * 0.6, v * 0.85)    # oranges -> rust
    if h < 0.2:
        return rgb(0.11, s * 0.6, v * 0.9)      # yellows -> ochre
    return rgb(0.08, s * 0.25, v * 0.85)        # purples -> ash


def main():
    for ts, fn in (('pokemon_center', clinic), ('shop', mart)):
        for i in range(6, 12):
            p = 'data/tilesets/secondary/%s/palettes/%02d.pal' % (ts, i)
            cols = [fn(c) if k else c for k, c in enumerate(pal(p))]
            open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    print('clinic + mart palettes written')


if __name__ == '__main__':
    main()
