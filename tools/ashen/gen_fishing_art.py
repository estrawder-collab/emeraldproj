#!/usr/bin/env python3
"""Ashen Requiem: the fishing rod is a wooden pole with an ember lure (Brendan's and May's fishing.png).

The rod is drawn in the player's palette: grey highlight (5) + black (15), tip (12). Rod pixels: those colours lying
OUTSIDE the body (every other colour, grown by one pixel) give the rod's line per frame, then rod colours within a
pixel of that line and connected to them; they become 13 (wood: mustard on Brendan, rust on May),
4 (dark wood) and 10 (ember lure). The splash/ripple colours already follow our water (gen_field_fx.py).
Re-runnable: reads the pictures from git REV.
"""
import io, os, subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REV = 'c54e470b'
FILES = ['graphics/object_events/pics/people/brendan/fishing.png', 'graphics/object_events/pics/people/may/fishing.png']
ROD = {5: 13, 6: 13, 15: 4, 12: 10, 13: 10}


def main():
    for f in FILES:
        im = Image.open(io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'show', '%s:%s' % (REV, f)])))
        w, h = im.size
        px = im.load()
        body = {(x, y) for y in range(h) for x in range(w) if px[x, y] != 0 and px[x, y] not in ROD}
        grown = {(x + dx, y + dy) for x, y in body for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
        n = 0
        for f0 in range(0, w, 32):                   # 32x32 frames: fit the rod's line, then follow it to the hands
            seeds = [(x, y) for y in range(h) for x in range(f0, f0 + 32) if px[x, y] in ROD and (x, y) not in grown]
            if len(seeds) < 3:
                continue
            mx = sum(x for x, _ in seeds) / len(seeds); my = sum(y for _, y in seeds) / len(seeds)
            sxx = sum((x - mx) ** 2 for x, _ in seeds); syy = sum((y - my) ** 2 for _, y in seeds)
            sxy = sum((x - mx) * (y - my) for x, y in seeds)
            import math
            a = 0.5 * math.atan2(2 * sxy, sxx - syy)
            dx, dy = math.cos(a), math.sin(a)
            near = lambda x, y: abs((x - mx) * dy - (y - my) * dx) <= 1.0
            rod = set(seeds); st = list(seeds)
            while st:
                x, y = st.pop()
                for ex in (-1, 0, 1):
                    for ey in (-1, 0, 1):
                        q = (x + ex, y + ey)
                        if q not in rod and f0 <= q[0] < f0 + 32 and 0 <= q[1] < h and px[q] in ROD and near(*q):
                            rod.add(q); st.append(q)
            for q in rod:
                px[q] = ROD[px[q]]
                n += 1
        im.save(os.path.join(ROOT, f))
        print(f, n, 'rod pixels')


if __name__ == '__main__':
    main()
