#!/usr/bin/env python3
"""Ashen Requiem: THE LOST EXHIBITS, a mid-game side quest (round 17; re-runnable; run after gen_glass.py, which it is
built from).

When Halcyon turned the city museum into the MUSEUM OF RENEWAL, ARCHIVIST TOMAS was told to bin the old exhibits. He hid
them instead, one at a time, wherever he could carry them on his lunch break. Six satchels (item-ball sprite):
  0 HALCYON SPIRE  THE FIRST LANTERN     1 HALCYON SPIRE (harbour)  THE FERRY BELL
  2 SPIRE ROAD     THE CITY CHARTER      3 SKYWAY                   THE MINER'S LAMP
  4 SPIRE ROAD     THE SCHOOL FLAG       5 HALCYON SPIRE            THE FOUNDERS' PHOTOGRAPH
TOMAS (the Museum of Renewal, 1F) pays once per exhibit (Nugget, Rare Candy x2, Ability Capsule, Big Pearl, PP Up x2,
Star Piece) and with all six gives you BRONZONG (lv 45), the old museum bell's ghost.
State: VAR_ASHEN_EXHIBITS (0x4068, was VAR_ROUTE109_STATE): bits 0-5 found, 8-13 paid, 14 done (src/ashen_letters.c
specials AshenExhibitTest / Set / Found / NextReward). Satchels hide with FLAG_TEMP_1A. Scripts between `@ >>> exhibits`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'exhibits'
gs.TAG = TAG
# index, map, target cell, what the print shows, caption
PHOTOS = [
    (0, 'HalcyonSpire', (8, 18), 'a brass lantern with a cracked green chimney. The label: the first gas lamp lit in CINDERHALL.', 'THE FIRST LANTERN'),
    (1, 'HalcyonSpire', (30, 30), 'a ship\'s bell, green with age, the ferry\'s name still raised on the rim.', 'THE FERRY BELL'),
    (2, 'SpireRoad', (14, 60), 'a rolled parchment in a tin tube: the city charter, signed by forty founding families.', 'THE CITY CHARTER'),
    (3, 'Skyway', (24, 14), 'a miner\'s carbide lamp, the kind the first pylon crews wore on the cliffs.', 'THE MINER\'S LAMP'),
    (4, 'SpireRoad', (30, 88), 'a faded school flag with a flame stitched in the corner, signed by a whole class.', 'THE SCHOOL FLAG'),
    (5, 'HalcyonSpire', (40, 20), 'a framed photograph of forty families on a bare hill, squinting into the sun.', 'THE FOUNDERS\' PHOTOGRAPH'),
]
REWARDS = ['ITEM_NUGGET', 'ITEM_RARE_CANDY, 2', 'ITEM_ABILITY_CAPSULE', 'ITEM_BIG_PEARL', 'ITEM_PP_UP, 2', 'ITEM_STAR_PIECE']
WHERE = ['somewhere in the SPIRE district', 'down by the SPIRE\'s harbour', 'along SPIRE ROAD', 'up on the SKYWAY',
         'deep down SPIRE ROAD, by the old tomb', 'on the SPIRE district\'s east side']
FLAGS = ['FLAG_TEMP_1A', 'FLAG_TEMP_1B', 'FLAG_TEMP_1A', 'FLAG_TEMP_1A', 'FLAG_TEMP_1B', 'FLAG_TEMP_1C']  # one per satchel on a map
HOME = 'HalcyonSpire_Museum'
INES = ('OBJ_EVENT_GFX_SCIENTIST_1', (5, 6))
VAR = 'VAR_ASHEN_EXHIBITS'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE LOST EXHIBITS (tools/ashen/gen_exhibits.py). VAR_ASHEN_EXHIBITS: bits 0-5 found, 8-13 paid for, 14 done.
#define ASHEN_EXHIBIT_COUNT 6

static u32 CountExhibits(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_EXHIBIT_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenExhibitTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_EXHIBITS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenExhibitSet(void)
{
    VarSet(VAR_ASHEN_EXHIBITS, VarGet(VAR_ASHEN_EXHIBITS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_EXHIBIT_COUNT if none)
void AshenExhibitFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_EXHIBITS);
    gSpecialVar_Result = CountExhibits(v, 0);
    for (i = 0; i < ASHEN_EXHIBIT_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_EXHIBIT_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenExhibitNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_EXHIBITS);
    for (i = 0; i < ASHEN_EXHIBIT_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_EXHIBITS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountExhibits(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE109_STATE\s+0x4068 // Unused Var',
               '#define VAR_ASHEN_EXHIBITS                               0x4068 // Ashen Requiem: THE LOST EXHIBITS (found 0-5, paid 8-13, done 14)', s)
    assert 'VAR_ASHEN_EXHIBITS' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE LOST EXHIBITS .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenExhibitTest' not in s:
        s = s.replace('\tdef_special AshenGlassNextReward\n', '\tdef_special AshenGlassNextReward\n' + ''.join(
            '\tdef_special AshenExhibit%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenExhibitTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenExhibitTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    blocks = {}
    for i, m, target, shows, caption in PHOTOS:
        S, T, lid = '%s_EventScript_Exhibit%d' % (m, i), '%s_Text_Exhibit%d' % (m, i), 'LOCALID_EXHIBIT_%d_' % i + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, 'OBJ_EVENT_GFX_ITEM_BALL', target, S)
        gs.set_flag(m, lid, FLAGS[i])
        gs.add_transition(m, '%s_OnTransitionExhibit%d' % (m, i))
        blk = '%s_OnTransitionExhibit%d::\n' % (m, i) + bit_test(i, if_false='%s_OnTransitionExhibit%dEnd' % (m, i)) + \
              '\tsetflag %s\n%s_OnTransitionExhibit%dEnd::\n\treturn\n\n' % (FLAGS[i], m, i)
        blk += '''%(S)s::
	lock
	msgbox %(T)sOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox %(T)sShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenExhibitSet
	removeobject %(lid)s
	msgbox %(T)sTaken, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Open', [BLUE + 'A satchel tucked out of sight, a museum tag tied to the strap: PROPERTY OF THE CITY. Inside: ' + shows])
        blk += text(T + 'Shows', [BLUE + 'The tag says "%s". Somebody wrote under it: "NOT FOR THE SKIP. T."' % caption])
        blk += text(T + 'Taken', [BLUE + 'You pack it carefully away.'])
        blocks[m] = blocks.get(m, '') + blk
    for m, blk in blocks.items():
        gs.put_block(m, blk)
    # ---- TOMAS in the museum
    m = HOME
    gfx, target = INES
    S, T = '%s_EventScript_Tomas' % m, '%s_Text_Tomas' % m
    gl.place(m, 'LOCALID_EXHIBIT_TOMAS', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenExhibitNextReward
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
	givemon SPECIES_BRONZONG, 45
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenExhibitSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotBronzong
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
	special AshenExhibitFound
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
    blk += text(T + 'Intro', ['TOMAS: Shh. I\'m the archivist. I was, before this place got \'renewed\'.',
                              'They told me to skip the old exhibits. The lantern, the charter, the ferry bell. Our whole city, in a skip.',
                              'I hid them instead, one at a time, on my lunch breaks. In satchels. Where nobody from HALCYON would look.',
                              'If you find one, bring it here. Quietly.'])
    thanks = ['TOMAS: The first lantern. They lit it the night the city got its name.',
              'TOMAS: The ferry bell! Every child in CINDERHALL rang it once on a school trip.',
              'TOMAS: The charter. Forty families, forty signatures. Nobody owned the hill. They all did.',
              'TOMAS: The miner\'s lamp. The pylon crews climbed the cliffs with these before there was a road.',
              'TOMAS: The school flag. I know three of those names. I carried one of them out myself.',
              'TOMAS: The founders. Look at them squinting. They had no idea what they were starting.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'TOMAS: Take this. From the gift-shop till, which is the only honest thing in here.'])
    blk += text(T + 'Count', ['TOMAS: {STR_VAR_1} of the six are back in my cupboard.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['TOMAS: I hid one %s. Satchel with a museum tag.' % WHERE[k]])
    blk += text(T + 'Final', ['TOMAS: All six. When the signs come down, they go back in the cases where they belong.',
                              'One more thing. The old museum had a bell in the tower. When they melted it down, something stayed behind.',
                              'It hums when nobody\'s here. It\'s been waiting for someone worth following.'])
    blk += text(T + 'GotBronzong', [BLUE + 'The museum\'s BRONZONG joined you!'])
    blk += text(T + 'Bye', ['TOMAS: It rings at the right moments. You\'ll see.'])
    blk += text(T + 'NoRoom', ['TOMAS: You\'ve no room for it. Make some, and come back.'])
    blk += text(T + 'Done', ['TOMAS: The cupboard\'s full and the cases are waiting. Soon.'])
    gs.put_block(m, blk)
    print('the lost exhibits written')


if __name__ == '__main__':
    main()
