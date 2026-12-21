#!/usr/bin/env python3
"""MOVE RELEARNER backdrop: the screen was the windows on plain black; now they sit on the party screen's charred ash
(the same 32x32 tileable pattern, gen_party_bg.pattern, a shade darker so the windows stand out).

Writes graphics/ashen_relearner/bg.png (32x32 = 16 tiles, 16 colours); move_relearner.c puts it on BG 2
(char base 2, map base 29, palette 13) repeated every 4x4 cells.

    python3 tools/ashen/gen_relearner_bg.py
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_party_bg


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    pal = [tuple(int(v * 0.8) for v in c) if 1 <= i <= 7 else c for i, c in enumerate(gen_party_bg.PAL)]
    pat = gen_party_bg.pattern()
    im = Image.new('P', (32, 32))
    im.putpalette([v for c in pal for v in c])
    for y in range(32):
        for x in range(32):
            im.putpixel((x, y), pat[y][x])
    im.save('graphics/ashen_relearner/bg.png')
    print('relearner backdrop written')


if __name__ == '__main__':
    main()
