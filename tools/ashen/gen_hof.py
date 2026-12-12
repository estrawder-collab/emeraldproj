#!/usr/bin/env python3
"""Ashen Requiem: the Hall of Fame as a memorial hall (interior sweep). Run from the repo root; re-runnable.

The Hall of Fame was the last room on a vanilla floor plan. It keeps its back wall, monitors and recording machine (the
FLDEFF_HALL_OF_FAME_RECORD lights are drawn at fixed screen spots over them), and the walk-in route (player x 7, Ilse
x 6, rows 16 -> 6) stays clear. New: a bronze-red runner from the door to the machine (x 6-8) and six memorial steles
with engraved names along the side walls (x 3 and x 11, two cells tall), drawn into gTileset_CableClub (cable club
rooms are unused here).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tsedit import TilesetEditor
from mapedit import Layout

LID = 'LAYOUT_EVER_GRANDE_CITY_HALL_OF_FAME'
FLOOR = 0x2F6
COVERED = 0x1000

# palette 1 (Building): 9 a53 dark bronze, 10 c63 red-bronze, 11 f86, 12 fc8 gold, 1 446 outline
def runner(col):
    """16x16 carpet cell; col 0 = left edge, 1 = middle, 2 = right edge."""
    px = [[9] * 16 for _ in range(16)]
    for y in range(16):
        if (y // 2) % 4 == 0:                        # faint woven band
            for x in range(16):
                px[y][x] = 10 if x % 4 == 1 else 9
    if col == 0:
        for y in range(16):
            px[y][0] = 1; px[y][1] = 9; px[y][3] = 12
    if col == 2:
        for y in range(16):
            px[y][15] = 1; px[y][14] = 9; px[y][12] = 12
    return px

# palette 0 (Building): 1 667 shadow, 2 999 stone, 3 ccc light, 4 fff
def stele():
    """16x32 standing stone with engraved name lines; 0 = transparent."""
    px = [[0] * 16 for _ in range(32)]
    top, bot, l, r = 3, 29, 3, 12
    for y in range(top, bot + 1):
        inset = 0
        if y == top: inset = 3
        elif y == top + 1: inset = 1
        for x in range(l + inset, r - inset + 1):
            c = 2
            if x == l + inset or y <= top + 1: c = 3
            if x == r - inset or y == bot: c = 1
            px[y][x] = c
    for i, y in enumerate(range(top + 5, bot - 3, 3)):  # engraved names: short dark strokes with a lit lower edge
        w = 5 if i % 2 else 4
        x0 = l + 2 + (i % 3 == 2)
        for x in range(x0, min(x0 + w, r - 1)):
            if (x + i) % 5 != 3:
                px[y][x] = 1
                px[y + 1][x] = 3
    for x in range(l - 1, r + 2):                     # plinth
        px[bot + 1][x] = 1
        if l <= x <= r: px[bot][x] = 2 if l < x < r else 1
    for x in range(l + 1, r + 3):                     # shadow on the floor
        if px[bot + 2 if bot + 2 < 32 else 31][x] == 0: px[min(bot + 2, 31)][x] = 1
    return px


L = Layout(LID)
for y in range(6, 16):                               # reset the body of the hall to plain floor (re-runs reuse the slots)
    for x in range(2, 13):
        L.set(x, y, FLOOR, 0, 3)
L.save()

ed = TilesetEditor('gTileset_Building', 'gTileset_CableClub', ingame=[LID])
floor = ed.meta(FLOOR)
fattr = ed.attr(FLOOR)
RUN = [ed.new_metatile(ed.put_layer(runner(c), [1] * 4) + floor[4:], fattr) for c in range(3)]
sp = stele()
ST = []
for half in range(2):
    q = [row[:] for row in sp[half * 16:half * 16 + 16]]
    ST.append(ed.new_metatile(floor[:4] + ed.put_layer(q, [0] * 4), COVERED))
ed.save()

L = Layout(LID)
for y in range(6, 16):
    for c in range(3):
        L.set(6 + c, y, RUN[c], 0, 3)
for x in (3, 11):
    for y0 in (7, 10, 13):
        L.set(x, y0, ST[0], 1, 3)
        L.set(x, y0 + 1, ST[1], 1, 3)
L.save()
print('runner', [hex(m) for m in RUN], 'stele', [hex(m) for m in ST])
