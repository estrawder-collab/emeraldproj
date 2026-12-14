#!/usr/bin/env python3
"""Ashen Requiem: warm text. The default text colour (DARK_GRAY, index 2) becomes a warm charcoal brown and its shadow
(LIGHT_GRAY, index 3) a warm ash, in the field message box palette (graphics/text_window/message_box.png = text palette 0)
and the standard menu palette (graphics/interface/std_menu.pal). Glyph shapes are untouched. Run AFTER gen_ui_theme.py
(which rewrites message_box.png's frame colours). Re-runnable.
"""
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
INK, SHADOW = (78, 64, 58), (214, 200, 186)


def main():
    p = os.path.join(ROOT, 'graphics/text_window/message_box.png')
    im = Image.open(p)
    pal = im.getpalette()[:48]
    pal[6:9], pal[9:12] = list(INK), list(SHADOW)
    im.putpalette(pal)
    im.save(p)
    p = os.path.join(ROOT, 'graphics/interface/std_menu.pal')
    lines = open(p).read().replace('\r', '').split('\n')
    lines[3 + 2] = '%d %d %d' % INK
    lines[3 + 3] = '%d %d %d' % SHADOW
    open(p, 'w', newline='\r\n').write('\n'.join(lines).rstrip('\n') + '\n')
    print('text tint written')


if __name__ == '__main__':
    main()
