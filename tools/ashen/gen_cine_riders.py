#!/usr/bin/env python3
"""Cinematic riders (intro bike scene + credits) and the Town Map head markers for the two protagonists.

The stock riding bodies (git REV) are remapped to the protagonists' colours, the heads are redrawn by hand
(storm trainer: spiky hair, forehead goggles, scarf, coat tail; ember girl: high ponytail), three look-back
heads each for the credits, and a storm lantern with a dithered, flickering glow hangs from the handlebar.
One 16-colour palette serves both riders and the separate bicycle sprite (indices 1-6, 8, 9, 15 are the
bicycle's): it is written to graphics/intro/scene_2/player.pal (intro) and into each credits PNG.

Re-runnable from the repo root:  python3 tools/ashen/gen_cine_riders.py [--preview out.png]
gen_map_icons.py also writes the two head markers from the stock art: do not re-run it after this.
"""
import sys, os, subprocess, io
import numpy as np
from PIL import Image

REPO = '.'
REV = 'e6b373d3'          # stock rider sheets (before this change)

PAL = [(74, 189, 172),   # 0 transparent
       (48, 40, 56),     # 1 K outline / coat dark
       (128, 128, 136),  # 2 G grey
       (184, 184, 192),  # 3 L light grey
       (248, 248, 248),  # 4 W white
       (176, 72, 40),    # 5 R rust
       (240, 128, 56),   # 6 O orange
       (80, 72, 96),     # 7 C charcoal
       (248, 208, 168),  # 8 S skin
       (216, 160, 120),  # 9 s skin shade
       (72, 40, 32),     # 10 D hair dark
       (120, 72, 48),    # 11 M hair mid
       (168, 112, 64),   # 12 H hair light / leather
       (255, 236, 152),  # 13 Y lamp light
       (112, 104, 128),  # 14 c coat highlight
       (131, 164, 65)]   # 15 grass (bicycle sprite)
CH = {'.': None, '_': 0, 'K': 1, 'G': 2, 'L': 3, 'W': 4, 'R': 5, 'O': 6, 'C': 7, 'S': 8, 's': 9,
      'D': 10, 'M': 11, 'H': 12, 'Y': 13, 'c': 14}
X0 = 12  # the text grids below start at x = 12


def stock(name):
    data = subprocess.check_output(['git', '-C', REPO, 'show', f'{REV}:graphics/intro/scene_2/{name}.png'])
    a = np.array(Image.open(io.BytesIO(data)))
    return [a[k * 64:(k + 1) * 64].copy() for k in range(a.shape[0] // 64)]


def stamp(f, rows, y0, dx=0, dy=0):
    """rows: list of strings; '.' leaves the pixel, '_' clears it."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            v = CH[ch]
            if v is None:
                continue
            x, y = X0 + i + dx, y0 + j + dy
            if 0 <= x < 64 and 0 <= y < 64:
                f[y, x] = v


def clear_head(f, pred):
    for y in range(64):
        for x in range(64):
            if pred(x - X0, y):
                f[y, x] = 0


# ------------------------------------------------------------------ HIM
def remap_him(s):
    f = s.copy()
    for y in range(64):
        for x in range(64):
            v = s[y, x]
            c = x - X0
            n = v
            if v == 2:
                n = 2 if (c < 16 and y >= 26) or y >= 44 else 7
            elif v in (3, 4):
                if y >= 45:
                    n = 12                      # shoe white -> boot leather
            elif v == 8:
                n = 14 if (c >= 12 and 23 <= y <= 29) else 8   # forearm -> sleeve
            elif v == 9:
                n = 7 if (c >= 12 and 23 <= y <= 29) else 9
            elif v == 11:                       # magenta light
                if y >= 45:
                    n = 11
                elif c < 12:
                    n = 8                       # glove -> hand
                else:
                    n = 6                       # emblem -> orange trim
            elif v == 12:                       # magenta dark
                if y >= 45:
                    n = 10
                elif c < 12:
                    n = 9
                elif y >= 40:
                    n = 2                       # pedal
                else:
                    n = 5
            elif v == 13:                       # green light
                if y >= 45:
                    n = 12
                elif c < 13:
                    n = 6                       # wristband -> orange cuff
                else:
                    n = 12                      # pack -> leather
            elif v == 14:                       # green dark
                if c < 13:
                    n = 5
                else:
                    n = 11
            f[y, x] = n
    return f


HIM_HEAD = [  # y0 = 6
    "...................K..................",
    "..............K...KMK..KK.............",
    ".............KMK.KMMMKKMMK............",
    "............KMHMKMHMMMMMDKK...........",
    "...........KMHHMMHHMMMDMMDMK..........",
    "..........KMHHMMMMMMMDMMMDDMKK........",
    "..........KMMMMMMDMMMMMMDDMMDDK.......",
    ".........KKKKKKMMMMDMMMDDMDDDK........",
    ".........KOWOOKRRRRRRRRRRDDDKK........",
    ".........KOOOOKSKMMDMMDDMDDK..........",
    "..........KKKKSSKsKMKDDMDDK...........",
    "...........GSSKWSssKSsKDDK............",
    "...........GSSKWSsSGSSKDK.............",
    "............sSSSSssSSsKK..............",
    "............KSSSsssK..................",
    ".............KGssss...................",
]
# scarf: wraps the neck, tail blown back
HIM_SCARF = [  # y0 = 19
    "..................KKKK................",
    "................KKLLGGKKKKK...........",
    ".............KLLLLGGGGLLLGGKK.........",
    "..............KGGLLGGGKGGLLGGK........",
    "...............KKGGGGK.KKGGLGK........",
    ".................KKKK....KKGK.........",
]


HIM_BACK4 = [  # y0 = 7, turning away, a sliver of face
    "...............K..K...K...............",
    "..............KMKKMK.KMK..............",
    ".............KMMMMMMKMMMK.............",
    "............KMHMMHMMMMDMMK............",
    "...........KMHHMMMMMDMMDMDK...........",
    "...........KMMMMMMDMMMDMMDDK..........",
    "..........KKRMMMDMMMMDMMDDMK..........",
    "..........KOORRRRRRRRRRRRDDK..........",
    "..........KKSKMMMDMMDMMDDDK...........",
    "...........KSSKMMMDMDMDDDK............",
    "...........KSSsKMDMsSKDDK.............",
    "...........KSSsKDDDsSKDK..............",
    "............KssKKDDDKK................",
    ".............KK..KKK..................",
]
HIM_BACK5 = [  # y0 = 7, back of the head
    "...............K...K..K...............",
    "..............KMK.KMKKMK..............",
    ".............KMMMKMMMMMMK.............",
    "............KMHMMMHMMMDMMK............",
    "...........KMHHMMMMMDMMDMDK...........",
    "...........KMMHMMMDMMMMDMDK...........",
    "...........KMMMMDMMMMDMMDDK...........",
    "...........KRRRRRRRRRRRRRRK...........",
    "...........KMMDMMMDMMDMMDDK...........",
    "..........KsMMMDMMDMMDDDDDsK..........",
    "..........KsDMMDDMDDMDDDDDsK..........",
    "...........KKDDMDDDMDDDDDKK...........",
    ".............KKDDDDDDDKK..............",
    "...............KKKKKKK................",
]
HIM_BACK6 = [  # y0 = 7, head tipped back
    "..............K...K..K................",
    ".............KMK.KMKKMK...............",
    "............KMMMKMMMMMMK..............",
    "...........KMHMMMHMMMDMMK.............",
    "..........KMHHMMMMMDMMDMDK............",
    "..........KMMHMMMDMMMMDMRK............",
    "..........KMMMMDMMMMRRRRDK............",
    "..........KMMMMRRRRRDMMDDK............",
    "..........KRRRRMMDMMDMMDDK............",
    "..........KMMMMDMMDMMDDDDsK...........",
    "..........KDDMMDDMDDMDDDDsK...........",
    "...........KKDDMDDDMDDDDKK............",
    ".............KKDDDDDDDKK..............",
    "...............KKKKKKK................",
]
HIM_SCARF_BACK = [  # y0 = 20
    "..............KKKKKKKKKKK.............",
    ".............KLLGGLLGGGLLKKK..........",
    "..............KGGLLGGGKGGLLGK.........",
    "...............KKKKKKK.KKGGLK.........",
    ".........................KKK..........",
]
# coat tail behind the saddle, two flutter states
HIM_TAIL = [
    [  # y0 = 29
        ".............................KKK......",
        "............................KCCcKKK...",
        "............................KCCCCccKK.",
        ".............................KCCCCCCOK",
        "..............................KOOCCCOK",
        "...............................KKOOOK.",
        ".................................KKK..",
    ],
    [
        ".............................KKK......",
        "............................KCCcKK....",
        "............................KCCCCcKKK.",
        ".............................KCCCCCCOK",
        ".............................KCCCCCOK.",
        "..............................KOOOOK..",
        "...............................KKKK...",
    ],
]


def him(frames, offs):
    out = []
    for k, s in enumerate(frames):
        dx, dy = offs[k]
        f = remap_him(s)
        clear_head(f, lambda c, y: (y <= 19 + dy) or (y <= 21 + dy and c <= 18 + dx))
        stamp(f, HIM_TAIL[k % 2], 29)
        if k < 4:
            stamp(f, HIM_HEAD, 6, dx, dy)
            stamp(f, HIM_SCARF, 19, dx, dy)
        else:
            stamp(f, [HIM_BACK4, HIM_BACK5, HIM_BACK6][k - 4], 7, dx, dy)
            stamp(f, HIM_SCARF_BACK, 20, dx, dy)
        out.append(f)
    return out


# ------------------------------------------------------------------ HER
def remap_her(s):
    f = s.copy()
    for y in range(64):
        for x in range(64):
            v = s[y, x]
            c = x - X0
            n = v
            if v == 2:
                if y >= 44 or (c < 16 and y >= 26):
                    n = 2
                elif c >= 26 and 27 <= y <= 36:
                    n = 10                      # pouch buckle
                else:
                    n = 0                       # loose hair strands (redrawn)
            elif v in (3, 4):
                if y >= 45:
                    n = 12
                elif c >= 16 and y >= 29:
                    n = 2                       # shorts stripe
            elif v == 7:
                if y >= 45:
                    n = 11
                elif c < 12:
                    n = 9 if y >= 29 else 8     # glove -> hand
                elif y < 30:
                    n = 9                       # arm / neck edge shading
                else:
                    n = 7                       # shorts
            elif v == 10:
                n = 0                           # stock hair (redrawn)
            elif v == 11:
                if y >= 45:
                    n = 11
                elif y >= 30:
                    n = 7
                else:
                    n = 6                       # top
            elif v == 12:
                if y >= 45:
                    n = 10
                elif y >= 40:
                    n = 2
                elif y >= 30:
                    n = 1
                else:
                    n = 5
            elif v == 13:
                n = 12
            elif v == 14:
                n = 11
            f[y, x] = n
    # outline pixels that belonged to the stock hair strands go too
    hair = (s == 10) | ((s == 2) & (f == 0))
    body = np.isin(s, (7, 8, 9, 11, 12, 13, 14))
    for y in range(1, 26):
        for x in range(1, 63):
            if s[y, x] == 1 and hair[y - 1:y + 2, x - 1:x + 2].any() and not body[y - 1:y + 2, x - 1:x + 2].any():
                f[y, x] = 0
    return f


HER_HEAD = [  # y0 = 8
    "..................KKKK................",
    "................KKDDMDKK....KKK.......",
    "..............KKDMMDDDDDKKLKDMDKK.....",
    ".............KDMMDDDDDDDDKLKDMMDDK....",
    ".............KDMDDDDDDDDDDKKDDMMDDK...",
    "............KDMDKsKKDDDDDDK.KDDMDDK...",
    "............KDDKSSsKKDDDDDK..KDDDDK...",
    "............KDKsKLSKDDDDDK...KDDDK....",
    "..............KSKWSKDDDDDK....KDDK....",
    "..............KSKWSsKDDDDK....KDK.....",
    "..............sSSSSssKDDDK.....K......",
    "..............KSSSssssKDK.............",
    "...............KGssss.................",
]


HER_BACK4 = [  # y0 = 8
    ".................KKKK.................",
    "...............KKDDMDKK...............",
    "..............KDDMMDDDDK..............",
    ".............KDMMDDDKKDDKKKKK.........",
    ".............KDMDDDKLLKDDKDMDKK.......",
    "............KDMDDDDDKKDDDKKDMMDK......",
    "............KDDKDDDDDDDDDK.KDDMDK.....",
    "............KDKsKDDDDDDDDK..KDDDDK....",
    ".............KSSKDDDDDDDDK...KDDDK....",
    ".............KSSsKDDDDDDK....KDDK.....",
    ".............KsSsKDDDDDK......KK......",
    "..............KssKKDDKK...............",
    "...............KK.KsK.................",
]
HER_BACK5 = [  # y0 = 8
    "................KKKKK.................",
    "..............KKDDMDDKK...............",
    ".............KDDMMDDDDDK..............",
    "............KDDMDDDKKDDDKKKK..........",
    "............KDMDDDKLLKDDKDMDKK........",
    "............KDMDDDDKKDDDKKDMMDK.......",
    "............KDDDDDDDDDDDDKKDDMDK......",
    "............KDDDMDDDDDDDDK.KDDDDK.....",
    "............KDDDMDDDDDDDDK..KDDDK.....",
    ".............KDDDMDDDDDDK...KDDK......",
    ".............KKDDDDDDDKK.....KK.......",
    "...............KKsssKK................",
    "................KsssK.................",
]


def her(frames, offs):
    out = []
    for k, s in enumerate(frames):
        dx, dy = offs[k]
        f = remap_her(s)
        clear_head(f, lambda c, y: (y <= 19 + dy) or (y <= 20 + dy and c <= 20 + dx))
        if k < 4:
            stamp(f, HER_HEAD, 8, dx, dy)
        else:
            stamp(f, [HER_BACK4, HER_BACK5, HER_BACK5][k - 4], 8, dx, dy)
        out.append(f)
    return out


LAMP = [  # storm lantern hung from the front of the handlebar; top-left at x = 8, y = 26
    "..KK..",
    ".KGGK.",
    "KWWYKK",
    "KWYYK.",
    "KYYOK.",
    ".KKK..",
]
LAMP_X, LAMP_Y = 8, 26


def lamp(frames):
    """Lantern + a dithered glow on the empty pixels around it (bigger and smaller by turns = flicker)."""
    cx, cy = LAMP_X + 2.0, LAMP_Y + 3.5
    out = []
    for k, f in enumerate(frames):
        f = f.copy()
        big = (k % 2 == 0)
        r1, r2, r3 = (2.6, 5.2, 7.4) if big else (2.2, 4.4, 6.2)
        for y in range(64):
            for x in range(64):
                if f[y, x] != 0:
                    continue
                dx = (x - cx) * (0.72 if x < cx else 1.25)      # reaches further ahead of the bike
                dy = (y - cy) * 1.05
                d = (dx * dx + dy * dy) ** 0.5
                if d <= r1:
                    f[y, x] = 13
                elif d <= r2 and (x + y) % 2 == 0:
                    f[y, x] = 13
                elif d <= r3 and (x + 2 * y + (0 if big else 2)) % 4 == 0:
                    f[y, x] = 13
        for j, row in enumerate(LAMP):
            for i, ch in enumerate(row):
                if ch != '.':
                    f[LAMP_Y + j, LAMP_X + i] = CH[ch]
        out.append(f)
    return out


def save_sheet(frames, path):
    a = np.concatenate(frames, 0).astype(np.uint8)
    im = Image.fromarray(a, 'P')
    flat = []
    for c in PAL:
        flat += list(c)
    im.putpalette(flat)
    im.save(path)


def preview(sets, path, scale=6, bg=(74, 189, 172)):
    rows = []
    for frames in sets:
        w = len(frames) * (64 * scale + 4) + 4
        r = Image.new('RGB', (w, 64 * scale + 8), (30, 30, 36))
        for k, f in enumerate(frames):
            rgb = np.zeros((64, 64, 3), np.uint8)
            for i, c in enumerate(PAL):
                rgb[f == i] = c
            rgb[f == 0] = bg
            r.paste(Image.fromarray(rgb).resize((64 * scale, 64 * scale), Image.NEAREST), (4 + k * (64 * scale + 4), 4))
        rows.append(r)
    W = max(r.width for r in rows)
    out = Image.new('RGB', (W, sum(r.height for r in rows)), (30, 30, 36))
    y = 0
    for r in rows:
        out.paste(r, (0, y))
        y += r.height
    out.save(path)


ICON_PAL = [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (140, 82, 63), (120, 72, 48),
            (72, 40, 32), (168, 112, 64), (43, 38, 35), (240, 128, 56), (176, 72, 40), (128, 128, 136),
            (184, 184, 192), (224, 176, 72), (255, 255, 255), (0, 0, 0)]
ICH = {'.': 0, 'S': 1, 's': 2, 't': 3, 'B': 4, 'M': 5, 'D': 6, 'H': 7, 'K': 8, 'O': 9, 'R': 10, 'G': 11, 'L': 12,
       'Y': 13, 'W': 14, 'X': 15}
HIM_ICON = [
    "................",
    ".....K..K..K....",
    "....KMKKMKKMK...",
    "...KMHMMHMMMDK..",
    "..KMHHMMMMMDMDK.",
    "..KKKKKMMKKKKDK.",
    ".KKOWOKRRKOWOKK.",
    ".KMKKKKMMKKKKMK.",
    ".BsMSSMSSMSSMsB.",
    ".BsSSXSSSSXSSsB.",
    "..BSSXSssSXSSB..",
    "..BtSSSssSSStB..",
    "...BtSSSSSStB...",
    "...KGGBttBGGK...",
    ".....KGLLGK.....",
    "................",
]
HER_ICON = [
    "................",
    "...........KK...",
    ".....KKKK.KDMK..",
    "...KKDDMDKKGDMK.",
    "..KDMMDDDDDKDDK.",
    ".KDMDDDDDDMDKDK.",
    ".KDDDDsDDDDDDK..",
    ".KDDsSSsDDsDDK..",
    ".KDsSSSSSSSsDK..",
    ".KDSSXSSSSXSDK..",
    ".KDtSXSssSXtDK..",
    ".KDBtSSssStBDK..",
    "..KKBtSSSStBKK..",
    "....KBttttBK....",
    ".....KKKKKK.....",
    "................",
]


def icon(rows, path):
    a = np.array([[ICH[c] for c in r] for r in rows], np.uint8)
    assert a.shape == (16, 16), a.shape
    im = Image.fromarray(a, 'P')
    flat = []
    for c in ICON_PAL:
        flat += list(c)
    im.putpalette(flat)
    im.save(path)
    return im


def composite(frames, bike, scale, bg=(74, 189, 172)):
    """rider frames over the bicycle sprite (drawn 8 px lower, behind the rider), as in the game."""
    tiles = []
    for k, f in enumerate(frames):
        canvas = np.zeros((64, 64), np.uint8)
        b = bike[k % len(bike)]
        canvas[24:56] = b
        canvas[f != 0] = f[f != 0]
        rgb = np.zeros((64, 64, 3), np.uint8)
        for i, c in enumerate(PAL):
            rgb[canvas == i] = c
        rgb[canvas == 0] = bg
        tiles.append(Image.fromarray(rgb).resize((64 * scale, 64 * scale), Image.NEAREST))
    out = Image.new('RGB', (len(tiles) * (64 * scale + 2) + 2, 64 * scale + 4), (30, 30, 36))
    for k, t in enumerate(tiles):
        out.paste(t, (2 + k * (64 * scale + 2), 2))
    return out


def build():
    bc, mc = stock('brendan_credits'), stock('may_credits')
    HIM_OFF = [(0, 0), (-1, 1), (-1, 2), (-1, 1), (0, 0), (0, 0), (0, 0)]
    HER_OFF = [(0, 0), (-1, 0), (-1, 0), (0, 0), (0, 0), (0, 0), (0, 1)]
    return lamp(him(bc, HIM_OFF)), lamp(her(mc, HER_OFF))


if __name__ == '__main__':
    hc, sc = build()
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        preview([hc, sc], sys.argv[2], 4)
        sys.exit(0)
    d = f'{REPO}/graphics/intro/scene_2'
    save_sheet(hc[:4], f'{d}/brendan.png')
    save_sheet(sc[:4], f'{d}/may.png')
    save_sheet(hc, f'{d}/brendan_credits.png')
    save_sheet(sc, f'{d}/may_credits.png')
    with open(f'{d}/player.pal', 'w', newline='') as fh:
        fh.write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in PAL))
    icon(HIM_ICON, f'{REPO}/graphics/pokenav/region_map/brendan_icon.png')
    icon(HER_ICON, f'{REPO}/graphics/pokenav/region_map/may_icon.png')
    print('wrote 4 rider sheets, player.pal, 2 map icons')
