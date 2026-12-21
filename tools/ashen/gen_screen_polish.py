#!/usr/bin/env python3
"""Screens that still wore Emerald's cool colours (round 39; re-runnable: palettes from git REV, PNG entries set in place).

  BERRY TAG (bag > berry > CHECK TAG): the mint tag and blue-striped backdrop -> parchment tag on the bag screen's
  ember stripes; the text boxes' white -> parchment (check_berry.pal 0/1 and berry_tag_screen.pal 0/1 together).
  SUMMARY: the boxes' near-white fills -> parchment, the lilac-white strip in every page header (tiles.png palette 4 entry 8) -> parchment, and the lilac
  markings (circle / square / triangle / heart; summary + PC box) -> warm ash.
  EGG HATCH: the platform glows amber; egg_hatch.c lays the relearner's ash pattern behind it.
The stat editor (gen_stat_editor_theme.py) and the relearner backdrop (gen_relearner_bg.py) were done the same round.

    python3 tools/ashen/gen_screen_polish.py
"""
import subprocess
from PIL import Image

REV = 'fdb68c19'
PARCH = (248, 240, 222)
PALS = {
    'graphics/bag/check_berry.pal': {
        1: PARCH,
        2: (246, 238, 222), 3: (234, 222, 198), 4: (224, 210, 184), 5: (214, 196, 168), 6: (204, 186, 158),
        7: (192, 172, 142), 8: (182, 160, 130),                              # 0: the tag's mint -> parchment
        16 * 3 + 1: (248, 242, 230), 16 * 3 + 2: (240, 230, 214), 16 * 3 + 3: (232, 218, 198),
        16 * 3 + 4: (224, 206, 182), 16 * 3 + 5: (216, 194, 166), 16 * 3 + 6: (208, 182, 150),
        16 * 3 + 7: (200, 170, 134), 16 * 3 + 8: (192, 158, 118),            # 3: pale blues -> warm whites
        16 * 4 + 12: (206, 132, 88), 16 * 4 + 13: (150, 78, 46)},            # 4: the blue stripes -> ember
    'graphics/bag/berry_tag_screen.pal': {0: PARCH, 1: PARCH},
    # EGG HATCH: the cream-yellow platform (trade GBA palette 2 entries 9-14) -> a warm amber glow
    'graphics/trade/gba_pal2.pal': {32 + 9: (255, 226, 170), 32 + 10: (236, 200, 140), 32 + 11: (214, 174, 116),
                                    32 + 12: (190, 146, 92), 32 + 13: (140, 100, 62), 32 + 14: (76, 52, 36)},
    'graphics/summary_screen/markings.pal': {1: (150, 126, 108), 2: (176, 150, 128)},
}
PNG = {'graphics/summary_screen/tiles.png': {(4, 8): PARCH,
       # the boxes' cool near-white fills (entry 5 of palettes 0/2/3/5) -> the parchment the other screens use
       (0, 5): (246, 238, 218), (2, 5): (246, 238, 218), (3, 5): (246, 238, 218), (5, 5): (246, 238, 218)}}


def readpal(text):
    l = text.replace('\r', '').split('\n')
    return [tuple(int(v) for v in l[3 + i].split()) for i in range(int(l[2]))]


def main():
    for path, table in PALS.items():
        cols = readpal(subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, text=True,
                                      check=True).stdout)
        for i, c in table.items():
            cols[i] = c
        open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))
    for path, table in PNG.items():
        im = Image.open(path)
        pal = im.getpalette()
        for (pl, e), c in table.items():
            pal[(pl * 16 + e) * 3:(pl * 16 + e) * 3 + 3] = list(c)
        im.putpalette(pal)
        im.save(path)
    print('screen palettes written')


if __name__ == '__main__':
    main()
