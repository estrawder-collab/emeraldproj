#!/usr/bin/env python3
"""Ashen Requiem: field objects in burnt-zone style (re-runnable from REV; run from the repo root).

  ITEM BALL (ball_poke.png, frames 0-2; the Poke Ball frames 3-4 stay for the opening animation that shares the sheet):
    a canvas supply satchel with a flap, strap and an pale Lantern Press tag, drawn in npc_3's colours.
  CUT TREE (cuttable_tree.png): the green bush's indices remapped to dark browns: a charred thornbush (the cut frames too).
  ROCK SMASH ROCK + STRENGTH BOULDER: grey slag with ember flecks, moved from the NPC_1 palette (olive) to NPC_3 (greys +
    ember), so the burn-zone palette (npc_3_ash) greys them further.
"""
import io, re, subprocess
from PIL import Image

REV = 'c54e470b'
D = 'graphics/object_events/pics/misc/'


def git_png(path):
    return Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True).stdout))


# 12x11 leather satchel, npc_3 indices: . clear, O outline 15, D shade 13, B body 12, L flap 11, H highlight 3, T tag 14, t 5
SATCHEL = [
    "....OOOO....",
    "...OD..DO...",
    ".OOOOOOOOOO.",
    "OLLLLLLLLLBO",
    "OLHHHHHHHLBO",
    "OBLLLDDLLBDO",
    "OBBBBTTBBBDO",
    "OBBBBTtBBBDO",
    "OBBBBBBBBDDO",
    ".ODDDDDDDDO.",
    "..OOOOOOOO..",
]
KEY = {'.': 0, 'O': 15, 'D': 13, 'B': 12, 'L': 11, 'H': 3, 'T': 14, 't': 5}


def satchel(im):
    px = im.load()
    for f in range(3):
        for y in range(32):
            for x in range(16):
                px[f * 16 + x, y] = 0
        for r, row in enumerate(SATCHEL):
            for c, ch in enumerate(row):
                px[f * 16 + 2 + c, 20 + r] = KEY[ch]
    return im


def remap(im, table):
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            px[x, y] = table.get(px[x, y], px[x, y])
    return im


def flecks(im, n_frames, w):
    """Ember pixels on mid-grey cells that sit next to the dark shade (cracks), a few per frame."""
    px = im.load()
    for f in range(n_frames):
        got = 0
        for y in range(2, im.height - 2):
            for x in range(f * w + 2, f * w + w - 2):
                if px[x, y] == 6 and px[x + 1, y] == 7 and px[x, y + 1] == 7 and (x * 3 + y) % 5 == 0 and got < 3:
                    px[x, y] = 11; got += 1
    return im


def main():
    satchel(git_png(D + 'ball_poke.png')).save(D + 'ball_poke.png')
    remap(git_png(D + 'cuttable_tree.png'), {8: 6, 9: 4, 10: 13}).save(D + 'cuttable_tree.png')
    flecks(remap(git_png(D + 'breakable_rock.png'), {11: 5, 12: 6, 13: 7}), 1, 16).save(D + 'breakable_rock.png')
    flecks(remap(git_png(D + 'pushable_boulder.png'), {11: 5, 12: 6, 13: 7}), 1, 16).save(D + 'pushable_boulder.png')
    p = 'src/data/object_events/object_event_graphics_info.h'
    s = open(p).read()
    for name in ('BreakableRock', 'PushableBoulder'):
        s = re.sub(r'(gObjectEventGraphicsInfo_%s = \{\n    \.tileTag = TAG_NONE,\n    \.paletteTag = )OBJ_EVENT_PAL_TAG_NPC_1' % name,
                   r'\1OBJ_EVENT_PAL_TAG_NPC_3', s)
        assert re.search(r'gObjectEventGraphicsInfo_%s = \{\n    \.tileTag = TAG_NONE,\n    \.paletteTag = OBJ_EVENT_PAL_TAG_NPC_3' % name, s), name
    open(p, 'w').write(s)
    print('field objects written')


if __name__ == '__main__':
    main()
