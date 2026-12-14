#!/usr/bin/env python3
"""Ashen Requiem: HALCYON paid for the clinics and bought the marts, and its mark (a pale sun over three waves inside a
ring, the same mark as the HALCYON battle transition) is on them now.

  ROOFS: the Poke Ball emblem on every clinic and mart roof (General primary tiles 0x134 / 0x144, the left half of the
    emblem; the right half is the same tiles flipped) is redrawn as the mark in each roof's own palette.
  CLINIC SIGN: "P.C" (tiles 0x147 / 0x148) reads CARE, in the MART sign's letters.
  FLOORS: a 2x2 seal is inlaid in the floor of LAYOUT_ASHEN_CLINIC (6-7, 6-7) and LAYOUT_ASHEN_MART (5-6, 6-7, above
    the mat), as new metatiles in gTileset_PokemonCenter / gTileset_Shop drawn with their floor palette (6).

Re-runnable: the primary tiles are read from git REV; the floor metatiles are added with tsedit (deduplicated).
Run it AFTER gen_clinic_mart.py (which rewrites both layouts) and gen_room_palettes.py.
"""
import io, math, os, subprocess, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
from tsedit import TilesetEditor, layouts_json
from mapedit import Layout

REV = 'c54e470b'
GEN_TILES = 'data/tilesets/primary/general/tiles.png'

# --- roof emblem: left 8 columns of the 16x14 mark (the right half is the mirror), rows 9-22 of the roof block
ROOF = [".....RRR",
        "...RRLLL",
        "..RLLddd",
        ".RLddd11",
        "RLddd111",
        "RLdd1111",
        "RLd22222",
        "RLdddddd",
        "RLd222d2",
        "RLdddddd",
        ".RL222d2",
        "..RLLddd",
        "...RRLLL",
        ".....RRR"]
ROOF_IDX = {'R': 7, 'L': 3, 'd': 7, '1': 1, '2': 3}

# --- clinic sign letters (3x5; rows 0-2 ink 13 on white 1, rows 3-4 ink 14 on 2; 11 = anti-alias corner)
LETTERS = {'C': ["bxx", "x..", "x..", "x..", "bxx"],
           'A': ["bxb", "x.x", "x.x", "xxx", "x.x"],
           'R': ["xxb", "x.x", "x.x", "xxb", "x.x"],
           'E': ["xxx", "x..", "xx.", "x..", "xxx"]}


def tile_xy(t):
    return (t % 16) * 8, (t // 16) * 8


def roofs_and_sign():
    im = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', '%s:%s' % (REV, GEN_TILES)])))
    px = im.load()
    for r, row in enumerate(ROOF):
        y = 9 + r                                 # roof block row 9..22
        t, ty = (0x134, y - 8) if y < 16 else (0x144, y - 16)
        bx, by = tile_xy(t)
        for x, ch in enumerate(row):
            if ch == '.':
                if px[bx + x, by + ty] not in (14, 6, 7):
                    px[bx + x, by + ty] = 14
            else:
                px[bx + x, by + ty] = ROOF_IDX[ch]
    word = 'CARE'
    for i, ch in enumerate(word):
        for ry in range(5):
            for cx in range(3):
                col = 1 + i * 4 + cx                  # sign columns 0..15 across tiles 0x147 | 0x148
                t = 0x147 if col < 8 else 0x148
                bx, by = tile_xy(t)
                v = LETTERS[ch][ry][cx]
                ink = 13 if ry < 3 else 14
                bg = 1 if ry < 3 else 2
                px[bx + col % 8, by + ry] = {'x': ink, 'b': 11 if ry < 3 else 14, '.': bg}[v]
        # gaps between letters
    for col in (0, 4, 8, 12):
        t = 0x147 if col < 8 else 0x148
        bx, by = tile_xy(t)
        for ry in range(5):
            px[bx + col % 8, by + ry] = 1 if ry < 3 else 2
    im.save(GEN_TILES)


def seal_pixels(floor, cols):
    """32x32 colour indices: the floor pattern with the mark inlaid."""
    out = [[floor[y % 16][x % 16] for x in range(32)] for y in range(32)]
    cx = cy = 15.5
    for y in range(32):
        for x in range(32):
            d = math.hypot(x - cx, y - cy)
            if 13.6 <= d < 14.8:
                out[y][x] = cols['out']
            elif 11.8 <= d < 13.6:
                out[y][x] = cols['ring']
            elif 11.0 <= d < 11.8:
                out[y][x] = cols['out']
            elif d < 11.0:
                out[y][x] = cols['fill']
                ds = math.hypot(x - cx, y - 17.0)
                if y < 17 and ds < 7.2:                       # the sun
                    out[y][x] = cols['sun_hi'] if math.hypot(x - cx + 1.5, y - 13.5) < 3.2 else cols['sun']
                elif 17 <= y < 19:                            # horizon
                    out[y][x] = cols['wave']
                else:
                    for k, yy in enumerate((21.0, 24.0, 27.0)):
                        if abs(y - (yy + 1.1 * math.sin((x - cx) / 2.0 + k * 1.3))) < 0.75:
                            out[y][x] = cols['wave']
    return out


SEALS = [
    ('LAYOUT_ASHEN_CLINIC', 0x202, (6, 6), dict(out=1, ring=13, fill=10, sun=14, sun_hi=8, wave=15)),
    ('LAYOUT_ASHEN_MART', 0x201, (5, 6), dict(out=1, ring=14, fill=7, sun=10, sun_hi=4, wave=12)),
]


def floors():
    lj = layouts_json()
    for lid, floor_mid, (x0, y0), cols in SEALS:
        l = lj[lid]
        L = Layout(lid)                                  # put plain floor back first, so a re-run frees the old seal
        for qy in range(2):
            for qx in range(2):
                i = (y0 + qy) * L.W + x0 + qx
                L.a[i] = (L.a[i] & ~0x3FF) | floor_mid
        L.save()
        ed = TilesetEditor(l['primary_tileset'], l['secondary_tileset'])
        floor, pals = ed.layer_pixels(floor_mid, 0)
        pal = pals[0]
        seal = seal_pixels(floor, cols)
        for qy in range(2):
            for qx in range(2):
                pix = [[seal[qy * 16 + y][qx * 16 + x] for x in range(16)] for y in range(16)]
                ents = ed.put_layer(pix, [pal] * 4) + [0, 0, 0, 0]
                mid = ed.new_metatile(ents, ed.attr(floor_mid))
                i = (y0 + qy) * L.W + x0 + qx
                L.a[i] = (L.a[i] & ~0x3FF) | mid
        ed.save()
        L.save()
        print(lid, 'seal at', x0, y0)


if __name__ == '__main__':
    roofs_and_sign()
    floors()
