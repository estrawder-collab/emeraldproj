#!/usr/bin/env python3
"""PARTY MENU ICONS: the held-item tag (yellow / orange) and the mail envelope (white / lavender) beside a POKeMON's icon
on the party screen become a leather tag with an ember stripe and a parchment envelope, like the bag and the menus.
The party screen's balls (gen_ball_art.py) and status icons (gen_type_icons.py) were done before. Palette only, same
16 entries (the .gbapal is loaded with its full size). Re-runnable: reads the vanilla PNG from git REV.
"""
import io, os, subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REV = 'c54e470b'
P = 'graphics/party_menu/hold_icons.png'
NEW = {
    1: (240, 226, 196), 2: (214, 190, 150), 3: (150, 120, 96),      # envelope
    4: (232, 196, 140), 5: (190, 146, 94), 6: (220, 96, 40), 7: (120, 70, 50),   # tag
    15: (70, 56, 48),                                                # outline
}


def main():
    im = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', '%s:%s' % (REV, P)], cwd=ROOT)))
    pal = im.getpalette()[:48]
    for i, rgb in NEW.items():
        pal[i * 3:i * 3 + 3] = list(rgb)
    im.putpalette(pal)
    im.save(os.path.join(ROOT, P))
    print(P, 'palette', len(im.getpalette()) // 3)


if __name__ == '__main__':
    main()
