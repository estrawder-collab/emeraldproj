#!/usr/bin/env python3
"""Ashen Requiem: THE TOY BOX, a mid-game side quest (re-runnable; run after gen_photos.py and the other people placers).

TEACHER HARTE taught the infant class at Cinderhall's school. The school was a shelter that night; the playroom roof came
down after everyone was out, and when HALCYON's crews cleared the rubble they trucked it off and dumped it along the roads.
The class toy box went with it. Six dolls, each with a child's name tag, still lie where the trucks tipped their loads:
  0 RUSTLINE  PIKACHU doll (ROSA)       1 GLASSFIELDS  SKITTY doll (BENJI)     2 LANTERNROW  SWABLU doll (AMARA)
  3 FLOODGATE ROAD  MARILL doll (TEO)   4 HOLLOW WOOD  DUSKULL doll (ODIN)     5 OLD QUARTER  TORCHIC doll (LILY)
Talking to a doll picks it up. HARTE (Gardenshade) pays once per doll (Soothe Bell, PP Up x2, Rare Candy x3, Ability
Capsule, Nugget x2, Bottle Cap); the children are grown now and she posts each doll on. With all six she gives the class
pet, TOGEPI (lv 25), "it hatched the week before; it never knew the school."
State: VAR_ASHEN_TOYS (0x40FF): bits 0-5 found, 8-13 paid, 14 done (specials AshenToyTest / Set / Found / NextReward,
src/ashen_letters.c). Dolls hide with FLAG_TEMP_1D, set in the map's ON_TRANSITION once found. Scripts between
`@ >>> toys` / `@ <<< toys`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'toys'
gs.TAG = TAG
# index, map, target cell, what the print shows, caption
TOYS = [
    (0, 'Rustline', (30, 16), 'OBJ_EVENT_GFX_PIKACHU_DOLL', 'PIKACHU', 'ROSA', 'It\'s been chewed on by something. Its ears are scorched at the tips.'),
    (1, 'Glassfields', (18, 40), 'OBJ_EVENT_GFX_SKITTY_DOLL', 'SKITTY', 'BENJI', 'Sand has got into the stitching. One button eye is melted to a bead of glass.'),
    (2, 'Lanternrow', (36, 18), 'OBJ_EVENT_GFX_SWABLU_DOLL', 'SWABLU', 'AMARA', 'Its cotton wings are grey with ash. Somebody sewed a little heart on its chest.'),
    (3, 'FloodgateRoad', (66, 12), 'OBJ_EVENT_GFX_MARILL_DOLL', 'MARILL', 'TEO', 'Waterlogged and dried out again many times. It squeaks when you squeeze it, faintly.'),
    (4, 'HollowWood', (8, 30), 'OBJ_EVENT_GFX_DUSKULL_DOLL', 'DUSKULL', 'ODIN', 'Moss grows on it. Nothing seems to have dared touch it.'),
    (5, 'OldQuarter', (12, 24), 'OBJ_EVENT_GFX_TORCHIC_DOLL', 'TORCHIC', 'LILY', 'It was left at the foot of a grave, propped up carefully, facing the cathedral.'),
]
REWARDS = ['ITEM_SOOTHE_BELL', 'ITEM_PP_UP, 2', 'ITEM_RARE_CANDY, 3', 'ITEM_ABILITY_CAPSULE', 'ITEM_NUGGET, 2', 'ITEM_BOTTLE_CAP']
WHERE = ['in RUSTLINE', 'out in the GLASSFIELDS', 'in LANTERNROW', 'along FLOODGATE ROAD', 'in HOLLOW WOOD', 'in the OLD QUARTER']
HOME = 'Gardenshade'
HARTE = ('OBJ_EVENT_GFX_WOMAN_5', (20, 15))
VAR = 'VAR_ASHEN_TOYS'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE TOY BOX (tools/ashen/gen_toys.py). VAR_ASHEN_TOYS: bits 0-5 dolls found, 8-13 paid for, 14 done.
#define ASHEN_TOY_COUNT 6

static u32 CountToys(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_TOY_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenToyTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_TOYS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenToySet(void)
{
    VarSet(VAR_ASHEN_TOYS, VarGet(VAR_ASHEN_TOYS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = dolls found, VAR_0x8005 = the first one still out (ASHEN_TOY_COUNT if none)
void AshenToyFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_TOYS);
    gSpecialVar_Result = CountToys(v, 0);
    for (i = 0; i < ASHEN_TOY_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first doll found but not paid for (marked paid now), ASHEN_TOY_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenToyNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_TOYS);
    for (i = 0; i < ASHEN_TOY_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_TOYS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountToys(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_UNUSED_0x40FF\s+0x40FF // Unused Var',
               '#define VAR_ASHEN_TOYS                                   0x40FF // Ashen Requiem: THE TOY BOX (dolls 0-5, paid 8-13, done 14)', s)
    assert 'VAR_ASHEN_TOYS' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE TOY BOX .*?(?=\n// -{20,}\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenToyTest' not in s:
        s = s.replace('\tdef_special AshenPhotoNextReward\n', '\tdef_special AshenPhotoNextReward\n' + ''.join(
            '\tdef_special AshenToy%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenToyTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenToyTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    for i, m, target, gfx, mon, child, look in TOYS:
        S, T, lid = '%s_EventScript_Toy' % m, '%s_Text_Toy' % m, 'LOCALID_TOY_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, gfx, target, S)
        gs.set_flag(m, lid, 'FLAG_TEMP_1D')
        gs.add_transition(m, '%s_OnTransitionToy' % m)
        blk = '%s_OnTransitionToy::\n' % m + bit_test(i, if_false='%s_OnTransitionToyEnd' % m) + \
              '\tsetflag FLAG_TEMP_1D\n%s_OnTransitionToyEnd::\n\treturn\n\n' % m
        blk += '''%(S)s::
	lock
	msgbox %(T)sLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject %(lid)s
	msgbox %(T)sTaken, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Look', [BLUE + 'A %s doll, half buried. %s' % (mon, look),
                                 BLUE + 'A name tag is sewn on its foot: "%s. INFANT CLASS. If found, please return to MISS HARTE."' % child])
        blk += text(T + 'Taken', [BLUE + 'You tuck %s\'s %s doll into your bag.' % (child, mon)])
        gs.put_block(m, blk)
    # ---- HARTE in Gardenshade
    m = HOME
    gfx, target = HARTE
    S, T = '%s_EventScript_Harte' % m, '%s_Text_Harte' % m
    gl.place(m, 'LOCALID_TOY_HARTE', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenToyNextReward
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
	givemon SPECIES_TOGEPI, 25
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenToySet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotTogepi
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
	special AshenToyFound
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
    blk += text(T + 'Intro', ['HARTE: I taught the infant class at the school. Twenty-two little ones.',
                              'We sheltered there that night. Everyone got out before the playroom roof came down. Everyone.',
                              'But HALCYON\'s trucks cleared the rubble and tipped it along the roads, and our toy box went with it.',
                              'Every child had a doll with a name tag. They\'re grown now, scattered all over. Some still ask.',
                              'If you see one of our dolls out there, would you bring it to me? I\'ll send it home.'])
    thanks = ['HARTE: ROSA\'s PIKACHU! She\'s an engineer\'s apprentice in RUSTLINE now. She\'ll pretend she doesn\'t want it.',
              'HARTE: BENJI\'s SKITTY. He cried for a week. He drives a water truck now, out the north road.',
              'HARTE: AMARA\'s SWABLU. She sewed that heart on herself, aged five. Crooked as anything.',
              'HARTE: TEO\'s MARILL. Still squeaks! He\'s at sea with the BRINEWORKS boats.',
              'HARTE: ODIN\'s DUSKULL. Nobody else would hold it. He\'s studying at the cathedral. Of course he is.',
              'HARTE: LILY\'s TORCHIC... at a grave? Oh. That\'s where her grandfather is. She must have left it with him.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'HARTE: Here. The school fund would want you to have something.'])
    blk += text(T + 'Count', ['HARTE: {STR_VAR_1} of our six dolls are home.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['HARTE: The trucks went %s too. There might be one of ours there.' % WHERE[k]])
    blk += text(T + 'Final', ['HARTE: All six. The toy box is empty again, in the good way.',
                              'Our class pet hatched the week before the ASHFALL. It never knew the school, only my flat.',
                              'It should see the world. Take our TOGEPI. Tell it about the children sometimes.'])
    blk += text(T + 'GotTogepi', [BLUE + 'MISS HARTE\'s TOGEPI joined you!'])
    blk += text(T + 'Bye', ['HARTE: Every one of them got out. I like to say it out loud now and then.'])
    blk += text(T + 'NoRoom', ['HARTE: You\'ve no room for our TOGEPI. Make some, and come back.'])
    blk += text(T + 'Done', ['HARTE: ROSA wrote to me. She sleeps with that PIKACHU on the shelf above her bed. Twenty-two years old.'])
    gs.put_block(m, blk)
    print('toy box written')


if __name__ == '__main__':
    main()
