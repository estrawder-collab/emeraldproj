#!/usr/bin/env python3
"""Ashen Requiem: the main cast's battle pictures in Gen 3 style (re-runnable, run from the repo root).

Each portrait starts from a different Gen 3 trainer picture than the one the character used to borrow (so the drawing
style, shading and outlines are the game's own), gets the character's colours by palette index, and has hand-placed pixel
edits for what makes it theirs:
  WREN    Picnicker body: rust-orange work jacket and cap, auburn hair and boots, welding goggles on the cap band.
  CORIN   Pokemon Ranger (M) body: ash-grey jacket and cap over a red shirt, charcoal trousers.
  ILSE    Agatha (FRLG) body: ink-navy dress, grey hair, an ink-stained apron, a storm lantern on her stick.
  MARA    Cooltrainer (F) body: platinum hair, Halcyon white and teal.
  MAELIS  Channeler body: ash-grey robe, ember sash and eyes, black hair.
  AUREL   Rich Boy body: charcoal suit, silver hair, white collar, teal tie, gold pin.
Writes graphics/trainers/front_pics/ashen_<name>.png (TRAINER_PIC_ASHEN_<NAME>). `--preview out.png` writes a 4x sheet.
"""
import sys
from PIL import Image

SRC = 'graphics/trainers/front_pics/%s.png'
PIC_REV = '716f1639'


def vanilla_pic(base):
    import io, subprocess
    data = subprocess.run(['git', 'show', '%s:%s' % (PIC_REV, SRC % base)], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(data))
OUT = 'graphics/trainers/front_pics/ashen_%s.png'
DARK = 15

CAST = {
    'wren': ('picnicker', {
        5: (242, 152, 84), 6: (204, 98, 46), 8: (122, 54, 26), 9: (92, 38, 22), 10: (200, 104, 58), 11: (148, 64, 34),
        12: (250, 206, 72), 13: (196, 140, 44), 7: (226, 196, 170)}),
    'corin': ('pokemon_ranger_m', {
        11: (198, 198, 204), 12: (146, 146, 156), 13: (90, 90, 102), 10: (226, 72, 56), 8: (176, 40, 38),
        6: (92, 92, 104), 7: (60, 60, 70), 4: (110, 80, 58), 5: (66, 44, 32)}),
    'ilse': ('elite_four_agatha_frlg', {
        5: (34, 42, 78), 6: (58, 72, 120), 7: (98, 118, 170), 10: (168, 168, 178), 11: (214, 214, 222),
        13: (196, 190, 178), 14: (236, 232, 220), 12: (150, 140, 130), 0: (208, 216, 236)}),
    'mara': ('cooltrainer_f', {
        9: (236, 232, 214), 10: (200, 192, 162), 11: (124, 118, 96), 5: (244, 250, 248), 6: (112, 200, 194),
        8: (40, 104, 106), 12: (232, 240, 238), 13: (90, 170, 166), 7: (240, 200, 90)}),
    'maelis': ('channeler_frlg', {
        7: (216, 208, 202), 10: (174, 166, 160), 8: (122, 114, 110), 9: (52, 48, 52), 5: (62, 58, 68),
        6: (30, 26, 34), 14: (244, 240, 236), 11: (236, 124, 58), 12: (180, 66, 32), 13: (98, 30, 18)}),
    'aurel': ('rich_boy', {
        5: (112, 112, 124), 6: (76, 76, 88), 7: (48, 48, 58), 8: (28, 28, 36), 10: (228, 228, 234),
        11: (176, 176, 190), 12: (64, 170, 164), 13: (30, 110, 110), 9: (244, 244, 240)}),
}

# hand edits: (x, y, palette index) after recolouring; 'box' fills a rectangle
def edits(name):
    e = []
    def px(x, y, i): e.append((x, y, i))
    def box(x0, y0, x1, y1, i):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): px(x, y, i)
    if name == 'wren':
        box(26, 14, 37, 14, DARK)                         # goggle strap across the cap band
        for gx in (27, 33):                               # two round lenses, amber glass
            box(gx, 12, gx + 3, 15, DARK)
            box(gx + 1, 13, gx + 2, 14, 12)
            px(gx + 1, 13, 14)
        px(31, 13, 13); px(32, 13, 13)                    # bridge
    if name == 'ilse':
        # a storm lantern on top of her stick: cap, lit glass, base
        box(19, 25, 23, 25, DARK); px(21, 24, DARK)
        box(18, 26, 24, 26, 8)
        box(18, 27, 24, 31, DARK)
        box(19, 27, 23, 30, 2)                            # warm lit glass
        box(20, 28, 22, 29, 1)
        px(21, 28, 14)
        px(35, 21, 3); px(36, 21, 3)                      # lips in skin tone, not the dress colour
        box(18, 32, 24, 32, 8)
        box(21, 33, 21, 34, 9)
    if name == 'maelis':
        px(31, 31, 13); px(32, 32, 13)                    # mouth stays dark under the ember recolour
    if name == 'aurel':
        # white collar in the open neck, teal tie, gold pin on the lapel
        for y, (a, b) in zip(range(26, 30), ((29, 34), (30, 33), (30, 33), (31, 32))):
            box(a, y, b, y, 9)
        box(31, 27, 32, 31, 12); box(31, 31, 32, 32, 13); px(31, 33, 13)
        px(27, 30, 10); px(27, 31, 11)
    return e


def build(name):
    base, cmap = CAST[name]
    im = vanilla_pic(base)          # the vanilla picture: gen_trainer_pics.py recolours the files in place
    assert im.mode == 'P'
    pal = im.getpalette()[:48]
    cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
    for i, c in cmap.items():
        cols[i] = c
    out = im.copy()
    o = out.load()
    for x, y, i in edits(name):
        o[x, y] = i
    flat = []
    for c in cols: flat += list(c)
    out.putpalette(flat + [0] * (768 - 48))
    return out


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        sheet = Image.new('RGB', (len(CAST) * 264, 256), (200, 194, 180))
        for k, n in enumerate(CAST):
            im = build(n)
            rgb = im.convert('RGB'); p = im.load()
            bg = Image.new('RGB', (64, 64), (200, 194, 180))
            for y in range(64):
                for x in range(64):
                    if p[x, y]: bg.putpixel((x, y), rgb.getpixel((x, y)))
            sheet.paste(bg.resize((256, 256), Image.NEAREST), (k * 264, 0))
        sheet.save(sys.argv[2])
    else:
        for n in CAST:
            build(n).save(OUT % n)
        print('wrote', ', '.join(CAST))
