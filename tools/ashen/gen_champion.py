#!/usr/bin/env python3
"""Ashen Requiem: CHAMPION PERKS (re-runnable).

Once FLAG_IS_CHAMPION is set (the Hall of Fame):
  * MARTS: every buy price is 20% off (AshenChampionPrice in src/ashen_champion.c, used by src/shop.c).
  * CLINICS: the nurse skips the YES/NO and the machine: the party is healed at once with a CHAMPION greeting
    (EventScript_PkmnCenterNurse_Champion, data/scripts/pkmn_center_nurse.inc calls into data/scripts/ashen_champion.inc).
  * CHALLENGERS: from story 39 one leader a day (RTC day % 9) waits in their own town's clinic (12,7) to battle the
    Champion with their rematch team; one win a day (FLAG_DAILY_ASHEN_CHALLENGER 0x920) pays that leader's prize.
    The nurse names today's challenger and town. Objects LOCALID_<MAP>_CHALLENGER, hidden with FLAG_TEMP_11 unless today.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text = gl.text
TAG = 'champion'
gs.TAG = TAG

# index, clinic map, leader, town (as the nurse says it), gfx, trainer, prize, lines
LEADERS = [
    ('SaltgateDocks', 'DEX', 'SALTGATE DOCKS', 'OBJ_EVENT_GFX_ASHEN_OW_DEX', 'TRAINER_DEX_REMATCH', 'ITEM_RARE_CANDY, 3',
     ['DEX: There you are. The CHAMPION, back at my docks. Rain\'s coming in off the bay. Fancy a soaking?',
      'DEX: Tide waits for nobody. Neither do I.', 'DEX: Ha! Washed out again. Take this, CHAMPION.']),
    ('Rustline', 'NADIA', 'RUSTLINE', 'OBJ_EVENT_GFX_ASHEN_OW_NADIA', 'TRAINER_NADIA_REMATCH', 'ITEM_PP_UP, 2',
     ['NADIA: I tuned every bolt on this team for one job: beating the CHAMPION. Want to see if it worked?',
      'NADIA: Full steam. No brakes.', 'NADIA: Back to the workshop, then. Here. Spare parts, for your trouble.']),
    ('Gardenshade', 'FERN', 'GARDENSHADE', 'OBJ_EVENT_GFX_ASHEN_OW_FERN', 'TRAINER_FERN_REMATCH', 'ITEM_ABILITY_CAPSULE',
     ['FERN: The soil readings can wait an hour. I\'d rather know how my team grows against yours.',
      'FERN: Roots first. Then thorns.', 'FERN: Good data. Take this, it\'s from the lab stores.']),
    ('TheKiln', 'BRAM', 'THE KILN', 'OBJ_EVENT_GFX_ASHEN_OW_BRAM', 'TRAINER_BRAM_REMATCH', 'ITEM_BOTTLE_CAP',
     ['BRAM: Furnace is lit and so am I. One round with the CHAMPION before my shift?',
      'BRAM: Into the fire, then.', 'BRAM: Tempered, not broken. Here, I found this in the slag.']),
    ('Lanternrow', 'VESPER', 'LANTERNROW', 'OBJ_EVENT_GFX_ASHEN_OW_VESPER', 'TRAINER_VESPER_REMATCH', 'ITEM_BIG_NUGGET',
     ['VESPER: I read today\'s cards. They said a CHAMPION would walk through that door. Shall we see what else they said?',
      'VESPER: The cards never lie. People do.', 'VESPER: The cards were kind to you. Take this.']),
    ('Brineworks', 'WREN', 'the BRINEWORKS', 'OBJ_EVENT_GFX_ASHEN_WREN', 'TRAINER_WREN_1', 'ITEM_STAR_PIECE, 2',
     ['WREN: Thought I\'d find you here. The twins say I need practice. You\'re the best practice there is.',
      'WREN: Scrap and stubbornness. Let\'s go!', 'WREN: One day, CHAMPION. One day. Here, I pinched this for you.']),
    ('OldQuarter', 'OSRIC', 'the OLD QUARTER', 'OBJ_EVENT_GFX_ASHEN_OW_OSRIC', 'TRAINER_OSRIC_REMATCH', 'ITEM_PP_MAX',
     ['OSRIC: The bells are quiet today. A battle would be a fitting prayer, CHAMPION.',
      'OSRIC: Let the slow go first.', 'OSRIC: Well fought. The cathedral\'s gift, with my blessing.']),
    ('Skyway', 'SKYE', 'the SKYWAY', 'OBJ_EVENT_GFX_ASHEN_OW_SKYE', 'TRAINER_SKYE_REMATCH', 'ITEM_HEART_SCALE, 3',
     ['SKYE: Wind\'s good today. Perfect for knocking a CHAMPION off their feet. Up for it?',
      'SKYE: Tailwind\'s behind me!', 'SKYE: Grounded again. Here, something from the hangar.']),
    ('HalcyonSpire', 'MARA', 'HALCYON SPIRE', 'OBJ_EVENT_GFX_ASHEN_MARA', 'TRAINER_MARA_REMATCH', 'ITEM_NUGGET, 3',
     ['MARA: I owe the city more than I can pay. Beating you would be a start. Will you battle me, CHAMPION?',
      'MARA: For the garden. For the 412.', 'MARA: Not today, then. Take this. It was my father\'s. I don\'t want it.']),
]
POS = (12, 7)
FLAG = 'FLAG_TEMP_11'


def lid(m):
    return 'LOCALID_%s_CHALLENGER' % re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def place(m, gfx):
    p = 'data/maps/%s_Clinic/map.json' % m
    j = json.load(open(p))
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid(m)]
    assert not any((o['x'], o['y']) == POS for o in j['object_events']), m
    j['object_events'].append({'local_id': lid(m), 'graphics_id': gfx, 'x': POS[0], 'y': POS[1], 'elevation': 3,
                               'movement_type': 'MOVEMENT_TYPE_FACE_LEFT', 'movement_range_x': 0, 'movement_range_y': 0,
                               'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                               'script': '%s_Clinic_EventScript_Challenger' % m, 'flag': FLAG})
    open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def main():
    inc = ['@ Ashen Requiem: CHAMPION PERKS (tools/ashen/gen_champion.py writes this file).', '']
    inc += ['EventScript_PkmnCenterNurse_Champion::',
            '\tincrementgamestat GAME_STAT_USED_POKECENTER',
            '\tplayse SE_USE_ITEM',
            '\tspecial HealPlayerParty',
            '\tcallnative UpdateFollowingPokemon',
            '\tspecialvar VAR_RESULT, AshenChallengerToday',
            '\tgoto_if_eq VAR_RESULT, 0xFF, EventScript_PkmnCenterNurse_ChampionPlain',
            '\tmessage Text_AshenNurseChampionVisitor',
            '\treturn', '',
            'EventScript_PkmnCenterNurse_ChampionPlain::',
            '\tmessage Text_AshenNurseChampion',
            '\treturn', '']
    inc += [text('Text_AshenNurseChampion', ['Welcome back, CHAMPION {PLAYER}! No waiting for you. Your POKéMON are fully rested.']).replace(':\n', '::\n', 1)]
    inc += [text('Text_AshenNurseChampionVisitor', ['Welcome back, CHAMPION {PLAYER}! No waiting for you. Your POKéMON are fully rested.',
                                                    '{STR_VAR_2} was asking after you. Today they\'re waiting at the clinic in {STR_VAR_3}.']).replace(':\n', '::\n', 1)]
    inc += ['EventScript_AshenChallenger::']
    for i in range(len(LEADERS)):
        inc.append('\tgoto_if_eq VAR_0x8008, %d, EventScript_AshenChallenger_%d' % (i, i))
    inc += ['\tend', '']
    for i, (m, who, town, gfx, tr, prize, (ask, intro, won)) in enumerate(LEADERS):
        P = 'EventScript_AshenChallenger_%d' % i
        T = 'Text_AshenChallenger_%d' % i
        inc += ['%s::' % P, '\tlock', '\tfaceplayer',
                '\tgoto_if_set FLAG_DAILY_ASHEN_CHALLENGER, %s_Done' % P,
                '\tmsgbox %s_Ask, MSGBOX_YESNO' % T,
                '\tgoto_if_eq VAR_RESULT, NO, %s_No' % P,
                '\tcleartrainerflag %s' % tr,
                '\ttrainerbattle_single %s, %s_Intro, %s_Defeat, %s_Won, NO_MUSIC' % (tr, T, T, P),
                '\trelease', '\tend', '',
                '%s_Won::' % P, '\tsetflag FLAG_DAILY_ASHEN_CHALLENGER', '\tmsgbox %s_Won, MSGBOX_DEFAULT' % T,
                '\tgiveitem %s' % prize, '\tmsgbox %s_After, MSGBOX_DEFAULT' % T, '\trelease', '\tend', '',
                '%s_No::' % P, '\tmsgbox %s_No, MSGBOX_DEFAULT' % T, '\trelease', '\tend', '',
                '%s_Done::' % P, '\tmsgbox %s_Done, MSGBOX_DEFAULT' % T, '\trelease', '\tend', '']
        inc += [text(T + '_Ask', [ask]), text(T + '_Intro', [intro]),
                text(T + '_Defeat', ['%s: That\'s the CHAMPION for you.' % who]),
                text(T + '_Won', [won]),
                text(T + '_After', ['%s: Leaders take turns looking for you. Ask any nurse who\'s out today.' % who]),
                text(T + '_No', ['%s: Another time, then. I\'ll be here today.' % who]),
                text(T + '_Done', ['%s: One a day is plenty. Tomorrow someone else gets their turn.' % who])]
    open('data/scripts/ashen_champion.inc', 'w').write('\n'.join(inc) + '\n')

    for i, (m, who, town, gfx, tr, prize, lines) in enumerate(LEADERS):
        place(m, gfx)
        cm = m + '_Clinic'
        blk = ('%s_EventScript_Challenger::\n\tsetvar VAR_0x8008, %d\n\tgoto EventScript_AshenChallenger\n\n'
               '%s_EventScript_ChallengerShow::\n\tsetflag %s\n\tspecialvar VAR_RESULT, AshenChallengerToday\n'
               '\tgoto_if_ne VAR_RESULT, %d, %s_EventScript_ChallengerShowEnd\n\tclearflag %s\n'
               '%s_EventScript_ChallengerShowEnd::\n\treturn\n') % (cm, i, cm, FLAG, i, cm, FLAG, cm)
        gs.put_block(cm, blk)
        s = open('data/maps/%s/scripts.inc' % cm).read()
        assert 'MAP_SCRIPT_ON_TRANSITION' in s, cm
        gs.add_transition(cm, '%s_EventScript_ChallengerShow' % cm)

    # C side
    names = ',\n'.join('    { COMPOUND_STRING("%s"), COMPOUND_STRING("%s") }' % (l[1], l[2]) for l in LEADERS)
    c = '''// Ashen Requiem: CHAMPION PERKS (tools/ashen/gen_champion.py writes this file). No EWRAM data here.
#include "global.h"
#include "event_data.h"
#include "rtc.h"
#include "string_util.h"
#include "constants/flags.h"
#include "constants/vars.h"

static const struct { const u8 *leader; const u8 *town; } sChallengers[] = {
%s
};

// returns (specialvar) and sets VAR_RESULT = today's challenger (clinic index, RTC day %% %d) from story 39 once Champion, else 0xFF;
// STR_VAR_2 = the leader, STR_VAR_3 = the town
u16 AshenChallengerToday(void)
{
    u32 i;
    gSpecialVar_Result = 0xFF;
    if (!FlagGet(FLAG_IS_CHAMPION) || VarGet(VAR_ASHEN_STORY) < 39)
        return 0xFF;
    RtcCalcLocalTime();
    i = gLocalTime.days %% ARRAY_COUNT(sChallengers);
    gSpecialVar_Result = i;
    StringCopy(gStringVar2, sChallengers[i].leader);
    StringCopy(gStringVar3, sChallengers[i].town);
    return i;
}

// Mart buy price: 20%% off for the Champion (never below 1)
u32 AshenChampionPrice(u32 price)
{
    if (price == 0 || !FlagGet(FLAG_IS_CHAMPION))
        return price;
    price = price * 4 / 5;
    return price ? price : 1;
}
''' % (names, len(LEADERS))
    open('src/ashen_champion.c', 'w').write(c)

    # wiring (idempotent)
    sp = open('data/specials.inc').read()
    if 'AshenChallengerToday' not in sp:
        sp = sp.replace('\tdef_special AshenChallengeToday\n', '\tdef_special AshenChallengeToday\n\tdef_special AshenChallengerToday\n', 1)
        open('data/specials.inc', 'w').write(sp)
    ev = open('data/event_scripts.s').read()
    if 'ashen_champion.inc' not in ev:
        ev = ev.replace('\t.include "data/scripts/ashen_mural.inc"\n', '\t.include "data/scripts/ashen_mural.inc"\n\t.include "data/scripts/ashen_champion.inc"\n', 1)
        open('data/event_scripts.s', 'w').write(ev)
    nu = open('data/scripts/pkmn_center_nurse.inc').read()
    hook = '\tfaceplayer\n\tsetvar VAR_0x8004, 0\n'
    if 'EventScript_PkmnCenterNurse_Champion' not in nu:
        nu = nu.replace('Common_EventScript_PkmnCenterNurse::\n\tlock\n' + hook,
                        'Common_EventScript_PkmnCenterNurse::\n\tlock\n' + hook +
                        '\t@ Ashen Requiem: CHAMPION PERKS (gen_champion.py): heal at once\n'
                        '\tgoto_if_set FLAG_IS_CHAMPION, EventScript_PkmnCenterNurse_Champion\n', 1)
        assert 'EventScript_PkmnCenterNurse_Champion' in nu
        open('data/scripts/pkmn_center_nurse.inc', 'w').write(nu)
    fl = open('include/constants/flags.h').read()
    fl = fl.replace('#define FLAG_UNUSED_0x920                           (DAILY_FLAGS_START + 0x0)  // Unused Flag',
                    '#define FLAG_DAILY_ASHEN_CHALLENGER                 (DAILY_FLAGS_START + 0x0)  // Ashen Requiem: champion challengers (gen_champion.py)')
    open('include/constants/flags.h', 'w').write(fl)
    ids = open('include/constants/map_event_ids.h').read()
    print('done; map_event_ids.h is generated from map.json at build time' if 'LOCALID' in ids else '')


if __name__ == '__main__':
    main()
