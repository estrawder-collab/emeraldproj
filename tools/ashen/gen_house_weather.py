#!/usr/bin/env python3
"""Ashen Requiem: the common red-roofed house (General primary metatiles 0x08-0x22: the Kiln, the Old Quarter, Glassfields,
Mirewood's pump house) weathered for Cinderhall. Run AFTER gen_roof_colors.py (the clinic roof no longer uses these
colours). Re-runnable: palette 1 and the house's own tiles are rewritten from git REV (only those tiles; the rest of tiles.png,
e.g. gen_halcyon_logo's and gen_roof_colors' work, is left alone).

  PALETTE: General palette 1 entries 11-14 (the vanilla roof reds) become a rust / burnt-clay ramp. They are also the red of
    the MART / CARE / GYM sign letters and the shuttle sign post, which turn rust too.
  SOOT: roof pixels of the house's own tiles (tiles no other primary metatile uses) get charred patches (darkest roof
    colour + the dark slate), denser near the eaves, so every house looks like it stood through the ash fall.
"""
import io, json, os, random, struct, subprocess, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
import gen_ruins
from mapedit import _ts_dir

REV = 'c54e470b'
D = 'data/tilesets/primary/general/'
HOUSE = [0x8, 0x9, 0xa, 0xb, 0xc, 0x10, 0x11, 0x12, 0x13, 0x14, 0x18, 0x19, 0x1a, 0x20, 0x22]   # not the door 0x21 (door anim)
RUST = [(212, 160, 126), (182, 120, 96), (150, 84, 70), (114, 58, 54)]


def git(p):
    return subprocess.check_output(['git', 'show', '%s:%s' % (REV, p)])


def main():
    # palette 1 entries 11-14
    lines = git(D + 'palettes/01.pal').decode().replace('\r', '').split('\n')
    for i, c in zip(range(11, 15), RUST):
        lines[3 + i] = '%d %d %d' % c
    open(D + 'palettes/01.pal', 'w', newline='\r\n').write('\n'.join(lines).rstrip('\n') + '\n')
    # which tiles only the house uses
    raw = open(D + 'metatiles.bin', 'rb').read()
    meta = [list(struct.unpack_from('<8H', raw, i * 16)) for i in range(len(raw) // 16)]
    house_tiles = {}
    for mid in HOUSE:
        for e in meta[mid]:
            if (e & 0x3FF) and (e >> 12) == 1: house_tiles[e & 0x3FF] = True
    other = set(e & 0x3FF for mid, m in enumerate(meta) if mid not in HOUSE and mid != 0x21 for e in m)
    # (secondary tilesets that point at these tiles draw the same house: our own tileset copies and seam copies)
    own = sorted(t for t in house_tiles if t not in other)
    im = Image.open(D + 'tiles.png'); px = im.load(); tw = im.size[0] // 8
    van = Image.open(io.BytesIO(git(D + 'tiles.png'))).load()
    rnd = random.Random(312)
    n = 0
    for t in own:
        bx, by = (t % tw) * 8, (t // tw) * 8
        for y in range(8):
            for x in range(8):
                v = van[bx + x, by + y]
                px[bx + x, by + y] = v
                if v in (11, 12, 13, 14):
                    r = rnd.random()
                    if r < 0.10: px[bx + x, by + y] = min(14, v + 2); n += 1
                    elif r < 0.14: px[bx + x, by + y] = 7; n += 1
    im.save(D + 'tiles.png')
    print('house weathered:', len(own), 'own tiles,', n, 'soot pixels')


if __name__ == '__main__':
    main()
