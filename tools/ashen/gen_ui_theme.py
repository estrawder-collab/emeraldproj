#!/usr/bin/env python3
"""Ashen Requiem: an ash-and-ember look for the menus and text boxes (re-runnable; reads the vanilla palettes from git REV).

Emerald's UI is cool blue and teal. Every colour here is remapped in HSV, keeping its brightness so text and edges stay
readable: pale and muted blues/greens/purples become warm ash greys, saturated ones (selection bars, accents) become
ember orange, reds/oranges/yellows lean to ember, whites and near-blacks stay. Text palettes are left alone.
Covered: the 20 text window frames (Options > FRAME), the field message box, sign and name boxes, the start/standard menu
background colours, the bag screen, party menu, summary screen, battle text box + action menu, and the main menu
(Continue / New Game) background, the naming keyboard (not its text colours) and the shop menu.
The OPTION menu's backdrop colour is in src/option_menu.c (sOptionMenuBg_Pal).
"""
import colorsys, io, subprocess
from PIL import Image

REV = '873f76d2'
PNGS = ['graphics/text_window/%d.png' % i for i in range(1, 21)] + [
    'graphics/text_window/message_box.png', 'graphics/text_window/signpost.png', 'graphics/text_window/name_box.png',
    'graphics/party_menu/bg.png', 'graphics/summary_screen/tiles.png', 'graphics/shop/menu.png']
PALS = ['graphics/bag/menu_male.pal', 'graphics/bag/menu_female.pal', 'graphics/battle_interface/textbox_0.pal',
        'graphics/battle_interface/textbox_1.pal', 'graphics/interface/main_menu_bg.pal',
        'graphics/naming_screen/menu.pal', 'graphics/naming_screen/buttons.pal', 'graphics/naming_screen/cursor.pal',
        'graphics/naming_screen/page_swap_upper.pal', 'graphics/naming_screen/page_swap_lower.pal',
        'graphics/naming_screen/page_swap_others.pal']
ASH_H, EMBER_H = 0.075, 0.055
# hand-set entries in palettes that also hold text colours (so they can't go through remap):
# the naming keyboard's three page colours (upper / lower / others) and the naming screen's top bar (text palette 2)
OVERRIDES = {'graphics/naming_screen/keyboard.pal': {13: (182, 170, 156), 14: (214, 150, 108), 15: (152, 152, 114)},
             'graphics/text_window/text_pal2.pal': {11: (255, 176, 96), 12: (232, 128, 56), 13: (64, 36, 28),
                                                    14: (118, 58, 34), 15: (150, 72, 40)}}

# the main menu's backdrop (entry 0) was a loud peach after the remap: dark ash behind CONTINUE / NEW GAME
POST = {'graphics/interface/main_menu_bg.pal': {0: (44, 36, 32)}}
# PNG palette entries set by hand after the remap (palette, entry): the summary screen's text palette 6 keeps a cool
# colour for the lowered nature stat (7/8) and the male symbol (11/12), the party screen its male symbol; the remap had
# made them ember like the reds, so male / female and raised / lowered looked the same
PNG_POST = {'graphics/summary_screen/tiles.png': {(6, 7): (150, 190, 214), (6, 8): (52, 104, 150),
                                                  (6, 11): (176, 214, 226), (6, 12): (70, 128, 170)},
            # party screen: the male symbol's two colours (sGenderMalePalIds 59/60 = palette 3 entries 11/12)
            'graphics/party_menu/bg.png': {(3, 11): (150, 190, 214), (3, 12): (52, 104, 150)},
            # shop buy screen: the white money / description panels and their greys -> parchment, like the menus
            'graphics/shop/menu.png': {(0, 1): (246, 238, 218), (0, 2): (210, 198, 178), (0, 3): (166, 154, 138)}}


def remap(c):
    r, g, b = c
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if s < 0.08 or v < 0.12 or v > 0.97 and s < 0.15:     # greys, black, white
        return c
    cool = 0.2 < h < 0.95
    if cool:
        if s > 0.45 and v > 0.35:                          # accents: ember
            nh, ns, nv = EMBER_H, min(1, s * 0.85), min(1, v * 1.02)
        else:                                              # panels: warm ash
            nh, ns, nv = ASH_H, s * 0.3, v * 0.97
    else:                                                  # reds/oranges/yellows: lean to ember
        nh, ns, nv = h * 0.6 + EMBER_H * 0.4, s, v
    return tuple(max(0, min(255, round(x * 255))) for x in colorsys.hsv_to_rgb(nh % 1, ns, nv))


def git_bytes(path):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True).stdout


def run():
    for p in PNGS:
        im = Image.open(io.BytesIO(git_bytes(p)))
        assert im.mode == 'P', p
        pal = im.getpalette()
        n = len(pal) // 3
        new = []
        for i in range(n):
            new += list(remap(tuple(pal[i * 3:i * 3 + 3])))
        for (pl, e), rgb in PNG_POST.get(p, {}).items():
            new[(pl * 16 + e) * 3:(pl * 16 + e) * 3 + 3] = list(rgb)
        im.putpalette(new)
        im.save(p, transparency=im.info.get('transparency')) if 'transparency' in im.info else im.save(p)
    for p in PALS:
        lines = git_bytes(p).decode().replace('\r', '').split('\n')
        n = int(lines[2])
        cols = [remap(tuple(int(x) for x in lines[3 + i].split())) for i in range(n)]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    for p, table in OVERRIDES.items():
        lines = git_bytes(p).decode().replace('\r', '').split('\n')
        n = int(lines[2])
        cols = [table.get(i, tuple(int(x) for x in lines[3 + i].split())) for i in range(n)]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    for p, table in POST.items():                      # after the remap: single entries set by hand
        lines = open(p).read().replace('\r', '').split('\n')
        n = int(lines[2])
        cols = [table.get(i, tuple(int(x) for x in lines[3 + i].split())) for i in range(n)]
        open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % n + ''.join('%d %d %d\n' % c for c in cols))
    print('ui theme: %d pngs, %d palettes' % (len(PNGS), len(PALS) + len(OVERRIDES)))


if __name__ == '__main__':
    run()
