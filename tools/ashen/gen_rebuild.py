#!/usr/bin/env python3
"""Ashen Requiem: REBUILD OLD CINDERHALL, postgame (round 22; re-runnable; after gen_postgame_ashfall.py,
gen_family_home.py and gen_cinderhall_polish.py).

SEAL: FOREMAN ROSALIND of the Lantern Press rebuilding committee. BURN: KEEPER ASHFORD of the Covenant. Both stand at
the plaza (src/ashen_rebuild.c keeps the donations: money ¥1,000-¥50,000 at a time, or every valuable in the BAG at its
full price). Four stages at ¥10,000 / 30,000 / 60,000 / 100,000 in all:
  SEAL 1 CLEAR THE STREETS (wrecks and burnt scrub gone), 2 GREEN THE YARDS (the ash yards turn to grass and flowers),
       3 OPEN THE HOUSES (three neighbours move back), 4 HOME AGAIN (three more; the town is alive).
  BURN 1 LIGHT THE BRAZIERS (four along the avenue), 2 CLEAR THE PILGRIM ROAD (wrecks and scrub gone), 3 GATHER THE
       FAITHFUL (two pilgrims), 4 RAISE THE SHRINE (candles by the memorial, an attendant).
Rewards per stage: Rare Candy x3, PP Max x2, Ability Patch, Gold Bottle Cap x2. A finished stage reloads the map in place.
Objects: FLAG_TEMP_11 braziers, _12 Seal neighbours, _13 Burn pilgrims, _14 Seal home-again, _15 Burn shrine.
Scripts between `@ >>> rebuild` / `@ <<< rebuild`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs
from mapedit import Layout

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'rebuild'
M = 'OldCinderhall'
P, T = '%s_EventScript_Rebuild' % M, '%s_Text_Rebuild' % M
ASPHALT, GROUND, YARD, GRASS, FLOWER = 0x223, 0x218, 0x20A, 0x001, 0x004
WRECKS = [(5, 13), (6, 13), (27, 13), (28, 13), (15, 19), (16, 19), (22, 22), (23, 22)]
SCRUB = [((25, 10), GROUND), ((26, 10), GROUND), ((25, 11), GROUND), ((26, 11), GROUND),
         ((9, 20), GROUND), ((10, 20), GROUND), ((9, 21), ASPHALT), ((10, 21), ASPHALT)]
FLAMES = [(12, 17), (19, 17), (13, 25), (18, 25)]
CANDLES = [(13, 7), (18, 7)]
# local id, gfx, target, flag, line
PEOPLE = [
    ('LOCALID_REBUILD_CARPENTER', 'OBJ_EVENT_GFX_MAN_3', (6, 10), 'FLAG_TEMP_12',
     'CARPENTER: New roof beams on the old bakery. Smell that? Sawdust instead of ash.'),
    ('LOCALID_REBUILD_SWEEPER', 'OBJ_EVENT_GFX_WOMAN_3', (24, 14), 'FLAG_TEMP_12',
     'NEIGHBOUR: I swept this step every morning for twenty years. Eight years off. My arm remembers.'),
    ('LOCALID_REBUILD_KID', 'OBJ_EVENT_GFX_BOY_2', (22, 9), 'FLAG_TEMP_12',
     'BOY: My gran says this was her street. Now it\'s mine too!'),
    ('LOCALID_REBUILD_MOTHER', 'OBJ_EVENT_GFX_WOMAN_5', (9, 23), 'FLAG_TEMP_14',
     'MOTHER: We were in the camp the whole forty days. Now we\'re home. Really home.'),
    ('LOCALID_REBUILD_ELDER', 'OBJ_EVENT_GFX_OLD_MAN', (25, 22), 'FLAG_TEMP_14',
     'ELDER: Four hundred and twelve names on that stone. Tonight there are lights in the windows again. Both are true.'),
    ('LOCALID_REBUILD_FIDDLER', 'OBJ_EVENT_GFX_MAN_5', (20, 11), 'FLAG_TEMP_14',
     'FIDDLER: First tune on the square since the ASHFALL. Requests? Anything but the Requiem.'),
    ('LOCALID_REBUILD_PILGRIM_1', 'OBJ_EVENT_GFX_HEX_MANIAC', (6, 10), 'FLAG_TEMP_13',
     'PILGRIM: We walked from the Spire with our lamps lit. The fire remembers this road.'),
    ('LOCALID_REBUILD_PILGRIM_2', 'OBJ_EVENT_GFX_OLD_WOMAN', (24, 14), 'FLAG_TEMP_13',
     'PILGRIM: My daughter\'s name is on the stone. I bring her an ember every year.'),
    ('LOCALID_REBUILD_ATTENDANT', 'OBJ_EVENT_GFX_EXPERT_M', (9, 23), 'FLAG_TEMP_15',
     'ATTENDANT: The shrine stays lit. Night and day. Someone must always be awake for them.'),
]
STAGES = {
    'Seal': ['CLEAR THE STREETS', 'GREEN THE YARDS', 'OPEN THE HOUSES', 'HOME AGAIN'],
    'Burn': ['LIGHT THE BRAZIERS', 'CLEAR THE PILGRIM ROAD', 'GATHER THE FAITHFUL', 'RAISE THE SHRINE'],
}
DONE = {
    'Seal': ['ROSALIND: The tow trucks came at dawn. Every wreck, every burnt thicket, gone. You can see the street now!',
             'ROSALIND: Grass seed in every yard, and the first flowers already. GARDENSHADE sent the seed. FERN says hello.',
             'ROSALIND: Three families have their keys back. Three! We had a party in the street last night.',
             'ROSALIND: That\'s it. That\'s the last of it. OLD CINDERHALL is a town again. Not what it was. Something new. Ours.'],
    'Burn': ['ASHFORD: Four braziers on the avenue, lit and fed. The fire walks the road again.',
             'ASHFORD: The pilgrim road is clear. No more wrecks between the faithful and the stone.',
             'ASHFORD: They come now. Every day a few more, carrying their lamps. The faithful gather.',
             'ASHFORD: The shrine is raised. The memorial burns with candles that will never go out. The ash is honoured.'],
}
REWARD = ['ITEM_RARE_CANDY, 3', 'ITEM_PP_MAX, 2', 'ITEM_ABILITY_PATCH', 'ITEM_GOLD_BOTTLE_CAP, 2']
MONEY = [(1000, 10), (5000, 50), (10000, 100), (50000, 500)]


def obj(j, lid, gfx, x, y, flag, script, move='MOVEMENT_TYPE_LOOK_AROUND'):
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
    j['object_events'].append({'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
        'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
        'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag})


def main():
    path = 'data/maps/%s/map.json' % M
    j = json.load(open(path))
    # clear our old objects first so place() sees the real free floor
    j['object_events'] = [o for o in j['object_events'] if not (o.get('local_id') or '').startswith('LOCALID_REBUILD')]
    open(path, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gl.cr._maps[M] = j
    gl.place(M, 'LOCALID_REBUILD_FOREMAN', 'OBJ_EVENT_GFX_HIKER', (18, 13), P)
    j = json.load(open(path))
    fo = [o for o in j['object_events'] if o.get('local_id') == 'LOCALID_REBUILD_FOREMAN'][0]
    fo['flag'] = 'FLAG_HIDE_CINDER_SEAL'
    obj(j, 'LOCALID_REBUILD_KEEPER', 'OBJ_EVENT_GFX_HEX_MANIAC', fo['x'], fo['y'], 'FLAG_HIDE_CINDER_BURN', P)
    for k, (x, y) in enumerate(FLAMES):
        obj(j, 'LOCALID_REBUILD_FLAME_%d' % k, 'OBJ_EVENT_GFX_ASHEN_FLAME', x, y, 'FLAG_TEMP_11', '0x0', 'MOVEMENT_TYPE_NONE')
    for k, (x, y) in enumerate(CANDLES):
        obj(j, 'LOCALID_REBUILD_CANDLE_%d' % k, 'OBJ_EVENT_GFX_ASHEN_CANDLE', x, y, 'FLAG_TEMP_15', '0x0', 'MOVEMENT_TYPE_NONE')
    open(path, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gl.cr._maps[M] = j
    lines = {}
    taken = {}
    for lid, gfx, target, flag, line in PEOPLE:
        S = '%s_EventScript_%s' % (M, lid[len('LOCALID_'):].title().replace('_', ''))
        if target in taken:                               # the Burn pilgrim takes the Seal neighbour's spot
            x, y = taken[target]
            j = json.load(open(path))
            obj(j, lid, gfx, x, y, flag, S)
            open(path, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
            gl.cr._maps[M] = j
        else:
            gl.place(M, lid, gfx, target, S)
            gs.set_flag(M, lid, flag)
            j = json.load(open(path))
            o = [o for o in j['object_events'] if o.get('local_id') == lid][0]
            taken[target] = (o['x'], o['y'])
        lines[S] = line

    L = Layout(json.load(open(path))['layout'])
    yards = [(x, y) for y in range(L.H) for x in range(L.W) if L.get(x, y)[0] == YARD]

    # ---- OnLoad: draw the stage reached
    b = '%s_OnLoadRebuild::\n\tgoto_if_lt VAR_ASHEN_STORY, 39, %s_OnLoadRebuildEnd\n\tspecial AshenRebuildStage\n' % (M, M)
    b += '\tgoto_if_set FLAG_REQUIEM_BURN, %s_OnLoadRebuildBurn\n' % M
    b += '\tgoto_if_lt VAR_RESULT, 1, %s_OnLoadRebuildEnd\n\tcall %s_OnLoadRebuildClear\n' % (M, M)
    b += '\tgoto_if_lt VAR_RESULT, 2, %s_OnLoadRebuildEnd\n' % M
    for k, (x, y) in enumerate(yards):
        mt = FLOWER if (x * 7 + y * 3) % 5 == 0 else GRASS
        b += '\tsetmetatile %d, %d, 0x%03X, FALSE\n' % (x, y, mt)
    b += '\tgoto %s_OnLoadRebuildEnd\n' % M
    b += '%s_OnLoadRebuildBurn::\n\tgoto_if_lt VAR_RESULT, 2, %s_OnLoadRebuildEnd\n\tcall %s_OnLoadRebuildClear\n' % (M, M, M)
    b += '%s_OnLoadRebuildEnd::\n\treturn\n\n' % M
    b += '%s_OnLoadRebuildClear::\n' % M
    for x, y in WRECKS:
        b += '\tsetmetatile %d, %d, 0x%03X, FALSE\n' % (x, y, ASPHALT)
    for (x, y), mt in SCRUB:
        b += '\tsetmetatile %d, %d, 0x%03X, FALSE\n' % (x, y, mt)
    b += '\treturn\n\n'

    # ---- OnTransition: who is out
    b += '%s_OnTransitionRebuild::\n' % M
    for f in ('FLAG_TEMP_11', 'FLAG_TEMP_12', 'FLAG_TEMP_13', 'FLAG_TEMP_14', 'FLAG_TEMP_15'):
        b += '\tsetflag %s\n' % f
    b += '\tgoto_if_lt VAR_ASHEN_STORY, 39, %s_OnTransitionRebuildEnd\n\tspecial AshenRebuildStage\n' % M
    b += '\tgoto_if_set FLAG_REQUIEM_BURN, %s_OnTransitionRebuildBurn\n' % M
    b += '\tgoto_if_lt VAR_RESULT, 3, %s_OnTransitionRebuildEnd\n\tclearflag FLAG_TEMP_12\n' % M
    b += '\tgoto_if_lt VAR_RESULT, 4, %s_OnTransitionRebuildEnd\n\tclearflag FLAG_TEMP_14\n' % M
    b += '\tgoto %s_OnTransitionRebuildEnd\n' % M
    b += '%s_OnTransitionRebuildBurn::\n\tgoto_if_lt VAR_RESULT, 1, %s_OnTransitionRebuildEnd\n\tclearflag FLAG_TEMP_11\n' % (M, M)
    b += '\tgoto_if_lt VAR_RESULT, 3, %s_OnTransitionRebuildEnd\n\tclearflag FLAG_TEMP_13\n' % M
    b += '\tgoto_if_lt VAR_RESULT, 4, %s_OnTransitionRebuildEnd\n\tclearflag FLAG_TEMP_15\n' % M
    b += '%s_OnTransitionRebuildEnd::\n\treturn\n\n' % M

    # ---- the foreman / keeper
    b += P + '::\n\tlock\n\tfaceplayer\n\tcall %sRewards\n\tspecial AshenRebuildStage\n' % P
    b += '\tgoto_if_eq VAR_RESULT, 4, %sDone\n' % P
    b += '\tgoto_if_set FLAG_REQUIEM_BURN, %sIntroBurn\n\tmsgbox %sIntroSeal, MSGBOX_DEFAULT\n\tgoto %sStatus\n' % (P, T, P)
    b += P + 'IntroBurn::\n\tmsgbox %sIntroBurn, MSGBOX_DEFAULT\n' % T
    b += P + 'Status::\n\tspecial AshenRebuildStage\n'
    for e in ('Seal', 'Burn'):
        for k in range(4):
            b += '\tgoto_if_eq VAR_0x8006, %d, %sName%s%d\n' % (k + 1, P, e, k) if e == 'Seal' else ''
    b += '\tgoto %sMenu\n' % P
    for k in range(4):
        b += P + 'NameSeal%d::\n\tgoto_if_set FLAG_REQUIEM_BURN, %sNameBurn%d\n\tbufferstring STR_VAR_2, %sStageSeal%d\n\tgoto %sMenu\n' % (k, P, k, T, k, P)
        b += P + 'NameBurn%d::\n\tbufferstring STR_VAR_2, %sStageBurn%d\n\tgoto %sMenu\n' % (k, T, k, P)
    b += P + 'Menu::\n\tshowmoneybox 19, 0\n\tmessage %sNeed\n\twaitmessage\n' % T
    for k, (yen, units) in enumerate(MONEY):
        b += '\tdynmultipush %sGive%d, %d\n' % (T, k, k + 1)
    b += '\tdynmultipush %sGiveValuables, 5\n\tdynmultipush %sGiveNone, 0\n' % (T, T)
    b += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 1, DYN_MULTICHOICE_CB_NONE\n'
    for k in range(4):
        b += '\tgoto_if_eq VAR_RESULT, %d, %sMoney%d\n' % (k + 1, P, k)
    b += '\tgoto_if_eq VAR_RESULT, 5, %sValuables\n' % P
    b += '\thidemoneybox\n\tmsgbox %sBye, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    for k, (yen, units) in enumerate(MONEY):
        b += P + 'Money%d::\n\tcheckmoney %d\n\tgoto_if_eq VAR_RESULT, FALSE, %sPoor\n' % (k, yen, P)
        b += '\tremovemoney %d\n\tupdatemoneybox\n\tplayse SE_SHOP\n\tsetvar VAR_0x8004, %d\n\tspecial AshenRebuildAdd\n' % (yen, units)
        b += '\tmsgbox %sThanks, MSGBOX_DEFAULT\n\tgoto %sAfterGift\n\n' % (T, P)
        b += text('%sGive%d' % (T, k), ['¥%s' % format(yen, ',')])
    b += text(T + 'GiveValuables', ['VALUABLES'])
    b += text(T + 'GiveNone', ['NOTHING'])
    b += P + 'Poor::\n\tmsgbox %sPoor, MSGBOX_DEFAULT\n\tgoto %sStatus\n\n' % (T, P)
    b += P + 'Valuables::\n\tspecial AshenRebuildValuables\n\tgoto_if_eq VAR_RESULT, 0, %sNoValuables\n' % P
    b += '\tmsgbox %sValuablesAsk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sStatus\n' % (T, P)
    b += '\tspecial AshenRebuildDonateValuables\n\tplayse SE_SHOP\n\tmsgbox %sThanks, MSGBOX_DEFAULT\n\tgoto %sAfterGift\n\n' % (T, P)
    b += P + 'NoValuables::\n\tmsgbox %sNoValuables, MSGBOX_DEFAULT\n\tgoto %sStatus\n\n' % (T, P)
    b += P + 'AfterGift::\n\tspecial AshenRebuildStage\n\tgoto_if_le VAR_RESULT, VAR_0x8005, %sStatus\n' % P
    b += '\thidemoneybox\n\tcall %sRewards\n\tclosemessage\n\tfadescreen FADE_TO_BLACK\n\tspecial AshenMT_RefreshMapInPlace\n\twaitstate\n\trelease\n\tend\n\n' % P
    # rewards for every stage reached and not yet paid
    b += P + 'Rewards::\n\tspecial AshenRebuildStage\n\tgoto_if_le VAR_RESULT, VAR_0x8005, %sRewardsEnd\n' % P
    for k in range(4):
        b += '\tgoto_if_eq VAR_0x8005, %d, %sStage%d\n' % (k, P, k)
    b += P + 'RewardsEnd::\n\treturn\n\n'
    for k in range(4):
        b += P + 'Stage%d::\n\tplayfanfare MUS_OBTAIN_BADGE\n\tgoto_if_set FLAG_REQUIEM_BURN, %sStage%dBurn\n' % (k, P, k)
        b += '\tmsgbox %sDoneSeal%d, MSGBOX_DEFAULT\n\tgoto %sStage%dGive\n' % (T, k, P, k)
        b += P + 'Stage%dBurn::\n\tmsgbox %sDoneBurn%d, MSGBOX_DEFAULT\n' % (k, T, k)
        b += P + 'Stage%dGive::\n\twaitfanfare\n\tgiveitem %s\n\tspecial AshenRebuildMarkRewarded\n\tgoto %sRewards\n\n' % (k, REWARD[k], P)
        b += text('%sDoneSeal%d' % (T, k), [DONE['Seal'][k]])
        b += text('%sDoneBurn%d' % (T, k), [DONE['Burn'][k]])
        b += text('%sStageSeal%d' % (T, k), [STAGES['Seal'][k]])
        b += text('%sStageBurn%d' % (T, k), [STAGES['Burn'][k]])
    b += P + 'Done::\n\tgoto_if_set FLAG_REQUIEM_BURN, %sDoneBurn\n\tmsgbox %sAllSeal, MSGBOX_DEFAULT\n\trelease\n\tend\n' % (P, T)
    b += P + 'DoneBurn::\n\tmsgbox %sAllBurn, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += text(T + 'IntroSeal', ['ROSALIND: LANTERN PRESS rebuilding committee. We\'re bringing OLD CINDERHALL back, one street at a time.',
                                'Money helps. So do valuables: nuggets, pearls, relics. We sell them on for timber and glass.'])
    b += text(T + 'IntroBurn', ['ASHFORD: The Covenant raises a shrine here, where the fire first answered. Every gift feeds the flame.',
                                'Coin, or treasures: nuggets, pearls, old relics. The faithful turn them into fire.'])
    b += text(T + 'Need', ['Next: {STR_VAR_2}. It needs ¥{STR_VAR_3} more. Will you give?'])
    b += text(T + 'Thanks', ['Thank you. Every bit goes into the town.'])
    b += text(T + 'Poor', ['You don\'t have that much on you.'])
    b += text(T + 'NoValuables', ['You\'re not carrying anything of value. Nuggets, pearls, stardust, relics: those all help.'])
    b += text(T + 'ValuablesAsk', ['Give every valuable in your BAG? They\'re worth ¥{STR_VAR_2} to us.'])
    b += text(T + 'Bye', ['Come back any time. The town will still be here. That\'s the point.'])
    b += text(T + 'AllSeal', ['ROSALIND: OLD CINDERHALL is home again. Go and walk it. That\'s all the thanks we need.'])
    b += text(T + 'AllBurn', ['ASHFORD: The shrine burns. Go to the stone and see. The ash is remembered.'])
    for S, line in lines.items():
        b += S + '::\n\tmsgbox %sText, MSGBOX_NPC\n\tend\n\n' % S
        b += text(S + 'Text', [line])
    gs.put_block(M, b)
    gs.add_transition(M, '%s_OnTransitionRebuild' % M)
    p = 'data/maps/%s/scripts.inc' % M
    s = open(p).read()
    if '\tcall %s_OnLoadRebuild\n' % M not in s:
        s = s.replace('%s_OnLoad:\n' % M, '%s_OnLoad:\n\tcall %s_OnLoadRebuild\n' % (M, M), 1)
        open(p, 'w').write(s)
    print('rebuild written; %d yard cells' % len(yards))


if __name__ == '__main__':
    main()
