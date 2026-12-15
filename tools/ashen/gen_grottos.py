#!/usr/bin/env python3
"""Ashen Requiem: HIDDEN GROTTOS (round 15; re-runnable). Three green hollows the fire never found, each behind a gap in
the roots on a route: read the tree (a bg sign, player facing north) and squeeze through.

  WITHERED WALK  -> Grotto_WitheredWalk : COMFEY lv 25, SHINY STONE
  HOLLOW WOOD    -> Grotto_HollowWood   : ZORUA lv 45, DUSK STONE
  SPIRE ROAD     -> Grotto_SpireRoad    : LARVESTA lv 55, BIG NUGGET
  FLOODGATE ROAD -> Grotto_FloodgateRoad: GOOMY lv 40, DAMP ROCK           (round 16, layout B)
  HOLLOW ROAD    -> Grotto_HollowRoad   : SINISTEA lv 45, REAPER CLOTH     (round 16, layout B)
  PYLON WALK     -> Grotto_PylonWalk    : TOGEDEMARU lv 50, ELECTRIC SEED  (round 16, layout B)
  OLD RAIL BRIDGE-> Grotto_OldRailBridge: FOMANTIS lv 18, LEAF STONE       (round 25, layout A)
  GLASSFIELDS    -> Grotto_Glassfields  : GLIMMET lv 32, HARD STONE        (round 25, layout B)
  OLD HIGHWAY    -> Grotto_OldHighway   : VAROOM lv 36, METAL COAT         (round 25, layout A)

All three share LAYOUT_ASHEN_GROTTO (16x14, General primary pieces only: a ring of whole 2x2 trees, a grass clearing,
a pond, tall grass, flowers; the way out is the gap in the bottom edge, a coord event on row 13). The POKeMON is met
once (caught or not); the item is taken once. State: VAR_ASHEN_GROTTOS (0x4061, the unused vanilla VAR_ROUTE102_STATE):
bits 0-2 POKeMON met, 4-6 item taken, 8-10 grotto found; grottos 3-5 the same bits of VAR_ASHEN_GROTTOS2 (0x405B, the
unused VAR_FORTREE_CITY_STATE), addressed as bit + 16; grottos 6-8 the same bits of VAR_ASHEN_GROTTOS3 (0x4060, the
vanilla VAR_ROUTE101_STATE, which only Route 101's own scripts use), addressed as bit + 32 (specials AshenGrottoTest / Set / Found in src/ashen_letters.c).
Layout B (LAYOUT_ASHEN_GROTTO_B) has the pond on the west side and the grass on the east. Hide flags FLAG_TEMP_11 (POKeMON) / FLAG_TEMP_12 (item), set on transition.
"""
import json, os, re, struct, sys
sys.path.insert(0, 'tools/ashen')
from ashenlib import BLUE, rd, wj, textblock
import check_reach as cr

W, H = 16, 14
TREE = (0x1D4, 0x1D5, 0x1DC, 0x1DD)
GRASS, TALL, FLOWER, SHORE = 0x001, 0x00D, 0x004, 0x002
POND_TOP, POND_MID = (0xB0, 0xB1, 0xB1, 0xB2), (0xB8, 0xA1, 0xA1, 0xBA)
LIDS = {'A': 'LAYOUT_ASHEN_GROTTO', 'B': 'LAYOUT_ASHEN_GROTTO_B'}
ENTRY = (7, 11)                  # where you arrive, facing up
MON_ITEM = {'A': ((6, 5), (12, 9)), 'B': ((9, 6), (3, 9))}
GROTTOS = [
    # i, route map, target cell for the root gap, map name, species, level, item, mapsec, music, the gap, the hollow
    (0, 'WitheredWalk', (18, 17), 'Grotto_WitheredWalk', 'COMFEY', 25, 'ITEM_SHINY_STONE', 'MAPSEC_WITHERED_WALK',
     'MUS_ASHEN_MEMORIAL',
     'Behind the dead hedge the roots of an old tree have split apart. Green light shows through the gap.',
     'A hollow full of flowers. The ash never got in here.'),
    (1, 'HollowWood', (12, 30), 'Grotto_HollowWood', 'ZORUA', 45, 'ITEM_DUSK_STONE', 'MAPSEC_HOLLOW_ROAD',
     'MUS_ASHEN_MEMORIAL',
     'Between two charred trunks there\'s a gap in the roots. Something rustles on the other side.',
     'A clearing the fire went round. The grass is still wet.'),
    (2, 'SpireRoad', (14, 44), 'Grotto_SpireRoad', 'LARVESTA', 55, 'ITEM_BIG_NUGGET', 'MAPSEC_SPIRE_ROAD',
     'MUS_ASHEN_MEMORIAL',
     'The roots of this tree arch up over a dark gap. It\'s warm in there, like a hearth.',
     'A sunlit hollow. Something has made a nest of warm ash by the pond.'),
    (3, 'FloodgateRoad', (50, 6), 'Grotto_FloodgateRoad', 'GOOMY', 40, 'ITEM_DAMP_ROCK', 'MAPSEC_FLOODGATE_ROAD',
     'MUS_ASHEN_MEMORIAL',
     'Water trickles out from under the roots of this tree. There\'s a gap big enough to crawl through.',
     'A dripping hollow. The canal seeps in here and the moss is a hand deep.'),
    (4, 'HollowRoad', (16, 58), 'Grotto_HollowRoad', 'SINISTEA', 45, 'ITEM_REAPER_CLOTH', 'MAPSEC_HOLLOW_ROAD',
     'MUS_ASHEN_MEMORIAL',
     'Someone has left a chipped teacup on the roots of this tree. Behind it, a gap.',
     'A quiet hollow. Old crockery is set out on a flat stone, as if for guests.'),
    (5, 'PylonWalk', (30, 15), 'Grotto_PylonWalk', 'TOGEDEMARU', 50, 'ITEM_ELECTRIC_SEED', 'MAPSEC_PYLON_WALK',
     'MUS_ASHEN_MEMORIAL',
     'A loose wire runs down into the roots of this tree and disappears through a gap. The air hums.',
     'A hollow under a fallen cable. The grass stands on end.'),
    (6, 'OldRailBridge', (8, 30), 'Grotto_OldRailBridge', 'FOMANTIS', 18, 'ITEM_LEAF_STONE', 'MAPSEC_OLD_RAIL_BRIDGE',
     'MUS_ASHEN_MEMORIAL',
     'The roots of this tree have grown over an old rail sleeper. Under it there\'s a gap, and pink petals.',
     'A hollow the trains never saw. Something pink is asleep in the sun.'),
    (7, 'Glassfields', (30, 60), 'Grotto_Glassfields', 'GLIMMET', 32, 'ITEM_HARD_STONE', 'MAPSEC_GLASSFIELDS',
     'MUS_ASHEN_MEMORIAL',
     'At the foot of the rock the sand has fallen into a hole. Light glints down there, like glass.',
     'A cool hollow under the sand. Green glass grows out of the walls like flowers.'),
    (8, 'OldHighway', (40, 3), 'Grotto_OldHighway', 'VAROOM', 36, 'ITEM_METAL_COAT', 'MAPSEC_OLD_HIGHWAY',
     'MUS_ASHEN_MEMORIAL',
     'Behind this tree there\'s a gap in the roots, and the smell of oil. Something inside is idling.',
     'A green hollow off the highway. Someone dumped an engine here years ago, and something lives in it.'),
]
EXTRA_TREES = {'Glassfields': (0x28D, 0x28E), 'OldHighway': (0x249, 0x24A)}   # charred bushes / ash-wood trees
VARIANT = {0: 'A', 1: 'A', 2: 'A', 3: 'B', 4: 'B', 5: 'B', 6: 'A', 7: 'B', 8: 'A'}
FLOWERS = {'A': [(3, 3), (5, 3), (4, 5), (11, 10), (13, 7), (2, 6)],
           'B': [(12, 3), (10, 3), (11, 5), (4, 11), (2, 7), (13, 6)]}


def build(v):
    LID = LIDS[v]
    g = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            m = TREE[(y % 2) * 2 + (x % 2)]
            g[y][x] = m | (1 << 10) | (3 << 12)
    def put(x, y, m, coll=0, elev=3):
        g[y][x] = m | (coll << 10) | (elev << 12)
    for y in range(2, 12):
        for x in range(2, 14):
            put(x, y, GRASS)
    for y in (12, 13):
        for x in range(6, 10):
            put(x, y, GRASS)
    px, tx = (9, 2) if v == 'A' else (3, 10)
    for i, m in enumerate(POND_TOP): put(px + i, 3, m, 0, 1)
    for i, m in enumerate(POND_MID): put(px + i, 4, m, 0, 1)
    for i in range(4): put(px + i, 5, SHORE)
    for y in range(8, 11):
        for x in range(tx, tx + 4):
            put(x, y, TALL)
    for x, y in FLOWERS[v]: put(x, y, FLOWER)
    d = 'data/layouts/AshenGrotto' + ('' if v == 'A' else 'B')
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
    open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[m | (1 << 10) | (3 << 12) for m in TREE]))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': LID, 'name': 'AshenGrotto%s_Layout' % ('' if v == 'A' else 'B'), 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Petalburg', 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == LID:
            LJ['layouts'][i] = e
            break
    else:
        LJ['layouts'].append(e)
    wj('data/layouts/layouts.json', LJ)


C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: HIDDEN GROTTOS (tools/ashen/gen_grottos.py). VAR_ASHEN_GROTTOS: bits 0-2 POKeMON met, 4-6 item taken,
// 8-10 grotto found; grottos 3-5 the same bits of VAR_ASHEN_GROTTOS2, addressed as bit + 16; grottos 6-8 the same bits
// of VAR_ASHEN_GROTTOS3, addressed as bit + 32.

static u16 AshenGrottoVar(u32 b)
{
    return b >= 32 ? VAR_ASHEN_GROTTOS3 : b >= 16 ? VAR_ASHEN_GROTTOS2 : VAR_ASHEN_GROTTOS;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenGrottoTest(void)
{
    u32 b = gSpecialVar_0x8004;
    gSpecialVar_Result = (VarGet(AshenGrottoVar(b)) >> (b & 15)) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenGrottoSet(void)
{
    u32 b = gSpecialVar_0x8004;
    u16 var = AshenGrottoVar(b);
    VarSet(var, VarGet(var) | (1 << (b & 15)));
}

// the nine found bits as one number (grotto i = bit i)
u32 AshenGrottoFoundMask(void)
{
    return ((VarGet(VAR_ASHEN_GROTTOS) >> 8) & 7) | (((VarGet(VAR_ASHEN_GROTTOS2) >> 8) & 7) << 3)
         | (((VarGet(VAR_ASHEN_GROTTOS3) >> 8) & 7) << 6);
}

// VAR_RESULT = grottos found
void AshenGrottoFound(void)
{
    u32 v = AshenGrottoFoundMask(), n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    gSpecialVar_Result = n;
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE102_STATE\s+0x4061 // Unused Var',
               '#define VAR_ASHEN_GROTTOS                                0x4061 // Ashen Requiem: HIDDEN GROTTOS (met 0-2, item 4-6, found 8-10)', s)
    s = re.sub(r'#define VAR_FORTREE_CITY_STATE\s+0x405B // Unused Var',
               '#define VAR_ASHEN_GROTTOS2                               0x405B // Ashen Requiem: HIDDEN GROTTOS 4-6 (same bits)', s)
    if 'VAR_ASHEN_GROTTOS3' not in s:
        a = '#define VAR_ROUTE101_STATE                               0x4060\n'
        assert a in s
        s = s.replace(a, a + '#define VAR_ASHEN_GROTTOS3                               0x4060 // Ashen Requiem: HIDDEN GROTTOS 7-9 (same bits; only Route 101 used it)\n')
    assert 'VAR_ASHEN_GROTTOS' in s and 'VAR_ASHEN_GROTTOS2' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: HIDDEN GROTTOS .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    s = s.replace('\tdef_special AshenGrottoTest\n\tdef_special AshenGrottoSet\n\tdef_special AshenGrottoFound\n', '')
    s = s.replace('\tdef_special AshenGrottoTest\n\tdef_special AshenGrottoSet\n', '')
    if 'AshenGrottoTest' not in s:
        s = s.replace('\tdef_special AshenVigilNextReward\n', '\tdef_special AshenVigilNextReward\n'
                      '\tdef_special AshenGrottoTest\n\tdef_special AshenGrottoSet\n\tdef_special AshenGrottoFound\n', 1)
        assert 'AshenGrottoTest' in s
    open(p, 'w').write(s)


def gbit(i, off):
    return 16 * (i // 3) + off + i % 3


def bit(b, op='Test'):
    return '\tsetvar VAR_0x8004, %d\n\tspecial AshenGrotto%s\n' % (b, op)


def root_gap(m, target):
    """A tree cell whose south neighbour is reachable open ground, nearest the target, clear of events."""
    j = cr.map_json(m)
    cr._maps[m] = j
    cr.check(m)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    goodxy = {(x, y) for (x, y, z) in good}
    busy = {(e['x'], e['y']) for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) +
            (j.get('bg_events') or []) + j['object_events']}
    best = None
    for (x, y) in goodxy:
        if y < 3 or not (2 <= x < L.W - 2) or y > L.H - 3 or (x, y - 1) in goodxy:
            continue
        m_, coll, el = L.get(x, y - 1)
        if m_ not in (0xC6, 0xC7, 0x149, 0x1DC, 0x1DD, 0x1E4, 0x1E5, 0x1E6, 0x1E7, 0x209, 0x20A, 0x20B, 0x20C, 0x20F, 0x210, 0x211, 0x212) \
           and m_ not in EXTRA_TREES.get(m, ()):
            continue
        if beh[(x, y)] != 'MB_NORMAL' or any(abs(x - bx) <= 1 and abs(y - by) <= 1 for (bx, by) in busy):
            continue
        d = (x - target[0]) ** 2 + (y - target[1]) ** 2
        if best is None or d < best[0]:
            best = (d, x, y)
    assert best, m
    return best[1], best[2] - 1          # the tree cell (sign); you stand below it


def main():
    build('A')
    build('B')
    plumbing()
    mg = json.load(open('data/maps/map_groups.json'))
    es = rd('data/event_scripts.s')
    for i, route, target, name, sp, lv, item, mapsec, music, gaptext, hollowtext in GROTTOS:
        mid = 'MAP_' + re.sub(r'(?<!^)([A-Z])', r'_\1', name).upper().replace('__', '_')
        # ---- the gap in the roots on the route
        rj = json.load(open('data/maps/%s/map.json' % route))
        S = '%s_EventScript_GrottoGap' % route
        rj['bg_events'] = [b for b in rj['bg_events'] if b.get('script') != S]
        cr._maps[route] = rj
        gx, gy = root_gap(route, target)
        rj['bg_events'].append({'type': 'sign', 'x': gx, 'y': gy, 'elevation': 0,
                                'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH', 'script': S})
        wj('data/maps/%s/map.json' % route, rj)
        blk = '''%(S)s::
	lockall
	msgbox %(T)s, MSGBOX_DEFAULT
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sEnd
	closemessage
%(found)s	playse SE_M_CUT
	warp %(MID)s, %(ex)d, %(ey)d
	waitstate
%(S)sEnd::
	releaseall
	end

''' % {'S': S, 'T': '%s_Text_GrottoGap' % route, 'MID': mid, 'ex': ENTRY[0], 'ey': ENTRY[1], 'found': bit(gbit(i, 8), 'Set')}
        blk += textblock('%s_Text_GrottoGap' % route, BLUE + gaptext)
        blk += textblock('%s_Text_GrottoGapAsk' % route, 'Squeeze through the roots?')
        p = 'data/maps/%s/scripts.inc' % route
        s = rd(p)
        s = re.sub(r'\n?@ >>> grotto.*?@ <<< grotto\n', '\n', s, flags=re.S)
        s = s.rstrip('\n') + '\n\n@ >>> grotto (tools/ashen/gen_grottos.py)\n' + blk + '@ <<< grotto\n'
        open(p, 'w').write(s)
        # ---- the grotto map
        P = name
        LID = LIDS[VARIANT[i]]
        MON_AT, ITEM_AT = MON_ITEM[VARIANT[i]]
        objs = [
            {'local_id': 'LOCALID_GROTTO_MON', 'graphics_id': 'OBJ_EVENT_GFX_SPECIES(%s)' % sp, 'x': MON_AT[0], 'y': MON_AT[1],
             'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0, 'movement_range_y': 0,
             'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': P + '_EventScript_Mon',
             'flag': 'FLAG_TEMP_11'},
            {'local_id': 'LOCALID_GROTTO_ITEM', 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': ITEM_AT[0], 'y': ITEM_AT[1],
             'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_NONE', 'movement_range_x': 0, 'movement_range_y': 0,
             'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': P + '_EventScript_Item',
             'flag': 'FLAG_TEMP_12'},
        ]
        coords = [{'type': 'trigger', 'x': x, 'y': 13, 'elevation': 3, 'var': 'VAR_TEMP_1', 'var_value': '0',
                   'script': P + '_EventScript_Leave'} for x in range(6, 10)]
        os.makedirs('data/maps/' + P, exist_ok=True)
        wj('data/maps/%s/map.json' % P, {
            'id': mid, 'name': P, 'layout': LID, 'music': music, 'region': 'REGION_HOENN',
            'region_map_section': mapsec, 'requires_flash': False, 'weather': 'WEATHER_SUNNY',
            'map_type': 'MAP_TYPE_ROUTE', 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True,
            'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
            'object_events': objs, 'warp_events': [], 'coord_events': coords,
            'bg_events': [{'type': 'sign', 'x': 3, 'y': 1, 'elevation': 0,
                           'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH', 'script': P + '_EventScript_Hollow'}]})
        sc = '''@ Ashen Requiem: a hidden grotto (tools/ashen/gen_grottos.py; re-run it rather than editing).
%(P)s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(P)s_OnTransition
	.byte 0

%(P)s_OnTransition:
	setvar VAR_TEMP_1, 0
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_12
%(met)s	call_if_eq VAR_RESULT, TRUE, %(P)s_EventScript_HideMon
%(took)s	call_if_eq VAR_RESULT, TRUE, %(P)s_EventScript_HideItem
	end

%(P)s_EventScript_HideMon::
	setflag FLAG_TEMP_11
	return

%(P)s_EventScript_HideItem::
	setflag FLAG_TEMP_12
	return

%(P)s_EventScript_Leave::
	lockall
	playse SE_M_CUT
	warp MAP_%(ROUTE)s, %(rx)d, %(ry)d
	waitstate
	releaseall
	end

%(P)s_EventScript_Hollow::
	msgbox %(P)s_Text_Hollow, MSGBOX_SIGN
	end

%(P)s_EventScript_Item::
	lock
	finditem %(item)s
	goto_if_eq VAR_0x8007, FALSE, %(P)s_EventScript_ItemEnd   @ Std_FindItem: TRUE if it fit in the bag
%(settook)s	setflag FLAG_TEMP_12
%(P)s_EventScript_ItemEnd::
	release
	end

%(P)s_EventScript_Mon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_%(sp)s, CRY_MODE_ENCOUNTER
	msgbox %(P)s_Text_Mon, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_%(sp)s, %(lv)d
%(setmet)s	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(P)s_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, %(P)s_EventScript_MonGone
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, %(P)s_EventScript_MonFled
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, %(P)s_EventScript_MonFled
	goto %(P)s_EventScript_MonGone
	end

%(P)s_EventScript_MonFled::
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_GROTTO_MON
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox %(P)s_Text_MonFled, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_MonGone::
	goto Common_EventScript_RemoveStaticPokemon
	end

''' % {'P': P, 'ROUTE': re.sub(r'(?<!^)([A-Z])', r'_\1', route).upper(), 'rx': gx, 'ry': gy + 1,
       'met': bit(gbit(i, 0)), 'took': bit(gbit(i, 4)), 'settook': bit(gbit(i, 4), 'Set'), 'setmet': bit(gbit(i, 0), 'Set'),
       'item': item, 'sp': sp, 'lv': lv}
        sc += textblock(P + '_Text_Hollow', BLUE + hollowtext)
        sc += textblock(P + '_Text_Mon', BLUE + 'The %s lifts its head. It has never seen a person before.' % sp)
        sc += textblock(P + '_Text_MonFled', BLUE + 'The %s slipped away through the roots. It won\'t be back.' % sp)
        open('data/maps/%s/scripts.inc' % P, 'w').write(sc)
        if P not in mg['gMapGroup_AshenRequiem']:
            mg['gMapGroup_AshenRequiem'].append(P)
        anchor = '\t.include "data/maps/HalcyonBreakwater/scripts.inc"\n'
        inc = '\t.include "data/maps/%s/scripts.inc"\n' % P
        if inc not in es:
            es = es.replace(anchor, anchor + inc)
        print('%-14s gap %d,%d -> %s (%s lv %d)' % (route, gx, gy, mid, sp, lv))
    wj('data/maps/map_groups.json', mg)
    open('data/event_scripts.s', 'w').write(es)


if __name__ == '__main__':
    main()
