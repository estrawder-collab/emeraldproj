#!/usr/bin/env python3
"""Ashen Requiem: the RAFT you ride on water (replaces the surf blob, graphics/field_effects/pics/surf_blob.png).

The vanilla blob is drawn with the PLAYER's palette; the raft gets its own (graphics/object_events/palettes/ashen_raft.pal,
OBJ_EVENT_PAL_TAG_ASHEN_RAFT 0x1178, loaded in FldEff_SurfBlob): 1-2 light (plank tops), 3 mid, 4 dark (seams, sides),
9 rope, 15 outline. The script also writes that palette and its C plumbing (idempotent).
Three 32x32 frames like vanilla: facing south, facing north, facing west (east = the west frame flipped).
Re-runnable: draws from scratch.
"""
import os
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
OUT = os.path.join(ROOT, 'graphics/field_effects/pics/surf_blob.png')
HI, LIGHT, MID, DARK, ROPE, INK = 1, 2, 3, 4, 9, 15


def frame_front(north=False):
    """Logs run away from the viewer (front/back view): five logs side by side, two lashed crossbeams."""
    f = [[0] * 32 for _ in range(32)]
    x0, x1, y0, y1 = 4, 27, 15, 27          # deck
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            i = (x - x0) % 5                # 5-px logs
            f[y][x] = [DARK, LIGHT, HI if y < y0 + 4 else LIGHT, MID, MID][i]
    # log ends along the front edge (rounded, cut wood)
    for x in range(x0, x1 + 1):
        i = (x - x0) % 5
        f[y1 + 1][x] = [INK, MID, LIGHT, MID, DARK][i]
        f[y1 + 2][x] = [0, INK, DARK, INK, 0][i] if i in (1, 2, 3) else 0
    # crossbeams (darker poles) with rope at the ends
    for by in ((y0 + 2, y1 - 2) if not north else (y0 + 3, y1 - 3)):
        for x in range(x0 - 1, x1 + 2):
            f[by][x] = DARK
            f[by + 1][x] = MID if x0 <= x <= x1 else DARK
        for x in (x0 + 1, x1 - 1):
            f[by][x] = ROPE
            f[by + 1][x] = ROPE
    outline(f)
    return f


def frame_side():
    """Facing west: the logs run left-right, their cut ends face forward (left)."""
    f = [[0] * 32 for _ in range(32)]
    x0, x1, y0, y1 = 3, 28, 16, 28
    for y in range(y0, y1 + 1):
        i = (y - y0) % 4                    # 4-px logs stacked toward the viewer
        for x in range(x0, x1 + 1):
            f[y][x] = [LIGHT, HI if y < y0 + 4 else LIGHT, MID, DARK][i]
        # rounded log end at the front
        f[y][x0] = [MID, LIGHT, MID, INK][i]
        f[y][x0 + 1] = [LIGHT, MID, DARK, DARK][i] if i != 3 else DARK
    # side of the bottom log (thickness toward the viewer)
    for x in range(x0 + 1, x1 + 1):
        f[y1 + 1][x] = DARK
    for bx in (x0 + 6, x1 - 5):
        for y in range(y0 - 1, y1 + 2):
            f[y][bx] = DARK
            f[y][bx + 1] = MID if y0 <= y <= y1 else DARK
        for y in (y0 + 1, y1 - 1):
            f[y][bx] = ROPE
            f[y][bx + 1] = ROPE
    outline(f)
    return f


def outline(f):
    """Ink every transparent pixel that touches the raft (4-neighbour), like Gen 3 sprite outlines."""
    h, w = len(f), len(f[0])
    add = []
    for y in range(h):
        for x in range(w):
            if f[y][x] == 0 and any(0 <= y + dy < h and 0 <= x + dx < w and f[y + dy][x + dx] not in (0, INK)
                                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                add.append((x, y))
    for x, y in add:
        f[y][x] = INK


PAL = [(115, 197, 164), (214, 180, 124), (184, 146, 96), (146, 108, 70), (98, 68, 46), (0, 0, 0), (0, 0, 0), (0, 0, 0),
       (0, 0, 0), (200, 188, 156), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (40, 28, 24)]
PALFILE = os.path.join(ROOT, 'graphics/object_events/palettes/ashen_raft.pal')


def sub(path, old, new):
    s = open(path).read()
    if new in s:
        return
    assert old in s, (path, old)
    open(path, 'w').write(s.replace(old, new, 1))


def plumbing():
    with open(PALFILE, 'w') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in PAL))
    sub(os.path.join(ROOT, 'include/constants/event_objects.h'),
        '#define OBJ_EVENT_PAL_TAG_ASHEN_NURSE    0x1176 // Ashen Requiem (gen_clinic_people.py)\n',
        '#define OBJ_EVENT_PAL_TAG_ASHEN_NURSE    0x1176 // Ashen Requiem (gen_clinic_people.py)\n'
        '#define OBJ_EVENT_PAL_TAG_ASHEN_RAFT     0x1178 // Ashen Requiem (gen_raft_sprite.py)\n')
    sub(os.path.join(ROOT, 'src/data/object_events/object_event_graphics.h'),
        'const u16 gObjectEventPal_AshenClerk[]',
        'const u16 gObjectEventPal_AshenRaft[] = INCGFX_U16("graphics/object_events/palettes/ashen_raft.pal", ".gbapal");\n'
        'const u16 gObjectEventPal_AshenClerk[]')
    sub(os.path.join(ROOT, 'src/event_object_movement.c'),
        '    {gObjectEventPal_AshenNurse, OBJ_EVENT_PAL_TAG_ASHEN_NURSE},\n',
        '    {gObjectEventPal_AshenNurse, OBJ_EVENT_PAL_TAG_ASHEN_NURSE},\n'
        '    {gObjectEventPal_AshenRaft, OBJ_EVENT_PAL_TAG_ASHEN_RAFT},\n')
    sub(os.path.join(ROOT, 'src/field_effect_helpers.c'),
        '        sprite->oam.paletteNum = LoadPlayerObjectEventPalette(gSaveBlock2Ptr->playerGender);\n',
        '        sprite->oam.paletteNum = LoadObjectEventPalette(OBJ_EVENT_PAL_TAG_ASHEN_RAFT); // Ashen Requiem: the RAFT\n')


def main():
    plumbing()
    pal = [v for c in PAL for v in c]
    im = Image.new('P', (96, 32), 0)
    im.putpalette(pal)
    for n, fr in enumerate((frame_front(), frame_front(north=True), frame_side())):
        for y in range(32):
            for x in range(32):
                im.putpixel((n * 32 + x, y), fr[y][x])
    im.save(OUT)
    print('wrote', OUT)


if __name__ == '__main__':
    main()
