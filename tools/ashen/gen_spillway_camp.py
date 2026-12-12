"""The Spillway's Lantern Press camp (art sweep). Run from repo root, AFTER gen_spillway.py. Re-runnable (the tent
metatiles are deduplicated by tsedit, so a re-run finds the same ones).

gen_spillway stamped Ever Grande's Pokemon Center at 27-30, rows 3-6 (door 28,6) and stood the Lantern Press medic in its
doorway (28,7): a clinic you could not enter. Now the plateau has the Press's field camp instead: a canvas tent (new art
in gTileset_EverGrande, 3x2 at 27-29, rows 5-6, flap at 28,6) with the medic in front of it, and grass where the clinic
was.
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor
from mapedit import Layout

TW, TH = 48, 32
CANVAS, SHADE, FOLD, DARKFOLD, LINE, DOOR = 11, 12, 13, 14, 8, 7     # palette 5: creams, outline, dark grey


def tent_px():
    px = [[0] * TW for _ in range(TH)]
    apex, base = 3, TH - 2
    for y in range(apex, base + 1):
        t = (y - apex) / (base - apex)
        half = 2 + t * (TW / 2 - 3)
        l, r = round(TW / 2 - half), round(TW / 2 + half) - 1
        for x in range(l, r + 1):
            c = CANVAS if x < TW // 2 else SHADE
            if (x - l) % 9 == 4 and t > 0.2: c = FOLD            # seams in the canvas
            px[y][x] = c
        px[y][l] = px[y][r] = LINE
        if t > 0.45:                                             # the open flap: a dark wedge with folded edges
            fh = round((t - 0.45) / 0.55 * 7)
            for x in range(TW // 2 - fh, TW // 2 + fh):
                px[y][x] = DOOR
            if fh:
                px[y][TW // 2 - fh - 1] = DARKFOLD
                px[y][TW // 2 + fh] = DARKFOLD
    for x in range(TW // 2 - 2, TW // 2 + 2):
        px[apex - 1][x] = LINE                                   # ridge cap
    px[apex - 3][TW // 2] = px[apex - 2][TW // 2] = LINE         # pole tip
    for x in range(3, TW - 3):
        if px[base][x] in (CANVAS, SHADE, FOLD): px[base][x] = DARKFOLD   # hem / shadow line
    for x in range(1, TW - 1):
        if px[base + 1][x] == 0 and 2 < x < TW - 3: px[base + 1][x] = FOLD if x % 3 else 0   # pegs and shadow
    return px


GRASS = 0x001
L = Layout('LAYOUT_SPILLWAY')
ELEV = L.get(26, 7)[2]                    # the plateau's level (5)
for y in range(3, 7):                     # the clinic's cells become grass (and a re-run frees the old tent slots first)
    for x in range(27, 31):
        L.set(x, y, GRASS, 0, ELEV)
L.save()
ed = TilesetEditor('gTileset_General', 'gTileset_EverGrande')
ground = ed.meta(GRASS)[:4]
px = tent_px()
TENT = {}
for cy in range(2):
    for cx in range(3):
        q = [[px[cy * 16 + y][cx * 16 + x] for x in range(16)] for y in range(16)]
        TENT[(cx, cy)] = ed.new_metatile(ground + ed.put_layer(q, [5, 5, 5, 5]), 0)
ed.save()

L = Layout('LAYOUT_SPILLWAY')
for (cx, cy), mid in TENT.items():
    L.set(27 + cx, 5 + cy, mid, 1, ELEV)
L.save()
print('tent', {k: hex(v) for k, v in TENT.items()})
