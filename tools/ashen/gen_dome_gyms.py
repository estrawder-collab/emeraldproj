#!/usr/bin/env python3
"""DOME GYMS: the two glass-dome gyms (LANTERNROW: Vesper, gTileset_Fallarbor; GARDENSHADE: Fern, our own scorched copy)
lose Emerald's sky-blue glass and the white winged ball in the middle. Palette 1 entries 9/10 (sky blue) are used only by
the dome in those layouts (the clinic/mart pieces that borrow palette 1 use 1-7 and 11-14), so they turn amber; the
emblem becomes a FLAME IN A RING, drawn as one picture over the dome's pixels and written back into its tiles. The design
is left-right symmetric because the dome's tiles are mirrored. On Gardenshade the scorch (index 8) stays on top.

Re-runnable: the dome tiles' original pixels are kept in tools/ashen/dome_tiles.json on the first run and redrawn from
there. Run after gen_ruins / gen_scars / gen_seam_tiles (tile slots are not added or moved).
"""
import json, math, os, struct, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STORE = os.path.join(ROOT, 'tools/ashen/dome_tiles.json')
GLASS = {2: (238, 222, 196), 3: (222, 196, 160), 4: (200, 164, 120), 9: (240, 172, 72), 10: (198, 112, 46)}
SLOT = 12

DOMES = {
    # name: (layout, tileset dir, dome cells x0, y0, w, h, emblem centre in dome pixels, keep index)
    'lanternrow': ('LAYOUT_LANTERNROW', 'fallarbor', 15, 3, 5, 5, (40, 42), None),
    'gardenshade': ('LAYOUT_GARDENSHADE', 'gardenshade', 12, 4, 5, 5, (40, 41), 8),
    'saltgate': ('LAYOUT_SALTGATE_DOCKS', 'slateport', 13, 9, 5, 5, (40, 42), 8),   # the ruined dome by the north gate
}
RADIUS = 10.5
# cells whose metatile's top layer is cleared: gen_boards nailed planks over Fern's dome while its door had no warp yet,
# and the door (14,8) opens fine, so the planks above it (14,7) only made it look shut
UNBOARD = {'gardenshade': [(14, 7)]}


def flame_px(dx, dy):
    """Symmetric emblem pixel for an offset from the centre (dx in half-pixel steps so x=+-0.5 mirror), or None."""
    r = math.hypot(dx, dy)
    if r > RADIUS:
        return None
    if r > RADIUS - 1.2:
        return 7                     # dark rim
    if r > RADIUS - 2.2:
        return 9                     # amber ring
    # teardrop flame: tip at top (dy = -8), round bottom (dy = +6)
    t = (dy + 8.0) / 14.0            # 0 at the tip, 1 at the bottom
    if 0.0 <= t <= 1.0:
        half = 6.2 * math.sin(math.pi * min(t, 0.999) ** 0.8) * (0.55 + 0.45 * t)
        # two side tongues
        if 0.25 < t < 0.5:
            half += 1.2 * math.sin((t - 0.25) / 0.25 * math.pi)
        a = abs(dx)
        if a <= half:
            f = a / max(half, 0.01)
            core = t > 0.55 and f < 0.35 and t < 0.92
            if core:
                return 1                 # white-hot core
            if f < 0.55 and t > 0.35:
                return 11                # orange
            if f < 0.8:
                return 13                # flame red
            return 14                    # outer red
    return 10                        # deep amber glass behind


def our_layouts():
    groups = json.load(open(os.path.join(ROOT, 'data/maps/map_groups.json')))
    out = set()
    for m in groups['gMapGroup_AshenRequiem']:
        out.add(json.load(open(os.path.join(ROOT, 'data/maps', m, 'map.json')))['layout'])
    return out


OUR_LAYOUTS = our_layouts()   # vanilla maps we never reach (Slateport, Route 109...) may share tiles freely


def load_layout(lid):
    L = json.load(open(os.path.join(ROOT, 'data/layouts/layouts.json')))['layouts']
    l = [a for a in L if a.get('id') == lid][0]
    d = open(os.path.join(ROOT, l['blockdata_filepath']), 'rb').read()
    return l, d


def main():
    store = json.load(open(STORE)) if os.path.exists(STORE) else {}
    for name, (lid, ts, x0, y0, w, h, (cx, cy), keep) in DOMES.items():
        l, blk = load_layout(lid)
        W = l['width']
        tdir = os.path.join(ROOT, 'data/tilesets/secondary', ts)
        mt = open(os.path.join(tdir, 'metatiles.bin'), 'rb').read()
        dome_mt = [[struct.unpack_from('<H', blk, ((y0 + r) * W + x0 + c) * 2)[0] & 0x3FF for c in range(w)]
                   for r in range(h)]
        flat = {m for row in dome_mt for m in row}
        flat = {m for m in flat if m >= 0x200}       # primary cells (ground around a ruined dome) are left alone
        dome_mt = [[m if m >= 0x200 else None for m in row] for row in dome_mt]
        # every placement of a palette-1 secondary tile in the dome: (tile, tx, ty) -> dome pixel
        place = []
        for r, row in enumerate(dome_mt):
            for c, m in enumerate(row):
                if m is None:
                    continue
                for k in range(8):
                    v = struct.unpack_from('<H', mt, (m - 0x200) * 16 + k * 2)[0]
                    t, hf, vf, pal = v & 0x3FF, v & 0x400, v & 0x800, v >> 12
                    if pal not in (1, SLOT) or t < 0x200:
                        continue
                    q = k % 4
                    place.append((t - 0x200, hf, vf, c * 16 + (q % 2) * 8, r * 16 + (q // 2) * 8, k >= 4))
        tiles = sorted({p[0] for p in place})
        # those tiles must belong to the dome alone (any metatile of the tileset that uses them is a dome metatile)
        for m in range(len(mt) // 16):
            if m + 0x200 in flat:
                continue
            for k in range(8):
                v = struct.unpack_from('<H', mt, m * 16 + k * 2)[0]
                if (v & 0x3FF) - 0x200 in tiles and v & 0x3FF >= 0x200:
                    # a metatile outside the dome shares the tile: only fine if no layout uses it
                    users = [a['id'] for a in json.load(open(os.path.join(ROOT, 'data/layouts/layouts.json')))['layouts']
                             if a.get('secondary_tileset') == l['secondary_tileset'] and a['id'] in OUR_LAYOUTS]
                    for u in users:
                        _, ub = load_layout(u)
                        if any((struct.unpack_from('<H', ub, i * 2)[0] & 0x3FF) == m + 0x200 for i in range(len(ub) // 2)):
                            raise SystemExit('%s: tile %03x shared with metatile %03x used in %s' % (name, v & 0x3FF, m + 0x200, u))
        im = Image.open(os.path.join(tdir, 'tiles.png'))
        px = im.load()
        tw = im.size[0] // 8
        key = name
        if key not in store:
            store[key] = {str(t): [px[(t % tw) * 8 + x, (t // tw) * 8 + y] for y in range(8) for x in range(8)] for t in tiles}
        orig = {int(t): v for t, v in store[key].items()}
        # write: desired pixel per dome position; conflicting writes to a shared tile pixel abort
        want = {}
        for t, hf, vf, bx, by, top in place:
            for y in range(8):
                for x in range(8):
                    sx, sy = (7 - x if hf else x), (7 - y if vf else y)
                    o = orig[t][sy * 8 + sx]
                    if o == 0:
                        continue           # transparent stays transparent (the layer under shows through)
                    if keep is not None and o == keep:
                        continue
                    X, Y = bx + x, by + y
                    v = flame_px(X - cx + 0.5, Y - cy + 0.5)
                    new = o if v is None else v
                    k2 = (t, sx, sy)
                    if k2 in want and want[k2] != new:
                        raise SystemExit('%s: tile %03x pixel %d,%d drawn twice differently' % (name, t, sx, sy))
                    want[k2] = new
        for t in tiles:
            for y in range(8):
                for x in range(8):
                    px[(t % tw) * 8 + x, (t // tw) * 8 + y] = want.get((t, x, y), orig[t][y * 8 + x])
        im.save(os.path.join(tdir, 'tiles.png'))
        # the dome's palette-1 entries -> slot 12 = General palette 1 with amber glass
        mtb = bytearray(mt)
        for m in flat:
            for k in range(8):
                o = (m - 0x200) * 16 + k * 2
                v = struct.unpack_from('<H', mtb, o)[0]
                if v >> 12 == 1:
                    struct.pack_into('<H', mtb, o, (v & 0x0FFF) | (SLOT << 12))
        for (ux, uy) in UNBOARD.get(name, []):
            m = struct.unpack_from('<H', blk, (uy * W + ux) * 2)[0] & 0x3FF
            for k in range(4, 8):
                struct.pack_into('<H', mtb, (m - 0x200) * 16 + k * 2, 0)
        open(os.path.join(tdir, 'metatiles.bin'), 'wb').write(bytes(mtb))
        lines = open(os.path.join(ROOT, 'data/tilesets/primary/general/palettes/01.pal')).read().split('\n')
        for i, rgb in GLASS.items():
            lines[3 + i] = '%d %d %d' % rgb
        open(os.path.join(tdir, 'palettes/%02d.pal' % SLOT), 'w').write('\n'.join(lines))
        print(name, 'dome tiles', len(tiles), 'pixels', len(want))
    json.dump(store, open(STORE, 'w'))


if __name__ == '__main__':
    main()
