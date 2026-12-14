#!/usr/bin/env python3
"""Ashen Requiem: SALTGATE'S MARKET STALLS (round 19). The stalls were Slateport's pyramid canopies; their roofs (layer 1,
palette 9 of gTileset_Slateport) are repainted as STRIPED AWNINGS: terra and cream bands 4 px wide (by pixel column, so the
stripes run on across neighbouring cells), the slanted highlight folded into the stripes, the eave edge scalloped dark.
New tiles + metatiles via tsedit (the originals stay for anything else that uses them); the market cells of
LAYOUT_SALTGATE_DOCKS (x 27-40, rows 22-34) point at the new metatiles. Re-runnable: the cells it changed are kept in
tools/ashen/market_stalls.json and put back first. `--preview out.png` renders the market before / after.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor
from mapedit import Layout

LID = 'LAYOUT_SALTGATE_DOCKS'
BOX = (27, 22, 41, 35)
STORE = 'tools/ashen/market_stalls.json'
ROOF = {0x205, 0x20d, 0x20e, 0x20f, 0x227, 0x225, 0x207, 0x235, 0x2f8, 0x2f9, 0x2fa, 0x22f, 0x22d, 0x237}
EAVE = {0x2f8, 0x2f9, 0x2fa, 0x235, 0x22f, 0x22d, 0x237}
PAL = 9
# stripe B: terra -> cream, dark terra -> mid tan, cream -> white; stripe A: white highlight -> terra (no slanted shine)
STRIPE_B = {12: 11, 13: 7, 11: 10, 7: 11}
STRIPE_A = {10: 12, 11: 12}


def restore(L):
    if os.path.exists(STORE):
        for k, v in json.load(open(STORE)).items():
            x, y = map(int, k.split(','))
            L.set(x, y, v[0], v[1], v[2])


def repaint(ed, mid):
    pix, pals = ed.layer_pixels(mid, 1)
    out = [row[:] for row in pix]
    for y in range(16):
        for x in range(16):
            q = (y // 8) * 2 + x // 8
            ci = pix[y][x]
            if pals[q] != PAL or ci == 0:
                continue
            band = (x // 4) & 1
            m = STRIPE_B if band else STRIPE_A
            out[y][x] = m.get(ci, ci)
    if mid in EAVE:
        # scallops: on the lowest roof row of each column, every other 4-px band dips one pixel darker
        for x in range(16):
            ys = [y for y in range(16) if out[y][x] and pals[(y // 8) * 2 + x // 8] == PAL and out[y][x] != 15]
            if ys and (x // 4) & 1 == 0:
                out[ys[-1]][x] = 13
    e = list(ed.meta(mid))
    e[4:8] = ed.put_layer_like(mid, 1, out, pals)
    return ed.new_metatile(e, ed.attr(mid))


def main():
    L = Layout(LID)
    restore(L)
    ed = TilesetEditor(L.meta['primary_tileset'], L.meta['secondary_tileset'])
    done, store = {}, {}
    x0, y0, x1, y1 = BOX
    for y in range(y0, y1):
        for x in range(x0, x1):
            m, c, e = L.get(x, y)
            if m in ROOF:
                if m not in done:
                    done[m] = repaint(ed, m)
                store['%d,%d' % (x, y)] = [m, c, e]
                L.set(x, y, done[m], c, e)
    ed.save()
    L.save()
    json.dump(store, open(STORE, 'w'), indent=0)
    print('stalls repainted: %d metatiles, %d cells' % (len(done), len(store)))


def preview(out):
    import subprocess
    from PIL import Image
    subprocess.run(['python3', 'tools/ashen/render_map.py', '.', LID, out + '.tmp.png', '3'], check=True, capture_output=True)
    im = Image.open(out + '.tmp.png')
    x0, y0, x1, y1 = BOX
    im.crop((x0 * 48, y0 * 48, x1 * 48, y1 * 48)).save(out)
    os.remove(out + '.tmp.png')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        preview(sys.argv[2])
    else:
        main()
