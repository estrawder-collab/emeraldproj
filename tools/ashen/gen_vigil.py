#!/usr/bin/env python3
"""Ashen Requiem: THE VIGIL, a mid-game side quest (round 14; re-runnable; run after gen_flames.py and the other
quest generators, since it places things the same way and avoids theirs).

SEXTON MERE keeps the candles in the Old Quarter (from story 24). The 412 names are on lists; but people also died where
nobody wrote anything down. Six empty candle holders stand at those places, each an unlit candle (OBJ_EVENT_GFX_VAR_0 =
OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT until lit, then the flickering OBJ_EVENT_GFX_ASHEN_CANDLE; set in the map's
ON_TRANSITION and swapped with removeobject/addobject when you light it):
  0 WITHERED WALK  the farm well       1 GLASSFIELDS   the bus shelter     2 OLD HIGHWAY     the toll booth
  3 FLOODGATE ROAD the sluice steps    4 HOLLOW ROAD   the chapel step     5 HOLLOW WOOD     the dead giant
Once MERE has given you the vigil candles, a holder offers to light one. MERE pays once per lit place (Revive x2, Full
Heal x3, Rare Candy x2, PP Up, Ability Capsule, Spell Tag) and with all six gives an EVIOLITE + Rare Candy x3.
State: VAR_ASHEN_VIGIL (0x4052, the unused vanilla VAR_DEWFORD_TOWN_STATE): bits 0-5 lit, 8-13 paid, 14 done,
15 started (specials AshenVigilTest / Set / Found / NextReward in src/ashen_letters.c).
Scripts sit between `@ >>> vigil` / `@ <<< vigil`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'vigil'
gs.TAG = TAG
VAR = 'VAR_ASHEN_VIGIL'
PLACES = [
    (0, 'WitheredWalk', (36, 8), 'the farm well',
     'A farmhand went down the well for water when the sirens didn\'t sound. The ash came down before he came up.'),
    (1, 'Glassfields', (26, 20), 'the bus shelter',
     'Eleven people waited here for the 03:30 evacuation bus. The shelter melted into the sand around them.'),
    (2, 'OldHighway', (52, 10), 'the toll booth',
     'The night attendant kept the barrier up and waved every car through without a ticket. Then the road burned.'),
    (3, 'FloodgateRoad', (34, 10), 'the sluice steps',
     'The lock keeper opened every gate by hand to send water toward the fires. Nobody saw him leave.'),
    (4, 'HollowRoad', (8, 14), 'the chapel step',
     'The village sheltered in the chapel. It was the only stone building. It was not enough.'),
    (5, 'HollowWood', (20, 26), 'the dead giant',
     'Two children hid in the hollow of the great tree. Their names were never on the school lists, because they never went.'),
]
REWARDS = ['ITEM_REVIVE, 2', 'ITEM_FULL_HEAL, 3', 'ITEM_RARE_CANDY, 2', 'ITEM_PP_UP', 'ITEM_ABILITY_CAPSULE', 'ITEM_SPELL_TAG']
WHERE = ['on WITHERED WALK', 'in the GLASSFIELDS', 'on the OLD HIGHWAY', 'on FLOODGATE ROAD', 'on HOLLOW ROAD', 'in HOLLOW WOOD']
HOME = 'OldQuarter'
MERE = ('OBJ_EVENT_GFX_OLD_WOMAN', (30, 8))

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE VIGIL (tools/ashen/gen_vigil.py). VAR_ASHEN_VIGIL: bits 0-5 lit, 8-13 paid, 14 done, 15 started.
#define ASHEN_VIGIL_COUNT 6

static u32 CountVigil(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_VIGIL_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenVigilTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_VIGIL) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenVigilSet(void)
{
    VarSet(VAR_ASHEN_VIGIL, VarGet(VAR_ASHEN_VIGIL) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = places lit, VAR_0x8005 = the first one still dark (ASHEN_VIGIL_COUNT if none)
void AshenVigilFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_VIGIL);
    gSpecialVar_Result = CountVigil(v, 0);
    for (i = 0; i < ASHEN_VIGIL_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first place lit but not paid for (marked paid now), ASHEN_VIGIL_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenVigilNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_VIGIL);
    for (i = 0; i < ASHEN_VIGIL_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_VIGIL, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountVigil(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_DEWFORD_TOWN_STATE\s+0x4052 // Unused Var',
               '#define VAR_ASHEN_VIGIL                                  0x4052 // Ashen Requiem: THE VIGIL (lit 0-5, paid 8-13, done 14, started 15)', s)
    assert 'VAR_ASHEN_VIGIL' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE VIGIL .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenVigilTest' not in s:
        s = s.replace('\tdef_special AshenStrayNextReward\n', '\tdef_special AshenStrayNextReward\n' + ''.join(
            '\tdef_special AshenVigil%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenVigilTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenVigilTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def lid_of(m): return 'LOCALID_VIGIL_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def make_static(m, lid):
    j = json.load(open('data/maps/%s/map.json' % m))
    for o in j['object_events']:
        if o.get('local_id') == lid:
            o['movement_type'] = 'MOVEMENT_TYPE_NONE'
            o['graphics_id'] = 'OBJ_EVENT_GFX_VAR_0'
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    cr._maps[m] = j


def main():
    plumbing()
    for i, m, target, what, story in PLACES:
        S, T, lid = '%s_EventScript_Vigil' % m, '%s_Text_Vigil' % m, lid_of(m)
        gl.place(m, lid, 'OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT', target, S)
        make_static(m, lid)
        gs.add_transition(m, '%s_OnTransitionVigil' % m)
        blk = '%s_OnTransitionVigil::\n\tsetvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT\n' % m + \
              bit_test(i, if_false='%s_OnTransitionVigilEnd' % m) + \
              '\tsetvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE\n%s_OnTransitionVigilEnd::\n\treturn\n\n' % m
        blk += '''%(S)s::
	lock
''' % {'S': S}
        blk += bit_test(i, if_true='%sLit' % S)
        blk += '''	msgbox %(T)sHolder, MSGBOX_DEFAULT
''' % {'T': T}
        blk += bit_test(15, if_false='%sNoCandle' % S)
        blk += '''	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sEnd
	setvar VAR_0x8004, %(i)d
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject %(lid)s
	addobject %(lid)s
	playse SE_M_EMBER
	waitse
	msgbox %(T)sLighting, MSGBOX_DEFAULT
	release
	end

%(S)sNoCandle::
	msgbox %(T)sNoCandle, MSGBOX_DEFAULT
%(S)sEnd::
	release
	end

%(S)sLit::
	msgbox %(T)sLit, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Holder', [BLUE + 'A burnt candle holder, pushed into the ground at %s. The candle in it was never lit.' % what])
        blk += text(T + 'NoCandle', [BLUE + 'There\'s nothing to light it with.'])
        blk += text(T + 'Ask', ['Light a vigil candle here?'])
        blk += text(T + 'Lighting', [BLUE + 'The wick takes. The flame leans, then stands up straight.', BLUE + story])
        blk += text(T + 'Lit', [BLUE + 'The vigil candle is still burning at %s.' % what])
        gs.put_block(m, blk)
    # ---- SEXTON MERE in the Old Quarter
    m = HOME
    gfx, target = MERE
    S, T = '%s_EventScript_Mere' % m, '%s_Text_Mere' % m
    gl.place(m, 'LOCALID_VIGIL_MERE', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += bit_test(15, if_false='%sIntro' % S)
    blk += '''%(S)sLoop::
	special AshenVigilNextReward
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
    blk += '''%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotCandles
	waitmessage
	waitfanfare
	msgbox %(T)sIntro2, MSGBOX_DEFAULT
	release
	end

%(S)sFinal::
	msgbox %(T)sFinal, MSGBOX_DEFAULT
	giveitem ITEM_EVIOLITE
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_0x8004, 14
	special AshenVigilSet
	msgbox %(T)sBye, MSGBOX_DEFAULT
	release
	end

%(S)sCount::
	goto_if_eq VAR_0x8005, 6, %(S)sFinal
	special AshenVigilFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['SEXTON MERE: I keep the candles. One for every name on the lists. Four hundred and twelve.',
                              'But the lists only hold the people someone missed. Some died where nobody saw, and nobody wrote them down.',
                              'Folk have set out holders at those places. Burnt things, pushed into the ash. There\'s never been a candle in them.',
                              'Take these. Light one wherever you find an empty holder. I\'m too old for the roads now.'])
    blk += text(T + 'GotCandles', [BLUE + 'You received a bundle of vigil candles!'])
    blk += text(T + 'Intro2', ['SEXTON MERE: Six places that I know of. Come and tell me when one of them is lit.'])
    thanks = ['SEXTON MERE: The farm well. His mother waited at the top of it for two days.',
              'SEXTON MERE: The bus shelter. The 03:30 came at 04:10. There was no one left to get on.',
              'SEXTON MERE: The toll booth. He let them all through. Every one of those drivers lived.',
              'SEXTON MERE: The sluice. The fires stopped at the canal that night. Now we know why.',
              'SEXTON MERE: The chapel step. I was christened in that chapel.',
              'SEXTON MERE: The great tree. Two little ones nobody counted. Now somebody has.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'SEXTON MERE: Thank you. Take this, for the walk.'])
    blk += text(T + 'Count', ['SEXTON MERE: {STR_VAR_1} of the six places have a candle now.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['SEXTON MERE: There\'s an empty holder %s. Look for it.' % WHERE[k]])
    blk += text(T + 'Final', ['SEXTON MERE: All six. Every place where someone was forgotten has a light in it tonight.',
                              'My husband used to say a candle is a promise you can see. Here. He\'d want this used.'])
    blk += text(T + 'Bye', ['SEXTON MERE: I\'ll add the six places to the evening prayers. You go on. You\'ve done the hard part.'])
    blk += text(T + 'Done', ['SEXTON MERE: Folk have started bringing their own candles to those places. The lights don\'t go out now.'])
    gs.put_block(m, blk)
    print('vigil written')


if __name__ == '__main__':
    main()
