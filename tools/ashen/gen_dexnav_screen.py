#!/usr/bin/env python3
"""DEXNAV SCREEN: the DexNav's full screen (graphics/dexnav/gui.pal, one BG palette) was the CFRU blue / red / white.
Colour by colour: the blue panels become charcoal and warm brown, the red headers ember, white parchment, the LAND
header's green a dusty moss. Tiles and tilemap untouched. Re-runnable (fixed values).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'graphics/dexnav/gui.pal')
NEW = {
    1: (240, 226, 196),                                     # white -> parchment
    2: (206, 96, 48), 9: (130, 52, 30), 15: (86, 36, 24),   # reds -> ember
    4: (52, 40, 34), 5: (92, 72, 58), 13: (128, 104, 84), 8: (160, 132, 104), 14: (214, 194, 160),   # blues -> browns
    6: (140, 140, 80), 10: (108, 112, 64), 12: (198, 198, 150),   # greens -> moss
    7: (100, 90, 82), 11: (180, 166, 150),                  # greys -> warm greys
}


def main():
    raw = open(P, newline='').read()
    nl = '\r\n' if '\r\n' in raw else '\n'
    lines = raw.split(nl)
    for i, rgb in NEW.items():
        lines[3 + i] = '%d %d %d' % rgb
    open(P, 'w', newline='').write(nl.join(lines))
    print('dexnav gui palette written')


if __name__ == '__main__':
    main()
