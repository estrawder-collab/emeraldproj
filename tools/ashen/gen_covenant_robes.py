#!/usr/bin/env python3
"""Ashen Requiem: dress every COVENANT member in the grey hooded robe (playtest request, Dec 2026).

The townsfolk call them the GREY ROBES; the Purification Tower's receptionist saw "grey robes, ember masks". Until now
they wore borrowed Hex Maniac / Pokemaniac / Black Belt sprites. OBJ_EVENT_GFX_ASHEN_ROBE (ember mask eyes) is the rank
and file, OBJ_EVENT_GFX_ASHEN_ROBE_RANK (an ember stole as well) the named ranks: heralds, sisters, keepers, kindlers,
the cantor. SISTER MAELIS keeps her own sprite.

Art: tools/ashen/robe_art/robe_drafts.py (from the owner's AI-generator drafts in robe_art/drafts/) writes the two map
sheets, the palette and the battle pictures ashen_cov_acolyte / _acolyte_f / _kindler (bearded) / _kindler_f; this script
registers them (TRAINER_PIC_ASHEN_COV_*) and points every robed trainer at one: women the female acolyte, men the acolyte,
ranks the kindler by gender (bosses with their own portrait keep it). Trainer
generators write vanilla pictures back, so re-run this after them (and after gen_npc_portraits.py).

Re-runnable. Map generators write their own graphics ids back, so RE-RUN THIS AFTER any generator that rewrites one of
the maps below (like gen_cast_sprites.py / gen_npc_portraits.py). Art: graphics/object_events/pics/people/ashen_robe*.png.
"""
import json, os, re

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
    'CoolingStack_Base': {'LOCALID_STACK_BRISK': RANK, 'LOCALID_STACK_ADA': ROBE},
    'CoolingStack_Top': {'LOCALID_STACK_MAGDA': RANK},
}


PICS = ('COV_ACOLYTE', 'COV_ACOLYTE_F', 'COV_KINDLER', 'COV_KINDLER_F')  # graphics/trainers/front_pics/ashen_cov_*.png (robe_art/robe_drafts.py)


def camel(k):
    return ''.join(w.capitalize() for w in k.split('_'))


def register_pics():
    p = 'include/constants/trainers.h'
    s = open(p).read()
    add = ''.join('    TRAINER_PIC_ASHEN_%s,\n' % k for k in PICS if 'TRAINER_PIC_ASHEN_%s,' % k not in s)
    if add:
        s = s.replace('    TRAINER_PIC_COUNT,\n', add + '    TRAINER_PIC_COUNT,\n', 1)
        open(p, 'w').write(s)
    p = 'src/data/graphics/trainers.h'
    s = open(p).read()
    decl = rows = ''
    for k in PICS:
        if 'gTrainerFrontPic_Ashen%s[]' % camel(k) in s:
            continue
        decl += ('const u32 gTrainerFrontPic_Ashen%s[] = INCGFX_U32("graphics/trainers/front_pics/ashen_%s.png", ".4bpp.smol");\n'
                 'const u16 gTrainerPalette_Ashen%s[] = INCGFX_U16("graphics/trainers/front_pics/ashen_%s.png", ".gbapal");\n'
                 % (camel(k), k.lower(), camel(k), k.lower()))
        rows += ('    [TRAINER_PIC_ASHEN_%s] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_Ashen%s, gTrainerPalette_Ashen%s),\n    },\n'
                 % (k, camel(k), camel(k)))
    if decl:
        a = 'const u32 gTrainerFrontPic_SalonMaidenAnabel[]'
        assert s.count(a) == 1
        s = s.replace(a, '// Ashen Requiem: the COVENANT\'s grey robes (tools/ashen/gen_covenant_robes.py)\n' + decl + a)
        a = '    [TRAINER_PIC_SALON_MAIDEN_ANABEL] =\n'
        assert s.count(a) == 1
        s = s.replace(a, rows + a)
        open(p, 'w').write(s)


def point_trainers():
    """every robed trainer gets a robe picture: women the female acolyte, men the acolyte, a rank the kindler.
    Bosses with a portrait of their own (Pic: Ashen <Name>) keep it."""
    alias = dict(re.findall(r'#define (TRAINER_\w+)\s+(TRAINER_\w+)', open('include/constants/opponents.h').read()))
    def res(t):
        while t in alias:
            t = alias[t]
        return t
    p = 'src/data/trainers.party'
    party = open(p).read()
    done = 0
    for mp, people in DRESS.items():
        m = json.load(open(f'data/maps/{mp}/map.json'))
        scr = open(f'data/maps/{mp}/scripts.inc').read()
        for o in m['object_events']:
            lid = o.get('local_id')
            if lid not in people:
                continue
            i = scr.find('\n' + o['script'] + ':')
            if i < 0:
                continue
            j = re.search(r'\n\w+::?\n', scr[i + 2:])
            body = scr[i:i + 2 + (j.start() if j else 800)]
            t = re.findall(r'trainerbattle\w*\s+(TRAINER_\w+)', body)
            if not t:
                continue
            tr = res(t[0])
            mb = re.search(r'=== %s ===\n((?:(?!===).*\n)*)' % tr, party)
            if not mb:
                continue
            block = mb.group(1)
            pic = re.search(r'\nPic: (.*)|^Pic: (.*)', block)
            cur = (pic.group(1) or pic.group(2)) if pic else ''
            if cur.startswith('Ashen') and not cur.startswith('Ashen Cov'):
                continue  # a boss's own portrait
            if people[lid] == RANK:
                want = 'Ashen Cov Kindler F' if re.search(r'Gender: Female', block) else 'Ashen Cov Kindler'
            elif re.search(r'Gender: Female', block):
                want = 'Ashen Cov Acolyte F'
            else:
                want = 'Ashen Cov Acolyte'
            nb = re.sub(r'(^|\n)Pic: [^\n]*', r'\1Pic: ' + want, block, count=1)
            if nb != block:
                party = party[:mb.start(1)] + nb + party[mb.end(1):]
                done += 1
    open(p, 'w').write(party)
    print(done, 'trainers given robe pictures')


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
    register_pics()
    point_trainers()


if __name__ == '__main__':
    main()
