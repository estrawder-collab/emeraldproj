#!/usr/bin/env python3
"""Ashen Requiem: the male player's battle front picture (run from the repo root).

front_source.png is the finished 64x64 picture (15 colours + transparency). This script fixes the order of its colours
into the trainer palette, writes graphics/trainers/palettes/brendan.pal, and writes the indexed
graphics/trainers/front_pics/brendan.png. The battle back picture (backpic.py) shares this palette and is drawn in the
same slots: 2-3 skin, 4 hair, 5/9 scarf, 6-7 coat, 8 outline, 10-11 ember.
"""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PALETTE = [(115, 197, 164),                                   # 0 transparent
           (0xff, 0xe1, 0xae), (0xff, 0xbe, 0x92), (0xd7, 0x8c, 0x67),   # 1-3 skin: light, base, shade
           (0x82, 0x42, 0x26),                                # 4 brown (hair, boots, satchel)
           (0x7e, 0x7e, 0x87),                                # 5 mid grey (scarf shade, lantern)
           (0x45, 0x45, 0x4c), (0x23, 0x21, 0x2b),            # 6-7 coat, coat shade / trousers
           (0, 0, 0),                                         # 8 outline
           (0xbb, 0xbb, 0xb6),                                # 9 ash (scarf)
           (0xff, 0x84, 0x14), (0xbc, 0x52, 0x18),            # 10-11 ember, ember shade
           (0xe0, 0xa7, 0x15),                                # 12 mustard
           (0xb8, 0x78, 0x42),                                # 13 light brown
           (0xff, 0xe8, 0x56),                                # 14 lantern yellow
           (0x4d, 0x26, 0x1a)]                                # 15 dark brown
def main():
    src = Image.open(os.path.join(HERE, 'front_source.png')).convert('RGBA'); assert src.size == (64, 64)
    slot = {c: i for i, c in enumerate(PALETTE) if i}
    data = []
    for r, g, b, a in src.getdata():
        if a < 128: data.append(0)
        else:
            assert (r, g, b) in slot, 'colour %r is not in PALETTE' % ((r, g, b),)
            data.append(slot[(r, g, b)])
    im = Image.new('P', (64, 64)); im.putpalette([v for c in PALETTE for v in c]); im.putdata(data)
    im.save('graphics/trainers/front_pics/brendan.png', bits=4)
    open('graphics/trainers/palettes/brendan.pal', 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in PALETTE))
    print('front picture and trainer palette written; %d colours used' % len(set(data) - {0}))
if __name__ == '__main__':
    main()
