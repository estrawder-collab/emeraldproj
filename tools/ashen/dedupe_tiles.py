#!/usr/bin/env python3
"""dedupe_tiles.py gTileset_X: free tile slots in a full secondary tileset without changing a single pixel on screen.

A tile whose pixels equal another tile's (or that tile mirrored / flipped) is folded into it: every metatile entry that
points at it is pointed at the kept tile, with the flip bits combined; an all-blank tile becomes the primary's blank
tile 0. The freed tiles are cleared, so tsedit sees them as free. Animation and door slots are never touched (their
pixels change at run time). Round 16: gTileset_Lilycove (the Spire's towers needed room for lit windows).
"""
import os, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from mapedit import _ts_dir
from gen_ruins import ANIM_RESERVED, DOOR_RESERVED
from own_tileset import callback_of


def main(ts):
    d = _ts_dir(ts)
    img = Image.open(os.path.join(d, 'tiles.png'))
    px = img.load()
    tw = img.size[0] // 8
    n = tw * (img.size[1] // 8)
    raw = open(os.path.join(d, 'metatiles.bin'), 'rb').read()
    metas = [list(struct.unpack_from('<8H', raw, i * 16)) for i in range(len(raw) // 16)]
    reserved = set(ANIM_RESERVED.get(callback_of(ts), ())) | set(DOOR_RESERVED)

    def pix(t):
        return tuple(px[(t % tw) * 8 + x, (t // tw) * 8 + y] & 15 for y in range(8) for x in range(8))

    def flips(b):
        rows = [b[i * 8:(i + 1) * 8] for i in range(8)]
        return {0: b, 1: tuple(v for r in rows for v in r[::-1]), 2: tuple(v for r in rows[::-1] for v in r),
                3: tuple(v for r in rows[::-1] for v in r[::-1])}

    keep = {}            # pixels (as stored) -> kept tile
    remap = {}           # tile -> (kept tile or None for blank, flip bits to XOR)
    for t in range(1, n):
        if t in reserved:
            continue
        b = pix(t)
        if not any(b):
            remap[t] = (None, 0)
            continue
        hit = None
        for f, v in flips(b).items():
            # tile t shown with flip f equals ... we need c with c flipped by f == t
            if v in keep:
                hit = (keep[v], f)
                break
        if hit:
            remap[t] = hit
        else:
            keep[b] = t
    changed = 0
    for m in metas:
        for k, e in enumerate(m):
            ti = e & 0x3FF
            if ti < 512 or (ti - 512) not in remap:
                continue
            c, f = remap[ti - 512]
            if c is None:
                m[k] = (e & 0xF000)          # primary tile 0 is blank
            else:
                m[k] = (e & 0xF000) | (((e >> 10) & 3) ^ f) << 10 | (512 + c)
            changed += 1
    for t in remap:
        for y in range(8):
            for x in range(8):
                px[(t % tw) * 8 + x, (t // tw) * 8 + y] = 0
    img.save(os.path.join(d, 'tiles.png'))
    open(os.path.join(d, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *m) for m in metas))
    print('%s: %d tiles folded (%d blank), %d metatile entries repointed' %
          (ts, len(remap), sum(1 for v in remap.values() if v[0] is None), changed))


if __name__ == '__main__':
    main(sys.argv[1])
