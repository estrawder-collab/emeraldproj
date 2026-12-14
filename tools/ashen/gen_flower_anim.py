#!/usr/bin/env python3
"""Ashen Requiem: the General tileset's swaying flowers fade (re-runnable from REV; run from the repo root).

The three flower animation frames (data/tilesets/primary/general/anim/flower/0-2.png) overwrite the flower tiles every few
frames on every map with General flowers. Their red petals (palette index 11) become the dusty brown-red of index 7 and
the peach centres (9) the darker peach of 5: faded, ash-dusted flowers, in the clean towns too. Only pixel indices change;
the General palettes (shared by every tree and lawn) are left alone.
"""
import io, subprocess
from PIL import Image

REV = 'c54e470b'
D = 'data/tilesets/primary/general/anim/flower/'


def main():
    for i in range(3):
        im = Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s%d.png' % (REV, D, i)], capture_output=True, check=True).stdout))
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                px[x, y] = {11: 7, 9: 5}.get(px[x, y], px[x, y])
        im.save(D + '%d.png' % i)
    print('flower frames written')


if __name__ == '__main__':
    main()
