#!/usr/bin/env python3
"""Ashen Requiem: the male player's battle back picture, 4 throw frames (run from the repo root).

Drawn at 64x64 in the trainer palette install_front.py writes, to match the front picture: spiky brown hair in three
tones, the goggle strap, the ash scarf, charcoal coat, ember bag strap and cuffs, black outline.
"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from install_front import PALETTE
SKIN, SKIN_D, HAIR, GREY, COAT, COAT_D, BLACK, ASH, EMBER, EMBER_D, HAIR_L, HAIR_D = 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15

def frame(pose):
    im = Image.new('P', (64, 64), 0); d = ImageDraw.Draw(im)
    lean = {0: (0, 0), 1: (1, 0), 2: (-1, 1), 3: (-2, 2)}[pose]
    def P(pts): return [(x + lean[0], y + lean[1]) for x, y in pts]
    def poly(pts, c): d.polygon(P(pts), fill=c)
    def line(pts, c, w=1): d.line(P(pts), fill=c, width=w)
    def dot(x, y, c): d.point(P([(x, y)]), fill=c)
    # throwing arm behind the body for the wind-up (viewer's right)
    def arm():
        if pose == 0:
            poly([(52, 44), (58, 50), (61, 63), (51, 63), (50, 50)], COAT); poly([(50, 50), (52, 63), (51, 63)], COAT_D)
            line([(50, 47), (51, 63)], BLACK)
        elif pose == 1:                                    # cocked back, hand up by the ear
            poly([(50, 42), (58, 38), (62, 32), (62, 24), (56, 24), (55, 31), (49, 36)], COAT)
            poly([(50, 42), (58, 38), (60, 35), (52, 38)], COAT_D)
            poly([(55, 22), (63, 22), (63, 25), (55, 25)], EMBER); line([(55, 25), (63, 25)], EMBER_D)
            d.ellipse([55 + lean[0], 14 + lean[1], 62 + lean[0], 21 + lean[1]], fill=SKIN); line([(56, 20), (60, 21)], SKIN_D); line([(55, 17), (55, 19)], SKIN_D)
        elif pose == 2:                                    # swung up and over
            poly([(49, 41), (56, 36), (55, 18), (48, 18), (48, 32)], COAT); poly([(48, 32), (48, 18), (50, 18), (50, 34)], COAT_D)
            poly([(47, 15), (56, 15), (56, 18), (47, 18)], EMBER); line([(47, 18), (56, 18)], EMBER_D)
            d.ellipse([47 + lean[0], 7 + lean[1], 55 + lean[0], 14 + lean[1]], fill=SKIN); line([(48, 13), (53, 14)], SKIN_D); line([(47, 10), (47, 12)], SKIN_D)
        else:                                              # follow-through, arm coming down across
            poly([(51, 43), (59, 46), (58, 55), (50, 58), (47, 52)], COAT); poly([(47, 52), (50, 58), (52, 57), (49, 51)], COAT_D)
            poly([(46, 56), (51, 59), (49, 62), (44, 59)], EMBER); line([(44, 59), (49, 62)], EMBER_D)
            poly([(41, 58), (46, 60), (45, 63), (40, 63)], SKIN)
    if pose in (1, 2): arm()
    # coat
    poly([(7, 63), (8, 47), (13, 40), (23, 36), (41, 36), (51, 40), (56, 47), (57, 63)], COAT)
    poly([(7, 63), (8, 47), (13, 40), (18, 39), (14, 48), (13, 63)], COAT_D)
    line([(32, 41), (32, 63)], COAT_D); line([(22, 44), (21, 63)], COAT_D); line([(44, 46), (45, 63)], COAT_D)
    poly([(20, 37), (44, 37), (46, 41), (18, 41)], COAT_D)                      # shadow under the scarf
    # near arm (viewer's left), hanging
    poly([(8, 46), (3, 55), (2, 63), (12, 63), (13, 50)], COAT); poly([(3, 55), (2, 63), (5, 63), (6, 54)], COAT_D)
    line([(13, 48), (12, 63)], BLACK)
    # bag strap, shoulder to hip
    line([(15, 41), (50, 63)], EMBER, 3); line([(14, 43), (47, 63)], EMBER_D)
    if pose in (0, 3): arm()
    # scarf: a bulky wrap with folds and a short tail
    d.ellipse([14 + lean[0], 25 + lean[1], 47 + lean[0], 41 + lean[1]], fill=ASH)
    poly([(17, 38), (13, 49), (20, 50), (23, 40)], ASH); line([(14, 48), (19, 49)], GREY); line([(18, 41), (16, 47)], GREY)
    line([(16, 37), (23, 40), (37, 40), (45, 37)], GREY); line([(19, 33), (25, 36), (30, 36)], GREY); line([(35, 37), (41, 35), (44, 32)], GREY); line([(15, 33), (15, 36)], GREY)
    line([(14, 37), (17, 40), (23, 42), (38, 42), (44, 40), (47, 37)], BLACK)
    # head: hair mass, spikes, tone clusters
    d.ellipse([16 + lean[0], 7 + lean[1], 45 + lean[0], 31 + lean[1]], fill=HAIR)
    for s_ in ([(19, 14), (11, 4), (24, 9)], [(23, 10), (25, 0), (31, 7)], [(30, 8), (37, 1), (38, 9)], [(37, 9), (48, 4), (43, 14)],
               [(17, 17), (8, 12), (16, 22)], [(45, 14), (53, 14), (46, 20)], [(17, 22), (9, 25), (18, 28)], [(44, 22), (52, 24), (44, 28)],
               [(19, 27), (16, 34), (25, 30)], [(26, 30), (31, 37), (34, 30)], [(35, 30), (42, 35), (42, 26)]):
        poly(s_, HAIR)
    poly([(17, 21), (45, 21), (44, 24), (18, 24)], HAIR_D)                                    # shadow just under the strap
    for s_ in ([(17, 31), (16, 34), (22, 30)], [(28, 33), (31, 37), (33, 32)], [(38, 32), (42, 35), (42, 31)], [(10, 25), (16, 25), (17, 28)], [(51, 24), (45, 25), (44, 28)],
               [(23, 24), (25, 29), (27, 24)], [(33, 24), (34, 30), (36, 24)], [(40, 24), (41, 28), (43, 24)]):
        poly(s_, HAIR_D)                                                                     # clump shadows and spike undersides
    for s_ in ([(27, 9), (35, 3), (37, 10), (32, 14)], [(20, 12), (24, 3), (27, 11)], [(38, 11), (45, 6), (42, 14)], [(12, 7), (17, 11), (19, 14)], [(10, 13), (15, 15), (16, 18)]):
        poly(s_, HAIR_L)                                                                     # highlights on the crown
    for a_, b_ in (((30, 13), (27, 6)), ((25, 14), (21, 8)), ((36, 13), (39, 7)), ((41, 15), (46, 10)), ((20, 16), (14, 14))):
        line([a_, b_], HAIR_D)
    line([(31, 12), (31, 14)], HAIR_L)
    # goggle strap and buckle
    line([(16, 17), (24, 19), (38, 19), (45, 17)], BLACK, 3); line([(18, 17), (25, 18), (37, 18), (43, 17)], GREY)
    poly([(29, 17), (33, 17), (33, 20), (29, 20)], ASH); line([(29, 20), (33, 20)], GREY)
    # ear
    poly([(45, 18), (47, 18), (48, 22), (45, 23)], SKIN); dot(46, 22, SKIN_D); dot(45, 22, SKIN_D)
    # black outline wherever the figure meets empty space (not along the bottom edge, where he runs off the frame)
    px = im.load(); edge = []
    for y in range(64):
        for x in range(64):
            if px[x, y] == 0 and any(0 <= x + a < 64 and 0 <= y + b < 64 and px[x + a, y + b] not in (0, BLACK) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): edge.append((x, y))
    for x, y in edge: px[x, y] = BLACK
    return im

def main(out='graphics/trainers/back_pics/brendan.png'):
    sheet = Image.new('P', (64, 256), 0); sheet.putpalette([v for c in PALETTE for v in c])
    for i in range(4): sheet.paste(frame(i), (0, i * 64))
    sheet.save(out, bits=4)
if __name__ == '__main__':
    main(*sys.argv[1:])
