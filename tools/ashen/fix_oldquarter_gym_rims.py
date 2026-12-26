"""Old Quarter gym: clean up the outline pieces the autotiler left floating in the void (playtest, Dec 2026).

Stray frame lines (the stage's outer frame, the right-hand double frame, short stubs under corners) are removed and
the wall blocks get their missing right-hand top corners (204 would be a plaque, so left ends stay open). Only metatile ids change; collision and elevation bits stay.
Re-runnable: each edit checks the cell's current id (old or new) first.
"""
import json, struct, os
os.chdir(os.path.join(os.path.dirname(__file__), '..', '..'))
lay = [x for x in json.load(open('data/layouts/layouts.json'))['layouts'] if x.get('id') == 'LAYOUT_OLD_QUARTER_GYM'][0]
W, H = lay['width'], lay['height']
path = lay['blockdata_filepath']
d = bytearray(open(path, 'rb').read())

EDITS = []
# the stage's outer frame (row 0 and column 0 of vanilla Dewford's room frame)
EDITS += [((x, 0), 0x239 if x else 0x238, 0x208) for x in range(7)]
EDITS += [((0, 1), 0x221, 0x20C), ((0, 2), 0x229, 0x20C), ((0, 3), 0x229, 0x20C), ((0, 4), 0x229, 0x20C),
          ((0, 5), 0x231, 0x214), ((0, 6), 0x20F, 0x208), ((1, 7), 0x207, 0x208)]
# frame corners that should be plain corners, and the stubs under them
EDITS += [((2, 9), 0x231, 0x214), ((2, 10), 0x20F, 0x208), ((3, 11), 0x208, 0x207),
          ((6, 13), 0x231, 0x214), ((6, 14), 0x20F, 0x208),
          ((1, 19), 0x231, 0x214), ((1, 20), 0x20F, 0x208), ((9, 20), 0x208, 0x207),
          ((14, 6), 0x207, 0x208), ((14, 10), 0x20F, 0x208), ((16, 14), 0x208, 0x207),
          ((9, 26), 0x208, 0x207), ((9, 27), 0x208, 0x20F)]
EDITS += [((6, 6), 0x20E, 0x217), ((3, 9), 0x21B, 0x222), ((2, 19), 0x21B, 0x222)]
# the right-hand double frame -> a single wall line
EDITS += [((17, y), 0x228, 0x20F) for y in range(5, 13)]

n = 0
for (x, y), old, new in EDITS:
    o = (y * W + x) * 2
    v = struct.unpack_from('<H', d, o)[0]
    m = v & 0x3FF
    if m == new:
        continue
    assert m == old, ((x, y), hex(m), hex(old))
    struct.pack_into('<H', d, o, (v & ~0x3FF) | new)
    n += 1
open(path, 'wb').write(d)
print(n, 'cells changed')
