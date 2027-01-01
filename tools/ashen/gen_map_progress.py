#!/usr/bin/env python3
"""Ashen Requiem: AREA PROGRESS on the Town Map / Fly map.

Writes src/data/ashen_map_progress.h: for every map of our group, each wild species, each sight trainer (trainer_type NORMAL /
SEE_ALL_DIRECTIONS / BURIED with a trainerbattle in its script) and each item (item-ball objects with an
obtained flag, hidden items) under the map's region_map_section. src/ashen_map_progress.c counts them, and
the map screens print "CAUGHT 5/9", "TRAINERS 3/7" and "ITEMS 2/5" under the name of the section under the cursor.

Conditions (cond): 0 always, 1 BURN ending only, 2 SEAL ending only, 3 not after the SEAL, 4 not after the BURN,
5 postgame (story 39+). Objects hidden with a FLAG_TEMP (quest satchels, strays) are left out, except the two
postgame maps whose ending trainers use FLAG_TEMP flags (the label that clears the flag says which ending).

Re-runnable. Run it after any generator that adds or moves trainers or items on our maps.
"""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'src', 'data', 'ashen_map_progress.h')

# Maps that only open after the Requiem choice (story 39).
POSTGAME = {
    'NorthReach', 'Mirewood', 'Mirewood_PumpHouse', 'OldCinderhall', 'OldCinderhall_FamilyHome', 'Relay_Entrance',
    'Relay_Inside', 'Undertow', 'HalcyonBay', 'HalcyonBay_Underwater', 'Spillway', 'SunkenIntake',
    'SunkenIntake_Underwater', 'CoolingStack_Base', 'CoolingStack_Top', 'HalcyonNorthStrand', 'HalcyonBreakwater',
    'ThaneResidence', 'HalcyonSpire_Circuit', 'WitheredWalk_Preserve', 'SafariPreserve_Meadow',
    'SafariPreserve_Wildwood', 'SafariPreserve_Lakeside',
}
for i in range(1, 5):
    POSTGAME.add(f'Meridian_{i}F')
POSTGAME.add('Meridian_Roof')

SIGHT = {'TRAINER_TYPE_NORMAL', 'TRAINER_TYPE_SEE_ALL_DIRECTIONS', 'TRAINER_TYPE_BURIED'}


def labels_of(text):
    out = {}
    for m in re.finditer(r'^(\w+)::?[ \t]*\n(.*?)(?=^\w+::?[ \t]*$|\Z)', text, re.S | re.M):
        out[m.group(1)] = m.group(2)
    return out


def trainer_of(label, labels, depth=0):
    body = labels.get(label, '')
    m = re.search(r'trainerbattle\w*[ \t]+[^\n]*?\b(TRAINER_\w+)', body)
    if m:
        return m.group(1)
    if depth < 2:
        for g in re.finditer(r'\b(?:goto|call)\s+(\w+)', body):
            t = trainer_of(g.group(1), labels, depth + 1)
            if t:
                return t
    return None


def temp_ending(flag, labels):
    for name, body in labels.items():
        if re.search(rf'clearflag\s+{flag}\b', body):
            if 'Burn' in name:
                return 1
            if 'Seal' in name:
                return 2
    return None


def main():
    groups = json.load(open(os.path.join(ROOT, 'data', 'maps', 'map_groups.json')))
    entries = []
    seen = set()
    every = {}
    import glob
    for f in glob.glob(os.path.join(ROOT, 'data', 'maps', '*', 'scripts.inc')) + glob.glob(os.path.join(ROOT, 'data', 'scripts', '*.inc')):
        every.update(labels_of(open(f).read()))
    for m in groups['gMapGroup_AshenRequiem']:
        j = json.load(open(os.path.join(ROOT, 'data', 'maps', m, 'map.json')))
        sec = j['region_map_section']
        path = os.path.join(ROOT, 'data', 'maps', m, 'scripts.inc')
        labels = labels_of(open(path).read()) if os.path.exists(path) else {}
        alllabels = dict(every)
        alllabels.update(labels)
        base = 5 if m in POSTGAME else 0
        for o in j.get('object_events', []):
            if o.get('type', 'object') != 'object':
                continue
            flag = o.get('flag', '0')
            script = o.get('script', '')
            cond = base
            if flag.startswith('FLAG_TEMP'):
                e = temp_ending(flag, labels)
                if e is None:
                    continue
                cond = e
            elif flag.endswith('_BURN'):
                cond = 1
            elif flag.endswith('_SEAL'):
                cond = 2
            elif flag == 'FLAG_HIDE_CORE_COVENANT':
                cond = 3
            elif flag == 'FLAG_HIDE_CORE_HALCYON_CREWS':
                cond = 4
            if o.get('trainer_type', 'TRAINER_TYPE_NONE') in SIGHT:
                t = trainer_of(script, alllabels)
                if t and ('T', sec, t) not in seen:
                    seen.add(('T', sec, t))
                    entries.append((sec, 0, t, cond, m))
            elif script == 'Common_EventScript_FindItem' and flag != '0' and not flag.startswith('FLAG_TEMP'):
                if ('I', flag) not in seen:
                    seen.add(('I', flag))
                    entries.append((sec, 1, flag, base, m))
        for b in j.get('bg_events', []):
            if b.get('type') == 'hidden_item' and b.get('flag'):
                if ('I', b['flag']) not in seen:
                    seen.add(('I', b['flag']))
                    entries.append((sec, 1, b['flag'], base, m))
    # Wild POKeMON: every species on the section's wild lists (land, water, fishing, Rock Smash, DexNav's hidden row,
    # the night lists). The SEAL ending's borrowed tables stand for North Reach / Mirewood / Old Cinderhall.
    mapsec_of = {}
    for m in groups['gMapGroup_AshenRequiem']:
        j = json.load(open(os.path.join(ROOT, 'data', 'maps', m, 'map.json')))
        mapsec_of[j['id']] = (j['region_map_section'], m)
    SEAL_TABLES = {'MAP_ROUTE115': 'MAP_NORTH_REACH', 'MAP_ROUTE119': 'MAP_MIREWOOD', 'MAP_ROUTE116': 'MAP_OLD_CINDERHALL'}
    wild = json.load(open(os.path.join(ROOT, 'src', 'data', 'wild_encounters.json')))
    for enc in wild['wild_encounter_groups'][0]['encounters']:
        mp = enc.get('map')
        cond = None
        if mp in SEAL_TABLES:
            mp, cond = SEAL_TABLES[mp], 2
        if mp not in mapsec_of:
            continue
        sec, m = mapsec_of[mp]
        if cond is None:
            cond = 1 if mp in SEAL_TABLES.values() else (5 if m in POSTGAME or m == 'Undertow' else 0)
        for field in ('land_mons', 'water_mons', 'fishing_mons', 'rock_smash_mons', 'hidden_mons'):
            for mon in enc.get(field, {}).get('mons', []):
                sp = mon.get('species', 'SPECIES_NONE')
                if sp == 'SPECIES_NONE' or ('S', sec, sp, cond) in seen:
                    continue
                seen.add(('S', sec, sp, cond))
                entries.append((sec, 2, sp, cond, m))
    entries.sort(key=lambda e: (e[0], e[1]))
    lines = ['// Generated by tools/ashen/gen_map_progress.py: do not edit by hand.',
             '// {mapsec, kind (0 trainer, 1 item flag, 2 wild species), id, cond} (see src/ashen_map_progress.c)',
             'static const struct AshenProgressEntry sAshenProgress[] =', '{']
    for sec, kind, ident, cond, m in entries:
        lines.append(f'    {{{sec}, {kind}, {ident}, {cond}}},   // {m}')
    lines.append('};')
    open(OUT, 'w').write('\n'.join(lines) + '\n')
    secs = {}
    for e in entries:
        s = secs.setdefault(e[0], [0, 0, 0])
        s[e[1]] += 1
    print(f'{len(entries)} entries in {len(secs)} sections -> {os.path.relpath(OUT, ROOT)}')
    for s, (t, i, w) in sorted(secs.items()):
        print(f'  {s}: {t} trainers, {i} items, {w} species')


if __name__ == '__main__':
    main()
