#!/usr/bin/env python3
"""Ashen Requiem: the COVENANT's grey robes, map sprites (round 2, Dec 2026).

A person's shape: a hooded head (face in the opening), a pinch at the neck, shoulders and sleeves held a little off the
body, a cord belt, a robe that flares at the hem. The ranked robe adds an ember stole.
Round 3: the three heads (pointed hood, face hidden in shadow, two ember eyes) are taken pixel for pixel from a Retro
Diffusion draft (rd_animation__small_sprites, 32x32, request ea292374, $0.07; rd_hood_draft.png beside this file), rows
7-15 of its down / up / left frames, mapped onto this palette. Writes ashen_robe.png /
ashen_robe_rank.png / ashen_robe.pal (9 frames of 16x32: down, up, left, then two steps each) into the folder given
(default: graphics/object_events/pics/people + palettes). `--preview out.png` writes an 8x preview instead.
"""
import os
import sys
from PIL import Image

PAL = {
    '.': (115, 197, 164),  # transparent
    'o': (40, 34, 34),     # outline
    'D': (80, 74, 72),     # robe greys, dark to light
    'M': (114, 108, 104),
    'L': (152, 146, 138),
    'W': (190, 184, 174),
    'H': (52, 46, 46),     # inside of the hood
    's': (222, 178, 142),  # skin
    'k': (172, 122, 96),
    'e': (34, 28, 30),     # eyes
    'c': (176, 146, 100),  # cord
    'E': (222, 108, 42),   # ember
    'r': (146, 60, 30),    # ember shade
}
ORDER = list(PAL)

HEAD_DOWN = [
    ".......oo.......",
    "......oWMo......",
    ".....oWLDMo.....",
    "....oLLooMMo....",
    "....oMooooHo....",
    "....ooEooEoo....",
    "...oDoEooEoDo...",
    "...oDooooooDo...",
    "...oHMooooMHo...",
]
BODY_DOWN = [
    "..ooDMLLLLMDoo..",
    ".oDDMLLWWLLMDDo.",
    ".oDMoLLWLLLoMDo.",
    ".oDMoLLWLLLoMDo.",
    ".oDMoccEEccoMDo.",
    ".oDMoLcWLcLoMDo.",
    ".oskoLLWLLMokso.",
    "..ooLLLWLLMMoo..",
    "...oLLLWLLMMo...",
    "..oLLLLWLLLMMo..",
    "..oLLLWLLLLMDo..",
    ".oLLLLWLLLMMDDo.",
    ".oDDMDDMMDDMDDo.",
    "..oooooooooooo..",
]
HEAD_UP = [
    ".......oo.......",
    "......oWLo......",
    ".....oDWWMo.....",
    ".....oDWWMo.....",
    "....oHLWLMHo....",
    "...oDMLWLMDHo...",
    "...oMLLMMMMDo...",
    "...oHHHHHHHHo...",
    "...ooHooooHoo...",
]
BODY_UP = [
    "..ooDMLLLLMDoo..",
    ".oDDMLLLLLLMDDo.",
    ".oDMoLLWLLLoMDo.",
    ".oDMoLLWLLLoMDo.",
    ".oDMoccccccoMDo.",
    ".oDMoLLWLLLoMDo.",
    ".oDDoLLWLLMoDDo.",
    "..ooLLLWLLMMoo..",
    "...oLLLWLLMMo...",
    "..oLLLLWLLLMMo..",
    "..oLLLWLLLLMDo..",
    ".oLLLLWLLLMMDDo.",
    ".oDDMDDMMDDMDDo.",
    "..oooooooooooo..",
]
HEAD_LEFT = [
    "........oooo....",
    "......ooLWLDo...",
    ".....oMWWWMDo...",
    ".....ooLLWMDo...",
    ".....oooMWMDo...",
    ".....ooEoLMHo...",
    ".....ooEoMHDo...",
    ".....ooooDHo....",
    ".....oooLDoHo...",
]
BODY_LEFT = [
    "....oDLLLMDoo...",
    "...oDMLWLLMDo...",
    "...oMLoWLLMDo...",
    "...oMLoWLLMDo...",
    "...occocccMDo...",
    "...oMLocLLMDo...",
    "...okso.LLMDo...",
    "...oooWLLLMDo...",
    "...oLLWLLLMMo...",
    "..oLLLWLLLLMDo..",
    "..oLLWLLLLMMDo..",
    "..oLLWLLLLMMDDo.",
    "..oDDMDDMDDMDDo.",
    "...ooooooooooo..",
]


def frame(head, body):
    rows = ['.' * 16] * (32 - len(head) - len(body)) + head + body
    assert len(rows) == 32 and all(len(r) == 16 for r in rows), [len(r) for r in rows]
    return [list(r) for r in rows]


def fix_left(rows):
    # the sleeve gap cell left '.' inside the outline in BODY_LEFT is the robe behind the hand
    for r in rows:
        for i, ch in enumerate(r):
            if ch == '.' and 0 < i < 15 and r[i - 1] in 'os' and r[i + 1] == 'L':
                r[i] = 'M'
    return rows


def sway(rows, dx):
    """a step: the bottom four rows (hem) swing dx pixels"""
    out = [r[:] for r in rows]
    for y in range(28, 32):
        src = rows[y]
        new = ['.'] * 16
        for x in range(16):
            sx = x - dx
            if 0 <= sx < 16:
                new[x] = src[sx]
        out[y] = new
    return out


RANK_SHADE = {'W': 'L', 'L': 'M', 'M': 'D', 'D': 'D'}


def ranked(rows, trim):
    """the ranked robe: a shade darker (charcoal) with ember trim at the collar, belt and hem"""
    out = []
    for y, r in enumerate(rows):
        row = []
        for x, ch in enumerate(r):
            if ch in RANK_SHADE:
                ch = RANK_SHADE[ch]
            if (y, x) in trim and ch not in 'o.sk':
                ch = 'E' if (x + y) % 3 else 'r'
            if ch == 'c' and y >= 18:
                ch = 'E'
            row.append(ch)
        out.append(row)
    return out


def trim_cells(rows):
    """collar = the first robe row under the hood; hem = the last robe row; plus one cell up the front (centre)"""
    cells = set()
    for x in range(16):
        if rows[18][x] not in 'o.':
            cells.add((18, x))
        if rows[30][x] not in 'o.':
            cells.add((30, x))
    return cells


def sheets():
    d = frame(HEAD_DOWN, BODY_DOWN)
    u = frame(HEAD_UP, BODY_UP)
    l = fix_left(frame(HEAD_LEFT, BODY_LEFT))
    plain = [d, u, l, sway(d, -1), sway(d, 1), sway(u, 1), sway(u, -1), sway(l, -1), sway(l, 1)]
    dr = ranked(d, trim_cells(d) | {(y, 7) for y in range(24, 30)} | {(y, 8) for y in range(24, 30)})
    ur = ranked(u, trim_cells(u))
    lr = ranked(l, trim_cells(l) | {(y, 5) for y in range(24, 30)})
    rank_frames = [dr, ur, lr, sway(dr, -1), sway(dr, 1), sway(ur, 1), sway(ur, -1), sway(lr, -1), sway(lr, 1)]
    return plain, rank_frames


def to_png(frames):
    im = Image.new('P', (16 * len(frames), 32))
    flat = [v for k in ORDER for v in PAL[k]] + [0, 0, 0] * (16 - len(ORDER))
    im.putpalette(flat)
    for i, f in enumerate(frames):
        for y, r in enumerate(f):
            for x, ch in enumerate(r):
                im.putpixel((i * 16 + x, y), ORDER.index(ch))
    return im


def main():
    plain, rank = sheets()
    a, b = to_png(plain), to_png(rank)
    if '--preview' in sys.argv:
        out = sys.argv[sys.argv.index('--preview') + 1]
        p = Image.new('RGB', (a.width * 8, 64 * 8 + 8), (60, 60, 60))
        p.paste(a.convert('RGB').resize((a.width * 8, 256), 0), (0, 0))
        p.paste(b.convert('RGB').resize((b.width * 8, 256), 0), (0, 264))
        p.save(out)
        return
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
    a.save(os.path.join(root, 'graphics/object_events/pics/people/ashen_robe.png'))
    b.save(os.path.join(root, 'graphics/object_events/pics/people/ashen_robe_rank.png'))
    with open(os.path.join(root, 'graphics/object_events/palettes/ashen_robe.pal'), 'w') as f:
        cols = [PAL[k] for k in ORDER] + [(0, 0, 0)] * (16 - len(ORDER))
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    print('wrote the robe sheets')


if __name__ == '__main__':
    main()
