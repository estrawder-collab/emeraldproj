#!/usr/bin/env python3
"""Ashen Requiem: bag icons for our own items (re-runnable, run from the repo root).

The field tools, MON TOOLS and the radioactive items used to borrow vanilla icons (a Rusted Sword for the Machete, a
Light Ball for the Storm Lantern...). Each icon here is drawn on a 24x24 canvas from filled shapes in materials; every
material is shaded the way Gen 3 item icons are (light where the pixel above-left is outside the material, dark where
the pixel below-right is), then outlined with the material's darkest colour, then a few hand-placed highlights. The
radioactive items share one picture per kind and change colour by tier (Dim / Glowing / Molten).

Writes graphics/items/icons/ashen_<name>.png + graphics/items/icon_palettes/ashen_<name>.pal, declares
gItemIcon_Ashen<Name> / gItemIconPalette_Ashen<Name> in src/data/graphics/items.h and points the items at them in
src/data/items.h. `--preview out.png` draws a sheet only.
"""
import re, sys
from PIL import Image, ImageDraw

ICONS = 'graphics/items/icons/ashen_%s.png'
PALS = 'graphics/items/icon_palettes/ashen_%s.pal'


class Icon:
    def __init__(self):
        self.mat = Image.new('L', (24, 24), 0)
        self.d = ImageDraw.Draw(self.mat)
        self.ramps = {}          # material id -> (light, mid, dark, outline)
        self.marks = []          # (x, y, rgb) after shading

    def material(self, mid, light, mid_c, dark, outline=None):
        self.ramps[mid] = (light, mid_c, dark, outline or tuple(max(0, int(c * 0.45)) for c in dark))

    def poly(self, pts, m): self.d.polygon(pts, fill=m)
    def rect(self, x0, y0, x1, y1, m): self.d.rectangle([x0, y0, x1, y1], fill=m)
    def ellipse(self, x0, y0, x1, y1, m): self.d.ellipse([x0, y0, x1, y1], fill=m)
    def line(self, pts, m, w=1): self.d.line(pts, fill=m, width=w)
    def px(self, x, y, rgb): self.marks.append((x, y, rgb))

    def render(self):
        m = self.mat.load()
        out = Image.new('RGBA', (24, 24), (0, 0, 0, 0))
        o = out.load()
        for y in range(24):
            for x in range(24):
                v = m[x, y]
                if not v: continue
                light, mid, dark, _ = self.ramps[v]
                ul = m[x - 1, y - 1] if x and y else 0
                up = m[x, y - 1] if y else 0
                lf = m[x - 1, y] if x else 0
                dr = m[x + 1, y + 1] if x < 23 and y < 23 else 0
                dn = m[x, y + 1] if y < 23 else 0
                rt = m[x + 1, y] if x < 23 else 0
                if dn != v or rt != v or dr != v: c = dark
                elif up != v or lf != v or ul != v: c = light
                else: c = mid
                o[x, y] = c + (255,)
        # outline: empty cells touching a material take that material's outline colour
        for y in range(24):
            for x in range(24):
                if m[x, y]: continue
                for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < 24 and 0 <= yy < 24 and m[xx, yy]:
                        o[x, y] = self.ramps[m[xx, yy]][3] + (255,); break
        for x, y, c in self.marks:
            o[x, y] = c + (255,)
        return out


STEEL = ((232, 236, 240), (168, 176, 188), (104, 112, 128))
RUST = ((220, 150, 96), (168, 96, 56), (110, 58, 34))
WOOD = ((214, 168, 108), (164, 116, 66), (108, 72, 40))
LEATHER = ((206, 150, 96), (156, 100, 58), (100, 60, 34))
ROPE = ((236, 214, 160), (196, 166, 108), (136, 108, 64))
GLASS = ((250, 236, 170), (246, 196, 92), (214, 130, 44))
DARK = ((110, 112, 122), (70, 72, 82), (40, 42, 50))
TEAL = ((128, 222, 210), (60, 168, 160), (28, 104, 104))
RED = ((246, 120, 96), (204, 64, 52), (130, 32, 28))
WHITE = ((250, 250, 250), (214, 218, 226), (160, 166, 180))
TIERS = {  # dim green / glowing yellow-green / molten orange
    'dim': ((180, 232, 150), (110, 184, 96), (58, 120, 60)),
    'glowing': ((240, 255, 150), (190, 236, 70), (110, 168, 30)),
    'molten': ((255, 220, 120), (250, 136, 48), (190, 60, 28)),
}


def machete():
    i = Icon(); i.material(1, *STEEL); i.material(2, *LEATHER); i.material(3, *RUST)
    i.poly([(6, 15), (19, 2), (22, 2), (22, 5), (11, 18)], 1)          # broad blade
    i.poly([(18, 5), (21, 3), (21, 4), (19, 6)], 3)                     # a rust patch near the tip
    i.poly([(4, 17), (6, 15), (9, 18), (7, 20)], 3)                     # guard
    i.line([(2, 22), (6, 18)], 2, 3)                                    # grip
    i.px(16, 6, (255, 255, 255)); i.px(15, 7, (255, 255, 255)); i.px(3, 21, (230, 180, 120))
    return i


def sledgehammer():
    i = Icon(); i.material(1, *DARK); i.material(2, *WOOD)
    i.line([(5, 20), (15, 8)], 2, 3)                                    # handle
    i.poly([(14, 0), (22, 8), (18, 12), (10, 4)], 1)                    # iron head across the handle
    i.px(13, 3, (170, 174, 186)); i.px(14, 4, (170, 174, 186)); i.px(15, 5, (150, 154, 166))
    return i


def haul_gloves():
    i = Icon(); i.material(1, *LEATHER); i.material(2, *ROPE)
    i.rect(6, 7, 15, 17, 1)                                             # palm
    for x in (6, 9, 12):
        i.rect(x, 2, x + 2, 8, 1)                                       # fingers
    i.poly([(15, 10), (19, 7), (20, 9), (16, 13)], 1)                   # thumb
    i.rect(5, 17, 16, 21, 2)                                            # cuff
    i.px(8, 4, (236, 190, 140)); i.px(11, 4, (236, 190, 140)); i.px(7, 9, (236, 190, 140))
    return i


def raft():
    i = Icon(); i.material(1, *WOOD); i.material(2, *ROPE)
    for k in range(4):                                                  # four logs, seen from above at an angle
        y = 5 + k * 4
        i.poly([(2 + k, y + 3), (17 + k, y - 2), (19 + k, y), (4 + k, y + 5)], 1)
    i.line([(7, 4), (10, 19)], 2, 1); i.line([(14, 2), (17, 17)], 2, 1)  # lashings
    return i


def mon_tools():
    i = Icon(); i.material(1, *RED); i.material(2, *STEEL); i.material(3, *DARK)
    i.rect(3, 9, 20, 20, 1)                                             # case
    i.rect(3, 9, 20, 11, 3)                                             # lid seam
    i.poly([(8, 9), (8, 5), (15, 5), (15, 9), (13, 9), (13, 7), (10, 7), (10, 9)], 3)  # handle
    i.rect(10, 13, 13, 15, 2)                                           # clasp
    i.px(5, 13, (255, 170, 150)); i.px(5, 14, (255, 170, 150))
    return i


def grapple_winch():
    i = Icon(); i.material(1, *STEEL); i.material(2, *ROPE); i.material(3, *DARK)
    i.ellipse(2, 11, 13, 22, 2); i.ellipse(5, 14, 10, 19, 3)            # coil of rope on its drum
    i.line([(11, 12), (15, 7)], 2, 1)                                   # shank
    i.line([(15, 7), (15, 2)], 1, 2)
    i.line([(15, 7), (20, 4), (21, 6)], 1, 2); i.line([(15, 7), (10, 4), (9, 6)], 1, 2)  # flukes
    i.line([(15, 8), (19, 11), (20, 9)], 1, 2)
    return i


def rebreather():
    i = Icon(); i.material(1, *DARK); i.material(2, *((190, 236, 250), (120, 196, 230), (70, 140, 190))); i.material(3, *TEAL)
    i.ellipse(2, 5, 21, 15, 1)                                          # mask frame
    i.ellipse(4, 7, 11, 13, 2); i.ellipse(12, 7, 19, 13, 2)             # two lenses
    i.line([(18, 15), (20, 19), (14, 21), (8, 21)], 3, 2)               # breathing hose
    i.rect(6, 19, 9, 22, 1)                                             # canister cap
    i.px(5, 8, (255, 255, 255)); i.px(13, 8, (255, 255, 255))
    return i


def storm_lantern():
    i = Icon(); i.material(1, *DARK); i.material(2, *GLASS); i.material(3, *((255, 250, 220), (255, 230, 150), (240, 180, 80)))
    i.line([(8, 5), (8, 2), (15, 2), (15, 5)], 1, 1)                    # handle
    i.rect(7, 5, 16, 7, 1)                                              # cap
    i.ellipse(6, 7, 17, 19, 2)                                          # glass globe, lit
    i.ellipse(10, 11, 13, 16, 3)                                        # flame
    i.line([(7, 13), (16, 13)], 1, 1); i.line([(11, 7), (11, 19)], 1, 1)  # guard wires
    i.rect(6, 19, 17, 21, 1)                                            # base
    return i


def core_shard(t):
    i = Icon(); i.material(1, *TIERS[t]); i.material(2, *DARK)
    i.poly([(11, 2), (16, 8), (14, 20), (8, 20), (6, 9)], 1)            # crystal
    i.poly([(16, 9), (20, 13), (17, 20), (14, 20)], 1)                  # second, smaller crystal
    i.rect(5, 20, 19, 22, 2)                                            # slag it grew out of
    i.px(10, 5, (255, 255, 255)); i.px(9, 7, (255, 255, 255)); i.px(17, 12, (255, 255, 255))
    return i


def rad_stim(t):
    i = Icon(); i.material(1, *WHITE); i.material(2, *TIERS[t]); i.material(3, *DARK)
    i.poly([(4, 16), (14, 6), (18, 10), (8, 20)], 1)                    # injector body
    i.poly([(7, 15), (13, 9), (15, 11), (9, 17)], 2)                    # the dose window
    i.poly([(14, 6), (17, 3), (21, 7), (18, 10)], 3)                    # plunger cap
    i.line([(5, 19), (2, 22)], 3, 1)                                    # needle
    i.px(10, 12, (255, 255, 255))
    return i


def rad_tonic(t):
    i = Icon(); i.material(1, *((236, 240, 236), (190, 200, 196), (130, 140, 140))); i.material(2, *TIERS[t]); i.material(3, *DARK)
    i.rect(10, 2, 13, 5, 3)                                             # stopper
    i.rect(9, 5, 14, 8, 1)                                              # neck
    i.ellipse(4, 7, 19, 22, 1)                                          # flask
    i.ellipse(5, 12, 18, 21, 2)                                         # tonic inside
    i.rect(9, 14, 14, 17, 3)                                            # hazard label
    i.px(11, 15, (250, 220, 60)); i.px(12, 15, (250, 220, 60)); i.px(11, 16, (250, 220, 60)); i.px(12, 16, (250, 220, 60))
    i.px(6, 10, (255, 255, 255)); i.px(7, 9, (255, 255, 255))
    return i


def ash_candy(t):
    i = Icon(); i.material(1, *((200, 196, 192), (146, 142, 140), (92, 88, 88))); i.material(2, *TIERS[t])
    i.ellipse(7, 7, 16, 16, 1)                                          # the candy, grey with ash
    i.poly([(7, 11), (2, 6), (2, 15)], 2); i.poly([(16, 12), (21, 8), (21, 17)], 2)  # twisted wrapper ends, glowing
    i.ellipse(10, 10, 13, 13, 2)                                        # glowing core
    i.px(9, 9, (240, 240, 236)); i.px(10, 8, (240, 240, 236))
    return i


def field_journal():
    i = Icon(); i.material(1, *LEATHER); i.material(2, *WHITE); i.material(3, *RED)
    i.rect(5, 3, 18, 21, 1)                                             # cover
    i.rect(17, 4, 19, 20, 2)                                            # page edges
    i.rect(7, 3, 8, 21, 3)                                              # spine band
    i.line([(13, 3), (13, 12)], 3, 1)                                   # ribbon
    i.px(10, 7, (236, 190, 140)); i.px(11, 7, (236, 190, 140)); i.px(10, 9, (236, 190, 140))
    return i


def signal_flare():
    i = Icon(); i.material(1, *RED); i.material(2, *DARK); i.material(3, *GLASS)
    i.poly([(5, 17), (14, 8), (17, 11), (8, 20)], 1)                   # flare tube, held at an angle
    i.poly([(4, 19), (6, 17), (9, 20), (7, 22)], 2)                    # grip cap
    i.poly([(14, 8), (16, 6), (19, 9), (17, 11)], 2)                   # nozzle
    i.ellipse(16, 2, 21, 7, 3)                                          # the spark
    i.px(18, 4, (255, 255, 240)); i.px(21, 2, (255, 214, 120)); i.px(15, 2, (255, 214, 120)); i.px(21, 7, (246, 150, 70))
    i.line([(8, 15), (11, 18)], 2, 1)                                   # band
    return i


def scrap_bike():
    i = Icon(); i.material(1, *DARK); i.material(2, *RUST); i.material(3, *STEEL)
    i.ellipse(1, 11, 10, 20, 1); i.ellipse(3, 13, 8, 18, 0)             # back wheel (tyre)
    i.ellipse(13, 11, 22, 20, 1); i.ellipse(15, 13, 20, 18, 0)          # front wheel
    i.line([(5, 15), (11, 9), (17, 15), (11, 15), (5, 15)], 2, 2)     # rusty frame
    i.line([(11, 9), (9, 6)], 2, 2); i.rect(7, 5, 11, 6, 1)            # seat post + seat
    i.line([(17, 15), (16, 6)], 3, 1); i.line([(14, 5), (19, 5)], 3, 2)  # fork + handlebar
    return i


def pirate_radio():
    i = Icon(); i.material(1, *LEATHER); i.material(2, *DARK); i.material(3, *STEEL); i.material(4, *RUST)
    i.rect(3, 9, 20, 20, 1)                                             # wooden cabinet
    i.rect(5, 11, 12, 18, 2)                                            # speaker cloth
    i.ellipse(14, 11, 18, 15, 4)                                        # tuning dial
    i.rect(14, 17, 18, 18, 3)                                           # knobs
    i.line([(17, 9), (21, 2)], 3, 1)                                    # bent aerial
    i.px(21, 1, (255, 214, 120))                                        # signal spark
    for y in (12, 14, 16):
        i.line([(6, y), (11, y)], 1, 1)                                 # grille slats
    return i


def miners_line():
    i = Icon(); i.material(1, *ROPE); i.material(2, *DARK); i.material(3, *STEEL); i.material(4, *RUST)
    i.ellipse(1, 7, 16, 22, 1)                                          # coiled rope
    i.ellipse(5, 11, 12, 18, 2)                                         # hole of the coil
    i.line([(14, 18), (18, 21), (22, 21)], 1, 2)                        # loose end
    i.ellipse(14, 1, 21, 10, 3); i.ellipse(16, 3, 19, 8, 2)             # steel ring (carabiner)
    i.line([(13, 9), (15, 7)], 1, 2)                                    # rope tied to the ring
    i.rect(20, 18, 22, 22, 4)                                           # rusted tag on the end
    for x, y in ((3, 10), (2, 14), (4, 19), (9, 8)):
        i.px(x, y, ROPE[0])                                             # rope twists catch the light
    return i


BRASS = ((250, 222, 140), (210, 168, 80), (148, 108, 42))
SMOKE = ((236, 232, 226), (196, 192, 186), (150, 146, 140))


def repel_censer():
    i = Icon(); i.material(1, *BRASS); i.material(2, *DARK); i.material(3, *SMOKE)
    i.line([(11, 1), (11, 6)], 2, 1)                                    # chain
    i.ellipse(9, 5, 13, 8, 1)                                           # lid knob
    i.poly([(5, 9), (17, 9), (15, 6), (7, 6)], 1)                       # domed lid
    i.ellipse(4, 9, 18, 19, 1)                                          # bowl
    for x in (7, 10, 13, 16):
        i.rect(x - 1, 12, x, 13, 2)                                     # vent holes
    i.rect(8, 19, 14, 21, 1)                                            # foot
    i.ellipse(17, 3, 21, 7, 3); i.ellipse(19, 0, 23, 4, 3)              # smoke curling off
    i.px(7, 11, (255, 246, 210)); i.px(8, 10, (255, 246, 210))          # shine
    for x in (6, 9, 12, 15):
        i.px(x, 13, (255, 120, 40))                                     # embers glowing inside
    return i


def press_camera():
    i = Icon(); i.material(1, *DARK); i.material(2, *STEEL); i.material(3, *LEATHER)
    i.rect(3, 9, 20, 20, 1)                                             # camera body
    i.rect(3, 9, 6, 20, 3)                                              # leather grip
    i.ellipse(9, 10, 18, 19, 2); i.ellipse(11, 12, 16, 17, 1)           # lens barrel and glass
    i.rect(14, 5, 17, 8, 2)                                             # flash stem
    i.ellipse(12, 0, 21, 6, 2)                                          # flash reflector
    i.px(12, 13, (200, 230, 255)); i.px(13, 13, (200, 230, 255))        # glint on the glass
    i.px(16, 2, (255, 250, 220))                                        # bulb
    return i


def box_link():
    i = Icon(); i.material(1, *DARK); i.material(2, *TEAL); i.material(3, *STEEL)
    i.rect(6, 4, 17, 21, 1)                                             # handset body
    i.rect(8, 6, 15, 12, 2)                                             # teal screen
    for y in (14, 17):
        for x in (8, 11, 14):
            i.rect(x, y, x + 1, y + 1, 3)                               # keys
    i.line([(15, 4), (19, 0)], 3, 1)                                    # aerial
    i.px(9, 7, (220, 255, 250)); i.px(10, 7, (220, 255, 250))           # screen glint
    for x in (9, 11, 13):
        i.px(x, 10, (255, 150, 60))                                     # box icons on the screen
    return i


ITEMS = {  # item constant -> (icon key, builder)
    'MACHETE': ('machete', machete), 'SLEDGEHAMMER': ('sledgehammer', sledgehammer), 'HAUL_GLOVES': ('haul_gloves', haul_gloves),
    'RAFT': ('raft', raft), 'MON_TOOLS': ('mon_tools', mon_tools), 'GRAPPLE_WINCH': ('grapple_winch', grapple_winch),
    'REBREATHER': ('rebreather', rebreather), 'STORM_LANTERN': ('storm_lantern', storm_lantern),
    'FIELD_JOURNAL': ('field_journal', field_journal), 'SIGNAL_FLARE': ('signal_flare', signal_flare),
    'MACH_BIKE': ('scrap_bike', scrap_bike), 'PIRATE_RADIO': ('pirate_radio', pirate_radio),
    'MINERS_LINE': ('miners_line', miners_line), 'REPEL_CENSER': ('repel_censer', repel_censer),
    'PRESS_CAMERA': ('press_camera', press_camera), 'BOX_LINK': ('box_link', box_link),
}
for t in ('dim', 'glowing', 'molten'):
    T = t.upper()
    ITEMS[T + '_CORE_SHARD'] = (t + '_core_shard', lambda t=t: core_shard(t))
    ITEMS[T + '_RAD_STIM'] = (t + '_rad_stim', lambda t=t: rad_stim(t))
    ITEMS[T + '_RAD_TONIC'] = (t + '_rad_tonic', lambda t=t: rad_tonic(t))
    ITEMS[T + '_ASH_CANDY'] = (t + '_ash_candy', lambda t=t: ash_candy(t))


def to_indexed(img):
    cols = []
    for y in range(24):
        for x in range(24):
            r, g, b, a = img.getpixel((x, y))
            if a and (r, g, b) not in cols: cols.append((r, g, b))
    assert len(cols) <= 15, len(cols)
    pal = [(115, 197, 164)] + cols + [(0, 0, 0)] * (15 - len(cols))
    out = Image.new('P', (24, 24), 0)
    for y in range(24):
        for x in range(24):
            r, g, b, a = img.getpixel((x, y))
            if a: out.putpixel((x, y), 1 + cols.index((r, g, b)))
    flat = []
    for c in pal: flat += list(c)
    out.putpalette(flat + [0] * (768 - 48))
    return out, pal


def camel(k): return ''.join(w.capitalize() for w in k.split('_'))


def write():
    decl = ''
    s = open('src/data/graphics/items.h').read()
    for const, (key, fn) in ITEMS.items():
        im, pal = to_indexed(fn().render())
        im.save(ICONS % key)
        open(PALS % key, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in pal))
        if 'gItemIcon_Ashen%s[]' % camel(key) not in s:
            decl += ('const u32 gItemIcon_Ashen%s[] = INCGFX_U32("graphics/items/icons/ashen_%s.png", ".4bpp.smol");\n'
                     'const u16 gItemIconPalette_Ashen%s[] = INCGFX_U16("graphics/items/icon_palettes/ashen_%s.pal", ".gbapal");\n'
                     % (camel(key), key, camel(key), key))
    if decl:
        s = s.rstrip('\n') + '\n\n// Ashen Requiem: our own item icons (tools/ashen/gen_item_icons.py)\n' + decl
        open('src/data/graphics/items.h', 'w').write(s)
    p = 'include/graphics.h'; s = open(p).read()
    ext = ''.join('extern const u32 gItemIcon_Ashen%s[];\nextern const u16 gItemIconPalette_Ashen%s[];\n' % (camel(k), camel(k))
                  for k, _ in ITEMS.values() if 'gItemIcon_Ashen%s[]' % camel(k) not in s)
    if ext:
        a = 'extern const u32 gItemIcon_RareCandy[];\n'
        assert s.count(a) == 1
        s = s.replace(a, a + '// Ashen Requiem (tools/ashen/gen_item_icons.py)\n' + ext)
        open(p, 'w').write(s)
    p = 'src/data/items.h'; s = open(p).read()
    for const, (key, fn) in ITEMS.items():
        a = s.index('    [ITEM_%s] =' % const); b = s.index('\n    },', a)
        blk = s[a:b]
        blk = re.sub(r'\.iconPic = \w+,', '.iconPic = gItemIcon_Ashen%s,' % camel(key), blk)
        blk = re.sub(r'\.iconPalette = \w+,', '.iconPalette = gItemIconPalette_Ashen%s,' % camel(key), blk)
        s = s[:a] + blk + s[b:]
    open(p, 'w').write(s)
    print('icons:', len(ITEMS))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        keys = list(ITEMS); cols = 10
        sheet = Image.new('RGB', (cols * 104, ((len(keys) + cols - 1) // cols) * 104), (230, 226, 216))
        for n, k in enumerate(keys):
            im = ITEMS[k][1]().render()
            bg = Image.new('RGBA', (24, 24), (230, 226, 216, 255)); bg.alpha_composite(im)
            sheet.paste(bg.convert('RGB').resize((96, 96), Image.NEAREST), ((n % cols) * 104, (n // cols) * 104))
        sheet.save(sys.argv[2])
    else:
        write()
