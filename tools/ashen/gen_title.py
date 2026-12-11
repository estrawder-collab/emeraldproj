"""Ashen Requiem title screen art. Run from repo root; rewrites the vanilla title screen assets in graphics/title_screen/:

  pokemon_logo.png + .pal   BG2, 256x64 8bpp affine: "ASHEN" in charred, ember-cracked serif capitals
  emerald_version.png       the banner sprite that drops under the logo (2 x 64x32, 16 colours): "REQUIEM"
  rayquaza.png + .bin       BG0, 4bpp tiles + tilemap (palette 14): a burnt city at dusk with the CORE's stack glowing
  rayquaza_and_clouds.pal   palette 14, shared with the clouds (BG1, entries 2 and 12 = smoke) and the pulsing glow (15,
                            animated by UpdateLegendaryMarkingColor in src/title_screen.c)

    python3 tools/ashen/gen_title.py [--mock out.png]
"""
import random, struct, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = 'graphics/title_screen/'
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf'

def write_pal(path, cols, n):
    cols = list(cols) + [(0, 0, 0)] * (n - len(cols))
    open(path, 'w').write('JASC-PAL\r\n0100\r\n%d\r\n' % n + ''.join('%d %d %d\r\n' % c for c in cols))

def gba(c):   # snap to the 5-bit colour the GBA will show
    return tuple((v >> 3) * 255 // 31 for v in c)

# ---------------------------------------------------------------- palette 14 (background + clouds)
P14 = [gba(c) for c in [
    (0, 0, 0),        # 0  transparent
    (20, 14, 26),     # 1  sky, top
    (168, 158, 150),  # 2  smoke, light (cloud layer)
    (34, 20, 34),     # 3  sky
    (54, 26, 38),     # 4  sky
    (82, 32, 40),     # 5  sky
    (122, 44, 38),    # 6  sky
    (168, 66, 38),    # 7  sky, low
    (214, 104, 48),   # 8  horizon glow
    (64, 32, 36),     # 9  far ruins
    (34, 18, 24),     # 10 near ruins
    (14, 8, 14),      # 11 foreground
    (110, 100, 98),   # 12 smoke, dark (cloud layer)
    (246, 168, 72),   # 13 lit windows / embers
    (92, 46, 40),     # 14 stack highlight
    (255, 200, 90),   # 15 the CORE's glow (animated)
]]
SKY = [1, 3, 4, 5, 6, 7, 8]

def background():
    W, H = 240, 160
    rnd = random.Random(7)
    img = Image.new('P', (W, H), 1)
    px = img.load()
    # sky: 7 bands, ordered dither between neighbours, brightest at the horizon (y ~ 122)
    bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
    top, hor = 0, 124
    for y in range(H):
        t = max(0.0, min(1.0, (y - top) / (hor - top))) ** 1.35 * (len(SKY) - 1)
        i = int(t); f = t - i
        for x in range(W):
            j = min(i + (1 if f * 16 > bayer[y % 4][x % 4] else 0), len(SKY) - 1)
            px[x, y] = SKY[j]
    d = ImageDraw.Draw(img)
    # far ruins: a ragged skyline of towers, some broken off
    x = 0
    while x < W:
        w = rnd.randint(8, 18); h = rnd.randint(18, 46)
        y0 = 150 - h
        d.rectangle([x, y0, x + w - 1, 159], fill=9)
        if rnd.random() < 0.5:   # broken top: a jagged notch
            n = rnd.randint(2, w // 2)
            d.polygon([(x + n, y0), (x + w - 1, y0), (x + w - 1, y0 + rnd.randint(4, 10))], fill=SKY[-2] if y0 > 100 else SKY[-3])
        x += w + rnd.randint(-2, 3)
    # the CORE: a cooling-tower stack, right of centre, cracked top glowing
    cx, ty, by = 184, 84, 150
    for y in range(ty, by):
        t = (y - ty) / (by - ty)
        half = 12 + 12 * (t - 0.35) ** 2 * 2.2 + 3 * t   # hyperboloid: waist a third of the way down, flaring base
        d.line([(cx - half, y), (cx + half, y)], fill=10)
        d.point((cx - half, y), fill=14); d.point((cx + half - 1, y), fill=9)
    rim = 12 + 12 * 0.35 ** 2 * 2.2
    d.line([(cx - rim, ty), (cx + rim, ty)], fill=15)
    for x0 in range(int(cx - rim), int(cx + rim) + 1):  # broken rim
        if rnd.random() < 0.3: d.line([(x0, ty), (x0, ty + rnd.randint(1, 4))], fill=SKY[3])
    for _ in range(7):                                # glowing cracks down the stack
        x0 = cx + rnd.randint(-10, 10); y0 = ty + rnd.randint(2, 20)
        for k in range(rnd.randint(5, 14)):
            d.point((x0, y0), fill=15 if k < 4 else 13); x0 += rnd.choice((-1, 0, 1)); y0 += 1
    # near ruins
    x = -4
    while x < W:
        w = rnd.randint(12, 26); h = rnd.randint(8, 26)
        y0 = 156 - h
        if not (cx - 24 < x + w // 2 < cx + 24) or h < 14:
            d.rectangle([x, y0, x + w - 1, 159], fill=10)
            for wy in range(y0 + 3, 152, 5):              # windows, a few lit
                for wx in range(x + 2, x + w - 2, 4):
                    if rnd.random() < 0.10: d.rectangle([wx, wy, wx + 1, wy + 1], fill=13)
                    elif rnd.random() < 0.25: d.rectangle([wx, wy, wx + 1, wy + 1], fill=9)
            if rnd.random() < 0.6:
                d.polygon([(x, y0), (x + rnd.randint(3, w - 3), y0 - rnd.randint(2, 7)), (x + w - 1, y0)], fill=10)
        x += w + rnd.randint(0, 4)
    d.rectangle([0, 154, W - 1, 159], fill=11)
    for x in range(0, W, 3):
        d.line([(x, 152 + rnd.randint(0, 2)), (x, 159)], fill=11)
    # embers drifting up from the stack
    for _ in range(26):
        ex = int(rnd.gauss(cx - 6, 34)); ey = rnd.randint(10, 108)
        if 0 <= ex < W and not (8 <= ey <= 84 and 30 <= ex <= 210 and rnd.random() < 0.7):
            px[ex, ey] = 13 if rnd.random() < 0.7 else 8
    return img

def tiles_and_map(img, pal_slot=14, max_tiles=512, blank_index=1):
    """4bpp tile sheet (16 tiles per row) + a 32x32 tilemap; dedupes tiles incl. flips."""
    W, H = img.size
    px = img.load()
    tiles, index, tmap = [], {}, [0] * 1024
    blank = tuple([blank_index] * 64)
    def key(t): return t
    def flips(t):
        rows = [t[i * 8:(i + 1) * 8] for i in range(8)]
        h = tuple(v for r in rows for v in r[::-1]); v = tuple(x for r in rows[::-1] for x in r)
        hv = tuple(x for r in rows[::-1] for x in r[::-1])
        return [(t, 0), (h, 1), (v, 2), (hv, 3)]
    def add(t):
        for f, fl in flips(t):
            if f in index: return index[f], fl
        index[t] = len(tiles); tiles.append(t); return index[t], 0
    add(blank)
    for ty in range(32):
        for tx in range(32):
            if tx * 8 < W and ty * 8 < H:
                t = tuple(px[tx * 8 + x, ty * 8 + y] for y in range(8) for x in range(8))
            else:
                t = blank
            n, fl = add(t)
            tmap[ty * 32 + tx] = n | (fl << 10) | (pal_slot << 12)
    assert len(tiles) <= max_tiles, len(tiles)
    rows = (len(tiles) + 15) // 16
    sheet = Image.new('P', (128, rows * 8), 0)
    for i, t in enumerate(tiles):
        for y in range(8):
            for x in range(8):
                sheet.putpixel(((i % 16) * 8 + x, (i // 16) * 8 + y), t[y * 8 + x])
    return sheet, struct.pack('<1024H', *tmap), len(tiles)

# ---------------------------------------------------------------- the logo (BG2, 8bpp, palette entries 1-223)
def text_mask(text, size, spacing, font=FONT):
    f = ImageFont.truetype(font, size)
    widths = [f.getbbox(ch)[2] - f.getbbox(ch)[0] for ch in text]
    W = sum(widths) + spacing * (len(text) - 1) + 8
    m = Image.new('L', (W, size * 2), 0); d = ImageDraw.Draw(m)
    x = 4
    for ch, w in zip(text, widths):
        d.text((x - f.getbbox(ch)[0], 0), ch, font=f, fill=255); x += w + spacing
    return m.crop(m.getbbox())

LOGO_PAL = [gba(c) for c in [
    (0, 0, 0),
    (12, 6, 10),      # 1 outline
    (96, 24, 18),     # 2 outer ember glow
    (60, 16, 14),     # 3 outer glow, faint
    (232, 226, 214),  # 4 ash highlight (top)
    (196, 188, 178),  # 5
    (156, 146, 138),  # 6
    (116, 106, 102),  # 7
    (80, 72, 72),     # 8 charcoal (bottom)
    (255, 176, 72),   # 9 ember crack, hot
    (224, 104, 40),   # 10 ember crack
    (52, 44, 46),     # 11 inner shadow
]]

def logo():
    m = text_mask('ASHEN', 52, 3)
    m = m.resize((min(m.width, 178), 44), Image.LANCZOS).point(lambda v: 255 if v > 110 else 0)
    W, H = 256, 64
    ox, oy = 91 - m.width // 2, 5
    full = Image.new('L', (W, H), 0); full.paste(m, (ox, oy))
    fill = full.load()
    out = Image.new('P', (W, H), 0); px = out.load()
    o1 = full.filter(ImageFilter.MaxFilter(3)).load()          # 1-px outline ring
    o2 = full.filter(ImageFilter.MaxFilter(5)).load()          # glow ring
    o3 = full.filter(ImageFilter.MaxFilter(7)).load()
    rnd = random.Random(11)
    cracks = set()
    for _ in range(11):                                         # ember cracks: thin veins down the letters
        for _try in range(80):
            x, y = rnd.randint(ox, ox + m.width - 1), rnd.randint(oy + 14, oy + 30)
            if fill[x, y] and fill[x, y + 6]: break
        dx = rnd.choice((-1, 1))
        for k in range(rnd.randint(8, 16)):
            if not (0 <= x < W and 0 <= y < H and fill[x, y]): break
            cracks.add((x, y))
            y += 1
            if rnd.random() < 0.45: x += dx
            if rnd.random() < 0.15: dx = -dx
    for y in range(H):
        for x in range(W):
            if fill[x, y]:
                t = (y - oy) / 44.0
                shade = [4, 5, 6, 7, 8][min(4, int(t * 5 + ((x * 7 + y * 13) % 5) / 10.0))]
                if not fill[x, max(0, y - 1)] or (y + 1 < H and not fill[x, y + 1]): shade = min(shade + 1, 8) if y - oy > 6 else 4
                if (x, y) in cracks: shade = 9 if y - oy > 26 else 10
                px[x, y] = shade
            elif o1[x, y]: px[x, y] = 1
            elif o2[x, y]: px[x, y] = 2 if y > oy + 18 else 3
            elif o3[x, y] and y > oy + 28 and (x + y) % 2: px[x, y] = 3
    assert out.crop((0, 0, 8, 8)).getbbox() is None, 'tile 0 must stay blank (the affine map fills with it)'
    out.putpalette([v for c in LOGO_PAL + [(0, 0, 0)] * (256 - len(LOGO_PAL)) for v in c])
    return out

# ---------------------------------------------------------------- the banner sprite ("REQUIEM", 128x32, 16 colours)
BAN_PAL = [gba(c) for c in [
    (255, 0, 255),    # 0 transparent
    (14, 8, 12),      # 1 outline
    (255, 210, 120),  # 2 ember, light
    (240, 150, 60),   # 3 ember
    (200, 96, 40),    # 4 ember, dark
    (150, 60, 34),    # 5 rule line
]]

def banner():
    m = text_mask('REQUIEM', 20, 3)
    m = m.resize((min(m.width, 104), 15), Image.LANCZOS).point(lambda v: 255 if v > 100 else 0)
    W, H = 128, 32
    full = Image.new('L', (W, H), 0); ox, oy = 64 - m.width // 2, 8
    full.paste(m, (ox, oy))
    f = full.load(); o = full.filter(ImageFilter.MaxFilter(3)).load()
    out = Image.new('P', (W, H), 0); px = out.load()
    for y in range(H):
        for x in range(W):
            if f[x, y]: px[x, y] = 2 if y < oy + 5 else (3 if y < oy + 11 else 4)
            elif o[x, y]: px[x, y] = 1
    for x in range(22, 106):                                    # a thin rule under the word, dotted at the ends
        if f[x, oy + 18] or o[x, oy + 18]: continue
        if abs(x - 64) < 30 or (x % 2): px[x, oy + 18] = 5
    out.putpalette([v for c in BAN_PAL + [(0, 0, 0)] * (16 - len(BAN_PAL)) for v in c])
    return out

def mock(bg, lg, bn, out):
    """What the finished title screen should look like (clouds and the press-start sprite left out)."""
    rgb = bg.convert('RGB').copy()
    for y in range(160):
        for x in range(240):
            v = lg.getpixel((x - 29, y)) if 0 <= x - 29 < 256 and y < 64 else 0
            if v: rgb.putpixel((x, y), LOGO_PAL[v])
            bx, by = x - 56, y - 50
            if 0 <= bx < 128 and 0 <= by < 32:
                b = bn.getpixel((bx, by))
                if b: rgb.putpixel((x, y), BAN_PAL[b])
    rgb.resize((720, 480), Image.NEAREST).save(out)

if __name__ == '__main__':
    bg = background(); bg.putpalette([v for c in P14 for v in c])
    sheet, tmap, n = tiles_and_map(bg)
    sheet.putpalette([v for c in P14 for v in c])
    lg = logo(); bn = banner()
    if '--mock' in sys.argv:
        mock(bg, lg, bn, sys.argv[sys.argv.index('--mock') + 1]); print('mock only,', n, 'bg tiles'); sys.exit()
    sheet.save(D + 'rayquaza.png'); open(D + 'rayquaza.bin', 'wb').write(tmap)
    write_pal(D + 'rayquaza_and_clouds.pal', P14, 16)
    lg.save(D + 'pokemon_logo.png'); write_pal(D + 'pokemon_logo.pal', LOGO_PAL, 256)
    bn.save(D + 'emerald_version.png', bits=8)
    print('wrote title assets,', n, 'bg tiles')
