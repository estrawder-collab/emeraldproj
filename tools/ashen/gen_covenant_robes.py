#!/usr/bin/env python3
"""Ashen Requiem: dress every COVENANT member in the grey hooded robe (playtest request, Dec 2026).

The townsfolk call them the GREY ROBES; the Purification Tower's receptionist saw "grey robes, ember masks". Until now
they wore borrowed Hex Maniac / Pokemaniac / Black Belt sprites. OBJ_EVENT_GFX_ASHEN_ROBE (ember mask eyes) is the rank
and file, OBJ_EVENT_GFX_ASHEN_ROBE_RANK (an ember stole as well) the named ranks: heralds, sisters, keepers, kindlers,
the cantor. SISTER MAELIS keeps her own sprite.

Art: tools/ashen/robe_art/build.py (run in that folder; copy ashen_robe*.png / .pal into graphics/object_events/).

Re-runnable. Map generators write their own graphics ids back, so RE-RUN THIS AFTER any generator that rewrites one of
the maps below (like gen_cast_sprites.py / gen_npc_portraits.py). Art: graphics/object_events/pics/people/ashen_robe*.png.
"""
import json, os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

ROBE = 'OBJ_EVENT_GFX_ASHEN_ROBE'
RANK = 'OBJ_EVENT_GFX_ASHEN_ROBE_RANK'

DRESS = {
    'AshenFerryDeck': {'LOCALID_FERRY_GRUNT_1': ROBE, 'LOCALID_FERRY_GRUNT_2': ROBE},
    'Lanternrow': {'LOCALID_LANTERN_PREACHER': ROBE, 'LOCALID_LANTERN_HERALD': RANK},
    'PurificationTower_1F': {'LOCALID_TOWER_GRUNT_1': ROBE},
    'PurificationTower_2F': {'LOCALID_TOWER_GRUNT_2': ROBE, 'LOCALID_TOWER_GRUNT_3': ROBE},
    'HollowWood': {'LOCALID_HOLLOW_WOOD_SCOUT': ROBE},
    'OldQuarter': {'LOCALID_OLDQ_ACOLYTE': ROBE},
    'OldQuarter_Mart': {'LOCALID_OLDQ_MART_SHOPPER': ROBE},
    'Catacombs_B1F': {'LOCALID_CATACOMB_MARK': ROBE},
    'Catacombs_B2F': {'LOCALID_CATACOMB_ZANDER': ROBE, 'LOCALID_CATACOMB_LEAH': ROBE},
    'TheCore': {'LOCALID_CORE_EMBER': ROBE, 'LOCALID_CORE_SOOT': ROBE, 'LOCALID_CORE_ASHE': ROBE,
                'LOCALID_CORE_PILGRIM': ROBE},
    # postgame, the BURN ending's people
    'NorthReach': {'LOCALID_REACH_ELDER': RANK, 'LOCALID_REACH_SETTLER': ROBE, 'LOCALID_REACH_VESTA': ROBE},
    'Mirewood': {'LOCALID_MIRE_TALLOW': ROBE, 'LOCALID_MIRE_BURNER': ROBE},
    'Relay_Inside': {'LOCALID_RELAY_CINDER': ROBE, 'LOCALID_RELAY_SOOTH': ROBE, 'LOCALID_RELAY_KINDLE': RANK},
    'OldCinderhall': {'LOCALID_CINDER_CASS': ROBE, 'LOCALID_CINDER_OREN': ROBE, 'LOCALID_CINDER_PILGRIM': ROBE,
                      'LOCALID_CINDER_KINDLER': ROBE, 'LOCALID_CINDER_EMBRY': RANK,
                      'LOCALID_REBUILD_PILGRIM_1': ROBE, 'LOCALID_REBUILD_PILGRIM_2': ROBE},
    'Undertow': {'LOCALID_UNDERTOW_HESTA': ROBE, 'LOCALID_UNDERTOW_CORM': ROBE, 'LOCALID_UNDERTOW_ACOLYTE': ROBE,
                 'LOCALID_UNDERTOW_VARN': RANK},
    'ThaneResidence': {'LOCALID_RESIDENCE_ASHA': ROBE, 'LOCALID_RESIDENCE_BRAND': ROBE,
                       'LOCALID_RESIDENCE_MARL': ROBE, 'LOCALID_RESIDENCE_HERALD': RANK},
    'HalcyonBreakwater': {'LOCALID_BREAKWATER_FINCH': ROBE, 'LOCALID_BREAKWATER_WICK': ROBE,
                          'LOCALID_BREAKWATER_ODO': RANK},
    'HalcyonNorthStrand': {'LOCALID_CAMP_PYRE': ROBE, 'LOCALID_CAMP_HUSH': ROBE, 'LOCALID_CAMP_SELWYN': RANK},
    'CoolingStack_Base': {'LOCALID_STACK_BRISK': ROBE, 'LOCALID_STACK_ADA': ROBE},
    'CoolingStack_Top': {'LOCALID_STACK_MAGDA': RANK},
}


def main():
    changed = 0
    for mp, people in DRESS.items():
        path = f'data/maps/{mp}/map.json'
        m = json.load(open(path))
        seen = set()
        for o in m['object_events']:
            lid = o.get('local_id')
            if lid in people:
                seen.add(lid)
                if o['graphics_id'] != people[lid]:
                    o['graphics_id'] = people[lid]
                    changed += 1
        missing = set(people) - seen
        assert not missing, (mp, missing)
        with open(path, 'w') as f:
            json.dump(m, f, indent=2)
            f.write('\n')
    print(changed, 'objects dressed')


if __name__ == '__main__':
    main()
