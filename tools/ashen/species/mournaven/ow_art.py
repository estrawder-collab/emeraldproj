"""Overworld (follower / wild) sprite: 6 frames of 32x32, drawn by hand.
Frame order: south, south 2, north, north 2, west, west 2."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crowlib import *
# overworld palette: the battle colours a step lighter, so the crow shows on dark ground
OWPAL = [
    BG,
    (16, 16, 24),     # 1 K outline
    (32, 40, 56),     # 2 d
    (48, 56, 72),     # 3 D
    (56, 72, 88),     # 4 m
    (72, 88, 104),    # 5 M
    (96, 112, 128),   # 6 L
    (128, 144, 152),  # 7 H
    (160, 160, 144),  # 8 c bone shade
    (224, 208, 176),  # 9 C bone
    (96, 56, 56),     # 10 u
    (152, 72, 48),    # 11 g glow
    (200, 88, 48),    # 12 o
    (232, 120, 56),   # 13 O
    (248, 176, 104),  # 14 Y
    (248, 224, 160),  # 15
]
CH = {'.': 0, 'K': 1, 'd': 2, 'D': 3, 'm': 4, 'M': 5, 'L': 6, 'H': 7, 'c': 8, 'C': 9, 'u': 10, 'g': 11, 'o': 12, 'O': 13, 'Y': 14}
SOUTH = """
.................
......KKKKK......
....KKLLLLLKK....
...KLLHHLLLLLK...
..KLLLLLLLLLLMK..
..KLLMMMMMMMLMK..
.KLLMKKKKKKKMMMK.
.KLMKdddddddKMMK.
.KMKdCCdCdCCdKMK.
.KMKdCKdCdKCdKMK.
KMMKddHHCHHddKMMK
KMDMKddHCHddKMDMK
KMDMDKdmCmdKDMDMK
KDKMDgOOCOOgDMKDK
.K.KDgOYYYOgDK.K.
...KDDgOOOgDDK...
...KdDDDdDDDdK...
....KdKDdDKdK....
.....KdK.KdK.....
....KKdK.KdKK....
....KKKK.KKKK....
"""
NORTH = """
.................
......KKKKK......
....KKLLLLLKK....
...KLLLHHLLLLK...
..KLLLLLLLLLLLK..
..KLLLLLLLLLLMK..
.KLLLLMMMMMLLLMK.
.KLLMMMMMMMMMLMK.
.KMMMMMKKKMMMMMK.
KMMMMKKMDMKKMMMMK
KMDMMDMMDMMDMMDMK
KMDMMDMMDMMDMMDMK
KDKMDMMDMMDMMDKDK
.K.KDMMDMMDMMK.K.
...KDMDDMDDMDK...
...KdDKDMDKDdK...
....KdKKDMKKdK...
.....KdKdKdK.....
.....KdK.KdK.....
....KKdK.KdKK....
....KKKK.KKKK....
"""
WEST = """
..................
......KKKKKK......
....KKLLLLLLKK....
...KLLHHLLLLLLK...
..KLLLLLLLLLLLMK..
.KLLLLLLLLLLLMMMK.
.KLLKKKKKKLLMMMMMK
KLLKCdCCdKMMDMMDMK
KLKCCdKCdKMMDMMDMK
.KCCHdddKMMMDMMDMK
.KCHHmKKgMMMDMMDMK
.KCHmKKgOOgMDMMDMK
.KCmK.KOYYOgDMMDMK
..KK..KgOOOgDMMDMK
.......KKgDDDMMDMK
........KdDDDMDDMK
........KdKKdDKDDK
.........KdK.KdKK.
.........KdK.KdK..
........KKdKKKdK..
........KKKKKKKK..
"""
def parse(s):
    rows = s.strip('\n').split('\n')
    w = len(rows[0]); assert all(len(r) == w for r in rows), [(i, len(r)) for i, r in enumerate(rows)]
    return [[CH[c] for c in r] for r in rows]
def place(art, base_y=29, cx=16):
    """art -> 32x32 cell, bottom row on base_y, centred on cx."""
    h, w = len(art), len(art[0])
    g = [[0] * 32 for _ in range(32)]
    x0 = cx - w // 2; y0 = base_y - h + 1
    for y in range(h):
        for x in range(w):
            g[y0 + y][x0 + x] = art[y][x]
    return g
def step(art, legs_from, lift):
    """second frame: body one pixel up (legs stretch), the leg in columns `lift` raised."""
    h, w = len(art), len(art[0])
    out = [[0] * w for _ in range(h)]
    for y in range(1, legs_from):
        out[y - 1] = list(art[y])
    out[legs_from - 1] = list(art[legs_from])
    for y in range(legs_from, h): out[y] = list(art[y])
    a, b = lift
    for x in range(a, b + 1):
        out[h - 1][x] = 0
        if out[h - 2][x]: out[h - 2][x] = 1
    return out
def frames():
    s, n, w = parse(SOUTH), parse(NORTH), parse(WEST)
    return [place(s), place(step(s, 18, (0, 8))), place(n), place(step(n, 18, (8, 16))), place(w), place(step(w, 17, (12, 17)))]
if __name__ == '__main__':
    fr = frames()
    preview(fr, os.path.join(TMP, 'mournaven_ow.png'), scale=8, pal=OWPAL, bg=(120, 160, 104))
    preview(fr, os.path.join(TMP, 'mournaven_ow_small.png'), scale=2, pal=OWPAL, bg=(120, 160, 104), gap=2)
