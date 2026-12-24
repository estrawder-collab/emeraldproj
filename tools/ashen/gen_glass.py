#!/usr/bin/env python3
"""Ashen Requiem: THE ROSE WINDOW, a mid-game side quest (round 16; re-runnable; run after gen_photos.py, which it is
built from, since it places people the same way and avoids theirs).

GLAZIER ODILE kept the OLD QUARTER cathedral's rose window. A month before the ASHFALL she took its six panels down to re-lead
them and sent them to six workshops round the city in padded crates; after the fire nobody fetched them back. The six
crates (item-ball sprite) still lie where the workshops stood:
  0 RUSTLINE        THE ENGINE       1 GLASSFIELDS    THE SAND        2 LANTERNROW   THE PRESS
  3 FLOODGATE ROAD  THE TIDE         4 HOLLOW ROAD    THE WOOD        5 SPIRE ROAD   THE HEIGHTS
Opening a crate takes the panel (any time). ODILE (Old Quarter, cathedral forecourt) pays once per panel (Rare Candy x2,
PP Up, Heart Scale x3, Ability Capsule, Star Piece x2, Bottle Cap), and with all six sets the window back and gives you the
CARBINK that grew in the crypt from the broken glass (lv 35).
State: VAR_ASHEN_GLASS (0x4055, the unused VAR_VERDANTURF_TOWN_STATE): bits 0-5 panels found, 8-13 paid, 14 done
(src/ashen_letters.c specials AshenGlassTest / Set / Found / NextReward). Crates hide with FLAG_TEMP_1F, set in the map's
ON_TRANSITION once that panel is found. Scripts sit between `@ >>> glass` / `@ <<< glass`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'glass'
gs.TAG = TAG
# index, map, target cell, what the print shows, caption
PHOTOS = [
    (0, 'Rustline', (30, 18), 'A locomotive in lead and amber, its firebox a single red pane.', 'THE ENGINE'),
    (1, 'Glassfields', (18, 30), 'A dune at noon, every grain a fleck of gold glass, a lizard sleeping in the sun.', 'THE SAND'),
    (2, 'Lanternrow', (36, 18), 'A printing press with lanterns hung from its frame, the paper coming off white as milk.', 'THE PRESS'),
    (3, 'FloodgateRoad', (64, 9), 'A canal lock with the gates open, blue glass water pouring through in a long silver curl.', 'THE TIDE'),
    (4, 'HollowRoad', (24, 70), 'A ring of green trees around a well, a white bird drinking at the rim.', 'THE WOOD'),
    (5, 'SpireRoad', (20, 30), 'The Spire as it was planned, a white tower on a hill, with no smoke anywhere.', 'THE HEIGHTS'),
]
REWARDS = ['ITEM_RARE_CANDY, 2', 'ITEM_PP_UP', 'ITEM_HEART_SCALE, 3', 'ITEM_ABILITY_CAPSULE', 'ITEM_STAR_PIECE, 2', 'ITEM_BOTTLE_CAP']
WHERE = ['in RUSTLINE', 'out in the GLASSFIELDS', 'in LANTERNROW', 'on FLOODGATE ROAD', 'on HOLLOW ROAD', 'on SPIRE ROAD']
HOME = 'OldQuarter'
INES = ('OBJ_EVENT_GFX_EXPERT_F', (21, 10))
VAR = 'VAR_ASHEN_GLASS'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE ROSE WINDOW (tools/ashen/gen_glass.py). VAR_ASHEN_GLASS: bits 0-5 panels found, 8-13 paid for, 14 done.
#define ASHEN_GLASS_COUNT 6

static u32 CountGlass(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_GLASS_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenGlassTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_GLASS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenGlassSet(void)
{
    VarSet(VAR_ASHEN_GLASS, VarGet(VAR_ASHEN_GLASS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_GLASS_COUNT if none)
void AshenGlassFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_GLASS);
    gSpecialVar_Result = CountGlass(v, 0);
    for (i = 0; i < ASHEN_GLASS_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_GLASS_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenGlassNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_GLASS);
    for (i = 0; i < ASHEN_GLASS_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_GLASS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountGlass(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_VERDANTURF_TOWN_STATE\s+0x4055 // Unused Var',
               '#define VAR_ASHEN_GLASS                                  0x4055 // Ashen Requiem: THE ROSE WINDOW (panels 0-5, paid 8-13, done 14)', s)
    assert 'VAR_ASHEN_GLASS' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE ROSE WINDOW .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenGlassTest' not in s:
        s = s.replace('\tdef_special AshenPhotoNextReward\n', '\tdef_special AshenPhotoNextReward\n' + ''.join(
            '\tdef_special AshenGlass%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenGlassTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenGlassTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    for i, m, target, shows, caption in PHOTOS:
        S, T, lid = '%s_EventScript_Glass' % m, '%s_Text_Glass' % m, 'LOCALID_GLASS_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, 'OBJ_EVENT_GFX_MOVING_BOX', target, S)
        gs.set_flag(m, lid, 'FLAG_TEMP_1F')
        gs.add_transition(m, '%s_OnTransitionGlass' % m)
        blk = '%s_OnTransitionGlass::\n' % m + bit_test(i, if_false='%s_OnTransitionGlassEnd' % m) + \
              '\tsetflag FLAG_TEMP_1F\n%s_OnTransitionGlassEnd::\n\treturn\n\n' % m
        blk += '''%(S)s::
	lock
	msgbox %(T)sOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox %(T)sShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject %(lid)s
	msgbox %(T)sTaken, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Open', [BLUE + 'A padded crate, nailed shut, stencilled CATHEDRAL - FRAGILE. You pry the lid up.'])
        blk += text(T + 'Shows', [BLUE + 'Inside, wrapped in felt, a panel of stained glass: ' + shows[0].lower() + shows[1:],
                                  BLUE + 'Scratched into the lead: "%s. O."' % caption])
        blk += text(T + 'Taken', [BLUE + 'You wrap the panel up again and carry it with you.'])
        gs.put_block(m, blk)
    # ---- ODILE in the Old Quarter
    m = HOME
    gfx, target = INES
    S, T = '%s_EventScript_Odile' % m, '%s_Text_Odile' % m
    gl.place(m, 'LOCALID_GLASS_ODILE', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenGlassNextReward
	goto_if_eq VAR_RESULT, 6, %(S)sCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
''' % {'S': S}
    for i in range(6): blk += '\tgoto_if_eq VAR_RESULT, %d, %sThank%d\n' % (i, S, i)
    blk += '\tend\n\n'
    for i in range(6):
        blk += '%sThank%d::\n\tmsgbox %sThank%d, MSGBOX_DEFAULT\n\tgoto %sPay\n\n' % (S, i, T, i, S)
    blk += '%sPay::\n' % S
    for k in range(1, 7): blk += '\tgoto_if_eq VAR_0x8009, %d, %sPay%d\n' % (k, S, k)
    blk += '\tend\n\n'
    for k in range(1, 7):
        blk += '%sPay%d::\n\tgiveitem %s\n' % (S, k, REWARDS[k - 1])
        blk += ('\tgoto %sLoop\n\n' % S) if k < 6 else ('\tgoto %sFinal\n\n' % S)
    blk += '''%(S)sFinal::
	msgbox %(T)sFinal, MSGBOX_DEFAULT
	givemon SPECIES_CARBINK, 35
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenGlassSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotCarbink
	waitmessage
	waitfanfare
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sNoRoom::
	msgbox %(T)sNoRoom, MSGBOX_DEFAULT
	release
	end

%(S)sCount::
	goto_if_eq VAR_0x8005, 6, %(S)sFinal
	special AshenGlassFound
	goto_if_eq VAR_RESULT, 0, %(S)sIntro
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    blk += '%(S)sIntro::\n\tmsgbox %(T)sIntro, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['ODILE: That window up there is boarded because it\'s empty. I kept the glass in it for thirty years.',
                              'A month before the ASHFALL I took the six panels down to re-lead them. Too much work for one pair of hands, so I sent them out to the city\'s workshops.',
                              'Then the fire. Nobody fetched anything back.',
                              'The crates are stencilled CATHEDRAL. If you find one, bring me the panel. I\'ll pay what I can.'])
    thanks = ['ODILE: THE ENGINE. The rail men paid for that one. They argued for a week about the colour of the smoke.',
              'ODILE: THE SAND. Made with sand from the GLASSFIELDS, back when it was only sand.',
              'ODILE: THE PRESS. The editor wanted his own face on it. I gave him a lantern instead.',
              'ODILE: THE TIDE. Not a crack in it. The canal was always kind to glass.',
              'ODILE: THE WOOD. That white bird is in the HOLLOW WOOD still, they say. I hope so.',
              'ODILE: THE HEIGHTS. Halcyon paid for this one. I put it at the top, where the light comes in last.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'ODILE: Here. For the walk.'])
    blk += text(T + 'Count', ['ODILE: {STR_VAR_1} of the six panels are back on my bench.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['ODILE: One of my crates went to a workshop %s. It may still be there.' % WHERE[k]])
    blk += text(T + 'Final', ['ODILE: All six. I\'ll have the window up again by the next service. Come and see the light come through.',
                              'One more thing. Down in the crypt, where the broken glass fell, something started to grow. A little stone that shines.',
                              'It follows me about the bench. I think it would rather follow you.'])
    blk += text(T + 'GotCarbink', [BLUE + 'The CARBINK from the crypt joined you!'])
    blk += text(T + 'Bye', ['ODILE: Keep it out of the rain. It sulks.'])
    blk += text(T + 'NoRoom', ['ODILE: You\'ve no room for it. Make some, and come back.'])
    blk += text(T + 'Done', ['ODILE: At evensong the window throws colours all down the aisle. The acolytes stand in them on purpose.'])
    gs.put_block(m, blk)
    print('the rose window (glass) written')


if __name__ == '__main__':
    main()
