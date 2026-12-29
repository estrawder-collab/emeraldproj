#!/usr/bin/env python3
"""Nadia's gym (Mauville gym tileset): the electric gates no longer flash bright cyan / dark navy every 2 frames
(a photosensitivity risk that also read as a black scribble in screenshots). Frame 1 is now frame 0's bright beam with
a third of its pixels in the darker shade, so the beam shimmers in place; the cadence in tileset_anims.c is 8 frames.
Re-runnable: frame 1 is rebuilt from frame 0 every time."""
from PIL import Image
D = 'data/tilesets/secondary/mauville_gym/anim/electric_gates/'
f0 = Image.open(D + '0.png')
f1 = f0.copy()
w, h = f0.size
px0, px1 = f0.load(), f1.load()
for y in range(h):
    for x in range(w):
        if px0[x, y] == 9:
            px1[x, y] = 10 if (x + 2 * y) % 3 == 0 else 9
f1.save(D + '1.png')
print('frame 1 rewritten')
