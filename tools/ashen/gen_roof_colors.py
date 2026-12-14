#!/usr/bin/env python3
"""Ashen Requiem: the clinic and mart roofs in HALCYON colours (run AFTER gen_halcyon_logo.py; re-runnable).

Vanilla: the clinic roof is red (General primary palette 1, entries 11-14) and the mart roof blue (palette 0, 9-14).
Those palette entries are shared with houses, signs and sea rocks, so the palettes stay as they are. Instead every tile
of the 24 roof metatiles (clinic 0x48-0x5b, mart 0x28-0x3b, three rows of four) is COPIED into a free General tile slot
(unused by every primary metatile and by every in-game secondary tileset, below the animation range), re-indexed into
primary palette 3 (white, greys, two teals, warm browns), and the metatiles point at the copies:
  CLINIC: ash-grey roof, HALCYON's mark with a teal field.     MART: teal roof, the mark with a dark field.
The original tiles are untouched (other buildings share some of them). Metatile entries are read from git REV, so a re-run
starts clean; the copies are listed in tools/ashen/roof_tiles.json.
"""
import io, json, os, struct, subprocess, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
from tsedit import TilesetEditor
import gen_ruins
from mapedit import _ts_dir
from gen_halcyon_logo import ROOF as MARK

REV = 'c54e470b'
D = 'data/tilesets/primary/general/'
CLINIC = [0x48 + r * 8 + c for r in range(3) for c in range(4)]
MART = [0x28 + r * 8 + c for r in range(3) for c in range(4)]
P3 = 3
JSON = 'tools/ashen/roof_tiles.json'


def git(p):
    return subprocess.check_output(['git', 'show', '%s:%s' % (REV, p)])


def lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def main():
    ed = TilesetEditor('gTileset_General', 'gTileset_Slateport')
    pals = ed.pals
    meta = [list(struct.unpack_from('<8H', git(D + 'metatiles.bin'), i * 16)) for i in range(len(git(D + 'metatiles.bin')) // 16)]
    im = Image.open(D + 'tiles.png')
    px = im.load()
    tw = im.size[0] // 8

    # free slots: not used by any primary metatile (vanilla entries) nor any in-game secondary, below 432 (animations)
    prev = json.load(open(JSON)) if os.path.exists(JSON) else {'slots': []}
    used = set(e & 0x3FF for m in meta for e in m)
    lj = json.load(open('data/layouts/layouts.json'))['layouts']
    ing = gen_ruins.ingame_layouts()
    for s in set(l['secondary_tileset'] for l in lj if l.get('id') in ing and l.get('primary_tileset') == 'gTileset_General'):
        raw = open(_ts_dir(s) + '/metatiles.bin', 'rb').read()
        used.update(v & 0x3FF for v in struct.unpack('<%dH' % (len(raw) // 2), raw) if (v & 0x3FF) < 512)
    used -= set(prev['slots'])
    free = [t for t in range(1, 432) if t not in used]

    def tile_pixels(t):
        return [[px[(t % tw) * 8 + x, (t // tw) * 8 + y] for x in range(8)] for y in range(8)]

    neutral = [1, 2, 3, 4, 5, 8]
    def nearest(c, idxs):
        return min(idxs, key=lambda i: sum((a - b) ** 2 for a, b in zip(pals[P3][i], c)))

    def remap(pix, srcpal, roofidx, ramp):
        rl = sorted(roofidx, key=lambda i: -lum(pals[srcpal][i]))
        out = []
        for row in pix:
            r = []
            for v in row:
                if v == 0: r.append(0)
                elif v in roofidx:
                    k = rl.index(v) * len(ramp) // len(rl)
                    r.append(ramp[k])
                elif pals[srcpal][v] in pals[P3]:
                    r.append(pals[P3].index(pals[srcpal][v]))
                else:
                    r.append(nearest(pals[srcpal][v], neutral))
            out.append(r)
        return out

    def mark(pix, t, field):
        # HALCYON's mark (gen_halcyon_logo.ROOF) over tiles 0x134 (roof rows 8-15) / 0x144 (rows 16-23), left half
        idx = {'R': 8, 'L': 7, 'd': field, '1': 1, '2': 7}
        y0 = 8 if t == 0x134 else 16
        for r, row in enumerate(MARK):
            y = 9 + r - y0
            if 0 <= y < 8:
                for x, ch in enumerate(row):
                    if ch != '.': pix[y][x] = idx[ch]
        return pix

    copies, slots = {}, []
    jobs = [(CLINIC, {1: [11, 12, 13, 14]}, [2, 3, 4, 5], 6), (MART, {0: [9, 10, 11, 12, 13, 14]}, [7, 7, 15, 15, 6, 6], 14)]
    for mids, roofmap, ramp, field in jobs:
        for mid in mids:
            m = meta[mid][:]
            for k, e in enumerate(m):
                t, pal = e & 0x3FF, e >> 12
                if t == 0 or pal not in roofmap: continue     # grass corners etc. (other palettes) stay as they are
                pix = remap(tile_pixels(t), pal, roofmap.get(pal, []), ramp)
                if t in (0x134, 0x144): pix = mark(pix, t, field)
                key = tuple(tuple(r) for r in pix)
                if key not in copies:
                    slot = free.pop(0)
                    copies[key] = slot; slots.append(slot)
                    for y in range(8):
                        for x in range(8):
                            px[(slot % tw) * 8 + x, (slot // tw) * 8 + y] = pix[y][x]
                m[k] = copies[key] | (e & 0x0C00) | (P3 << 12)
            ed.pmeta[mid] = m
    im.save(D + 'tiles.png')
    raw = bytearray(open(D + 'metatiles.bin', 'rb').read())
    for mid in CLINIC + MART:
        struct.pack_into('<8H', raw, mid * 16, *ed.pmeta[mid])
    open(D + 'metatiles.bin', 'wb').write(bytes(raw))
    json.dump({'slots': sorted(slots)}, open(JSON, 'w'))
    print('roof tiles copied:', len(slots), 'free left:', len(free))


if __name__ == '__main__':
    main()
