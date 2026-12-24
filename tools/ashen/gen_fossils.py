#!/usr/bin/env python3
"""Ashen Requiem: THE DIG + THE FOSSIL BENCH (round 18; re-runnable).

The heat of the ASHFALL cracked the GLASSFIELDS' bedrock open. PROSPECTOR HETTY (Glassfields, by the sealed ruins) works the
cracks: once a day (FLAG_DAILY_ASHEN_DIG 0x927) she lets you dig, and you turn up one of eleven fossils at random.
DR. NAOMI, a palaeontologist Fern took in at the GARDENSHADE LAB, revives them on the spot (lv 30). The kinds revived
are kept in VAR_ASHEN_FOSSILS (0x406B, was VAR_ROUTE112_STATE), one bit each (specials AshenFossilSet / AshenFossilCount
in src/ashen_letters.c; the medal reads the count). Scripts between `@ >>> fossils` / `@ <<< fossils`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'fossils'
gs.TAG = TAG
FOSSILS = [  # item, species, what it looks like in the rock
    ('ITEM_HELIX_FOSSIL', 'SPECIES_OMANYTE', 'a spiral shell'),
    ('ITEM_DOME_FOSSIL', 'SPECIES_KABUTO', 'a domed shell'),
    ('ITEM_OLD_AMBER', 'SPECIES_AERODACTYL', 'a lump of amber'),
    ('ITEM_ROOT_FOSSIL', 'SPECIES_LILEEP', 'a stone root'),
    ('ITEM_CLAW_FOSSIL', 'SPECIES_ANORITH', 'a stone claw'),
    ('ITEM_SKULL_FOSSIL', 'SPECIES_CRANIDOS', 'a thick skull'),
    ('ITEM_ARMOR_FOSSIL', 'SPECIES_SHIELDON', 'an armoured plate'),
    ('ITEM_COVER_FOSSIL', 'SPECIES_TIRTOUGA', 'a shell cover'),
    ('ITEM_PLUME_FOSSIL', 'SPECIES_ARCHEN', 'a feathered imprint'),
    ('ITEM_JAW_FOSSIL', 'SPECIES_TYRUNT', 'a great jaw'),
    ('ITEM_SAIL_FOSSIL', 'SPECIES_AMAURA', 'a fan of bone'),
]

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE FOSSIL BENCH (tools/ashen/gen_fossils.py). VAR_ASHEN_FOSSILS: one bit per kind revived.
// VAR_0x8004 = kind -> sets its bit
void AshenFossilSet(void)
{
    VarSet(VAR_ASHEN_FOSSILS, VarGet(VAR_ASHEN_FOSSILS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = kinds revived
void AshenFossilCount(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_FOSSILS);
    for (i = 0; i < 11; i++)
        n += (v >> i) & 1;
    gSpecialVar_Result = n;
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE112_STATE\s+0x406B // Unused Var',
               '#define VAR_ASHEN_FOSSILS                                0x406B // Ashen Requiem: fossil kinds revived (bits 0-10)', s)
    assert 'VAR_ASHEN_FOSSILS' in s; open(p, 'w').write(s)
    p = 'include/constants/flags.h'; s = open(p).read()
    s = re.sub(r'#define FLAG_UNUSED_0x927\s+\(DAILY_FLAGS_START \+ 0x7\)  // Unused Flag',
               '#define FLAG_DAILY_ASHEN_DIG                        (DAILY_FLAGS_START + 0x7)  // Ashen Requiem: Hetty\'s dig (gen_fossils.py)', s)
    assert 'FLAG_DAILY_ASHEN_DIG' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE FOSSIL BENCH .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenFossilSet' not in s:
        s = s.replace('\tdef_special AshenBandNextReward\n', '\tdef_special AshenBandNextReward\n\tdef_special AshenFossilSet\n\tdef_special AshenFossilCount\n', 1)
        assert 'AshenFossilSet' in s
    open(p, 'w').write(s)


def main():
    plumbing()
    # ---- HETTY in the Glassfields
    m = 'Glassfields'
    S, T = '%s_EventScript_Hetty' % m, '%s_Text_Hetty' % m
    gl.place(m, 'LOCALID_FOSSIL_HETTY', 'OBJ_EVENT_GFX_HIKER', (33, 90), S)
    blk = '''%(S)s::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_DIG, %(S)sDug
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sNo
	msgbox %(T)sDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	playse SE_M_DIG
	waitse
	setflag FLAG_DAILY_ASHEN_DIG
	random %(N)d
''' % {'S': S, 'T': T, 'N': len(FOSSILS)}
    for k in range(len(FOSSILS)): blk += '\tgoto_if_eq VAR_RESULT, %d, %sGot%d\n' % (k, S, k)
    blk += '\tend\n\n'
    for k, (item, sp, look) in enumerate(FOSSILS):
        blk += '%sGot%d::\n\tmsgbox %sGot%d, MSGBOX_DEFAULT\n\tgiveitem %s\n\tgoto %sAfter\n\n' % (S, k, T, k, item, S)
        blk += text(T + 'Got%d' % k, [BLUE + 'Under the glass crust, your trowel scrapes something hard: %s, set in the old rock.' % look])
    blk += '''%(S)sAfter::
	msgbox %(T)sAfter, MSGBOX_DEFAULT
	release
	end

%(S)sNo::
	msgbox %(T)sNo, MSGBOX_DEFAULT
	release
	end

%(S)sDug::
	msgbox %(T)sDug, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'Ask', ['HETTY: The heat that night cracked the bedrock wide open. Things in there nobody\'s seen for a million years.',
                            'HETTY: I let one digger a day into my crack. Want a go?'])
    blk += text(T + 'Dig', [BLUE + 'HETTY hands you a trowel. You climb down into the crack and dig.'])
    blk += text(T + 'After', ['HETTY: Not bad! Take it to the GARDENSHADE LAB. FERN\'s got a fossil doctor working out of the back now.'])
    blk += text(T + 'No', ['HETTY: Suit yourself. The rock\'ll still be here tomorrow. It\'s good at that.'])
    blk += text(T + 'Dug', ['HETTY: One dig a day. The crack needs to settle. Come back tomorrow.'])
    gs.put_block(m, blk)
    # ---- DR. NAOMI at the lab
    m = 'Gardenshade_Lab'
    S, T = '%s_EventScript_Naomi' % m, '%s_Text_Naomi' % m
    gl.place(m, 'LOCALID_FOSSIL_NAOMI', 'OBJ_EVENT_GFX_SCIENTIST_1', (4, 7), S)
    blk = '%(S)s::\n\tlock\n\tfaceplayer\n' % {'S': S}
    for k, (item, sp, look) in enumerate(FOSSILS):
        blk += '\tcheckitem %s\n\tgoto_if_eq VAR_RESULT, TRUE, %sHas%d\n' % (item, S, k)
    blk += '\tmsgbox %sNone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    for k, (item, sp, look) in enumerate(FOSSILS):
        blk += '''%(S)sHas%(k)d::
	bufferitemname STR_VAR_1, %(item)s
	msgbox %(T)sAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sNo
	msgbox %(T)sWork, MSGBOX_DEFAULT
	givemon %(sp)s, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	removeitem %(item)s
	setvar VAR_0x8004, %(k)d
	special AshenFossilSet
	bufferspeciesname STR_VAR_2, %(sp)s
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGot
	waitmessage
	waitfanfare
	msgbox %(T)sAfter, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'k': k, 'item': item, 'sp': sp}
    blk += '''%(S)sNo::
	msgbox %(T)sNo, MSGBOX_DEFAULT
	release
	end

%(S)sNoRoom::
	msgbox %(T)sNoRoom, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T}
    blk += text(T + 'None', ['NAOMI: I\'m a palaeontologist. FERN lets me use the soil analyser after hours. It reads bone as well as dirt.',
                             'NAOMI: HETTY\'s been pulling fossils out of the GLASSFIELDS. Bring me one and I\'ll bring it back.'])
    blk += text(T + 'Ask', ['NAOMI: Oh! Is that a {STR_VAR_1}? Shall I wake it up?'])
    blk += text(T + 'Work', [BLUE + 'NAOMI sets the fossil in the old analyser. It hums, then clicks, then something inside it moves.'])
    blk += text(T + 'Got', [BLUE + 'The {STR_VAR_2} woke up and joined you!'])
    blk += text(T + 'After', ['NAOMI: A million years asleep, and the first thing it sees is this city. Be kind to it.'])
    blk += text(T + 'No', ['NAOMI: It\'s waited this long. It can wait.'])
    blk += text(T + 'NoRoom', ['NAOMI: You\'ve no room for it. I\'ll keep the fossil until you do.'])
    gs.put_block(m, blk)
    print('the dig + fossil bench written')


if __name__ == '__main__':
    main()
