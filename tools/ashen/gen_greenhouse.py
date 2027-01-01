#!/usr/bin/env python3
"""Ashen Requiem: THE GREENHOUSE (round 17; re-runnable; run after gen_gardenshade.py / gen_window_lights.py and the
people-placing generators).

The old CINDERHALL GREENHOUSE stood on Gardenshade's north-west bed (x 3-7, rows 4-7: a log fence over dead stalks); its
glass is long gone. GREENKEEPER WILLA waits there. Once FERN's soil report is out (story 11) she asks you to help turn
the beds over: rows 5 and 7 become berry soil (General 0x14b-0x14d, the Withered Walk soil) with six berry trees on
x 4-6 (BERRY_TREE_ASHEN_GREENHOUSE_1-6 = ids 100-105, empty at first; row 6 stays the walkway between them). From then
on she hands out one rare seed a day (FLAG_DAILY_ASHEN_GREENHOUSE 0x926): Lum, Sitrus, Liechi, Ganlon, Salac, Petaya,
Apicot, Starf by RTC day. VAR_ASHEN_GREENHOUSE (0x4067, was VAR_ROUTE108_STATE): bit 0 restored, bits 8-15 seeds given.
The trees hide with FLAG_TEMP_1B until the beds are restored; Gardenshade_OnLoad sets the soil.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'greenhouse'
gs.TAG = TAG
M = 'Gardenshade'
ROWS = (5, 7)
SOIL = {3: 0x14b, 4: 0x14c, 5: 0x14c, 6: 0x14c, 7: 0x14d}
TREES = [(x, y) for y in ROWS for x in (4, 5, 6)]
SEEDS = ['ITEM_LUM_BERRY', 'ITEM_SITRUS_BERRY', 'ITEM_LIECHI_BERRY', 'ITEM_GANLON_BERRY', 'ITEM_SALAC_BERRY',
         'ITEM_PETAYA_BERRY', 'ITEM_APICOT_BERRY', 'ITEM_STARF_BERRY']


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE108_STATE\s+0x4067 // Unused Var',
               '#define VAR_ASHEN_GREENHOUSE                             0x4067 // Ashen Requiem: the greenhouse (restored 0, seeds 8-15)', s)
    assert 'VAR_ASHEN_GREENHOUSE' in s; open(p, 'w').write(s)
    p = 'include/constants/flags.h'; s = open(p).read()
    s = re.sub(r'#define FLAG_UNUSED_0x926\s+\(DAILY_FLAGS_START \+ 0x6\)  // Unused Flag',
               '#define FLAG_DAILY_ASHEN_GREENHOUSE                 (DAILY_FLAGS_START + 0x6)  // Ashen Requiem: the greenhouse seed (gen_greenhouse.py)', s)
    assert 'FLAG_DAILY_ASHEN_GREENHOUSE' in s; open(p, 'w').write(s)
    p = 'include/constants/berry.h'; s = open(p).read()
    if 'BERRY_TREE_ASHEN_GREENHOUSE_1' not in s:
        s = s.replace('// Remainder are unused', '// Ashen Requiem: the Gardenshade greenhouse (gen_greenhouse.py)\n' +
                      ''.join('#define BERRY_TREE_ASHEN_GREENHOUSE_%d %d\n' % (i + 1, 100 + i) for i in range(6)) +
                      '\n// Remainder are unused', 1)
        open(p, 'w').write(s)


def main():
    plumbing()
    j = json.load(open('data/maps/%s/map.json' % M))
    j['object_events'] = [o for o in j['object_events'] if not o.get('local_id', '').startswith('LOCALID_GREENHOUSE_')]
    for i, (x, y) in enumerate(TREES):
        j['object_events'].append({
            'local_id': 'LOCALID_GREENHOUSE_TREE_%d' % (i + 1), 'graphics_id': 'OBJ_EVENT_GFX_BERRY_TREE', 'x': x, 'y': y,
            'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_BERRY_TREE_GROWTH', 'movement_range_x': 0,
            'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': 'BERRY_TREE_ASHEN_GREENHOUSE_%d' % (i + 1), 'script': 'BerryTreeScript',
            'flag': 'FLAG_TEMP_1B'})
    open('data/maps/%s/map.json' % M, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    S, T = '%s_EventScript_Willa' % M, '%s_Text_Willa' % M
    # WILLA stands above the fence (the street is too full for gl.place's open-floor rule)
    j = json.load(open('data/maps/%s/map.json' % M))
    j['object_events'].append({
        'local_id': 'LOCALID_GREENHOUSE_WILLA', 'graphics_id': 'OBJ_EVENT_GFX_WOMAN_3', 'x': 5, 'y': 3, 'elevation': 3,
        'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': S, 'flag': '0'})
    open('data/maps/%s/map.json' % M, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    gs.add_transition(M, '%s_OnTransitionGreenhouse' % M)
    # the soil, on load
    p = 'data/maps/%s/scripts.inc' % M; s = open(p).read()
    if '\tcall %s_OnLoadGreenhouse\n' % M not in s:
        s = s.replace('%s_OnLoad:\n' % M, '%s_OnLoad:\n\tcall %s_OnLoadGreenhouse\n' % (M, M), 1)
        open(p, 'w').write(s)
    soil = ''.join('\tsetmetatile %d, %d, 0x%x, TRUE\n' % (x, y, m) for y in ROWS for x, m in SOIL.items())
    blk = '''%(M)s_OnLoadGreenhouse::
	call %(M)s_GreenhouseTest
	goto_if_eq VAR_RESULT, FALSE, %(M)s_OnLoadGreenhouseEnd
%(soil)s%(M)s_OnLoadGreenhouseEnd::
	return

%(M)s_OnTransitionGreenhouse::
	setflag FLAG_TEMP_1B
	call %(M)s_GreenhouseTest
	goto_if_eq VAR_RESULT, FALSE, %(M)s_OnTransitionGreenhouseEnd
	clearflag FLAG_TEMP_1B
%(M)s_OnTransitionGreenhouseEnd::
	return

@ VAR_RESULT = TRUE once the beds are turned over (bit 0 of VAR_ASHEN_GREENHOUSE; the var is only ever 0 or odd)
%(M)s_GreenhouseTest::
	setvar VAR_RESULT, FALSE
	goto_if_eq VAR_ASHEN_GREENHOUSE, 0, %(M)s_GreenhouseTestEnd
	setvar VAR_RESULT, TRUE
%(M)s_GreenhouseTestEnd::
	return

%(S)s::
	lock
	faceplayer
	call %(M)s_GreenhouseTest
	goto_if_eq VAR_RESULT, TRUE, %(S)sSeed
	goto_if_ge VAR_ASHEN_STORY, 11, %(S)sAsk
	msgbox %(T)sBefore, MSGBOX_DEFAULT
	release
	end

%(S)sAsk::
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sLater
	msgbox %(T)sWork, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setvar VAR_ASHEN_GREENHOUSE, 1
%(soil)s	special DrawWholeMapView
	clearflag FLAG_TEMP_1B
%(add)s	playse SE_M_DIG
	waitse
	fadescreen FADE_FROM_BLACK
	msgbox %(T)sDone, MSGBOX_DEFAULT
	goto %(S)sSeed
	end

%(S)sLater::
	msgbox %(T)sLater, MSGBOX_DEFAULT
	release
	end

%(S)sSeed::
	goto_if_set FLAG_DAILY_ASHEN_GREENHOUSE, %(S)sTomorrow
	msgbox %(T)sSeedIntro, MSGBOX_DEFAULT
	special AshenGreenhouseSeed
''' % {'M': M, 'S': S, 'T': T, 'soil': soil,
       'add': ''.join('\taddobject LOCALID_GREENHOUSE_TREE_%d\n' % (i + 1) for i in range(len(TREES)))}
    for i in range(len(SEEDS)):
        blk += '\tgoto_if_eq VAR_RESULT, %d, %sSeed%d\n' % (i, S, i)
    blk += '\tgoto %sSeed0\n\n' % S
    for i, item in enumerate(SEEDS):
        blk += '%sSeed%d::\n\tgiveitem %s\n\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n\tgoto %sGot\n\n' % (S, i, item, S, S)
    blk += '''%(S)sGot::
	setflag FLAG_DAILY_ASHEN_GREENHOUSE
	addvar VAR_ASHEN_GREENHOUSE, 256
	msgbox %(T)sPlant, MSGBOX_DEFAULT
	release
	end

%(S)sFull::
	release
	end

%(S)sTomorrow::
	msgbox %(T)sTomorrow, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'Before', ['WILLA: This was the CINDERHALL GREENHOUSE. Sixty years of seedlings, and the glass came down in one night.',
                               'Nobody will let me plant until we know what\'s in the soil. FERN\'s testing it now.'])
    blk += text(T + 'Ask', ['WILLA: FERN\'s report is out! The poison\'s in the dust, not the soil underneath.',
                            'If we turn the beds over, they\'ll grow again. Will you lend me your back for an hour?'])
    blk += text(T + 'Work', ['WILLA: Grab a spade! Top layer off, into the sacks, good earth up.'])
    blk += text(T + 'Done', [BLUE + 'The two beds are dark, wet soil again.',
                             'WILLA: Look at that. Plant anything you like here. I\'ll keep the weeds off.'])
    blk += text(T + 'Later', ['WILLA: When you\'ve the time, then.'])
    blk += text(T + 'SeedIntro', ['WILLA: I saved seeds from the old greenhouse. One a day, and they\'re the rare ones.'])
    blk += text(T + 'Plant', ['WILLA: Plant it in my beds and it\'ll come up strong.',
                            'Put two kinds side by side, and now and then the plants cross. A LUM next to a SITRUS, say. You never know what comes up.'])
    blk += text(T + 'Tomorrow', ['WILLA: That\'s today\'s seed gone. The beds are yours, though. Water them!'])
    gs.put_block(M, blk)
    # the seed of the day
    open('src/ashen_greenhouse.c', 'w').write('''// Ashen Requiem: the greenhouse (tools/ashen/gen_greenhouse.py writes this file). No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "rtc.h"

// VAR_RESULT = today's rare seed (0-7)
void AshenGreenhouseSeed(void)
{
    RtcCalcLocalTime();
    gSpecialVar_Result = (gLocalTime.days * 5 + 2) % 8;
}
''')
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenGreenhouseSeed' not in s:
        s = s.replace('\tdef_special AshenChallengePrize\n', '\tdef_special AshenChallengePrize\n\tdef_special AshenGreenhouseSeed\n', 1)
        open(p, 'w').write(s)
    print('greenhouse written')


if __name__ == '__main__':
    main()
