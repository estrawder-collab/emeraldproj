#!/usr/bin/env python3
"""Ashen Requiem: NIGHT wild POKeMON (OW_TIME_OF_DAY_ENCOUNTERS).

Re-runnable. For each route in NIGHT, writes a `<base_label>_Night` land list right after the route's own entry in
src/data/wild_encounters.json: a copy of the day list with a few classic places (0-11) swapped for night species. The
swapped place keeps its level range (a level belongs to the route). Places 12+ (the Cinderhall species) are copied as
they are, so those stay just as common at night. Only land lists: water, fishing, Rock Smash and the DexNav hidden row
fall back to the day tables (expansion falls back per area when a time has no list).

The engine reads a table for TIME_NIGHT from any label ending in _Night; every other time falls back to
OW_TIME_OF_DAY_FALLBACK (TIME_MORNING) = the plain label. RUN IT AFTER any generator that rewrites these routes' land
lists (add_species.py, gen_wild_review.py, the map generators): it rebuilds every night list from the day list.
The Return quest's lines (Budew, Cacnea, Natu, Shinx, Swablu, Phantump) are never swapped out.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, 'src/data/wild_encounters.json')

# map -> {classic place: night species}
NIGHT = {
    'MAP_SALTGATE_DOCKS':  {2: 'HOOTHOOT', 3: 'RATTATA_ALOLA', 7: 'SPINARAK', 9: 'HOOTHOOT', 11: 'GASTLY'},
    'MAP_OLD_RAIL_BRIDGE': {2: 'HOOTHOOT', 3: 'NOIBAT', 6: 'DUSKULL', 9: 'MISDREAVUS', 11: 'GASTLY'},
    'MAP_WITHERED_WALK':   {2: 'VOLBEAT', 4: 'HOOTHOOT', 7: 'ILLUMISE', 10: 'MORELULL'},
    'MAP_GLASSFIELDS':     {2: 'YAMASK_GALAR', 7: 'SABLEYE', 9: 'GOLETT'},
    'MAP_OLD_HIGHWAY':     {0: 'DRIFLOON', 2: 'NOIBAT', 4: 'HOUNDOUR', 7: 'MURKROW', 8: 'MISDREAVUS'},
    'MAP_FLOODGATE_ROAD':  {1: 'STUNKY', 3: 'PURRLOIN', 9: 'INKAY', 10: 'DUSCLOPS'},
    'MAP_HOLLOW_WOOD':     {3: 'GOURGEIST', 7: 'DUSCLOPS', 11: 'SPIRITOMB'},
    'MAP_PYLON_WALK':      {0: 'NOIVERN', 1: 'HONCHKROW', 7: 'DRIFBLIM'},
    'MAP_SPIRE_ROAD':      {1: 'MORGREM', 5: 'HATTREM', 6: 'SABLEYE', 9: 'MISMAGIUS'},
}
KEEP = {'SPECIES_BUDEW', 'SPECIES_CACNEA', 'SPECIES_NATU', 'SPECIES_SHINX', 'SPECIES_SWABLU', 'SPECIES_PHANTUMP'}


def main():
    check = '--check' in sys.argv
    d = json.load(open(PATH))
    group = next(g for g in d['wild_encounter_groups'] if g['label'] == 'gWildMonHeaders')
    enc = [e for e in group['encounters'] if not e.get('base_label', '').endswith('_Night')]
    out, made = [], []
    for e in enc:
        out.append(e)
        swaps = NIGHT.get(e.get('map'))
        if not swaps:
            continue
        land = e['land_mons']
        mons = [dict(m) for m in land['mons']]
        for place, sp in swaps.items():
            assert mons[place]['species'] not in KEEP, (e['map'], place, mons[place]['species'])
            mons[place]['species'] = 'SPECIES_' + sp
        night_land = {k: v for k, v in land.items() if k != 'mons'}
        night_land['mons'] = mons
        out.append({'map': e['map'], 'base_label': e['base_label'] + '_Night', 'land_mons': night_land})
        made.append(e['map'])
    missing = set(NIGHT) - set(made)
    assert not missing, missing
    if check:
        old = [x for x in group['encounters']]
        print('up to date' if old == out else 'night lists differ: re-run')
        return
    group['encounters'] = out
    with open(PATH, 'w') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print('night lists for', len(made), 'routes')


if __name__ == '__main__':
    main()
