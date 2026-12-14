#!/usr/bin/env python3
"""Ashen Requiem: the PC box wallpapers as places in Cinderhall (re-runnable from git REV).

Each of the 16 default wallpapers keeps its drawing (frame.png + bg.png) and gets a new palette and a new name:
every colour keeps its brightness, takes the place's hue, and its saturation is scaled; strongly saturated colours
take the place's accent hue instead. The wallpaper set names change too, and the storage screen's own palettes
(scrolling background, menus, text windows) get the ash-and-ember remap the other menus use.
`--preview out.png` draws every recoloured frame + bg without writing.
"""
import colorsys, io, re, subprocess, sys
from PIL import Image

REV = 'dc9e39d3'
D = 'graphics/pokemon_storage/wallpapers/%s/%s.png'
# folder: (menu enum, new name, hue deg, sat scale, accent hue deg, value scale)
THEMES = {
    'forest':     ('MENU_FOREST', 'HOLLOW', 80, 0.35, 20, 0.85),
    'city':       ('MENU_CITY', 'HALCYON', 176, 0.45, 176, 1.0),
    'desert':     ('MENU_DESERT', 'GLASSFIELD', 34, 0.35, 18, 0.95),
    'savanna':    ('MENU_SAVANNA', 'WITHERED', 42, 0.45, 20, 0.95),
    'crag':       ('MENU_CRAG', 'THE KILN', 16, 0.45, 12, 0.85),
    'volcano':    ('MENU_VOLCANO', 'THE CORE', 14, 0.9, 30, 1.0),
    'snow':       ('MENU_SNOW', 'ASHFALL', 30, 0.08, 18, 0.92),
    'cave':       ('MENU_CAVE', 'CATACOMBS', 36, 0.2, 280, 0.8),
    'beach':      ('MENU_BEACH', 'SALTGATE', 200, 0.25, 30, 0.95),
    'seafloor':   ('MENU_SEAFLOOR', 'UNDERTOW', 186, 0.55, 170, 0.8),
    'river':      ('MENU_RIVER', 'FLOODGATE', 160, 0.3, 40, 0.88),
    'sky':        ('MENU_SKY', 'SKYWAY', 28, 0.5, 22, 1.0),
    'polkadot':   ('MENU_POLKADOT', 'EMBERS', 20, 0.15, 24, 0.75),
    'pokecenter': ('MENU_POKECENTER', 'CLINIC', 140, 0.3, 140, 1.0),
    'machine':    ('MENU_MACHINE', 'RELAY', 40, 0.45, 28, 0.9),
    'plain':      ('MENU_SIMPLE', 'ASH', 28, 0.12, 18, 1.0),
}
SETS = {'MENU_SCENERY_1': 'ROADS', 'MENU_SCENERY_2': 'BURN ZONE', 'MENU_SCENERY_3': 'COAST', 'MENU_ETCETERA': 'OTHER'}
# the PKMN DATA panel prints its text on palette 3 (the scrolling background): entries 4/5 = the male symbol (6/7 the
# female); the remap made them ember like the female's, so they stay a slate blue (the background tiles use 8-10)
UI_KEEP_COOL = {p: {4: (96, 150, 206), 5: (52, 104, 150)} for p in
                ['graphics/pokemon_storage/scrolling_bg.pal', 'graphics/pokemon_storage/scrolling_bg_move_items.pal']}
UI_PALS = ['graphics/pokemon_storage/scrolling_bg.pal', 'graphics/pokemon_storage/interface.pal',
           'graphics/pokemon_storage/display_menu.pal', 'graphics/pokemon_storage/party_menu.pal',
           'graphics/pokemon_storage/text_windows.pal', 'graphics/pokemon_storage/box_selection_popup.pal',
           'graphics/pokemon_storage/scrolling_bg_move_items.pal']


def git_bytes(p): return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True).stdout


def theme_remap(c, hue, sat, acc, val):
    h, s, v = colorsys.rgb_to_hsv(*(x / 255 for x in c))
    if v > 0.97 and s < 0.03: return c
    if s < 0.06: nh, ns = hue, 0.06 * sat * 4
    elif s > 0.6 and v > 0.45: nh, ns = acc, min(1, s * 0.9)
    else: nh, ns = hue, min(1, s * sat + 0.04)
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(nh / 360, ns, v * val))


def ui_remap(c):
    h, s, v = colorsys.rgb_to_hsv(*(x / 255 for x in c))
    if s < 0.1 or v < 0.1 or (v > 0.96 and s < 0.15): return c
    deg = h * 360
    if 75 <= deg < 300:
        nh, ns, nv = (20, min(1, s * 0.85), v) if (s > 0.55 and v > 0.55) else (24, s * 0.22, v * 0.9)
    else:
        nh, ns, nv = 18, min(1, s), v
    return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(nh / 360, ns, nv))


def recolour_png(path, fn):
    im = Image.open(io.BytesIO(git_bytes(path)))
    pal = im.getpalette(); n = len(pal) // 3
    new = []
    for i in range(n): new += list(fn(tuple(pal[i * 3:i * 3 + 3])) if i else pal[0:3])
    im.putpalette(new)
    return im


def main(preview=None):
    sheet = Image.new('RGB', (4 * 168, 4 * 56), (200, 194, 180)) if preview else None
    for k, (folder, (menu, name, hue, sat, acc, val)) in enumerate(THEMES.items()):
        fn = lambda c: theme_remap(c, hue, sat, acc, val)
        fr = recolour_png(D % (folder, 'frame'), fn)
        bg = recolour_png(D % (folder, 'bg'), fn)
        if preview:
            x, y = (k % 4) * 168, (k // 4) * 56
            sheet.paste(fr.convert('RGB'), (x, y)); sheet.paste(bg.convert('RGB').resize((48, 32), Image.NEAREST), (x + 130, y))
        else:
            fr.save(D % (folder, 'frame')); bg.save(D % (folder, 'bg'))
    if preview:
        sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(preview); return
    p = 'src/pokemon_storage_system.c'; s = open(p).read()
    for folder, (menu, name, *_r) in THEMES.items():
        s = re.sub(r'(\[%s\]\s*= COMPOUND_STRING\(")[^"]*("\),)' % menu, lambda m: m.group(1) + name + m.group(2), s)
    for menu, name in SETS.items():
        s = re.sub(r'(\[%s\]\s*= COMPOUND_STRING\(")[^"]*("\),)' % menu, lambda m: m.group(1) + name + m.group(2), s)
    open(p, 'w').write(s)
    for p in UI_PALS:
        l = git_bytes(p).decode().replace('\r', '').split('\n'); n = int(l[2])
        cols = [ui_remap(tuple(int(x) for x in l[3 + i].split())) for i in range(n)]
        for i, c in UI_KEEP_COOL.get(p, {}).items():
            cols[i] = c
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    print('box wallpapers + storage screen written')


if __name__ == '__main__':
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--preview' else None)
