"""tsedit.py: add tiles and metatiles to a secondary tileset without disturbing anything an in-game map uses.

    from tsedit import TilesetEditor
    ed = TilesetEditor('gTileset_General', 'gTileset_Fallarbor')
    ed.visible(mid) -> 16x16 grid of (palette, colour index) or None (what the player sees, top over bottom)
    ed.layer_pixels(mid, layer) -> 16x16 colour indices of one layer (0 = transparent), plus its 4 palettes
    ed.put_tile(pal, 8x8 pixels) -> metatile entry (deduplicated; raises OutOfSlots when full)
    ed.new_metatile(entries, attr) -> metatile id (512+), deduplicated
    ed.save()

Free slots = tile/metatile slots that no in-game layout (gen_ruins.ingame_layouts) of this tileset references, minus the
slots the tileset's animation writes.
"""
import os, re, struct, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout, _ts_dir
from gen_ruins import extra_metatiles, ANIM_RESERVED, DOOR_RESERVED, ingame_layouts, load_pals
from own_tileset import callback_of
import json


class OutOfSlots(Exception):
    pass


def layouts_json():
    return {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}


class TilesetEditor:
    def __init__(self, prim, sec, ingame=None):
        self.prim, self.sec = prim, sec
        self.d, self.pd = _ts_dir(sec), _ts_dir(prim)
        ppals, spals = load_pals(prim), load_pals(sec)
        self.pals = ppals[:6] + spals[6:13] + ppals[13:]
        self.pimg = Image.open(os.path.join(self.pd, 'tiles.png'))
        simg = Image.open(os.path.join(self.d, 'tiles.png'))
        if simg.size != (128, 256):
            grown = Image.new('P', (128, 256), 0)
            grown.putpalette(simg.getpalette())
            grown.paste(simg, (0, 0))
            simg = grown
        self.simg = simg
        self.ppx, self.spx = self.pimg.load(), self.simg.load()
        raw = open(os.path.join(self.d, 'metatiles.bin'), 'rb').read()
        self.smeta = [list(struct.unpack_from('<8H', raw, i * 16)) for i in range(len(raw) // 16)]
        raw = open(os.path.join(self.d, 'metatile_attributes.bin'), 'rb').read()
        self.sattr = list(struct.unpack('<%dH' % (len(raw) // 2), raw))
        raw = open(os.path.join(self.pd, 'metatiles.bin'), 'rb').read()
        self.pmeta = [list(struct.unpack_from('<8H', raw, i * 16)) for i in range(len(raw) // 16)]
        raw = open(os.path.join(self.pd, 'metatile_attributes.bin'), 'rb').read()
        self.pattr = list(struct.unpack('<%dH' % (len(raw) // 2), raw))

        lj = layouts_json()
        ingame = ingame if ingame is not None else ingame_layouts()
        used_tiles = set(ANIM_RESERVED.get(callback_of(sec), ())) | set(DOOR_RESERVED)
        tile_meta = set()
        for lid in ingame:
            if lj[lid]['secondary_tileset'] != sec:
                continue
            L = Layout(lid)
            for v in L.a:
                if (v & 0x3FF) >= 512:
                    tile_meta.add((v & 0x3FF) - 512)
            tile_meta.update(m - 512 for m in extra_metatiles(lid) if m >= 512)
        for mi in tile_meta:
            if mi < len(self.smeta):
                for e in self.smeta[mi]:
                    if (e & 0x3FF) >= 512:
                        used_tiles.add((e & 0x3FF) - 512)
        self.free_tiles = [t for t in range(1, 512) if t not in used_tiles]
        self.free_meta = [mi for mi in range(512) if mi not in tile_meta]
        self.new_tiles, self.new_metas = {}, {}

    # --- reading
    def meta(self, mid):
        return self.smeta[mid - 512] if mid >= 512 else self.pmeta[mid]

    def attr(self, mid):
        return self.sattr[mid - 512] if mid >= 512 else self.pattr[mid]

    def tile(self, e):
        idx = e & 0x3FF
        if idx < 512:
            img, px, t = self.pimg, self.ppx, idx
        else:
            img, px, t = self.simg, self.spx, idx - 512
        tw = img.size[0] // 8
        if t >= tw * (img.size[1] // 8):
            return [[0] * 8 for _ in range(8)]
        hf, vf = e >> 10 & 1, e >> 11 & 1
        return [[px[(t % tw) * 8 + (7 - x if hf else x), (t // tw) * 8 + (7 - y if vf else y)] & 15
                 for x in range(8)] for y in range(8)]

    def layer_pixels(self, mid, layer):
        """16x16 colour indices of one layer and the palette of each 8x8 quadrant."""
        e = self.meta(mid)
        pix = [[0] * 16 for _ in range(16)]
        pals = []
        for q in range(4):
            t = self.tile(e[layer * 4 + q])
            pals.append(e[layer * 4 + q] >> 12)
            for y in range(8):
                for x in range(8):
                    pix[(q // 2) * 8 + y][(q % 2) * 8 + x] = t[y][x]
        return pix, pals

    def rgb(self, pal, ci):
        return self.pals[pal][ci]

    # --- writing
    def _existing(self):
        """pixels (and flipped pixels) -> (tile, flip bits) for every secondary tile some in-game metatile uses"""
        if getattr(self, '_exist', None) is None:
            self._exist = {}
            free = set(self.free_tiles)
            tw = self.simg.size[0] // 8
            n = min(512, tw * (self.simg.size[1] // 8))
            for t in range(1, n):
                if t in free:
                    continue
                base = [[self.spx[(t % tw) * 8 + x, (t // tw) * 8 + y] & 15 for x in range(8)] for y in range(8)]
                for hf in (0, 1):
                    for vf in (0, 1):
                        pix = [[base[7 - y if vf else y][7 - x if hf else x] for x in range(8)] for y in range(8)]
                        self._exist.setdefault(tuple(tuple(r) for r in pix), (t, hf, vf))
        return self._exist

    def put_tile(self, pal, pix):
        key = (pal, tuple(tuple(r) for r in pix))
        if key not in self.new_tiles:
            if not any(pix[y][x] for y in range(8) for x in range(8)):
                return pal << 12      # tile 0 of the primary is blank
            hit = self._existing().get(key[1])
            if hit:                   # the same pixels are already a tile (maybe flipped): reuse it
                t, hf, vf = hit
                return (512 + t) | (hf << 10) | (vf << 11) | (pal << 12)
            if not self.free_tiles:
                raise OutOfSlots(self.sec + ': out of tile slots')
            slot = self.free_tiles.pop(0)
            self.new_tiles[key] = slot
            for y in range(8):
                for x in range(8):
                    self.spx[(slot % 16) * 8 + x, (slot // 16) * 8 + y] = pix[y][x]
        return (512 + self.new_tiles[key]) | (pal << 12)

    def put_layer(self, pix16, pals4):
        """Four entries for a 16x16 layer (pals4 = palette per quadrant)."""
        out = []
        for q in range(4):
            oy, ox = (q // 2) * 8, (q % 2) * 8
            out.append(self.put_tile(pals4[q], [[pix16[oy + y][ox + x] for x in range(8)] for y in range(8)]))
        return out

    def put_layer_like(self, mid, layer, pix16, pals4):
        """Like put_layer, but quadrants identical to metatile mid's own keep their original entry (no new tile)."""
        orig = self.meta(mid)
        opix, opals = self.layer_pixels(mid, layer)
        out = []
        for q in range(4):
            oy, ox = (q // 2) * 8, (q % 2) * 8
            px = [[pix16[oy + y][ox + x] for x in range(8)] for y in range(8)]
            same = pals4[q] == opals[q] and all(px[y][x] == opix[oy + y][ox + x] for y in range(8) for x in range(8))
            out.append(orig[layer * 4 + q] if same else self.put_tile(pals4[q], px))
        return out

    def new_metatile(self, entries, attr):
        key = (tuple(entries), attr)
        if key not in self.new_metas:
            if not self.free_meta:
                raise OutOfSlots(self.sec + ': out of metatile slots')
            mi = self.free_meta.pop(0)
            while mi >= len(self.smeta):
                self.smeta.append([0] * 8)
                self.sattr.append(0)
            self.smeta[mi] = list(entries)
            self.sattr[mi] = attr
            self.new_metas[key] = 512 + mi
        return self.new_metas[key]

    def save(self):
        self.simg.save(os.path.join(self.d, 'tiles.png'))
        open(os.path.join(self.d, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *e) for e in self.smeta))
        open(os.path.join(self.d, 'metatile_attributes.bin'), 'wb').write(
            struct.pack('<%dH' % len(self.sattr), *self.sattr))
        g = open('src/data/tilesets/graphics.h').read()
        rel = os.path.relpath(os.path.join(self.d, 'tiles.png'))
        g2 = re.sub(r'(INCGFX_U32\("%s", "[^"]+", "-num_tiles )\d+' % re.escape(rel), r'\g<1>512', g)
        open('src/data/tilesets/graphics.h', 'w').write(g2)
