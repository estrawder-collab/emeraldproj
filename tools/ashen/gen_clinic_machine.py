#!/usr/bin/env python3
"""CLINIC HEAL MACHINE: the silver Pokemon Center machine behind the medic's counter (gTileset_PokemonCenter metatiles
222/223/22a/22b, tiles 300-331 that nothing else uses) is repainted brass and copper with a cream face, and its red
cross turns Halcyon teal. Palette 6 indices are remapped per pixel; the dark ball tray stays. Re-runnable: the tiles
are read from git REV.
"""
import io, subprocess
from PIL import Image

REV = 'c54e470b'
P = 'data/tilesets/secondary/pokemon_center/tiles.png'
TILES = [0x300, 0x301, 0x310, 0x311, 0x320, 0x321, 0x330, 0x331]
MAP = {4: 8, 3: 14, 2: 5, 7: 13, 6: 15, 9: 13, 12: 14}

van = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{REV}:{P}'])))
cur = Image.open(P)
vp, cp = van.load(), cur.load()
tw = cur.size[0] // 8
for t in TILES:
    t -= 0x200
    for y in range(8):
        for x in range(8):
            X, Y = (t % tw) * 8 + x, (t // tw) * 8 + y
            cp[X, Y] = MAP.get(vp[X, Y], vp[X, Y])
cur.save(P)
print('heal machine repainted')
