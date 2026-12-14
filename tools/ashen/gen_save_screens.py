#!/usr/bin/env python3
"""Ashen Requiem: the new-game narration screen and the CONTINUE / NEW GAME menu (re-runnable).

- The new-game narration ("Eight years ago, the heart of CINDERHALL stopped...") showed Professor Birch and Emerald's yellow
  sky over a green lab floor. ILSE's portrait (graphics/trainers/front_pics/ashen_ilse.png, same 64x64 4bpp format) replaces
  graphics/birch_speech/birch.png, and the backdrop palettes (bg0/bg1/bg2.pal) become a dusk gradient over ash ground.
- The title menu (src/main_menu.c) drew its window borders in blue (boy) / pink (girl) on white: ember / rose on parchment.
"""
import re

B = 'graphics/birch_speech/'


def jasc(path, cols):
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


SKY = [(250, 214, 168), (238, 186, 134), (220, 156, 108), (196, 126, 88), (166, 98, 72), (134, 74, 58), (102, 54, 46),
       (72, 38, 36)]
GROUND = [(206, 196, 182), (176, 166, 152), (148, 138, 126), (122, 112, 102), (98, 90, 82), (78, 70, 64)]


def main():
    from PIL import Image
    im = Image.open('graphics/trainers/front_pics/ashen_ilse.png')
    im.putpalette(im.getpalette()[:48])      # 16 colours: the .gbapal is a [16] array
    im.save(B + 'birch.png')
    pal = [(0, 0, 0)] + SKY + GROUND + [(0, 0, 0)]
    jasc(B + 'bg0.pal', pal)
    jasc(B + 'bg1.pal', pal)
    jasc(B + 'bg2.pal', SKY + [(0, 0, 0)] * 8)
    p = 'src/main_menu.c'
    s = open(p).read()
    for a, b in (('palette = RGB_WHITE;\n        LoadPalette(&palette, BG_PLTT_ID(15) + 10',
                  'palette = RGB(29, 27, 24); // Ashen Requiem: parchment (was white)\n        LoadPalette(&palette, BG_PLTT_ID(15) + 10'),
                 ('palette = RGB(26, 26, 25);\n        LoadPalette(&palette, BG_PLTT_ID(15) + 12',
                  'palette = RGB(24, 22, 19);\n        LoadPalette(&palette, BG_PLTT_ID(15) + 12'),
                 ('palette = RGB(4, 16, 31);', 'palette = RGB(26, 12, 4); // Ashen Requiem: ember (was blue)'),
                 ('palette = RGB(31, 3, 21);', 'palette = RGB(23, 8, 11); // Ashen Requiem: rose (was pink)')):
        if a in s: s = s.replace(a, b)
    open(p, 'w').write(s)
    print('save / continue screens written')


if __name__ == '__main__':
    main()
