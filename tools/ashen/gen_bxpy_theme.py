#!/usr/bin/env python3
"""Ashen Requiem: the Bring X Pick Y team-sheet screen (Circuit PICK THREE) in the ash-and-ember colours. Re-runnable
(maps the vanilla colours, so it reads them from git first). The olive wallpaper becomes warm ash, the player's blue
slots slate, the opponent's orange slots keep their ember; text palettes untouched."""
import os, subprocess, io
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REV = 'expansion/1.18.0'
MAP = {(98, 156, 131): (88, 76, 68), (139, 156, 41): (124, 100, 76), (205, 213, 123): (216, 200, 168),
       (180, 180, 90): (176, 152, 120), (131, 197, 222): (160, 172, 184), (57, 148, 222): (104, 124, 144),
       (41, 123, 180): (68, 84, 104)}
for f in ('graphics/bxpy/emerald/partyBg.png', 'graphics/bxpy/emerald/wallpaper.png'):
    im = Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (REV, f)], capture_output=True, check=True).stdout))
    p = im.getpalette()
    for i in range(len(p) // 3):
        c = tuple(p[i * 3:i * 3 + 3])
        if c in MAP: p[i * 3:i * 3 + 3] = MAP[c]
    im.putpalette(p)
    im.save(f)
    print('themed', f)
