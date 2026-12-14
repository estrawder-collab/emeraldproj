#!/usr/bin/env python3
"""TRAINER CARD FRONT: the big POKe BALL engraved behind the player's picture becomes CINDERHALL's mark, a flame inside
a ring, engraved the same way (the ball's two stripe-matched tones, palette indices 10/11, so every star tier's
palette still colours it). The card's other tiles are untouched. The first run keeps the card as it was in
tools/ashen/card_front_orig/ and every run starts from there, so it can be re-run; new tiles go into tile slots no
tilemap uses.

    python3 tools/ashen/gen_card_front.py [--preview out.png]
"""
import io, math, os, struct, subprocess, sys
from PIL import Image

ORIG = 'tools/ashen/card_front_orig/'
D = 'graphics/trainer_card/'
X0, X1, Y0, Y1 = 18, 28, 5, 14          # tile box redrawn (cols, rows)
CX, CY = 183.5, 75.5                    # emblem centre in pixels


def git_bytes(path):
    name = os.path.basename(path)
    if not os.path.exists(ORIG + name):
        os.makedirs(ORIG, exist_ok=True)
        open(ORIG + name, 'wb').write(open(path, 'rb').read())
    return open(ORIG + name, 'rb').read()


def _flame(dx, y, top, mid, r, sway_amp):
    """A flame: a round base (circle of radius r at y=mid) under a curved point rising to y=top."""
    if math.hypot(dx, y - mid) <= r:
        return True
    if top <= y < mid:
        t = (y - top) / (mid - top)                       # 0 at the tip, 1 where the base circle starts
        half = r * (t ** 0.8) * (1.0 - 0.18 * (1 - t))
        sway = sway_amp * math.sin(t * math.pi) * (1 - t) * 1.6
        return abs(dx - sway) <= half
    return False


def emblem(x, y, cx=CX, cy=CY, k=1.0):
    """True where the engraving is (k scales it about its centre)."""
    dx, dy = (x + 0.5 - cx) / k, (y + 0.5 - cy) / k
    if 25.0 <= math.hypot(dx, dy) <= 31.6:                # the ring
        return True
    yy = dy + CY
    if _flame(dx, yy, 51.5, 82.0, 13.0, 3.0):
        return not _flame(dx + 1.0, yy, 67.0, 85.5, 6.2, -1.5)   # the inner tongue shows the stripes
    return False


# the card's BACK carries a smaller copy of the mark behind the records, right of centre
BCX, BCY, BK = 178.5, 99.5, 0.72


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    tiles = Image.open(io.BytesIO(git_bytes(D + 'tiles.png')))
    pal = tiles.getpalette()
    tp = tiles.load()
    ntiles = (tiles.width // 8) * (tiles.height // 8)
    T = [[[tp[(i % 16) * 8 + x, (i // 16) * 8 + y] for x in range(8)] for y in range(8)] for i in range(ntiles)]
    maps = {}
    for f in ('front.bin', 'front_link.bin', 'back.bin', 'bg.bin'):
        b = git_bytes(D + f)
        maps[f] = list(struct.unpack('<%dH' % (len(b) // 2), b))
    used = {e & 0x3FF for m in maps.values() for e in m}
    free = [i for i in range(ntiles) if i not in used]

    def get(e):
        t = T[e & 0x3FF]
        if e & 0x400:
            t = [r[::-1] for r in t]
        if e & 0x800:
            t = t[::-1]
        return t

    fm = maps['front.bin']
    comp = [[0] * 240 for _ in range(160)]
    for ty in range(20):
        for tx in range(30):
            t = get(fm[ty * 30 + tx])
            for y in range(8):
                for x in range(8):
                    comp[ty * 8 + y][tx * 8 + x] = t[y][x]
    for y in range(Y0 * 8, Y1 * 8):
        row_bg = 1 if (y % 4) in (0, 3) else 2     # the card's stripes (white / pale)
        ink = 10 if row_bg == 1 else 11            # the ball's two tones
        for x in range(X0 * 8, X1 * 8):
            comp[y][x] = ink if emblem(x, y) else row_bg
    # re-tile the box
    index = {}
    for i in used:
        for flip in (0, 0x400, 0x800, 0xC00):
            key = tuple(tuple(r) for r in get(i | flip))
            index.setdefault(key, i | flip)
    new = {}
    for ty in range(Y0, Y1):
        for tx in range(X0, X1):
            blk = tuple(tuple(comp[ty * 8 + y][tx * 8 + x] for x in range(8)) for y in range(8))
            e = index.get(blk)
            if e is None:
                i = free.pop(0)
                T[i] = [list(r) for r in blk]
                for flip in (0, 0x400, 0x800, 0xC00):
                    index.setdefault(tuple(tuple(r) for r in get(i | flip)), i | flip)
                e = i
            pal_bits = fm[ty * 30 + tx] & 0xF000
            new[(tx, ty)] = e | pal_bits
    for f in ('front.bin', 'front_link.bin'):
        m = maps[f]
        for (tx, ty), e in new.items():
            m[ty * 30 + tx] = e
        open(D + f, 'wb').write(struct.pack('<%dH' % len(m), *m))
    # --- the back: the same mark, smaller, engraved into the stripes (LoadBgTiles loads 192 tiles: room to grow)
    while len(T) < 192:
        free.append(len(T))
        T.append([[0] * 8 for _ in range(8)])
    bm = maps['back.bin']
    bx0, bx1 = int((BCX - 24) // 8), int((BCX + 24) // 8) + 1
    by0, by1 = int((BCY - 24) // 8), int((BCY + 24) // 8) + 1
    for ty in range(by0, by1):
        for tx in range(bx0, bx1):
            e = bm[ty * 30 + tx]
            if (e & 0x3FF) not in (1, 61):
                continue                    # only the plain striped field
            t = get(e)
            blk = []
            for y in range(8):
                row = []
                for x in range(8):
                    c = t[y][x]
                    if c in (1, 2) and emblem(tx * 8 + x, ty * 8 + y, BCX, BCY, BK):
                        c = 10 if c == 1 else 11
                    row.append(c)
                blk.append(tuple(row))
            blk = tuple(blk)
            ne = index.get(blk)
            if ne is None:
                i = free.pop(0)
                T[i] = [list(r) for r in blk]
                for flip in (0, 0x400, 0x800, 0xC00):
                    index.setdefault(tuple(tuple(r) for r in get(i | flip)), i | flip)
                ne = i
            bm[ty * 30 + tx] = ne | (e & 0xF000)
    open(D + 'back.bin', 'wb').write(struct.pack('<%dH' % len(bm), *bm))
    ntiles = len(T)
    out = Image.new('P', (128, (ntiles // 16) * 8))
    out.putpalette(pal)
    op = out.load()
    for i in range(ntiles):
        for y in range(8):
            for x in range(8):
                op[(i % 16) * 8 + x, (i // 16) * 8 + y] = T[i][y][x]
    out.save(D + 'tiles.png')
    print('tiles used now: %d, free left %d' % (ntiles - len(free), len(free)))
    # the card's stripes were still mint green / blue-white on the plain and bronze cards: warm parchment
    for f, cols in (('green.pal', {1: (250, 246, 236), 2: (236, 228, 208)}), ('bronze.pal', {1: (250, 244, 232)})):
        L = open(D + f).read().replace('\r', '').split('\n')
        for i, c in cols.items():
            L[3 + i] = '%d %d %d' % c
        open(D + f, 'w').write('\n'.join(L))
    if '--preview' in sys.argv:
        img = Image.new('P', (240, 160)); img.putpalette(pal); ip = img.load()
        for ty in range(20):
            for tx in range(30):
                t = get(maps['back.bin' if '--back' in sys.argv else 'front.bin'][ty * 30 + tx])
                for y in range(8):
                    for x in range(8):
                        ip[tx * 8 + x, ty * 8 + y] = t[y][x]
        img.convert('RGB').resize((720, 480), Image.NEAREST).save(sys.argv[sys.argv.index('--preview') + 1])


if __name__ == '__main__':
    main()
