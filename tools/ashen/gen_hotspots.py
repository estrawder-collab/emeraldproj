#!/usr/bin/env python3
"""Ashen Requiem: GEIGER HOTSPOTS + DISTILLATION RIGS + FIELD STILL (Jan 2027, the owner's gameplay-loops spec; re-runnable).

HOTSPOTS: twelve bg signs on burn-zone maps (HOT list: map, tier 0 Dim / 1 Glowing / 2 Molten). With the GEIGER COUNTER in the
bag one can be dug once a day (FLAG_DAILY_ASHEN_NODE_01-12 = daily flags 0x940-0x94B); a storm on the map (ash, downpour,
thunderstorm, sandstorm) brings that map's spent ones back once a day (FLAG_DAILY_ASHEN_NODE_STORM 0x94C). Loot in
src/ashen_hotspots.c (AshenHotspotRoll): Ash Candy 50%, Rad Stim / Tonic 30%, a wild POKeMON from the map holding a Core
Shard 20%. The Geiger shows live ones like hidden items, and switching it on reads the nearest (AshenGeigerNearest).

RIGS: a DISTILLER runs one in Gardenshade's GROWERS' HALL, Lanternrow's THE LAST LANTERN and the Holding Camp
(HalcyonNorthStrand, postgame); from story 11 the first talk gives the FIELD STILL (ITEM_FIELD_STILL 906, key item), which
opens the same rig anywhere. Recipes in src/ashen_hotspots.c.

Writes: map.json bg events / objects, data/scripts/ashen_hotspots.inc, src/data/ashen_hotspots.h. Run check_text.py after.
"""
import json, random, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as C
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
HOT = [('WitheredWalk', 0), ('Glassfields', 1), ('Glassfields', 1), ('TheKiln', 1), ('FurnaceTunnels', 1),
       ('OldHighway', 1), ('Lanternrow', 1), ('FloodgateRoad', 1), ('HollowRoad', 1), ('OldQuarter', 2), ('TheCore', 2),
       ('Mirewood', 2)]
OK = ('MB_NORMAL', 'MB_CAVE', 'MB_MOUNTAIN_TOP', 'MB_DEEP_SAND', 'MB_SAND', 'MB_ASHGRASS', 'MB_TALL_GRASS', 'MB_SHORT_GRASS')
DISTILLERS = [('Gardenshade_Hall', 'LOCALID_GARDENSHADE_DISTILLER', (6, 4)),
              ('Lanternrow_Hall', 'LOCALID_LANTERNROW_DISTILLER', (3, 4)),
              ('HalcyonNorthStrand', 'LOCALID_STRAND_DISTILLER', (6, 16))]
MARK = 'EventScript_AshenHotspot_'


def spots(m, count, seed):
    j = C.map_json(m)
    j['bg_events'] = [b for b in j.get('bg_events') or [] if not b.get('script', '').startswith(MARK)]
    C._maps[m] = j
    L, beh = C.layout(j['layout'])
    C.check(m)
    seen, good, ents, blocked = C.check.last
    reach = {(x, y) for (x, y, z) in good}
    busy = set()
    for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) + (j.get('bg_events') or []) + j['object_events']:
        busy.add((e['x'], e['y']))
    sight = set()
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE': continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(0, n + 1): sight.add((o['x'] + dx * k, o['y'] + dy * k))
    cand = []
    for (x, y) in sorted(reach):
        if not (2 <= x < L.W - 2 and 2 <= y < L.H - 2) or (x, y) in sight or (x, y) in ents: continue
        if beh[(x, y)] not in OK: continue
        if any(abs(x - bx) <= 2 and abs(y - by) <= 2 for (bx, by) in busy): continue
        if sum((x + dx, y + dy) in reach for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 3: continue
        cand.append((x, y))
    rnd = random.Random(seed)
    rnd.shuffle(cand)
    out = []
    for c in cand:
        if all(abs(c[0] - o[0]) + abs(c[1] - o[1]) >= 14 for o in out): out.append(c)
        if len(out) == count: break
    assert len(out) == count, (m, len(cand))
    return out, j


def flags():
    p = 'include/constants/flags.h'; s = open(p).read()
    for i in range(13):
        k = 0x20 + i
        name = 'FLAG_DAILY_ASHEN_NODE_%02d' % (i + 1) if i < 12 else 'FLAG_DAILY_ASHEN_NODE_STORM'
        if name in s: continue
        s, c = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)\(DAILY_FLAGS_START \+ 0x%X\)(\s*)// Unused Flag' % (0x920 + k, k),
                       '#define %-43s (DAILY_FLAGS_START + 0x%X) // Ashen Requiem: Geiger hotspot (gen_hotspots.py)' % (name, k), s)
        assert c == 1, hex(0x920 + k)
    open(p, 'w').write(s)


def main():
    flags()
    per = {}
    for i, (m, t) in enumerate(HOT):
        per.setdefault(m, []).append((i, t))
    rows = []
    for m, lst in per.items():
        cells, j = spots(m, len(lst), 'ashen-hot-' + m)
        for (i, t), (x, y) in zip(lst, cells):
            j['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0,
                                   'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': '%s%02d' % (MARK, i + 1)})
            rows.append((i, m, x, y, t))
            print('%-15s hotspot %2d at %d,%d tier %d' % (m, i + 1, x, y, t))
        open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        C._maps[m] = j
    rows.sort()
    def mapc(m): return 'MAP_' + re.sub(r'(?<!^)(?<!_)([A-Z])', r'_\1', m).upper()
    h = '// Ashen Requiem: written by tools/ashen/gen_hotspots.py\nstatic const struct AshenHotspot sAshenHotspots[] = {\n'
    for i, m, x, y, t in rows:
        h += '    { MAP_GROUP(%s), MAP_NUM(%s), %d, %d, %d },\n' % (mapc(m), mapc(m), x, y, t)
    open('src/data/ashen_hotspots.h', 'w').write(h + '};\n')

    inc = ['@ Ashen Requiem: GEIGER HOTSPOTS and the DISTILLATION RIG (tools/ashen/gen_hotspots.py writes this file).', '']
    for i, m, x, y, t in rows:
        inc += ['%s%02d::' % (MARK, i + 1), '\tsetvar VAR_0x8004, %d' % i, '\tgoto EventScript_AshenHotspot', '']
    inc += ['EventScript_AshenHotspot::', '\tlockall',
            '\tcheckitem ITEM_DOWSING_MACHINE', '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenHotspot_NoGeiger',
            '\tspecial AshenHotspotCheck', '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenHotspot_Spent',
            '\tgoto_if_eq VAR_RESULT, 2, EventScript_AshenHotspot_Storm',
            'EventScript_AshenHotspot_Dig::',
            '\tplayse SE_PIN', '\tmsgbox Text_AshenHotspot_Clicks, MSGBOX_DEFAULT',
            '\tspecial AshenHotspotRoll',
            '\tgoto_if_eq VAR_RESULT, 2, EventScript_AshenHotspot_Battle',
            '\tgiveitem VAR_0x8005, VAR_0x8006', '\treleaseall', '\tend', '',
            'EventScript_AshenHotspot_Battle::', '\tplayse SE_M_DIG', '\tmsgbox Text_AshenHotspot_Stirs, MSGBOX_DEFAULT',
            '\tdowildbattle', '\treleaseall', '\tend', '',
            'EventScript_AshenHotspot_Storm::', '\tmsgbox Text_AshenHotspot_Storm, MSGBOX_DEFAULT',
            '\tgoto EventScript_AshenHotspot_Dig', '',
            'EventScript_AshenHotspot_Spent::', '\tmsgbox Text_AshenHotspot_Spent, MSGBOX_DEFAULT', '\treleaseall', '\tend', '',
            'EventScript_AshenHotspot_NoGeiger::', '\tmsgbox Text_AshenHotspot_NoGeiger, MSGBOX_DEFAULT', '\treleaseall', '\tend', '']
    inc += [text('Text_AshenHotspot_Clicks', [BLUE + 'The GEIGER COUNTER clicks furiously beneath the caked ash!']),
            text('Text_AshenHotspot_Stirs', [BLUE + 'Something under the ash stirs... and it isn\'t happy to be dug up!']),
            text('Text_AshenHotspot_Storm', [BLUE + 'The storm has stirred the ash. The GEIGER COUNTER picks the trace up again.']),
            text('Text_AshenHotspot_Spent', [BLUE + 'The ash here is cold and inert. The GEIGER COUNTER stays silent.']),
            text('Text_AshenHotspot_NoGeiger', [BLUE + 'The ash here feels warm underfoot. Something might be buried in it.'])]

    # the rig
    inc += ['EventScript_AshenDistiller::', '\tlock', '\tfaceplayer',
            '\tgoto_if_lt VAR_ASHEN_STORY, 11, EventScript_AshenDistiller_Early',
            '\tcheckitem ITEM_FIELD_STILL', '\tgoto_if_eq VAR_RESULT, TRUE, EventScript_AshenDistiller_Rig',
            '\tmsgbox Text_AshenDistiller_Intro, MSGBOX_DEFAULT', '\tgiveitem ITEM_FIELD_STILL',
            '\tmsgbox Text_AshenDistiller_Recipes, MSGBOX_DEFAULT',
            'EventScript_AshenDistiller_Rig::', '\tcall EventScript_AshenRigMenu', '\trelease', '\tend', '',
            'EventScript_AshenDistiller_Early::', '\tmsgbox Text_AshenDistiller_Early, MSGBOX_DEFAULT', '\trelease', '\tend', '',
            '@ the FIELD STILL key item runs this (item_use.c)',
            'EventScript_DistillationRig::', '\tlockall', '\tcall EventScript_AshenRigMenu', '\treleaseall', '\tend', '',
            'EventScript_AshenRigMenu::',
            '\tspecial AshenRigPushRecipes',
            '\tgoto_if_eq VAR_RESULT, 0, EventScript_AshenRig_Nothing',
            '\tmessage Text_AshenRig_Which', '\twaitmessage',
            '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE',
            '\tgoto_if_eq VAR_RESULT, MULTI_B_PRESSED, EventScript_AshenRig_Cancel',
            '\tgoto_if_eq VAR_RESULT, 9, EventScript_AshenRig_Catalyst',
            '\tcopyvar VAR_0x8004, VAR_RESULT', '\tspecial AshenRigMake',
            '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenRig_Nothing',
            '\tplayse SE_M_BUBBLE3', '\tmsgbox Text_AshenRig_Bubbles, MSGBOX_DEFAULT',
            '\tgiveitem VAR_0x8005', '\treturn', '',
            'EventScript_AshenRig_Catalyst::', '\tmsgbox Text_AshenRig_CatalystWho, MSGBOX_DEFAULT',
            '\tspecial ChoosePartyMon', '\twaitstate',
            '\tgoto_if_ge VAR_0x8004, PARTY_SIZE, EventScript_AshenRig_Cancel',
            '\tspecial TryInfusePartyMonGigantamax',
            '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenRig_CatalystNo',
            '\tbufferpartymonnick STR_VAR_1, VAR_0x8004', '\tplayse SE_M_MEGA_KICK', '\tmsgbox Text_AshenRig_CatalystYes, MSGBOX_DEFAULT',
            '\treturn', '',
            'EventScript_AshenRig_CatalystNo::', '\tmsgbox Text_AshenRig_CatalystNo, MSGBOX_DEFAULT', '\treturn', '',
            'EventScript_AshenRig_Nothing::', '\tmsgbox Text_AshenRig_Nothing, MSGBOX_DEFAULT', '\treturn', '',
            'EventScript_AshenRig_Cancel::', '\treturn', '']
    inc += [text('Text_AshenDistiller_Early', ['DISTILLER: The still runs on ash. Radioactive ash. Nobody here has brought me any worth boiling yet.']),
            text('Text_AshenDistiller_Intro', ['DISTILLER: A GEIGER COUNTER on your belt? Then you\'ll be finding ash candy. Don\'t eat it raw. Boil it down.',
                                               'Here, take my spare FIELD STILL. It folds into a pack. Set it up anywhere.']),
            text('Text_AshenDistiller_Recipes', ['DISTILLER: Two candies and a TAMATO BERRY make a RAD STIM. Three and FRESH WATER, a RAD TONIC. Five and a HARD STONE, a CORE SHARD.',
                                                 'Three MOLTEN candies over a CORE SHARD makes a catalyst. It wakes the giant in a POKéMON that has one.']),
            text('Text_AshenRig_Which', ['The rig hisses. Which batch?']),
            text('Text_AshenRig_Bubbles', [BLUE + 'The ash boils down to a thick, glowing residue...']),
            text('Text_AshenRig_Nothing', ['You don\'t have the makings of anything. Ash candy and a second ingredient: see the recipe card.']),
            text('Text_AshenRig_CatalystWho', ['Which POKéMON takes the catalyst?']),
            text('Text_AshenRig_CatalystYes', [BLUE + '{STR_VAR_1} drinks in the glow. It can Gigantamax now!']),
            text('Text_AshenRig_CatalystNo', ['It won\'t take. It needs a POKéMON with a Gigantamax form that doesn\'t have it yet.'])]
    open('data/scripts/ashen_hotspots.inc', 'w').write('\n'.join(inc) + '\n')

    import gen_crew
    for m, lid, target in DISTILLERS:
        if m.endswith('_Hall'):
            j = json.load(open('data/maps/%s/map.json' % m))
            j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
            open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
            x, y = gen_crew.free_spot(m)
            j['object_events'].append({'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_SCIENTIST_1', 'x': x, 'y': y,
                'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
                'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                'script': 'EventScript_AshenDistiller', 'flag': '0'})
            open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
            print('%-18s %s at %d,%d' % (m, lid, x, y))
        else:   # the camp: a fixed open cell by the intake board
            j = json.load(open('data/maps/%s/map.json' % m))
            j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
            j['object_events'].append({'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_SCIENTIST_1', 'x': target[0],
                'y': target[1], 'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0,
                'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                'script': 'EventScript_AshenDistiller', 'flag': '0'})
            open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')

    # wiring (idempotent)
    sp = open('data/specials.inc').read()
    for name in ('AshenHotspotCheck', 'AshenHotspotRoll', 'AshenRigPushRecipes', 'AshenRigMake',
                 'TryInfusePartyMonGigantamax', 'CheckSpeciesCaught', 'CheckExactSpeciesOwned'):
        if 'def_special %s\n' % name not in sp:
            sp = sp.replace('\tdef_special AshenChallengerToday\n', '\tdef_special AshenChallengerToday\n\tdef_special %s\n' % name, 1)
    open('data/specials.inc', 'w').write(sp)
    ev = open('data/event_scripts.s').read()
    if 'ashen_hotspots.inc' not in ev:
        ev = ev.replace('\t.include "data/scripts/ashen_champion.inc"\n',
                        '\t.include "data/scripts/ashen_champion.inc"\n\t.include "data/scripts/ashen_hotspots.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(ev)


if __name__ == '__main__':
    main()
