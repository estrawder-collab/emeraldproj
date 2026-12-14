#!/usr/bin/env python3
"""PARTY SCREEN BACKGROUND: the khaki pinstripe behind the party slots becomes charred ash with a few embers.

The background fill is one tile (14, palette 1) repeated over 488 cells of graphics/party_menu/bg.bin. It becomes a
32x32 tileable pattern (16 new tiles at 62-77) on a new palette 11; the party menu loads 12 palettes instead of 11
(party_menu.c; 11 and 12 were free there, 13-15 are the window palettes). The original bg.png / bg.bin are kept in
tools/ashen/party_bg_orig/ on the first run and every run starts from there.

    python3 tools/ashen/gen_party_bg.py [--preview out.png]
"""
import math, os, random, re, struct, sys
from PIL import Image

ORIG = 'tools/ashen/party_bg_orig/'
D = 'graphics/party_menu/'
FIRST = 62          # 62-77: tile 0x4F (79) on is the window frame (party_menu.c)
PAL = [(0, 0, 0), (52, 43, 40), (62, 51, 46), (72, 59, 52), (82, 67, 58), (94, 77, 66), (110, 91, 78),
       (132, 112, 96), (120, 60, 34), (176, 86, 40), (226, 132, 60), (250, 190, 110),
       (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)]


def keep(name):
    if not os.path.exists(ORIG + name):
        os.makedirs(ORIG, exist_ok=True)
        open(ORIG + name, 'wb').write(open(D + name, 'rb').read())
    return ORIG + name


def lattice(n, rnd):
    return [[rnd.random() for _ in range(n)] for _ in range(n)]


def sample(lat, n, x, y, size=32):
    """Periodic bilinear value noise."""
    fx, fy = x * n / size, y * n / size
    x0, y0 = int(fx) % n, int(fy) % n
    x1, y1 = (x0 + 1) % n, (y0 + 1) % n
    tx, ty = fx - int(fx), fy - int(fy)
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a = lat[y0][x0] * (1 - tx) + lat[y0][x1] * tx
    b = lat[y1][x0] * (1 - tx) + lat[y1][x1] * tx
    return a * (1 - ty) + b * ty


def pattern():
    rnd = random.Random(312)
    L1, L2, L3 = lattice(4, rnd), lattice(8, rnd), lattice(16, rnd)
    px = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            v = 0.55 * sample(L1, 4, x, y) + 0.3 * sample(L2, 8, x, y) + 0.15 * sample(L3, 16, x, y)
            v += 0.06 * math.sin((x + y * 0.5) * 2 * math.pi / 32)        # a faint drift of soot
            px[y][x] = 1 + max(0, min(4, int((v - 0.18) * 7.5)))
    # pale ash flecks
    for _ in range(14):
        x, y = rnd.randrange(32), rnd.randrange(32)
        px[y][x] = 6 if rnd.random() < 0.7 else 7
    # a few embers, each a bright core with a dim rim
    for (x, y) in ((6, 9), (23, 4), (17, 22), (29, 27)):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            px[(y + dy) % 32][(x + dx) % 32] = max(px[(y + dy) % 32][(x + dx) % 32], 8)
        px[y][x] = 10 if (x + y) % 3 else 11
        px[(y + 1) % 32][(x + 1) % 32] = 9
    return px


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    src = Image.open(keep('bg.png'))
    bmap = list(struct.unpack('<1024H', open(keep('bg.bin'), 'rb').read()))
    pal = src.getpalette()[:11 * 48]
    # palette 1's khaki (frame band, empty slots) -> scorched leather, so it sits on the ash
    for i, c in ((3, (112, 78, 48)), (4, (168, 128, 88)), (5, (140, 102, 66))):
        pal[(16 + i) * 3:(16 + i) * 3 + 3] = list(c)
    for c in PAL:
        pal += list(c)
    out = Image.new('P', (64, 80))
    out.putpalette(pal)
    out.paste(src, (0, 0))
    op = out.load()
    pat = pattern()
    for ty in range(4):
        for tx in range(4):
            t = FIRST + ty * 4 + tx
            for y in range(8):
                for x in range(8):
                    op[(t % 8) * 8 + x, (t // 8) * 8 + y] = 11 * 16 + pat[ty * 8 + y][tx * 8 + x]
    out.save(D + 'bg.png')
    n = 0
    for i, e in enumerate(bmap):
        if (e & 0x3FF) == 14 and (e >> 12) == 1:
            x, y = i % 32, i // 32
            bmap[i] = (FIRST + (y % 4) * 4 + (x % 4)) | (11 << 12)
            n += 1
    open(D + 'bg.bin', 'wb').write(struct.pack('<1024H', *bmap))
    g = open('src/graphics.c').read()
    g = re.sub(r'(graphics/party_menu/bg\.png", "\.4bpp\.smol", "-num_tiles )\d+', r'\g<1>78', g)
    open('src/graphics.c', 'w').write(g)
    pm = open('src/party_menu.c').read()
    pm = pm.replace('LoadPalette(gPartyMenuBg_Pal, BG_PLTT_ID(0), 11 * PLTT_SIZE_4BPP);',
                    'LoadPalette(gPartyMenuBg_Pal, BG_PLTT_ID(0), 12 * PLTT_SIZE_4BPP); // 11 = ash (gen_party_bg.py)')
    open('src/party_menu.c', 'w').write(pm)
    print('party background: %d cells' % n)
    if '--preview' in sys.argv:
        img = Image.new('RGB', (64, 64))
        for y in range(64):
            for x in range(64):
                img.putpixel((x, y), PAL[pat[y % 32][x % 32]])
        img.resize((256, 256), Image.NEAREST).save(sys.argv[sys.argv.index('--preview') + 1])


if __name__ == '__main__':
    main()
