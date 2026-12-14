#!/usr/bin/env python3
"""Ashen Requiem: warm text. The default text colour (DARK_GRAY, index 2) becomes a warm charcoal brown and its shadow
(LIGHT_GRAY, index 3) a warm ash, and the fill (WHITE, index 1) parchment, in the field message box palette (graphics/text_window/message_box.png = text palette 0)
and the standard menu palette (graphics/interface/std_menu.pal). Glyph shapes are untouched. Run AFTER gen_ui_theme.py
(which rewrites message_box.png's frame colours). Re-runnable.
"""
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
INK, SHADOW = (78, 64, 58), (214, 200, 186)
PAPER = (246, 238, 218)    # round 12: the window fill (WHITE, index 1) is parchment like the battle menus
FRAME1_WARM = {(48, 46, 45): (48, 42, 36), (103, 98, 94): (103, 91, 75), (127, 123, 120): (127, 114, 96), (144, 136, 129): (144, 126, 103), (183, 181, 178): (183, 168, 142), (222, 213, 222): (222, 198, 177)}


def main():
    p = os.path.join(ROOT, 'graphics/text_window/message_box.png')
    im = Image.open(p)
    pal = im.getpalette()[:48]
    pal[3:6], pal[6:9], pal[9:12] = list(PAPER), list(INK), list(SHADOW)
    im.putpalette(pal)
    im.save(p)
    p = os.path.join(ROOT, 'graphics/interface/std_menu.pal')
    lines = open(p).read().replace('\r', '').split('\n')
    lines[3 + 1] = '%d %d %d' % PAPER
    lines[3 + 2] = '%d %d %d' % INK
    lines[3 + 3] = '%d %d %d' % SHADOW
    open(p, 'w', newline='\r\n').write('\n'.join(lines).rstrip('\n') + '\n')
    # the frames' inner strip (pure white) would leave a white seam around the parchment fill
    n = 0
    for f in ['message_box.png'] + ['%d.png' % i for i in range(1, 21)]:
        p = os.path.join(ROOT, 'graphics/text_window', f)
        im = Image.open(p)
        pal = im.getpalette()[:48]
        used = set(im.getdata()) if not hasattr(im, 'get_flattened_data') else set(im.get_flattened_data())
        for i in used:
            if i and min(pal[i * 3:i * 3 + 3]) >= 240:
                pal[i * 3:i * 3 + 3] = list(PAPER)
                n += 1
        if f == '1.png':    # the default frame: its cool greys warm up to sit beside the parchment
            for i in used:
                c = tuple(pal[i * 3:i * 3 + 3])
                if c in FRAME1_WARM:
                    pal[i * 3:i * 3 + 3] = list(FRAME1_WARM[c])
        im.putpalette(pal)
        im.save(p)
    print('text tint written;', n, 'frame whites -> parchment')


if __name__ == '__main__':
    main()
