"""Ashen Requiem opening cinematic art. Run from repo root after gen_title.py.

Scene 1/2 sprites are rebuilt from the species' follower (overworld) sprites, left-facing frames 4-5, at native size:
  scene_2/torchic.png   -> GRAFAIAI  (runs beside the bike, then trips: frames 3-5 are rotated copies)
  scene_2/volbeat.png   -> CHANDELURE (floats beside the rider)
  scene_2/manectric.png -> TINKATON  (runs past; 32x32 frames sit at the bottom of the 64x64 cells)
  scene_2/flygon.png    -> HO-OH     (crosses the sky; top 64x64 = the bird, bottom half blank)
  scene_1/flygon.png    -> HO-OH's silhouette over the fields
The credits' bike scenes use the same sheets.

Scene 3 (the FLASH, src/intro.c Task_AshenFlash_*) reuses the title skyline (graphics/title_screen/rayquaza.png/.bin)
with two palettes made here, plus a caption layer:
  graphics/intro/ashen/core_night.pal  the city at 03:12, the CORE's stack glowing (colour 15 is animated)
  graphics/intro/ashen/core_ash.pal    the same city after the flash: grey, no lights
  graphics/intro/ashen/caption.png/.bin "CINDERHALL / EIGHT YEARS AGO" + "03:12" (BG1, palette 13)
"""
import os, struct, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, 'tools/ashen')
import gen_title as T

S2, S1, AD = 'graphics/intro/scene_2/', 'graphics/intro/scene_1/', 'graphics/intro/ashen/'
os.makedirs(AD, exist_ok=True)

def frames(species, n_expected=None):
    im = Image.open('graphics/pokemon/%s/overworld.png' % species)
    h = im.height; n = im.width // h
    return [im.crop((i * h, 0, (i + 1) * h, h)) for i in range(n)], im.getpalette()[:48]

def sheet(cells, w, h, pal, path):
    out = Image.new('P', (w, h * len(cells)), 0)
    for i, c in enumerate(cells):
        out.paste(c, (0, i * h))
    out.putpalette(pal + [0] * (48 - len(pal)))
    out.save(path)

def place(frame, w, h, dx=0, dy=0, bottom=True):
    cell = Image.new('P', (w, h), 0)
    x = (w - frame.width) // 2 + dx
    y = (h - frame.height if bottom else 0) + dy
    cell.paste(frame, (x, y))
    return cell

def rotated(frame, deg):
    """Rotate a 32x32 sprite frame about its feet; transparent index 0 fills the corners."""
    big = Image.new('P', (64, 64), 0); big.paste(frame, (16, 16))
    r = big.rotate(deg, resample=Image.NEAREST, center=(32, 46), fillcolor=0)
    bb = r.getbbox() or (16, 16, 48, 48)
    r = r.crop(bb)
    cell = Image.new('P', (32, 32), 0)
    cell.paste(r, ((32 - r.width) // 2, 32 - r.height))
    return cell

# ---- GRAFAIAI (Torchic's slot: walk 3 frames, trip 3 frames, 32x32)
f, pal = frames('grafaiai'); a, b = f[4], f[5]
cells = [place(a, 32, 32), place(b, 32, 32), place(a, 32, 32, dy=-1),
         rotated(a, 25), rotated(a, 60), rotated(a, 90)]
sheet(cells, 32, 32, pal, S2 + 'torchic.png')

# ---- CHANDELURE (Volbeat's slot: 2 frames, 32x32)
f, pal = frames('chandelure')
sheet([place(f[4], 32, 32), place(f[5], 32, 32, dy=-1)], 32, 32, pal, S2 + 'volbeat.png')

# ---- TINKATON (Manectric's slot: 4 running frames, 64x64)
f, pal = frames('tinkaton'); a, b = f[4], f[5]
sheet([place(a, 64, 64), place(b, 64, 64, dy=-2), place(a, 64, 64, dy=-1), place(b, 64, 64)], 64, 64, pal,
      S2 + 'manectric.png')

# ---- HO-OH in the sky (Flygon's slot: two 64x64 halves stacked; the bird fills the first, the second is blank)
f, pal = frames('ho_oh')
sheet([place(f[4], 64, 64, bottom=False), Image.new('P', (64, 64), 0)], 64, 64, pal, S2 + 'flygon.png')

# ---- HO-OH silhouette (scene 1, 64x32, one colour: palette index 1 of the vanilla file)
wings = f[0].crop(f[0].getbbox())
wings = wings.resize((64, max(8, round(wings.height * 64 / wings.width))), Image.NEAREST)
if wings.height > 32:
    wings = wings.resize((round(wings.width * 32 / wings.height), 32), Image.NEAREST)
sil = Image.new('P', (64, 32), 0)
sil.paste(wings.point(lambda v: 1 if v else 0), ((64 - wings.width) // 2, (32 - wings.height) // 2))
old = Image.open(S1 + 'flygon.png')
sil.putpalette(old.getpalette()[:48])
sil.save(S1 + 'flygon.png')

# ---- scene 3 palettes (same indices as the title skyline, palette 14 there; loaded into slot 14 here too)
g = T.gba
NIGHT = list(T.P14)
NIGHT[1], NIGHT[3], NIGHT[4], NIGHT[5], NIGHT[6], NIGHT[7], NIGHT[8] = [g(c) for c in [
    (8, 8, 22), (14, 12, 32), (22, 16, 42), (34, 20, 48), (52, 24, 48), (86, 32, 42), (132, 50, 36)]]
NIGHT[9], NIGHT[10], NIGHT[11], NIGHT[14] = [g(c) for c in [(30, 20, 34), (16, 10, 20), (8, 6, 10), (60, 30, 36)]]
NIGHT[2], NIGHT[12] = g((90, 80, 92)), g((60, 54, 64))
ASH = list(T.P14)
ASH[1], ASH[3], ASH[4], ASH[5], ASH[6], ASH[7], ASH[8] = [g(c) for c in [
    (70, 68, 70), (88, 86, 86), (106, 104, 102), (124, 120, 116), (140, 136, 130), (156, 150, 144), (172, 166, 158)]]
ASH[9], ASH[10], ASH[11], ASH[13], ASH[14], ASH[15] = [g(c) for c in [
    (84, 80, 80), (52, 50, 52), (34, 32, 34), (52, 50, 52), (70, 66, 66), (96, 92, 90)]]
ASH[2], ASH[12] = g((190, 186, 180)), g((150, 146, 140))
T.write_pal(AD + 'core_night.pal', NIGHT, 16)
T.write_pal(AD + 'core_ash.pal', ASH, 16)

# ---- caption (BG1, palette 13): top-left, two lines
CAP_PAL = [(0, 0, 0), (8, 6, 10), (220, 212, 198), (240, 160, 70)]
CH = 40   # caption strip height: text starts a tile down from the top edge
img = Image.new('P', (240, CH), 0)
mask = Image.new('L', (240, CH), 0); accent = Image.new('L', (240, CH), 0)
def lay(dst, x, y, text, size, gap=1):
    """Letter by letter (the font's own kerning leaves holes at this size)."""
    fnt = ImageFont.truetype(T.FONT, size); d = ImageDraw.Draw(dst)
    for ch in text:
        if ch == ' ': x += size // 3; continue
        bb = fnt.getbbox(ch)
        d.text((x - bb[0], y), ch, font=fnt, fill=255); x += bb[2] - bb[0] + gap
lay(mask, 6, 8, 'CINDERHALL, EIGHT YEARS AGO', 12, gap=0)   # 228 px wide
lay(accent, 6, 22, '03:12', 13)
m = mask.point(lambda v: 255 if v > 120 else 0); a = accent.point(lambda v: 255 if v > 120 else 0)
allm = Image.new('L', (240, CH), 0); allm.paste(255, mask=m); allm.paste(255, mask=a)
ring = allm.filter(ImageFilter.MaxFilter(3))
px = img.load(); M, A, R = m.load(), a.load(), ring.load()
for y in range(CH):
    for x in range(240):
        if M[x, y]: px[x, y] = 2
        elif A[x, y]: px[x, y] = 3
        elif R[x, y]: px[x, y] = 1
img.putpalette([v for c in CAP_PAL for v in T.gba(c)] + [0] * (48 - 12))
capsheet, capmap, n = T.tiles_and_map(img, pal_slot=13, max_tiles=128, blank_index=0)
capsheet.putpalette([v for c in CAP_PAL for v in T.gba(c)] + [0] * (48 - 12))
capsheet.save(AD + 'caption.png'); open(AD + 'caption.bin', 'wb').write(capmap)
T.write_pal(AD + 'caption.pal', [T.gba(c) for c in CAP_PAL], 16)
print('wrote intro sprites, scene 3 palettes, caption (%d tiles)' % n)
