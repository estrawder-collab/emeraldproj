#!/usr/bin/env python3
"""Ashen Requiem: wild encounter review (re-runnable; edits src/data/wild_encounters.json in place).

The land tables already follow the level caps chapter by chapter. What didn't:
  * Water you can only reach on the RAFT (from badge 6, cap 44) was still at the vanilla early levels (10-25) on Saltgate
    Docks, Old Rail Bridge and Withered Walk -> 38-44.
  * Fishing on those three maps: Old Rod slots stay low, but the GOOD ROD (Floodgate Road, chapter 6) and SUPER ROD (the
    Spire, chapter 9) slots were 10-30 -> 38-44 and 55-62.
  * Floodgate Road's canal and Hollow Road's dead lake / sea had no water or fishing table at all -> new ones that fit
    the place (canal: Wooper line, Chinchou line, Basculin; dead lake: Frillish line, Quagsire, Mantine at sea).
Slot layout: water 60/30/5/4/1, fishing old 70/30, good 60/20/20, super 40/40/15/4/1.
"""
import json

P = 'src/data/wild_encounters.json'


def S(name): return 'SPECIES_' + name.upper()
def slots(rows): return [{'min_level': a, 'max_level': b, 'species': S(s)} for (s, a, b) in rows]


def raise_early(e):
    if 'water_mons' in e:
        levels = [(38, 42), (38, 42), (40, 43), (42, 44), (42, 44)]
        for m, (a, b) in zip(e['water_mons']['mons'], levels):
            m['min_level'], m['max_level'] = a, b
    if 'fishing_mons' in e:
        lv = [None, None, (38, 42), (38, 42), (40, 44), (55, 58), (55, 58), (56, 60), (58, 62), (58, 62)]
        for m, l in zip(e['fishing_mons']['mons'], lv):
            if l: m['min_level'], m['max_level'] = l


NEW = {
    'gFloodgateRoad': {
        'water_mons': {'encounter_rate': 4, 'mons': slots([('Wooper', 40, 43), ('Chinchou', 40, 43), ('Quagsire', 41, 44),
                                                           ('Lanturn', 42, 44), ('Pelipper', 42, 44)])},
        'fishing_mons': {'encounter_rate': 30, 'mons': slots([
            ('Magikarp', 5, 10), ('Chinchou', 5, 10), ('Basculin', 38, 42), ('Chinchou', 38, 42), ('Barboach', 40, 44),
            ('Whiscash', 55, 58), ('Lanturn', 55, 58), ('Basculin', 56, 60), ('Gyarados', 58, 62), ('Eelektross', 58, 62)])},
    },
    'gHollowRoad': {
        'water_mons': {'encounter_rate': 4, 'mons': slots([('Frillish', 44, 48), ('Quagsire', 44, 48), ('Tentacruel', 45, 49),
                                                           ('Jellicent', 47, 50), ('Mantine', 47, 50)])},
        'fishing_mons': {'encounter_rate': 30, 'mons': slots([
            ('Magikarp', 5, 10), ('Frillish', 5, 10), ('Barboach', 40, 44), ('Frillish', 40, 44), ('Goldeen', 42, 46),
            ('Whiscash', 55, 58), ('Jellicent', 55, 58), ('Seaking', 56, 60), ('Gyarados', 58, 62), ('Dhelmise', 58, 62)])},
    },
}


def main():
    W = json.load(open(P))
    done = set()
    for g in W['wild_encounter_groups']:
        for e in g['encounters']:
            lab = e.get('base_label')
            if lab in ('gSaltgateDocks', 'gOldRailBridge', 'gWitheredWalk'):
                raise_early(e); done.add(lab)
            if lab in NEW:
                e.update(NEW[lab]); done.add(lab)
    assert len(done) == 5, done
    json.dump(W, open(P, 'w'), indent=2)
    open(P, 'a').write('\n')
    print('wild review applied:', ', '.join(sorted(done)))


if __name__ == '__main__':
    main()
