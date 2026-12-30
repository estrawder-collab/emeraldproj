#!/usr/bin/env python3
"""Ashen Requiem: the BATTLE FILE summary page's background tilemap (Dec 2026).

Built from the MOVES page's (graphics/summary_screen/page_battle_moves.bin): the two header bars lose their baked
"MOVES" / "DESCRIPTION" labels (window text is printed there instead), the move list box becomes plain ground (the view
window covers it), and the left EFFECT box (columns 0-9, rows 13-19, which the MOVES page only slides in while a move is
picked) is left out. Writes graphics/summary_screen/page_ashen_kit.bin. Re-runnable.
"""
import struct

SRC = 'graphics/summary_screen/page_battle_moves.bin'
DST = 'graphics/summary_screen/page_ashen_kit.bin'

t = list(struct.unpack('<1024H', open(SRC, 'rb').read()))


def at(r, c):
    return t[r * 32 + c]


def put(r, c, v):
    t[r * 32 + c] = v


fill_bar = at(3, 11)      # header bar fill (074)
plain = at(12, 11)        # plain ground (021)
assert fill_bar & 0x3FF == 0x074 and plain & 0x3FF == 0x021
for c in range(12, 21):   # "MOVES"
    assert 0x0C0 <= at(3, c) & 0x3FF <= 0x0C8
    put(3, c, fill_bar)
for c in range(12, 22):   # "DESCRIPTION"
    assert 0x0D0 <= at(14, c) & 0x3FF <= 0x0D9
    put(14, c, fill_bar)
for r in range(4, 12):    # the move list box: the view window lies over it
    for c in range(10, 30):
        put(r, c, plain)
for r in range(13, 20):   # the EFFECT box
    for c in range(0, 10):
        put(r, c, 0)
open(DST, 'wb').write(struct.pack('<1024H', *t))
print('wrote', DST)
