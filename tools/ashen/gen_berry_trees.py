#!/usr/bin/env python3
"""Ashen Requiem: berry plants grow in ash-poisoned soil (graphics/object_events/pics/berry_trees/*.png).

The trees are drawn in the NPC_1-4 palettes (SetBerryTreeGraphicsById now looks them up by tag and through
AshenObjectPalette, so in the burn zone they take the dusty npc_*_ash colours). On top of that, the tree stages
(not the dirt pile or sprout) get WITHERED leaves: in each picture's leaf mass (its most common colour) about one
pixel in five turns dark brown (index 4, the same brown in every NPC palette). Re-runnable: reads from git REV.
"""
import io, os, subprocess, glob
from collections import Counter
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REV = 'c54e470b'
DIR = 'graphics/object_events/pics/berry_trees/'
SKIP = {'dirt_pile.png', 'sprout.png'}
DEAD = 4


def main():
    n = 0
    for path in sorted(glob.glob(os.path.join(ROOT, DIR, '*.png'))):
        name = os.path.basename(path)
        if name in SKIP:
            continue
        rel = DIR + name
        im = Image.open(io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'show', '%s:%s' % (REV, rel)])))
        px = im.load()
        w, h = im.size
        c = Counter(v for v in im.get_flattened_data() if v)
        leaf = c.most_common(1)[0][0]
        if leaf == DEAD:
            leaf = c.most_common(2)[1][0]
        for y in range(h):
            for x in range(w):
                if px[x, y] == leaf and (x * 7 + y * 3 + (x * y) % 5) % 5 == 0:
                    px[x, y] = DEAD
        im.save(path)
        n += 1
    print(n, 'berry trees withered')


if __name__ == '__main__':
    main()
