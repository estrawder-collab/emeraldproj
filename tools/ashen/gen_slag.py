#!/usr/bin/env python3
"""Ashen Requiem: SLAG LUMPS to break for loot (expansion 1.18's Rock Smash item drops, OW_ROCK_SMASH_ITEMS GEN_4).

Before this the whole game had one breakable rock (North Reach 26,51). Each lump here is an ordinary breakable rock
(EventScript_RockSmash: SLEDGEHAMMER, walk-into, or a POKeMON's ROCK SMASH) placed by gen_letters.place on open
ground with all eight neighbours walkable, so a lump never closes a path, and out of trainer sight. Lumps come back
every time the map loads (no flag), as in Gen 4; the loot table is in src/data/rock_smash_items.h (25% a lump).
Re-runnable: objects are replaced by local id. Run check_maps.py after it."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import gen_letters as gl  # noqa: E402

# map -> target spots (the nearest good cell to each is used)
SPOTS = {
    'Glassfields': [(20, 86), (14, 60), (22, 30), (30, 120)],
    'TheKiln': [(4, 20), (8, 21)],
    'FurnaceTunnels': [(18, 30), (6, 14), (28, 4)],
    'OldHighway': [(26, 15), (80, 4)],
}


def main():
    # the one rock that was already there
    p = 'data/maps/NorthReach/map.json'
    j = json.load(open(p))
    for o in j['object_events']:
        if o.get('script') == 'EventScript_RockSmash':
            o['rock_smash_item_table'] = 'ROCK_SMASH_ITEM_TABLE_DEFAULT'
    open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    for m, spots in SPOTS.items():
        for i, t in enumerate(spots, 1):
            lid = 'LOCALID_SLAG_%s_%d' % (gl.lid_of(m)[len('LOCALID_LETTER_'):], i)
            gl.place(m, lid, 'OBJ_EVENT_GFX_BREAKABLE_ROCK', t, 'EventScript_RockSmash',
                     ok_beh=('MB_NORMAL', 'MB_SAND', 'MB_DEEP_SAND', 'MB_CAVE', 'MB_ASHGRASS'))
        # place() caches each map's json, so set the rock fields once all of a map's lumps are down
        p = 'data/maps/%s/map.json' % m
        j = json.load(open(p))
        for o in j['object_events']:
            if str(o.get('local_id', '')).startswith('LOCALID_SLAG_'):
                o['movement_type'] = 'MOVEMENT_TYPE_NONE'
                # named table: without one the engine asserts (dev builds stop on an error screen)
                o['rock_smash_item_table'] = 'ROCK_SMASH_ITEM_TABLE_DEFAULT'
        open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')

if __name__ == '__main__':
    main()
