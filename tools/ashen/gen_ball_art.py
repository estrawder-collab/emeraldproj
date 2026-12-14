#!/usr/bin/env python3
"""Ashen Requiem: cinder-coloured balls (re-runnable from REV; run from the repo root).

  graphics/balls/poke.png (the POKé BALL thrown, shaken and opened in battle): red top -> deep ember, white -> parchment.
  graphics/party_menu/pokeball.png (+ the unused small one): the party slots' balls in the same ember and parchment.
  field_effects/palettes/pokeball_glow.pal (the clinic machine's balls and their flash): red -> ember, white -> parchment,
    the blue flash -> a gold glow.
Other ball kinds keep their own colours (they are told apart by them).
"""
import io, subprocess
from PIL import Image

REV = 'c54e470b'
PARCH = (240, 232, 214)


def git(p, text=False):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, p)], capture_output=True, check=True, text=text).stdout


def png(path, table):
    im = Image.open(io.BytesIO(git(path)))
    p = im.getpalette()[:48]
    for i, c in table.items(): p[i * 3:i * 3 + 3] = c
    im.putpalette(p); im.save(path)


def pal(path, table):
    lines = git(path, True).replace('\r', '').split('\n')
    cols = [table.get(i, tuple(int(x) for x in lines[3 + i].split())) for i in range(16)]
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))


def main():
    png('graphics/balls/poke.png', {1: (104, 30, 14), 2: (150, 48, 20), 3: (200, 92, 40), 4: (255, 188, 120), 5: PARCH,
                                    6: (150, 140, 130), 7: (70, 62, 58)})
    for f in ('graphics/party_menu/pokeball.png', 'graphics/party_menu/pokeball_small.png'):
        png(f, {7: (246, 190, 120), 8: (246, 190, 120), 9: PARCH, 10: PARCH, 11: (150, 50, 20), 12: (196, 84, 36),
                13: (186, 176, 164), 14: (186, 176, 164), 6: (110, 100, 94), 15: (76, 68, 64)})
    pal('graphics/field_effects/palettes/pokeball_glow.pal',
        {1: PARCH, 5: (130, 40, 18), 6: (210, 90, 40), 7: (250, 160, 100), 8: PARCH, 11: PARCH,
         12: (255, 230, 170), 13: (240, 196, 130), 14: (220, 160, 100), 15: (180, 110, 60)})
    print('ball art written')


if __name__ == '__main__':
    main()
