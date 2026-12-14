#!/usr/bin/env python3
"""GYM EXTERIORS: the common gym building (General primary metatiles 1aa-1cd, used by the Kiln, Brineworks and Old
Quarter gyms) gets a slate roof instead of Emerald's yellow one, and the POKe BALL beside the GYM letters becomes a
flame in a ring. Only tiles the gym alone uses are touched (checked below), so no other building changes.
Run after gen_house_weather.py (gen_halcyon_logo.py rewrites tiles.png from REV). Re-runnable: the gym's tiles are
read from git REV each time.
"""
import io, json, os, struct, subprocess, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REV = 'c54e470b'
D = 'data/tilesets/primary/general/'
ROOF_TILES = [0x153, 0x154, 0x155, 0x163, 0x164, 0x165, 0x173, 0x174, 0x175, 0x176, 0x177, 0x0ca, 0x186, 0x187]
ROOF_MAP = {11: 5, 12: 5, 13: 6, 14: 7}         # palette 5: yellow roof -> slate greys
EMBLEM_TILE = 0x156
EMBLEM = [  # palette 5 indices; '.' keep the tile's own pixel
    '..8888..',
    '.8.e..8.',
    '8.ede..8',
    '8.eddc.8',
    '8.edcc.8',
    '8..ccc.8',
    '.8....8.',
    '..8888..',
]
GYM_MT = [0x1aa, 0x1ab, 0x1ac] + list(range(0x1b2, 0x1b5)) + list(range(0x1b8, 0x1bd)) + list(range(0x1c0, 0x1c6)) + \
    list(range(0x1c8, 0x1ce))


def git_bytes(p):
    return subprocess.check_output(['git', 'show', f'{REV}:{p}'])


def main():
    mt = open(D + 'metatiles.bin', 'rb').read()
    users = {}
    for m in range(len(mt) // 16):
        for i in range(8):
            t = struct.unpack_from('<H', mt, m * 16 + i * 2)[0] & 0x3FF
            users.setdefault(t, set()).add(m)
    for t in ROOF_TILES + [EMBLEM_TILE]:
        assert users.get(t, set()) <= set(GYM_MT), 'tile %03x is shared: %s' % (t, users[t])
    van = Image.open(io.BytesIO(git_bytes(D + 'tiles.png')))
    cur = Image.open(D + 'tiles.png')
    vp, cp = van.load(), cur.load()
    tw = cur.size[0] // 8
    for t in ROOF_TILES:
        for y in range(8):
            for x in range(8):
                X, Y = (t % tw) * 8 + x, (t // tw) * 8 + y
                v = vp[X, Y]
                cp[X, Y] = ROOF_MAP.get(v, v)
    t = EMBLEM_TILE
    for y in range(8):
        for x in range(8):
            X, Y = (t % tw) * 8 + x, (t // tw) * 8 + y
            ch = EMBLEM[y][x]
            cp[X, Y] = vp[X, Y] if ch == '.' else {'8': 8, 'e': 14, 'd': 13, 'c': 11}[ch]
    # the ball's other half on the next tiles (157/166/167) stays: it's the GYM lettering's left edge
    cur.save(D + 'tiles.png')
    print('gym roof + emblem redrawn')


# The Kiln's round GYM sign (gTileset_Lavaridge 29f over 2a7): the POKe BALL on it becomes the same flame. New metatiles
# through tsedit (free slots only); the Kiln layout points at them. State: tools/ashen/gym_sign.json.
SIGN_TOP, SIGN_BOT = 0x29F, 0x2A7
SIGN_FLAME = [  # rows 11-15 of the top metatile + rows 0-6 of the bottom one, x 2-13; digits = palette 1 rust 11-14
    '....44......',
    '...434..4...',
    '...4334.44..',
    '..43234343..',
    '..43212324..',
    '.4321112234.',
    '.4321111234.',
    '.4322112234.',
    '..43222234..',
    '...433334...',
    '...444444...',
    '..44444444..',
]


def kiln_sign():
    from mapedit import Layout
    from tsedit import TilesetEditor
    state_p = 'tools/ashen/gym_sign.json'
    state = json.load(open(state_p)) if os.path.exists(state_p) else {}
    back = {v: int(k) for k, v in state.items()}
    L = Layout('LAYOUT_THE_KILN')
    for i, v in enumerate(L.a):
        if (v & 0x3FF) in back:
            L.a[i] = (v & ~0x3FF) | back[v & 0x3FF]
    L.save()
    ed = TilesetEditor('gTileset_General', 'gTileset_Lavaridge')
    new = {}
    for mid, rows in ((SIGN_TOP, range(11, 16)), (SIGN_BOT, range(0, 7))):
        pix, pals = ed.layer_pixels(mid, 1)
        for y in rows:
            r = y - 11 if mid == SIGN_TOP else y + 5
            for x in range(2, 14):
                ch = SIGN_FLAME[r][x - 2]
                pix[y][x] = 2 if ch == '.' else 10 + int(ch)
        bottom = list(ed.meta(mid)[:4])
        new[mid] = ed.new_metatile(bottom + ed.put_layer_like(mid, 1, pix, pals), ed.attr(mid))
    ed.save()
    L = Layout('LAYOUT_THE_KILN')
    for i, v in enumerate(L.a):
        if (v & 0x3FF) in new:
            L.a[i] = (v & ~0x3FF) | new[v & 0x3FF]
    L.save()
    json.dump({str(k): v for k, v in new.items()}, open(state_p, 'w'))
    print('Kiln gym sign ->', ['%03x' % v for v in new.values()])


if __name__ == '__main__':
    main()
    kiln_sign()
