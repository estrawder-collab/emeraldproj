"""Render a pokeemerald layout to PNG. Usage: render_map.py REPO LAYOUT_ID OUT.png [scale]"""
import json, struct, sys, os
from PIL import Image

REPO, LAYOUT_ID, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SCALE = int(sys.argv[4]) if len(sys.argv) > 4 else 1

def ts_dir(label):
    # gTileset_GenericBuilding -> generic_building ; decide primary/secondary by existence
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

def load_pal(d):
    pals = []
    for i in range(16):
        p = os.path.join(d, 'palettes', '%02d.pal' % i)
        lines = open(p).read().split()[3:] if os.path.exists(p) else []
        cols = [tuple(int(x) for x in lines[j*3:j*3+3]) for j in range(16)] if lines else [(255, 0, 255)] * 16
        pals.append(cols)
    return pals

def load_tiles(d):
    im = Image.open(os.path.join(d, 'tiles.png'))
    if im.mode != 'P':
        raise SystemExit('tiles.png not indexed in ' + d)
    w, h = im.size
    px = im.load()
    tiles = []
    for ty in range(h // 8):
        for tx in range(w // 8):
            tiles.append([[px[tx*8+x, ty*8+y] & 15 for x in range(8)] for y in range(8)])
    return tiles

def load_metatiles(d):
    b = open(os.path.join(d, 'metatiles.bin'), 'rb').read()
    return [struct.unpack_from('<8H', b, i) for i in range(0, len(b), 16)]

layouts = json.load(open(os.path.join(REPO, 'data/layouts/layouts.json')))['layouts']
L = next(l for l in layouts if l.get('id') == LAYOUT_ID)
pd, sd = ts_dir(L['primary_tileset']), ts_dir(L['secondary_tileset'])
ppal, spal = load_pal(pd), load_pal(sd)
FR = 'frlg' in pd
NP, NT = (7, 640) if FR else (6, 512)
pals = ppal[:NP] + spal[NP:13] + ppal[13:]
# ASHEN_TINT=s,r,g,b previews src/fieldmap.c AshenTintColor (same integer math on 5-bit channels)
if os.environ.get('ASHEN_TINT'):
    S, MR, MG, MB = (int(v) for v in os.environ['ASHEN_TINT'].split(','))
    def tint(c):
        r, g, b = (v >> 3 for v in c)
        l = (r * 77 + g * 151 + b * 28) >> 8
        r, g, b = (v + (((l - v) * S) >> 8) for v in (r, g, b))
        r, g, b = (r * MR) >> 8, (g * MG) >> 8, (b * MB) >> 8
        return tuple(min(31, max(0, v)) << 3 for v in (r, g, b))
    pals = [[tint(c) for c in pl] if i < 13 else pl for i, pl in enumerate(pals)]
tiles = load_tiles(pd)
tiles = tiles[:NT] + [[[0]*8]*8] * max(0, NT - len(tiles))
tiles += load_tiles(sd)
metas = load_metatiles(pd)[:NT]
metas += [(0,)*8] * (NT - len(metas))
metas += load_metatiles(sd)

W, H = L['width'], L['height']
blocks = struct.unpack('<%dH' % (W*H), open(os.path.join(REPO, L['blockdata_filepath']), 'rb').read()[:W*H*2])
img = Image.new('RGB', (W*16, H*16))
px = img.load()

def draw_tile(entry, ox, oy, transparent):
    t = entry & 0x3FF; hf = entry >> 10 & 1; vf = entry >> 11 & 1; pal = entry >> 12
    if t >= len(tiles):
        return
    tl = tiles[t]
    for y in range(8):
        for x in range(8):
            c = tl[7-y if vf else y][7-x if hf else x]
            if transparent and c == 0:
                continue
            px[ox+x, oy+y] = pals[pal][c]

for i, bl in enumerate(blocks):
    mid = bl & 0x3FF
    bx, by = (i % W) * 16, (i // W) * 16
    m = metas[mid] if mid < len(metas) else (0,)*8
    for layer in range(2):
        for k in range(4):
            draw_tile(m[layer*4+k], bx + (k % 2)*8, by + (k // 2)*8, layer == 1)

if SCALE != 1:
    img = img.resize((img.width*SCALE, img.height*SCALE), Image.NEAREST)
img.save(OUT)
print('rendered', LAYOUT_ID, W, H)
