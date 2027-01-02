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

CINDERHALL FORMS (Jan 2027, the owner's "encounter rates by time of day" table in the project doc "Cinderhall
regional forms"): FORMS puts each form on classic places whose share comes closest to its day / night rate (dawn
and dusk use the day list). A form's place keeps the level of the species it replaced. The replaced species are kept in
tools/ashen/form_wild_slots.json, so a re-run puts them back first and then places the forms again. Water lists have
no night list: a water rate is used all day. Maps with no night list of their own get one (a copy of the day list).
The 12 March vigil (half of OLD CINDERHALL's land POKeMON are Cinderhall MAROWAK) is in src/wild_encounter.c
(AshenVigilSpecies).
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
# map -> [(species, area, day %, night %)]; ROUTE115 / 116 / 119 are the Seal ending's tables for North Reach,
# Old Cinderhall and Mirewood. Habitats with no wild list of their own (Saltgate's and Rustline's yards, the Kiln, the
# Brineworks, Gardenshade, Lanternrow, the Holding Camp) use the nearest route that has one.
FORMS = {
    'MAP_OLD_RAIL_BRIDGE':  [('ROOKIDEE_CINDERHALL', 'land', 15, 25), ('SKARMORY_CINDERHALL', 'land', 0, 5)],  # the rail yards
    'MAP_FURNACE_TUNNELS':  [('KOFFING_CINDERHALL', 'land', 10, 20), ('WEEZING_CINDERHALL', 'land', 0, 8)],  # under the Kiln
    'MAP_FLOODGATE_ROAD':   [('GRIMER_CINDERHALL', 'land', 10, 30)],             # the Brineworks' drains
    'MAP_SPILLWAY':         [('MUK_CINDERHALL', 'water', 10, 10)],
    'MAP_MIREWOOD':         [('PARAS_CINDERHALL', 'land', 10, 20), ('PARASECT_CINDERHALL', 'land', 0, 20)],
    'MAP_ROUTE119':         [('PARAS_CINDERHALL', 'land', 10, 20), ('PARASECT_CINDERHALL', 'land', 0, 20)],
    'MAP_NORTH_REACH':      [('TANGELA_CINDERHALL', 'land', 10, 25), ('TANGROWTH_CINDERHALL', 'land', 0, 4)],
    'MAP_ROUTE115':         [('TANGELA_CINDERHALL', 'land', 10, 25), ('TANGROWTH_CINDERHALL', 'land', 0, 4)],
    'MAP_OLD_CINDERHALL':   [('CUBONE_CINDERHALL', 'land', 10, 20), ('MAROWAK_CINDERHALL', 'land', 0, 10),
                             ('WEEZING_CINDERHALL', 'land', 0, 5), ('PORYGON_CINDERHALL', 'land', 0, 10),
                             ('PORYGON_Z_CINDERHALL', 'land', 0, 5)],
    'MAP_ROUTE116':         [('CUBONE_CINDERHALL', 'land', 10, 20), ('MAROWAK_CINDERHALL', 'land', 0, 10),
                             ('WEEZING_CINDERHALL', 'land', 0, 5), ('PORYGON_CINDERHALL', 'land', 0, 10),
                             ('PORYGON_Z_CINDERHALL', 'land', 0, 5)],
    'MAP_RELAY_INSIDE':     [('PORYGON_CINDERHALL', 'land', 0, 10), ('PORYGON_Z_CINDERHALL', 'land', 0, 5)],           # HALCYON NET's drives (for Lanternrow's terminals)
    'MAP_HALCYON_BAY':      [('CHINCHOU_CINDERHALL', 'water', 10, 10)],
    'MAP_HALCYON_BAY_UNDERWATER': [('LANTURN_CINDERHALL', 'water', 10, 10)],
}
SLOTS_FILE = os.path.join(ROOT, 'tools/ashen/form_wild_slots.json')
# first stages on late maps stay under their evolution level (owner, 2 Jan 2027): species -> (min, max); the places'
# own levels are kept in SLOTS_FILE under 'label:area:i:lv' and put back on a re-run
FORM_LEVELS = {'CUBONE_CINDERHALL': (22, 26), 'PARAS_CINDERHALL': (18, 22)}
LAND_SHARE = [16, 16, 8, 8, 8, 8, 5, 5, 4, 4, 1, 1]
LAND_TAKE = [4, 4, 2, 2, 2, 2]                 # the third row's places 12+j take from classic place j
WATER_SHARE = [56, 26, 5, 4, 1]
WATER_TAKE = [4, 4]


def shares(mons, area):
    share, take, n = (LAND_SHARE, LAND_TAKE, 12) if area == 'land' else (WATER_SHARE, WATER_TAKE, 5)
    out = list(share)
    for j, t in enumerate(take):
        if n + j < len(mons) and mons[n + j]['species'] != 'SPECIES_NONE':
            out[j] -= t
    return out


def place_form(mons, area, species, pct, locked):
    """put species on the free classic places whose share sums closest to pct (fewest places, then the rarest)"""
    if pct <= 0:
        return
    sh = shares(mons, area); n = len(sh)
    free = [i for i in range(n) if i not in locked and mons[i]['species'] not in KEEP]
    best = None
    for mask in range(1, 1 << len(free)):
        idx = [free[k] for k in range(len(free)) if mask >> k & 1]
        if len(idx) > 4: continue
        key = (abs(sum(sh[i] for i in idx) - pct), len(idx), -sum(idx))
        if best is None or key < best[0]: best = (key, idx)
    for i in best[1]:
        mons[i]['species'] = 'SPECIES_' + species; locked.add(i)


KEEP = {'SPECIES_BUDEW', 'SPECIES_CACNEA', 'SPECIES_NATU', 'SPECIES_SHINX', 'SPECIES_SWABLU', 'SPECIES_PHANTUMP'}


def form_day(e, forms, saved):
    """the day list (and water): place the forms, remembering what each place held"""
    locked = {'land': set(), 'water': set()}
    for sp, area, day, _ in forms:
        key = area + '_mons'
        if key not in e: continue
        mons = e[key]['mons']
        before = [m['species'] for m in mons]
        place_form(mons, area, sp, day, locked[area])
        for i, (a, b) in enumerate(zip(before, [m['species'] for m in mons])):
            if a != b: saved['%s:%s:%d' % (e['base_label'], area, i)] = a


def main():
    check = '--check' in sys.argv
    d = json.load(open(PATH))
    group = next(g for g in d['wild_encounter_groups'] if g['label'] == 'gWildMonHeaders')
    before = json.loads(json.dumps(group['encounters']))   # for --check (the restore below edits in place)
    # the Cinderhall forms: put back what they replaced last time (from the day lists; night lists are rebuilt)
    saved = json.load(open(SLOTS_FILE)) if os.path.exists(SLOTS_FILE) else {}
    for e in group['encounters']:
        for key, sp in saved.items():
            parts = key.split(':')
            if e.get('base_label') != parts[0]: continue
            m = e[parts[1] + '_mons']['mons'][int(parts[2])]
            if len(parts) == 4: m['min_level'], m['max_level'] = sp
            else: m['species'] = sp
    saved = {k: v for k, v in saved.items() if len(k.split(':')) == 3}
    enc = [e for e in group['encounters'] if not e.get('base_label', '').endswith('_Night')]
    out, made = [], []
    for e in enc:
        out.append(e)
        swaps = NIGHT.get(e.get('map'))
        forms = FORMS.get(e.get('map'), [])
        if swaps is None and not any(a == 'land' and n for _, a, _, n in forms):
            form_day(e, forms, saved)
            continue
        swaps = swaps or {}
        land = e['land_mons']
        mons = [dict(m) for m in land['mons']]
        for place, sp in swaps.items():
            assert mons[place]['species'] not in KEEP, (e['map'], place, mons[place]['species'])
            mons[place]['species'] = 'SPECIES_' + sp
        locked = set(swaps)
        for sp, area, _, pct in forms:
            if area == "land": place_form(mons, "land", sp, pct, locked)
        form_day(e, forms, saved)
        night_land = {k: v for k, v in land.items() if k != 'mons'}
        night_land['mons'] = mons
        out.append({'map': e['map'], 'base_label': e['base_label'] + '_Night', 'land_mons': night_land})
        made.append(e['map'])
    for e in out:
        for area in ('land', 'water'):
            if area + '_mons' not in e: continue
            for i, m in enumerate(e[area + '_mons']['mons']):
                lv = FORM_LEVELS.get(m['species'].replace('SPECIES_', ''))
                if lv and (m['min_level'], m['max_level']) != lv:
                    saved['%s:%s:%d:lv' % (e['base_label'], area, i)] = [m['min_level'], m['max_level']]
                    m['min_level'], m['max_level'] = lv
    missing = set(NIGHT) - set(made)
    if not check:
        with open(SLOTS_FILE, 'w') as fh: json.dump(saved, fh, indent=1, sort_keys=True); fh.write('\n')
    assert not missing, missing
    if check:
        old = before
        print('up to date' if old == out else 'night lists differ: re-run')
        return
    group['encounters'] = out
    with open(PATH, 'w') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print('night lists for', len(made), 'routes')


if __name__ == '__main__':
    main()
