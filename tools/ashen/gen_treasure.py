#!/usr/bin/env python3
"""Ashen Requiem: TREASURE MAPS, a side quest (round 22; re-runnable; after the town/route generators and gen_static).

Somebody tore a smuggler's map into four and hid the pieces in RUSTLINE, THE KILN, the BRINEWORKS and the SKYWAY (satchel
objects LOCALID_TREASURE_<MAP>, FLAG_TEMP_16). Each scrap shows a landmark on another road and an X: the signal box on
the OLD RAIL BRIDGE, the oasis pool in the GLASSFIELDS, the boarded house on HOLLOW ROAD, the sealed tomb on SPIRE ROAD.
Face the X (a bg event on plain ground) with the scrap in hand and you dig up the cache (Rare Candy x5 / Gold Bottle Cap /
PP Max x3 / Big Nugget); all four: Ability Patch + Comet Shard. Without the scrap the ground is just ground.
VAR_ASHEN_TREASURE (0x4069): scraps 0-3, dug 8-11, done 14 (AshenBitTest / Set / Count).
Scripts between `@ >>> treasure` / `@ <<< treasure`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'treasure'
VAR, HIDE = 'VAR_ASHEN_TREASURE', 'FLAG_TEMP_16'
# i, scrap map, scrap target, cache map, cache target, landmark, landmark cell, reward
TREASURE = [
    (0, 'Rustline', (9, 17), 'OldRailBridge', (9, 80), 'the SIGNAL BOX on its island', (6, 78), 'ITEM_RARE_CANDY, 5'),
    (1, 'TheKiln', (6, 17), 'Glassfields', (25, 117), 'the oasis pool', (28, 117), 'ITEM_GOLD_BOTTLE_CAP'),
    (2, 'Brineworks', (16, 40), 'HollowRoad', (15, 54), 'the boarded house by the sea', (12, 52), 'ITEM_PP_MAX, 3'),
    (3, 'Skyway', (34, 21), 'SpireRoad', (12, 91), 'the sealed tomb', (8, 87), 'ITEM_BIG_NUGGET'),
]
ROAD = {'OldRailBridge': 'the OLD RAIL BRIDGE', 'Glassfields': 'the GLASSFIELDS', 'HollowRoad': 'HOLLOW ROAD',
        'SpireRoad': 'SPIRE ROAD'}


def lid(m):
    return 'LOCALID_TREASURE_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def find_cell(m, target):
    """a reachable plain cell near target (gen_letters.place's rules), without leaving an object there"""
    tmp = 'LOCALID_TREASURE_TMP'
    gl.place(m, tmp, 'OBJ_EVENT_GFX_ITEM_BALL', target, '0x0')
    j = json.load(open('data/maps/%s/map.json' % m))
    o = [o for o in j['object_events'] if o.get('local_id') == tmp][0]
    j['object_events'] = [o2 for o2 in j['object_events'] if o2.get('local_id') != tmp]
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gl.cr._maps[m] = j
    return o['x'], o['y']


def direction(dx, dy):
    if abs(dx) >= 3 * abs(dy):
        dy = 0
    elif abs(dy) >= 3 * abs(dx):
        dx = 0
    ns = 'south' if dy > 0 else ('north' if dy < 0 else '')
    ew = 'east' if dx > 0 else ('west' if dx < 0 else '')
    return (ns + '-' + ew).strip('-') if ns and ew else (ns or ew)


def main():
    for i, sm, st, cm, ct, landmark, lcell, reward in TREASURE:
        # the cache: a bg event on plain ground
        j = json.load(open('data/maps/%s/map.json' % cm))
        S = '%s_EventScript_Treasure' % cm
        j['bg_events'] = [b for b in j.get('bg_events', []) if b.get('script') != S]
        open('data/maps/%s/map.json' % cm, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        gl.cr._maps[cm] = j
        x, y = find_cell(cm, ct)
        j = json.load(open('data/maps/%s/map.json' % cm))
        j['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0,
                               'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': S})
        open('data/maps/%s/map.json' % cm, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        gl.cr._maps[cm] = j
        dx, dy = x - lcell[0], y - lcell[1]
        steps = abs(dx) + abs(dy)
        clue = '%s, %d paces %s of %s' % (ROAD[cm], steps, direction(dx, dy), landmark)
        T = '%s_Text_Treasure' % cm
        b = S + '::\n\tlockall\n' + bit(i, None, S + 'Nothing') + bit(8 + i, S + 'Dug')
        b += '\tmsgbox %sDig, MSGBOX_DEFAULT\n\tplayse SE_M_DIG\n\twaitse\n\tdelay 20\n' % T
        b += setbit(8 + i) + '\tmsgbox %sFound, MSGBOX_DEFAULT\n\tgiveitem %s\n' % (T, reward)
        b += '\tsetvar VAR_0x8005, %s\n\tcall EventScript_AshenTreasureCheckAll\n\treleaseall\n\tend\n\n' % VAR
        b += S + 'Dug::\n\tmsgbox %sFilled, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n' % T
        b += S + 'Nothing::\n\treleaseall\n\tend\n\n'
        b += text(T + 'Dig', [BLUE + 'The ground here matches the X on the map scrap. {PLAYER} digs into the ash...'])
        b += text(T + 'Found', [BLUE + 'A rusted tin box, sealed with wax. Inside, wrapped in oilcloth...'])
        b += text(T + 'Filled', [BLUE + 'The hole where the cache was, filled back in.'])
        gs.put_block(cm, b)
        print('%-14s cache at %d,%d  (%s)' % (cm, x, y, clue))

        # the scrap
        L = lid(sm)
        gl.place(sm, L, 'OBJ_EVENT_GFX_ITEM_BALL', st, '%s_EventScript_TreasureScrap' % sm)
        gs.set_flag(sm, L, HIDE)
        P, T = '%s_EventScript_TreasureScrap' % sm, '%s_Text_TreasureScrap' % sm
        b = '%s_OnTransitionTreasure::\n' % sm + bit(i, '%s_OnTransitionTreasureHide' % sm)
        b += '\tclearflag %s\n\treturn\n%s_OnTransitionTreasureHide::\n\tsetflag %s\n\treturn\n\n' % (HIDE, sm, HIDE)
        b += P + '::\n\tlock\n\tplayse SE_SELECT\n' + setbit(i)
        b += '\tremoveobject %s\n\tsetflag %s\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (L, HIDE, T)
        b += text(T, [BLUE + 'Inside the satchel: a torn scrap of a hand-drawn map, smudged with soot.',
                      BLUE + 'It shows %s and an X: %s.' % (ROAD[cm], clue)])
        gs.put_block(sm, b)
        gs.add_transition(sm, '%s_OnTransitionTreasure' % sm)
    # shared: all four dug
    s = '@ Ashen Requiem: treasure maps (tools/ashen/gen_treasure.py)\n'
    s += 'EventScript_AshenTreasureCheckAll::\n\tsetvar VAR_0x8004, 14\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, TRUE, EventScript_AshenTreasureRet\n'
    for k in range(4):
        s += '\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenTreasureRet\n' % (8 + k)
    s += '\tsetvar VAR_0x8004, 14\n\tspecial AshenBitSet\n\tmsgbox EventScript_AshenTreasure_Text_All, MSGBOX_DEFAULT\n'
    s += '\tgiveitem ITEM_ABILITY_PATCH\n\tgiveitem ITEM_COMET_SHARD\nEventScript_AshenTreasureRet::\n\treturn\n\n'
    s += text('EventScript_AshenTreasure_Text_All', [BLUE + 'That was the fourth cache. Under the oilcloth, a note in the same hand as the map:',
                                                     '"If you found all four, you earned the rest. Spend it on something that grows. - R."'])
    open('data/scripts/ashen_treasure.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    if 'ashen_treasure.inc' not in es:
        es = es.replace('\t.include "data/scripts/ashen_shuttle.inc"\n', '\t.include "data/scripts/ashen_shuttle.inc"\n\t.include "data/scripts/ashen_treasure.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(es)
    print('treasure written')


if __name__ == '__main__':
    main()
