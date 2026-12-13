#!/usr/bin/env python3
"""Ashen Requiem: the location banner (map name popup) in Cinderhall's own styles (re-runnable).

Emerald draws the banner from two pictures per theme: the 80x24 plate behind the name and an "outline" sheet of 30 tiles
(12 top edge, left/right edge top/mid/bottom, 12 bottom edge) that DrawMapNamePopUpFrame lays out around it. Both share
one 16-colour palette (2 = text, 3 = text shadow). This draws a 96x40 banner per theme, cuts it into those two sheets and
gives our map sections a theme (the block between `// >>> ashen popups` / `// <<<` in src/map_name_popup.c):
  WOOD slot   -> CINDER PLANK   charred boards with embers in the seams   (burn-zone towns, Saltgate)
  MARBLE slot -> HALCYON        brushed steel frame, teal glass plate      (the Spire, the Relay, the Meridian, the bay)
  STONE slot  -> SLAG           grey slag with ember cracks                (routes, the Core, tunnels, Mirewood, Undertow)
  BRICK slot  -> SOOT BRICK     soot-black brick under a stone lintel      (the Kiln, Old Quarter, Old Cinderhall)
  UNDERWATER / STONE2 -> murky teal (the Sunken Intake; underwater maps also load underwater.pal, the same palette)
`--preview out.png` draws every banner with a sample name.
"""
import math, random, re, sys
from PIL import Image, ImageDraw

D = 'graphics/map_popup/'
TEXT = [(0, 0, 0), (0, 0, 0), (255, 255, 255), (44, 30, 26), (0, 0, 0)]  # 0 clear, 2 text, 3 shadow


def pal(extra):
    cols = TEXT + extra
    assert len(cols) == 16
    return cols


THEMES = {
    'wood': pal([(28, 20, 18), (48, 36, 32), (68, 50, 42), (88, 64, 52), (110, 80, 62), (132, 98, 74),
                 (150, 60, 30), (220, 104, 40), (255, 170, 80), (255, 226, 160), (20, 14, 12)]),
    'marble': pal([(24, 40, 44), (34, 70, 74), (46, 96, 100), (60, 122, 124), (90, 160, 158), (150, 200, 196),
                   (110, 118, 122), (160, 168, 172), (206, 212, 214), (236, 240, 240), (16, 24, 26)]),
    'stone': pal([(30, 28, 28), (52, 48, 46), (74, 70, 66), (96, 90, 86), (118, 112, 106), (142, 136, 128),
                  (150, 54, 26), (222, 100, 36), (255, 168, 72), (255, 222, 150), (18, 16, 16)]),
    'brick': pal([(30, 22, 20), (52, 30, 26), (78, 40, 32), (102, 52, 40), (124, 66, 50), (60, 52, 48),
                  (96, 90, 84), (132, 126, 118), (168, 162, 152), (200, 120, 60), (18, 14, 12)]),
    'underwater': pal([(14, 34, 40), (22, 52, 60), (30, 72, 80), (40, 94, 100), (60, 120, 124), (96, 156, 156),
                       (70, 100, 96), (110, 140, 132), (160, 190, 180), (210, 232, 224), (10, 22, 26)]),
}
THEMES['stone2'] = THEMES['underwater']
# palette slots: 5 darkest .. 10 lightest base, 11-14 accent (dark..light), 15 near-black outline

SECTIONS = {
    'wood': ['SALTGATE_DOCKS', 'LAST_FERRY', 'RUSTLINE', 'GARDENSHADE', 'LANTERNROW', 'BRINEWORKS', 'SKYWAY',
             'NORTH_REACH'],
    'marble': ['HALCYON_SPIRE', 'HALCYON_BAY', 'HALCYON_RELAY', 'THE_MERIDIAN'],
    'stone': ['OLD_RAIL_BRIDGE', 'WITHERED_WALK', 'GLASSFIELDS', 'FURNACE_TUNNELS', 'OLD_HIGHWAY', 'THE_CORE',
              'FLOODGATE_ROAD', 'HOLLOW_ROAD', 'PYLON_WALK', 'SPIRE_ROAD', 'SPILLWAY', 'MIREWOOD', 'THE_UNDERTOW'],
    'brick': ['THE_KILN', 'OLD_QUARTER', 'OLD_CINDERHALL'],
    'underwater': ['SUNKEN_INTAKE'],
}
ENUM = {'wood': 'MAPPOPUP_THEME_WOOD', 'marble': 'MAPPOPUP_THEME_MARBLE', 'stone': 'MAPPOPUP_THEME_STONE',
        'brick': 'MAPPOPUP_THEME_BRICK', 'underwater': 'MAPPOPUP_THEME_UNDERWATER'}

W, H = 96, 40          # whole banner; the plate is the inner 80x24 at (8, 8)


def noise(rnd, n):
    return [rnd.random() for _ in range(n)]


def draw(theme, seed=1):
    rnd = random.Random(seed)
    im = Image.new('P', (W, H), 0)
    d = ImageDraw.Draw(im)
    px = im.load()
    if theme == 'wood':
        # frame: charred beams, nails at the corners
        d.rectangle((0, 0, W - 1, H - 1), fill=6)
        for y in range(H):
            for x in range(W):
                if 8 <= x < 88 and 8 <= y < 32: continue
                g = math.sin(x * 0.35 + y * 0.9) + rnd.random() * 0.8
                px[x, y] = 5 if g > 1.1 else (7 if g < -0.6 else 6)
        d.rectangle((0, 0, W - 1, H - 1), outline=15)
        d.rectangle((7, 7, 88, 32), outline=15)
        for cx, cy in ((3, 3), (W - 4, 3), (3, H - 4), (W - 4, H - 4)):
            d.rectangle((cx - 1, cy - 1, cx + 1, cy + 1), fill=10); px[cx, cy] = 12
        # plate: three boards with grain; embers glow in the seams
        for b, (y0, base) in enumerate(((8, 8), (16, 7), (24, 8))):
            for y in range(y0, y0 + 8):
                for x in range(8, 88):
                    g = math.sin(x * 0.18 + b * 2 + math.sin(y * 1.7 + x * 0.05) * 1.4) + rnd.random() * 0.5
                    px[x, y] = base + (1 if g > 1.0 else 0) - (1 if g < -0.9 else 0)
            for x in range(8, 88):
                px[x, y0] = 6 if b else px[x, y0]
            if b:
                for x in range(8, 88):
                    if rnd.random() < 0.22:
                        px[x, y0] = 12 if rnd.random() < 0.6 else 13
                        if rnd.random() < 0.3: px[x, y0 - 1] = 11
        for k in range(10):  # knots
            x, y = rnd.randrange(12, 84), rnd.randrange(10, 30)
            px[x, y] = 5; px[x + 1, y] = 6
    elif theme == 'marble':
        d.rectangle((0, 0, W - 1, H - 1), fill=12)
        for y in range(H):
            for x in range(W):
                if 8 <= x < 88 and 8 <= y < 32: continue
                px[x, y] = 13 if (y < 3 or (y > 3 and (x + y) % 9 == 0)) else 12
        d.rectangle((0, 0, W - 1, H - 1), outline=15)
        d.line((1, H - 2, W - 2, H - 2), fill=11); d.line((W - 2, 1, W - 2, H - 2), fill=11)
        d.rectangle((7, 7, 88, 32), outline=5)
        d.rectangle((6, 6, 89, 33), outline=10)
        for cx, cy in ((3, 3), (W - 4, 3), (3, H - 4), (W - 4, H - 4)):
            px[cx, cy] = 11; px[cx + 1, cy + 1] = 14
        # glass plate: teal, darker at the bottom, a light streak and the sun-over-waves mark
        for y in range(8, 32):
            for x in range(8, 88):
                t = (y - 8) / 24
                px[x, y] = 8 if t < 0.35 else (7 if t < 0.75 else 6)
        d.line((10, 9, 86, 9), fill=9)
        for x in range(14, 40, 1):
            y = 12 + (x - 14) // 6
            if 8 <= y < 32: px[x, y] = 9
        cx, cy = 80, 20
        d.pieslice((cx - 5, cy - 4, cx + 5, cy + 6), 180, 360, fill=10)
        for k, yy in enumerate((cy + 2, cy + 4)):
            for x in range(cx - 6, cx + 7):
                px[x, yy + (1 if (x + k) % 4 < 2 else 0)] = 9
    elif theme == 'stone':
        for y in range(H):
            for x in range(W):
                n = math.sin(x * 0.4 + math.sin(y * 0.5) * 2) + math.sin(y * 0.7 + x * 0.13) + rnd.random() * 1.2
                inner = 8 <= x < 88 and 8 <= y < 32
                v = 7 + int(n) if inner else 6 + int(n * 0.8)
                px[x, y] = max(5, min(10 if not inner else 9, v))
        # rough outer silhouette
        for x in range(W):
            for y in range(rnd.randrange(0, 2)): px[x, y] = 0
            for y in range(H - rnd.randrange(0, 2), H): px[x, y] = 0
        d.rectangle((7, 7, 88, 32), outline=15)
        # ember cracks across the plate
        for c in range(4):
            x, y = rnd.randrange(10, 86), rnd.choice((8, 31))
            dy = 1 if y == 8 else -1
            for k in range(rnd.randrange(8, 16)):
                if not (8 <= x < 88 and 8 <= y < 32): break
                px[x, y] = 12 if k % 3 else 13
                if rnd.random() < 0.5: px[min(87, x + 1), y] = 11
                y += dy; x += rnd.choice((-1, 0, 1))
    elif theme == 'brick':
        # lintel frame of pale stone
        for y in range(H):
            for x in range(W):
                if 8 <= x < 88 and 8 <= y < 32: continue
                px[x, y] = 11 + (1 if rnd.random() < 0.3 else 0) - (1 if (x % 16 == 0) else 0)
        d.rectangle((0, 0, W - 1, H - 1), outline=15)
        d.line((1, 1, W - 2, 1), fill=13)
        d.rectangle((7, 7, 88, 32), outline=15)
        # bricks, soot heavier at the top
        for y in range(8, 32):
            row = (y - 8) // 6
            off = 0 if row % 2 == 0 else 8
            for x in range(8, 88):
                if (y - 8) % 6 == 5 or (x + off) % 16 == 15:
                    px[x, y] = 10
                    continue
                soot = (32 - y) / 24
                v = 8 + (1 if rnd.random() < 0.25 else 0) - (1 if rnd.random() < soot * 0.9 else 0) - (1 if rnd.random() < soot * 0.5 else 0)
                px[x, y] = max(5, v)
        for k in range(6):  # a glowing crack in the mortar
            x = rnd.randrange(12, 84); y = 8 + 6 * rnd.randrange(0, 4) + 5
            if y < 32:
                for i in range(3): px[min(87, x + i), y] = 14
    else:  # underwater
        for y in range(H):
            for x in range(W):
                inner = 8 <= x < 88 and 8 <= y < 32
                t = y / H
                base = (8 if t < 0.3 else 7 if t < 0.7 else 6) if inner else 11 + (1 if math.sin(x * 0.6 + y) > 0.5 else 0)
                px[x, y] = base
        d.rectangle((0, 0, W - 1, H - 1), outline=15)
        d.rectangle((7, 7, 88, 32), outline=15)
        for k in range(14):
            x, y = rnd.randrange(10, 86), rnd.randrange(10, 30)
            px[x, y] = 13 if rnd.random() < 0.5 else 14
    return im


def put_palette(im, cols):
    flat = []
    for c in cols: flat += list(c)
    im.putpalette(flat)   # 16 entries: the .gbapal is made from the PNG's palette


def split(im):
    """-> (plate 80x24, outline sheet 80x24 in the 30-tile order)"""
    plate = im.crop((8, 8, 88, 32))
    order = [(i, 0) for i in range(12)] + [(0, 1), (11, 1), (0, 2), (11, 2), (0, 3), (11, 3)] + [(i, 4) for i in range(12)]
    sheet = Image.new('P', (80, 24), 0)
    for k, (tx, ty) in enumerate(order):
        sheet.paste(im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8)), ((k % 10) * 8, (k // 10) * 8))
    return plate, sheet


def write_c():
    p = 'src/map_name_popup.c'
    s = open(p).read()
    s = re.sub(r'\n    // >>> ashen popups.*?// <<< ashen popups\n', '\n', s, flags=re.S)
    lines = ['    // >>> ashen popups (tools/ashen/gen_map_popups.py)']
    for theme, secs in SECTIONS.items():
        for sec in secs:
            lines.append('    [MAPSEC_%s - KANTO_MAPSEC_COUNT] = %s,' % (sec, ENUM[theme]))
    lines.append('    // <<< ashen popups')
    anchor = '    [MAPSEC_TRAINER_HILL - KANTO_MAPSEC_COUNT] = MAPPOPUP_THEME_MARBLE,\n'
    assert anchor in s
    s = s.replace(anchor, anchor + '\n'.join(lines) + '\n', 1)
    open(p, 'w').write(s)


def write_jasc(path, cols):
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))


def main(preview=None):
    ims = {}
    for i, theme in enumerate(['wood', 'marble', 'stone', 'brick', 'underwater', 'stone2']):
        im = draw(theme, seed=i + 3)
        put_palette(im, THEMES[theme])
        ims[theme] = im
    if preview:
        from PIL import ImageFont
        sheet = Image.new('RGB', (W * 3 + 40, H * 2 + 30), (60, 50, 46))
        for k, theme in enumerate(['wood', 'marble', 'stone', 'brick', 'underwater']):
            rgb = ims[theme].convert('RGBA')
            bg = Image.new('RGBA', rgb.size, (120, 140, 110, 255)); bg.alpha_composite(rgb)
            dd = ImageDraw.Draw(bg)
            dd.text((21, 13), theme.upper(), fill=THEMES[theme][3]); dd.text((20, 12), theme.upper(), fill=(255, 255, 255))
            sheet.paste(bg.convert('RGB'), ((k % 3) * (W + 10) + 5, (k // 3) * (H + 10) + 5))
        sheet.resize((sheet.width * 3, sheet.height * 3), Image.NEAREST).save(preview)
        return
    for theme, im in ims.items():
        plate, sheet = split(im)
        put_palette(plate, THEMES[theme]); put_palette(sheet, THEMES[theme])
        plate.save(D + theme + '.png'); sheet.save(D + theme + '_outline.png')
    write_jasc(D + 'underwater.pal', THEMES['underwater'])
    write_c()
    print('map popups written')


if __name__ == '__main__':
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--preview' else None)
