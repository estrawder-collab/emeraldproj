#!/usr/bin/env python3
"""Ashen Requiem: THE WEIGH-IN, a daily fishing contest (round 16; re-runnable; run after gen_photos / gen_glass, since it
places its NPC the same way and avoids theirs).

WEIGHMASTER BRISBY keeps the canal anglers' scale on Floodgate Road's pier, by the OLD ANGLER (who gives the GOOD ROD).
Each day (RTC day count) names one of the canal's fish (MAGIKARP, CHINCHOU, BARBOACH, BASCULIN, WHISCASH, LANTURN,
GYARADOS, EELEKTROSS; any form counts) and a weight to beat (the species' weight x 1.05-1.15). Bring one heavier and win
the day's prize (Net / Dive / Lure Ball x3, Big Pearl, Mystic Water, Pearl String, Rare Candy, Heart Scale x2), once a
day (FLAG_DAILY_ASHEN_FISH 0x924). The size roll is the one Emerald's Lotad/Seedot contest used (personality + IVs).
VAR_ASHEN_FISH (0x4059, the unused VAR_MAUVILLE_CITY_STATE): record in hectograms (bits 0-14), bit 15 = won once.
Specials AshenFishToday / Weigh / Record / Prize in src/ashen_fishing.c. Scripts between `@ >>> fishing` / `@ <<< fishing`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'fishing'
gs.TAG = TAG
M = 'FloodgateRoad'
PRIZES = ['ITEM_NET_BALL, 3', 'ITEM_DIVE_BALL, 3', 'ITEM_LURE_BALL, 3', 'ITEM_BIG_PEARL', 'ITEM_MYSTIC_WATER',
          'ITEM_PEARL_STRING', 'ITEM_RARE_CANDY', 'ITEM_HEART_SCALE, 2']


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_MAUVILLE_CITY_STATE\s+0x4059 // Unused Var',
               '#define VAR_ASHEN_FISH                                   0x4059 // Ashen Requiem: THE WEIGH-IN (record hg 0-14, won 15)', s)
    assert 'VAR_ASHEN_FISH ' in s; open(p, 'w').write(s)
    p = 'include/constants/flags.h'; s = open(p).read()
    s = re.sub(r'#define FLAG_UNUSED_0x924\s+\(DAILY_FLAGS_START \+ 0x4\)  // Unused Flag',
               '#define FLAG_DAILY_ASHEN_FISH                       (DAILY_FLAGS_START + 0x4)  // Ashen Requiem: the weigh-in (gen_fishing.py)', s)
    assert 'FLAG_DAILY_ASHEN_FISH' in s; open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenFishToday' not in s:
        s = s.replace('\tdef_special AshenGlassNextReward\n', '\tdef_special AshenGlassNextReward\n' + ''.join(
            '\tdef_special AshenFish%s\n' % n for n in ('Today', 'Weigh', 'Record', 'Prize')), 1)
        assert 'AshenFishToday' in s
    open(p, 'w').write(s)


def main():
    plumbing()
    S, T = '%s_EventScript_Weighmaster' % M, '%s_Text_Weighmaster' % M
    gl.place(M, 'LOCALID_FLOOD_WEIGHMASTER', 'OBJ_EVENT_GFX_FISHERMAN', (46, 14), S)
    blk = '''%(S)s::
	lock
	faceplayer
	special AshenFishToday
	goto_if_set FLAG_DAILY_ASHEN_FISH, %(S)sDone
	msgbox %(T)sToday, MSGBOX_DEFAULT
	special AshenFishRecord
	call_if_ne VAR_RESULT, 0, %(S)sShowRecord
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sBye
	msgbox %(T)sPick, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, %(S)sBye
	special AshenFishToday
	special AshenFishWeigh
	goto_if_eq VAR_RESULT, 0, %(S)sEgg
	goto_if_eq VAR_RESULT, 1, %(S)sWrong
	playse SE_BALL_TRAY_EXIT
	waitse
	msgbox %(T)sScale, MSGBOX_DEFAULT
	goto_if_eq VAR_RESULT, 2, %(S)sLight
	playfanfare MUS_LEVEL_UP
	waitfanfare
	setflag FLAG_DAILY_ASHEN_FISH
	msgbox %(T)sWin, MSGBOX_DEFAULT
	call_if_eq VAR_0x8005, TRUE, %(S)sNewRecord
	special AshenFishPrize
''' % {'S': S, 'T': T}
    for i in range(len(PRIZES)):
        blk += '\tgoto_if_eq VAR_RESULT, %d, %sPrize%d\n' % (i, S, i)
    blk += '\tgoto %sPrize0\n\n' % S
    for i, p in enumerate(PRIZES):
        blk += '%sPrize%d::\n\tgiveitem %s\n\tgoto %sBye\n\n' % (S, i, p, S)
    blk += '''%(S)sShowRecord::
	msgbox %(T)sRecord, MSGBOX_DEFAULT
	return

%(S)sNewRecord::
	msgbox %(T)sNewRecord, MSGBOX_DEFAULT
	return

%(S)sEgg::
	msgbox %(T)sEgg, MSGBOX_DEFAULT
	release
	end

%(S)sWrong::
	msgbox %(T)sWrong, MSGBOX_DEFAULT
	release
	end

%(S)sLight::
	msgbox %(T)sLight, MSGBOX_DEFAULT
	release
	end

%(S)sDone::
	msgbox %(T)sDone, MSGBOX_DEFAULT
	release
	end

%(S)sBye::
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'Today', ['BRISBY: Weigh-in\'s open! The canal anglers have kept this scale since before the floodgates.',
                              'Today\'s fish is {STR_VAR_1}. The one to beat weighs {STR_VAR_2}.'])
    blk += text(T + 'Record', ['BRISBY: Your best winner so far: {STR_VAR_3}.'])
    blk += text(T + 'Ask', ['Got a {STR_VAR_1} for the scale?'])
    blk += text(T + 'Pick', ['BRISBY: Let\'s see it, then.'])
    blk += text(T + 'Egg', ['BRISBY: I don\'t weigh eggs. They roll off.'])
    blk += text(T + 'Wrong', ['BRISBY: That\'s no {STR_VAR_1}. Rules are rules, even now.'])
    blk += text(T + 'Scale', [BLUE + 'The needle swings round and settles. {STR_VAR_2}.'])
    blk += text(T + 'Light', ['BRISBY: {STR_VAR_2}. Close, but the canal\'s had bigger today. Try your rod again.'])
    blk += text(T + 'Win', ['BRISBY: {STR_VAR_2}! That beats the day! Write it on the board!',
                            'Here\'s the prize. The anglers chip in for it.'])
    blk += text(T + 'NewRecord', ['BRISBY: That\'s your heaviest winner yet. I\'ll chalk it up.'])
    blk += text(T + 'Done', ['BRISBY: You\'ve won today already. Tomorrow\'s fish is a different one. Come back.'])
    blk += text(T + 'Bye', ['BRISBY: Tight lines.'])
    gs.put_block(M, blk)
    print('weigh-in (fishing) written')


if __name__ == '__main__':
    main()
