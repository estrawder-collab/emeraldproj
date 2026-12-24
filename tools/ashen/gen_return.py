#!/usr/bin/env python3
"""Ashen Requiem: THE RETURN, a mid-game side quest (re-runnable; run after gen_photos.py, which places people the same way).

RANGER ODALYS keeps the burn zone's wildlife census for the LANTERN PRESS nature page. Eight years ago the fire drove every
wild POKeMON out of CINDERHALL; six kinds are the sign that they are coming back. Catch one of each (or anything in its
line: the POKeDEX's caught flags are read, so it counts whenever you caught it) and she pays for each:
  0 BUDEW line (WITHERED WALK)   1 CACNEA line (GLASSFIELDS)    2 NATU line (OLD HIGHWAY)
  3 SHINX line (FLOODGATE ROAD)  4 PHANTUMP line (HOLLOW ROAD)  5 SWABLU line (PYLON WALK)
Rewards: Great Ball x5, Revive x2, Rare Candy x2, Ultra Ball x5, PP Up, Ability Capsule; with all six the CATCHING CHARM.
State: VAR_ASHEN_RETURN (0x40FE): bits 0-5 paid, 14 done, 15 started (src/ashen_letters.c specials AshenReturnTest / Set /
Caught / NextReward). ODALYS stands in RUSTLINE. Scripts sit between `@ >>> return` / `@ <<< return`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'return'
LINES = [('BUDEW', 'ROSELIA', 'ROSERADE'), ('CACNEA', 'CACTURNE'), ('NATU', 'XATU'), ('SHINX', 'LUXIO', 'LUXRAY'),
         ('PHANTUMP', 'TREVENANT'), ('SWABLU', 'ALTARIA')]
WHERE = ['on the WITHERED WALK', 'in the GLASSFIELDS', 'on the OLD HIGHWAY', 'along FLOODGATE ROAD', 'on HOLLOW ROAD',
         'on PYLON WALK']
REWARDS = ['ITEM_GREAT_BALL, 5', 'ITEM_REVIVE, 2', 'ITEM_RARE_CANDY, 2', 'ITEM_ULTRA_BALL, 5', 'ITEM_PP_UP', 'ITEM_ABILITY_CAPSULE']
HOME = 'Rustline'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE RETURN (tools/ashen/gen_return.py). VAR_ASHEN_RETURN: bits 0-5 paid for, 14 done, 15 started.
#define ASHEN_RETURN_COUNT 6
static const u16 sAshenReturnLines[ASHEN_RETURN_COUNT][3] = {
%s
};

static bool32 AshenReturnLineCaught(u32 i)
{
    u32 j;
    for (j = 0; j < 3 && sAshenReturnLines[i][j] != SPECIES_NONE; j++)
        if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(sAshenReturnLines[i][j]), FLAG_GET_CAUGHT))
            return TRUE;
    return FALSE;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenReturnTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_RETURN) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenReturnSet(void)
{
    VarSet(VAR_ASHEN_RETURN, VarGet(VAR_ASHEN_RETURN) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = how many of the six lines are caught, VAR_0x8005 = the first one not caught (ASHEN_RETURN_COUNT if none)
void AshenReturnCaught(void)
{
    u32 i, n = 0, first = ASHEN_RETURN_COUNT;
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
    {
        if (AshenReturnLineCaught(i))
            n++;
        else if (first == ASHEN_RETURN_COUNT)
            first = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = first;
}

// VAR_RESULT = the first line caught but not paid for (marked paid now), ASHEN_RETURN_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenReturnNextReward(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_RETURN);
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
    {
        if (AshenReturnLineCaught(i) && !((v >> i) & 1))
        {
            v |= 1 << i;
            VarSet(VAR_ASHEN_RETURN, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    for (i = 0; i < ASHEN_RETURN_COUNT; i++)
        n += (v >> i) & 1;
    gSpecialVar_0x8005 = n;
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_UNUSED_0x40FE\s+0x40FE // Unused Var',
               '#define VAR_ASHEN_RETURN                                 0x40FE // Ashen Requiem: THE RETURN (paid 0-5, done 14, started 15)', s)
    assert 'VAR_ASHEN_RETURN' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE RETURN .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    rows = ',\n'.join('    {%s}' % ', '.join(['SPECIES_' + x for x in l] + ['SPECIES_NONE'] * (3 - len(l))) for l in LINES)
    s = s.rstrip('\n') + '\n' + C % rows
    for inc in ('#include "pokedex.h"\n', '#include "constants/species.h"\n'):
        if inc not in s: s = s.replace('#include "rtc.h"\n', '#include "rtc.h"\n' + inc, 1)
    open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenReturnTest' not in s:
        s = s.replace('\tdef_special AshenPhotoNextReward\n', '\tdef_special AshenPhotoNextReward\n' + ''.join(
            '\tdef_special AshenReturn%s\n' % n for n in ('Test', 'Set', 'Caught', 'NextReward')), 1)
        assert 'AshenReturnTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenReturnTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    m = HOME
    S, T = '%s_EventScript_Odalys' % m, '%s_Text_Odalys' % m
    gl.place(m, 'LOCALID_RETURN_ODALYS', 'OBJ_EVENT_GFX_WOMAN_3', (22, 17), S)
    blk = '%s::\n\tlock\n\tfaceplayer\n' % S
    blk += bit_test(15, if_false='%sIntro' % S) + bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenReturnNextReward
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
	giveitem ITEM_CATCHING_CHARM
	setvar VAR_0x8004, 14
	special AshenReturnSet
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenReturnSet
	release
	end

%(S)sCount::
	goto_if_eq VAR_0x8005, 6, %(S)sFinal
	special AshenReturnCaught
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['RANGER ODALYS. I keep the wildlife census for the LANTERN PRESS nature page.',
                              'The night of the ASHFALL, everything wild ran. Eight years the burn zone was silent. No birdsong. Nothing in the grass.',
                              'Now they\'re coming back. A few kinds, a few at a time. I need proof, not rumours.',
                              'Catch me one of each of the six I\'m tracking. Any of their line will do. I read your POKéDEX, not your box.'])
    thanks = ['ODALYS: BUDEW! The first buds out on the WITHERED WALK. FERN will cry.',
              'ODALYS: CACNEA, out in the glass. Nothing should live out there. Something does.',
              'ODALYS: NATU on the OLD HIGHWAY. They watch the road like they\'re waiting for the traffic.',
              'ODALYS: SHINX by the canal. Their sparks used to light the levee at night. They will again.',
              'ODALYS: PHANTUMP on HOLLOW ROAD. A sad one to log. But it means the wood is a home again.',
              'ODALYS: SWABLU on the pylons! They\'re singing up there. I heard it myself last week.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'ODALYS: That goes in the census. Here, for the trouble.'])
    blk += text(T + 'Count', ['ODALYS: {STR_VAR_1} of the six are in the census.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['ODALYS: Still missing: %s, %s.' % ('the ' + LINES[k][0] + ' line', WHERE[k])])
    blk += text(T + 'Final', ['ODALYS: All six. The census goes in tomorrow\'s paper: THE WILD IS COMING BACK.',
                              'This charm was my mentor\'s. Wild POKéMON settle in your BALLS easier with it. Take it.'])
    blk += text(T + 'Bye', ['ODALYS: Go easy on them out there. They\'ve had a hard eight years too.'])
    blk += text(T + 'Done', ['ODALYS: I hear a new bird every morning now. I\'ve stopped writing them all down.'])
    gs.put_block(m, blk)
    print('the return written')


if __name__ == '__main__':
    main()
