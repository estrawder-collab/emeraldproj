#!/usr/bin/env python3
"""Ashen Requiem: new battle pictures for the main cast, drawn from scratch (re-runnable, run from the repo root).

Each portrait is built in a 64x64 grid out of MATERIALS (skin, hair, two cloths, accent), each a flat shape drawn with
polygons/ellipses in layer order. Then every material gets Gen-3-style shading from its shape (light where the pixel up or
up-left is outside it, dark where down or down-right is outside it), a dark outline goes round the figure and between
materials, and the face (eyes, brows, mouth) is placed by hand. 16 colours: 0 = transparent, 15 = outline.

Writes graphics/trainers/front_pics/ashen_<name>.png (the files gen_cast_sprites.py first made as recolours), so
TRAINER_PIC_ASHEN_<NAME> picks them up. `--preview out.png` writes a 4x sheet instead.
"""
import sys
from PIL import Image, ImageDraw

S = 64
BG, OUT = 0, 15
# material -> (light, mid, dark) palette indices
SLOTS = {'skin': (1, 2, 3), 'hair': (4, 5, 6), 'cloth': (7, 8, 9), 'cloth2': (10, 11, 12), 'accent': (13, 13, 13), 'white': (14, 14, 14)}
MAT_ID = {m: i + 1 for i, m in enumerate(SLOTS)}


class Pic:
    def __init__(self):
        self.m = Image.new('L', (S, S), 0)          # material ids
        self.d = ImageDraw.Draw(self.m)
        self.marks = []                              # (x, y, palette index) drawn last
        self.ink_img = Image.new('L', (S, S), 0)     # hand-drawn outline strokes (folds, overlapping limbs)

    def poly(self, mat, pts):
        self.d.polygon(pts, fill=MAT_ID[mat])

    def ell(self, mat, box):
        self.d.ellipse(box, fill=MAT_ID[mat])

    def rect(self, mat, box):
        self.d.rectangle(box, fill=MAT_ID[mat])

    def line(self, mat, pts, w):
        self.d.line(pts, fill=MAT_ID[mat], width=w, joint='curve')

    def ink(self, pts):
        ImageDraw.Draw(self.ink_img).line(pts, fill=1, width=1)

    def px(self, x, y, idx):
        self.marks.append((x, y, idx))

    def render(self):
        mats = list(SLOTS)
        m = self.m.load()
        out = Image.new('P', (S, S), BG)
        o = out.load()
        def mat(x, y):
            return m[x, y] if 0 <= x < S and 0 <= y < S else 0
        for y in range(S):
            for x in range(S):
                v = m[x, y]
                if not v: continue
                lt, md, dk = SLOTS[mats[v - 1]]
                up, left, dn, right = mat(x, y - 1), mat(x - 1, y), mat(x, y + 1), mat(x + 1, y)
                dn2, rt2 = mat(x, y + 2), mat(x + 1, y + 1)
                if up != v or left != v:
                    o[x, y] = lt
                elif dn != v or right != v or dn2 != v or rt2 != v:
                    o[x, y] = dk
                else:
                    o[x, y] = md
        # outline: around the figure, and on boundaries between materials (drawn on the lower/right side's pixel)
        for y in range(S):
            for x in range(S):
                v = m[x, y]
                if not v:
                    if any(mat(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                        o[x, y] = OUT
                    continue
                for dx, dy in ((-1, 0), (0, -1)):
                    w = mat(x + dx, y + dy)
                    if w and w != v and mats[v - 1] not in ('accent', 'white') and mats[w - 1] not in ('accent', 'white'):
                        o[x, y] = OUT
        ik = self.ink_img.load()
        for y in range(S):
            for x in range(S):
                if ik[x, y] and m[x, y]:
                    o[x, y] = OUT
        for x, y, idx in self.marks:
            o[x, y] = idx
        return out


def face(p, cx, ey, look=0, brow=1, mouth='flat', eye_h=2, gap=5):
    """eyes centred on cx at row ey; look shifts the pupils; brow: 1 normal, 2 stern, 0 none."""
    for ex in (cx - gap // 2 - 2, cx + (gap + 1) // 2):
        for yy in range(eye_h):
            p.px(ex, ey + yy, OUT); p.px(ex + 1, ey + yy, OUT)
        p.px(ex + (1 if look >= 0 else 0), ey, 14)          # catch light
        if brow:
            by = ey - 2
            if brow == 2:
                inner = ex + 1 if ex < cx else ex
                p.px(ex, by, OUT); p.px(ex + 1, by, OUT); p.px(inner, by + 1, OUT)
            else:
                p.px(ex, by, OUT); p.px(ex + 1, by, OUT)
    my = ey + eye_h + 4
    if mouth == 'flat':
        p.px(cx - 1, my, 3); p.px(cx, my, 3)
    elif mouth == 'smile':
        p.px(cx - 2, my, 3); p.px(cx - 1, my + 1, 3); p.px(cx, my + 1, 3); p.px(cx + 1, my, 3)
    elif mouth == 'grin':
        for xx in range(cx - 2, cx + 2): p.px(xx, my, OUT)
        p.px(cx - 1, my + 1, 3); p.px(cx, my + 1, 3)
    elif mouth == 'frown':
        p.px(cx - 2, my + 1, 3); p.px(cx - 1, my, 3); p.px(cx, my, 3); p.px(cx + 1, my + 1, 3)


# ---------------------------------------------------------------- the cast
def head(p, cx, top, w=22, h=21):
    p.rect('skin', (cx - 3, top + h - 3, cx + 3, top + h + 4))           # neck
    p.ell('skin', (cx - w // 2, top, cx + w // 2, top + h))
    p.ell('skin', (cx - w // 2 - 1, top + h // 2 - 2, cx - w // 2 + 2, top + h // 2 + 3))   # ears
    p.ell('skin', (cx + w // 2 - 2, top + h // 2 - 2, cx + w // 2 + 1, top + h // 2 + 3))


def wren():
    """Scrappy mechanic: cap backwards with goggles on it, rolled sleeves, big wrench over the shoulder, grin."""
    p = Pic()
    p.poly('cloth2', [(21, 48), (31, 48), (30, 63), (22, 63)])
    p.poly('cloth2', [(33, 48), (43, 48), (42, 63), (34, 63)])
    p.poly('cloth', [(17, 29), (47, 29), (49, 50), (15, 50)])
    p.poly('cloth', [(17, 29), (11, 36), (15, 40), (21, 33)])
    p.poly('skin', [(12, 36), (8, 44), (14, 48), (18, 45), (15, 42), (16, 38)])          # hand on hip
    p.poly('cloth', [(47, 29), (52, 34), (55, 30), (50, 26)])
    p.poly('skin', [(52, 32), (56, 22), (56, 15), (51, 15), (50, 22), (48, 28)])          # arm up
    p.line('accent', [(54, 18), (43, 8)], 4)                                             # wrench shaft
    p.poly('accent', [(37, 3), (45, 2), (48, 8), (44, 11), (43, 7), (40, 6), (39, 9), (36, 8)])   # open jaw
    p.rect('cloth2', (15, 46, 49, 48))                                                   # belt
    p.rect('hair', (38, 43, 44, 50))                                                     # tool pouch
    p.rect('white', (31, 31, 33, 35))                                                    # open collar
    p.ink([(21, 33), (17, 30)]); p.ink([(32, 36), (32, 45)])
    head(p, 32, 8)
    p.poly('hair', [(21, 17), (23, 11), (41, 11), (43, 17), (43, 22), (40, 17), (35, 15), (28, 15), (24, 18), (21, 23)])
    p.poly('cloth2', [(22, 6), (42, 6), (44, 13), (20, 13)])
    p.poly('cloth2', [(14, 10), (22, 9), (22, 13), (14, 13)])
    p.rect('accent', (25, 8, 30, 11)); p.rect('accent', (34, 8, 39, 11))
    p.px(26, 9, 14); p.px(35, 9, 14)
    face(p, 32, 18, mouth='grin', brow=1)
    p.px(25, 22, 3); p.px(39, 22, 3)
    return p


def corin():
    """The rival: ash-grey cap and jacket over a red shirt, arm thrown forward to send out a POKeMON."""
    p = Pic()
    p.poly('cloth2', [(22, 47), (31, 47), (29, 63), (21, 63)])
    p.poly('cloth2', [(33, 47), (42, 47), (44, 63), (35, 63)])
    p.poly('cloth', [(18, 28), (46, 28), (47, 49), (17, 49)])
    p.poly('cloth2', [(17, 28), (25, 28), (26, 49), (16, 49)])
    p.poly('cloth2', [(39, 28), (47, 28), (48, 49), (38, 49)])
    p.poly('cloth2', [(18, 29), (6, 33), (5, 39), (18, 37)])
    p.poly('skin', [(6, 33), (1, 35), (1, 40), (5, 39)])
    p.ell('accent', (0, 27, 7, 34)); p.rect('white', (1, 31, 6, 33))
    p.poly('cloth2', [(46, 29), (55, 37), (52, 43), (44, 35)])
    p.ell('skin', (51, 39, 58, 46))
    p.ink([(18, 37), (18, 30)]); p.ink([(44, 35), (46, 30)])
    head(p, 31, 7)
    p.poly('hair', [(20, 16), (22, 24), (25, 16), (37, 16), (40, 24), (42, 16), (40, 11), (22, 11)])
    p.poly('cloth2', [(21, 3), (42, 3), (44, 11), (19, 11)])
    p.poly('cloth2', [(15, 10), (36, 10), (34, 14), (13, 14)])
    p.rect('accent', (29, 4, 33, 8))
    face(p, 30, 17, look=-1, brow=2, mouth='flat')
    return p


def ilse():
    """Lantern Press editor: older, upright, ink-dark coat, gold scarf, grey hair in a bun, holding up a storm lantern."""
    p = Pic()
    p.poly('cloth', [(18, 28), (44, 28), (48, 63), (14, 63)])
    p.poly('cloth2', [(28, 28), (34, 28), (33, 63), (29, 63)])
    p.poly('accent', [(21, 26), (41, 26), (39, 32), (23, 32)])
    p.poly('accent', [(34, 30), (38, 30), (40, 43), (35, 43)])
    p.poly('cloth', [(18, 29), (12, 46), (16, 48), (22, 34)])
    p.ell('skin', (11, 45, 17, 51))
    p.poly('cloth', [(43, 29), (51, 35), (53, 26), (49, 24), (48, 30), (44, 28)])
    p.ell('skin', (49, 20, 55, 26))
    p.ink([(22, 34), (18, 48)])
    p.rect('cloth2', (51, 12, 53, 20))
    p.poly('cloth2', [(46, 11), (58, 11), (59, 13), (45, 13)])
    p.rect('white', (47, 13, 57, 21))
    p.rect('accent', (49, 15, 55, 19))
    p.rect('cloth2', (46, 21, 58, 23))
    head(p, 30, 7)
    p.ell('hair', (33, 1, 43, 10))                                                       # bun, back-right
    p.poly('hair', [(19, 18), (20, 11), (25, 7), (33, 6), (40, 9), (42, 15), (41, 19), (38, 12), (31, 10), (24, 13), (21, 21)])
    face(p, 30, 17, brow=2, mouth='flat', eye_h=1)
    p.px(24, 22, 3); p.px(36, 22, 3)
    return p


def mara():
    """The Director's daughter: white and teal, arms folded high, chin up, long pale hair."""
    p = Pic()
    p.poly('hair', [(19, 13), (45, 13), (48, 44), (43, 48), (21, 48), (16, 44)])
    p.poly('cloth', [(17, 29), (47, 29), (50, 63), (14, 63)])
    p.poly('cloth2', [(30, 29), (34, 29), (34, 63), (30, 63)])
    p.poly('cloth2', [(14, 58), (50, 58), (50, 63), (14, 63)])
    p.poly('cloth', [(16, 31), (13, 40), (19, 42), (21, 34)])                              # upper arms
    p.poly('cloth', [(48, 31), (51, 40), (45, 42), (43, 34)])
    p.poly('cloth2', [(16, 39), (44, 38), (45, 42), (17, 43)])                             # lower forearm (teal cuff)
    p.poly('cloth', [(20, 34), (47, 34), (47, 38), (20, 38)])                              # upper forearm
    p.ink([(20, 38), (47, 38)]); p.ink([(20, 34), (47, 34)])
    p.ell('skin', (45, 32, 51, 38)); p.ell('skin', (13, 37, 19, 43))
    p.rect('accent', (31, 30, 33, 32))
    head(p, 32, 7)
    p.poly('hair', [(20, 18), (21, 9), (29, 4), (39, 5), (44, 11), (44, 20), (41, 12), (33, 10), (26, 13), (22, 22)])
    face(p, 32, 17, brow=2, mouth='flat')
    return p


def maelis():
    """Sister of the Covenant: hooded ash robe with crimson stole, hands clasped round an ember charm, eyes lowered."""
    p = Pic()
    p.poly('cloth', [(19, 22), (45, 22), (51, 63), (13, 63)])
    p.poly('accent', [(25, 26), (29, 26), (27, 63), (23, 63)])
    p.poly('accent', [(35, 26), (39, 26), (41, 63), (37, 63)])
    p.poly('cloth', [(19, 26), (13, 42), (28, 46), (30, 40)])
    p.poly('cloth', [(45, 26), (51, 42), (36, 46), (34, 40)])
    p.ell('skin', (26, 40, 38, 47))
    p.ink([(30, 40), (19, 27)]); p.ink([(34, 40), (45, 27)])
    p.rect('cloth2', (31, 32, 33, 39))
    p.ell('white', (29, 36, 35, 42))
    p.ell('cloth', (16, 1, 48, 32))
    head(p, 32, 7)
    p.poly('hair', [(21, 15), (26, 10), (38, 10), (43, 15), (43, 26), (40, 16), (24, 16), (21, 26)])
    face(p, 32, 18, brow=0, mouth='flat', eye_h=1)
    return p


def aurel():
    """The Champion: charcoal suit with gold edges, teal tie, one hand at his cuff, composed smile."""
    p = Pic()
    p.poly('cloth', [(21, 48), (31, 48), (31, 63), (22, 63)])
    p.poly('cloth', [(33, 48), (43, 48), (42, 63), (33, 63)])
    p.poly('cloth', [(16, 28), (48, 28), (49, 52), (15, 52)])
    p.poly('white', [(27, 28), (37, 28), (35, 39), (29, 39)])
    p.poly('cloth2', [(31, 29), (33, 29), (34, 41), (32, 43), (30, 41)])
    p.line('accent', [(27, 29), (30, 43)], 1); p.line('accent', [(37, 29), (34, 43)], 1)
    p.poly('cloth', [(48, 30), (51, 40), (30, 47), (28, 42), (44, 38)])
    p.ell('skin', (23, 41, 30, 48))
    p.ink([(44, 38), (28, 42)]); p.ink([(51, 40), (31, 47)])
    p.poly('cloth', [(16, 30), (12, 48), (18, 50), (21, 36)])
    p.ink([(21, 36), (18, 50)]); p.ink([(32, 52), (32, 46)])
    p.rect('accent', (12, 46, 18, 48))
    p.ell('skin', (12, 48, 18, 54))
    head(p, 32, 7)
    p.poly('hair', [(20, 17), (21, 8), (29, 3), (39, 4), (44, 10), (44, 17), (40, 10), (31, 8), (27, 12), (24, 9)])
    face(p, 32, 17, brow=1, mouth='smile', eye_h=1)
    return p


CAST = {
    'wren': (wren, [(250, 200, 160), (226, 160, 120), (176, 112, 82), (214, 130, 70), (176, 86, 40), (118, 52, 24),
                    (246, 156, 92), (214, 104, 46), (150, 64, 28), (96, 96, 108), (66, 66, 78), (40, 40, 50),
                    (232, 200, 64), (240, 240, 232)]),
    'corin': (corin, [(250, 206, 168), (228, 168, 128), (180, 118, 88), (120, 92, 70), (86, 62, 46), (56, 40, 30),
                      (238, 92, 72), (200, 48, 40), (130, 28, 28), (178, 178, 186), (122, 122, 134), (72, 72, 84),
                      (232, 72, 56), (244, 244, 240)]),
    'ilse': (ilse, [(246, 210, 180), (216, 172, 140), (164, 120, 96), (222, 222, 226), (176, 176, 186), (120, 120, 132),
                    (94, 112, 160), (56, 70, 116), (30, 36, 64), (120, 100, 70), (84, 68, 48), (52, 40, 30),
                    (236, 186, 70), (252, 246, 210)]),
    'mara': (mara, [(252, 220, 196), (232, 184, 156), (182, 132, 110), (236, 230, 206), (200, 190, 158), (146, 134, 104),
                    (248, 252, 250), (206, 220, 222), (140, 160, 168), (100, 196, 190), (52, 146, 142), (28, 94, 96),
                    (104, 204, 196), (255, 255, 255)]),
    'maelis': (maelis, [(240, 206, 186), (210, 164, 144), (160, 116, 100), (70, 62, 72), (44, 38, 48), (24, 20, 28),
                        (196, 190, 184), (148, 140, 136), (100, 94, 92), (200, 120, 40), (150, 80, 28), (96, 48, 20),
                        (170, 36, 32), (255, 196, 96)]),
    'aurel': (aurel, [(246, 214, 188), (220, 176, 148), (170, 128, 104), (236, 232, 220), (196, 190, 172), (140, 134, 118),
                      (98, 98, 108), (66, 66, 76), (38, 38, 46), (90, 186, 180), (44, 130, 128), (24, 84, 84),
                      (222, 178, 70), (246, 246, 240)]),
}


def build(name):
    fn, cols = CAST[name]
    img = fn().render()
    pal = [(0, 255, 255)] + cols + [(24, 20, 24)]
    img.putpalette(sum([list(c) for c in pal], []) + [0] * (768 - 48))
    return img


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        sheet = Image.new('RGB', (len(CAST) * 64 * 4 + (len(CAST) - 1) * 8, 64 * 4), (190, 180, 160))
        for i, n in enumerate(CAST):
            im = build(n).convert('RGBA')
            bgc = Image.new('RGBA', im.size, (190, 180, 160, 255))
            px = build(n).load()
            mask = Image.new('L', im.size, 0)
            for y in range(64):
                for x in range(64):
                    if px[x, y]: mask.putpixel((x, y), 255)
            bgc.paste(im, (0, 0), mask)
            sheet.paste(bgc.convert('RGB').resize((256, 256), Image.NEAREST), (i * (256 + 8), 0))
        sheet.save(sys.argv[2])
    else:
        for n in CAST:
            build(n).save('graphics/trainers/front_pics/ashen_%s.png' % n)
        print('wrote', ', '.join(CAST))
