"""mapedit.py: small helpers for editing layouts and previewing them (import from repo root).

    from mapedit import Layout
    L = Layout('LAYOUT_ROUTE110')
    L.get(x, y) -> (metatile, collision, elevation);  L.set(x, y, metatile, collision=None, elevation=None)
    L.copy_rect(src_x, src_y, w, h, dst_x, dst_y)       # copy blocks within the layout
    L.save()                                            # writes map.bin
    L.render(path, box=(x0, y0, x1, y1), scale=2, grid=True, tint=None)  # PNG preview
    metatile_sheet(layout_id, ids, path)                # preview a list of metatile ids with labels

tint: 'withered' or 'memory' to preview the Ashen palette tints, or None.
"""
import json, os, struct
from PIL import Image, ImageDraw

TINTS = {'withered': (200, 250, 205, 170), 'memory': None}
REPO = '.'


def _layouts():
    return json.load(open(os.path.join(REPO, 'data/layouts/layouts.json')))


def _ts_dir(label):
    name = label.replace('gTileset_', '')
    snake = ''.join('_' + c.lower() if c.isupper() else c for c in name).lstrip('_').replace('__', '_')
    for kind in ('primary', 'secondary'):
        d = os.path.join(REPO, 'data/tilesets', kind, snake)
        if os.path.isdir(d):
            return d
    flat = name.lower().replace('_', '')
    for kind in ('primary', 'secondary'):
        for n in os.listdir(os.path.join(REPO, 'data/tilesets', kind)):
            if n.replace('_', '') in (flat, flat + 'frlg'):
                return os.path.join(REPO, 'data/tilesets', kind, n)
    raise SystemExit('tileset dir not found for ' + label)


def _load_pal(d):
    pals = []
    for i in range(16):
        p = os.path.join(d, 'palettes', '%02d.pal' % i)
        lines = open(p).read().split()[3:] if os.path.exists(p) else []
        cols = [tuple(int(x) for x in lines[j*3:j*3+3]) for j in range(16)] if lines else [(255, 0, 255)] * 16
        pals.append(cols)
    return pals


def _load_tiles(d):
    im = Image.open(os.path.join(d, 'tiles.png'))
    w, h = im.size
    px = im.load()
    return [[[px[tx*8+x, ty*8+y] & 15 for x in range(8)] for y in range(8)]
            for ty in range(h // 8) for tx in range(w // 8)]


def _load_metatiles(d):
    b = open(os.path.join(d, 'metatiles.bin'), 'rb').read()
    return [struct.unpack_from('<8H', b, i) for i in range(0, len(b), 16)]


def _tint_fn(tint):
    if tint is None:
        return lambda c: c
    S, MR, MG, MB = TINTS[tint] if isinstance(tint, str) else tint
    def f(c):
        r, g, b = (v >> 3 for v in c)
        l = (r * 77 + g * 151 + b * 28) >> 8
        r, g, b = (v + (((l - v) * S) >> 8) for v in (r, g, b))
        r, g, b = (r * MR) >> 8, (g * MG) >> 8, (b * MB) >> 8
        return tuple(min(31, max(0, v)) << 3 for v in (r, g, b))
    return f


class Tilesets:
    def __init__(self, primary, secondary, tint=None):
        pd, sd = _ts_dir(primary), _ts_dir(secondary)
        ppal, spal = _load_pal(pd), _load_pal(sd)
        np_, nt = (7, 640) if 'frlg' in pd else (6, 512)
        pals = ppal[:np_] + spal[np_:13] + ppal[13:]
        tf = _tint_fn(tint)
        self.pals = [[tf(c) for c in pl] if i < 13 else pl for i, pl in enumerate(pals)]
        tiles = _load_tiles(pd)
        self.tiles = tiles[:nt] + [[[0]*8]*8] * max(0, nt - len(tiles)) + _load_tiles(sd)
        metas = _load_metatiles(pd)[:nt]
        self.metas = metas + [(0,)*8] * (nt - len(metas)) + _load_metatiles(sd)

    def draw(self, img, mid, bx, by):
        px = img.load()
        m = self.metas[mid] if mid < len(self.metas) else (0,)*8
        for layer in range(2):
            for k in range(4):
                e = m[layer*4+k]
                t = e & 0x3FF; hf = e >> 10 & 1; vf = e >> 11 & 1; pal = e >> 12
                if t >= len(self.tiles):
                    continue
                tl = self.tiles[t]
                ox, oy = bx + (k % 2)*8, by + (k // 2)*8
                for y in range(8):
                    for x in range(8):
                        c = tl[7-y if vf else y][7-x if hf else x]
                        if layer == 1 and c == 0:
                            continue
                        px[ox+x, oy+y] = self.pals[pal][c]


class Layout:
    def __init__(self, layout_id):
        self.id = layout_id
        self.meta = next(l for l in _layouts()['layouts'] if l.get('id') == layout_id)
        self.W, self.H = self.meta['width'], self.meta['height']
        self.path = os.path.join(REPO, self.meta['blockdata_filepath'])
        self.a = list(struct.unpack('<%dH' % (self.W*self.H), open(self.path, 'rb').read()[:self.W*self.H*2]))

    def raw(self, x, y):
        return self.a[y*self.W + x]

    def get(self, x, y):
        v = self.a[y*self.W + x]
        return v & 0x3FF, (v >> 10) & 3, v >> 12

    def set(self, x, y, mid, collision=None, elevation=None):
        _, c, e = self.get(x, y)
        c = c if collision is None else collision
        e = e if elevation is None else elevation
        self.a[y*self.W + x] = (mid & 0x3FF) | (c << 10) | (e << 12)

    def set_raw(self, x, y, v):
        self.a[y*self.W + x] = v

    def copy_rect(self, sx, sy, w, h, dx, dy, src=None):
        src = src or self
        vals = [[src.raw(sx+i, sy+j) for i in range(w)] for j in range(h)]
        for j in range(h):
            for i in range(w):
                self.set_raw(dx+i, dy+j, vals[j][i])

    def save(self):
        open(self.path, 'wb').write(struct.pack('<%dH' % len(self.a), *self.a))

    def render(self, out, box=None, scale=2, grid=False, tint=None, marks=()):
        x0, y0, x1, y1 = box or (0, 0, self.W, self.H)
        ts = Tilesets(self.meta['primary_tileset'], self.meta['secondary_tileset'], tint)
        img = Image.new('RGB', ((x1-x0)*16, (y1-y0)*16))
        for y in range(y0, y1):
            for x in range(x0, x1):
                ts.draw(img, self.get(x, y)[0], (x-x0)*16, (y-y0)*16)
        if scale != 1:
            img = img.resize((img.width*scale, img.height*scale), Image.NEAREST)
        d = ImageDraw.Draw(img)
        s = 16*scale
        for (mx, my, col) in marks:
            d.rectangle([(mx-x0)*s, (my-y0)*s, (mx-x0+1)*s-1, (my-y0+1)*s-1], outline=col, width=2)
        if grid:
            for x in range(x0, x1):
                for y in range(y0, y1):
                    if (x - x0) % 2 == 0 and (y - y0) % 2 == 0:
                        d.text(((x-x0)*s+1, (y-y0)*s+1), '%d,%d' % (x, y), fill=(255, 255, 0))
        img.save(out)
        return img


def metatile_sheet(layout_id, ids, out, scale=3, cols=8, tint=None):
    meta = next(l for l in _layouts()['layouts'] if l.get('id') == layout_id)
    ts = Tilesets(meta['primary_tileset'], meta['secondary_tileset'], tint)
    rows = (len(ids) + cols - 1) // cols
    img = Image.new('RGB', (cols*16, rows*16), (255, 0, 255))
    for i, mid in enumerate(ids):
        ts.draw(img, mid, (i % cols)*16, (i // cols)*16)
    img = img.resize((img.width*scale, img.height*scale), Image.NEAREST)
    d = ImageDraw.Draw(img)
    for i, mid in enumerate(ids):
        d.text(((i % cols)*16*scale+1, (i // cols)*16*scale+1), '%03x' % mid, fill=(255, 255, 0))
    img.save(out)
    return img
