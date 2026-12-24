#!/usr/bin/env python3
"""Ashen Requiem: THE BRASS BAND, a mid-game side quest (round 18; re-runnable; run after gen_exhibits.py).

The CINDERHALL CIVIC BAND played every Founders' Day in the Lanternrow square. After the ASHFALL nobody had the heart. Its old
bandmaster, MAESTRO PIM (Lanternrow), wants one more concert, for the names. Six players live scattered across the region
and haven't touched their instruments in eight years:
  0 SALTGATE   OLA, tuba          1 RUSTLINE   RUSS, cornet        2 THE KILN    KIT, snare drum
  3 BRINEWORKS MAVIS, trombone    4 OLD QUARTER EDDA, clarinet     5 SKYWAY      BEA, glockenspiel
Before PIM asks you, each player just has a sad line about their instrument. After, talking to one signs them up (they
head off to Lanternrow and are gone from their town). PIM pays once per player (Metronome, Rare Candy x2, Throat Spray,
PP Up x2, Shell Bell, Ability Capsule) and with all six plays the concert and gives you ALTARIA (lv 40), the band's old
mascot's grandchild.
State: VAR_ASHEN_BAND (0x406A, was VAR_ROUTE111_STATE): bits 0-5 found, 8-13 paid, 14 done, 15 started (specials
AshenBandTest / Set / Found / NextReward, src/ashen_letters.c). Players hide with FLAG_TEMP_1E. Scripts between
`@ >>> band` / `@ <<< band`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'band'
gs.TAG = TAG
# index, map, target, gfx, name, instrument, line before, line when joining
PLAYERS = [
    (0, 'SaltgateDocks', (22, 30), 'OBJ_EVENT_GFX_FAT_MAN', 'OLA', 'TUBA',
     'I had a tuba once. Sold it for a month\'s rent the winter after the ASHFALL. Didn\'t miss it. Much.',
     'PIM wants the band back? ...The pawnshop still has my tuba. I check every week. I\'ll get it out.'),
    (1, 'Rustline', (24, 16), 'OBJ_EVENT_GFX_MAN_3', 'RUSS', 'CORNET',
     'You hear that whistle off the yard? That\'s the nearest I get to a cornet now.',
     'One concert. For the names. ...My lip\'s gone, but I can still find the notes. Tell PIM I\'m in.'),
    (2, 'TheKiln', (16, 16), 'OBJ_EVENT_GFX_YOUNGSTER', 'KIT', 'SNARE DRUM',
     'I was the drummer. Fourteen, the youngest they ever had. I keep time on the furnace pipes now.',
     'A real snare again? I\'ve been practising on the pipes for eight years. I\'m READY.'),
    (3, 'Brineworks', (24, 26), 'OBJ_EVENT_GFX_WOMAN_2', 'MAVIS', 'TROMBONE',
     'The trombone\'s under my bed. I can\'t bring myself to open the case. My brother tuned it last.',
     'He\'d want it played. He\'d want it played LOUD. All right. I\'ll open the case.'),
    (4, 'OldQuarter', (22, 18), 'OBJ_EVENT_GFX_OLD_WOMAN', 'EDDA', 'CLARINET',
     'I play the clarinet at funerals now. Only funerals. There have been a great many.',
     'A concert that isn\'t a funeral. I\'d almost forgotten there was such a thing. Yes, dear. Yes.'),
    (5, 'Skyway', (20, 12), 'OBJ_EVENT_GFX_LASS', 'BEA', 'GLOCKENSPIEL',
     'My glockenspiel\'s still on the express. The bells rattle when the wind gets up. I can hear it from here.',
     'Then I\'d better climb up and get it before the wind takes it. Tell the MAESTRO to save me a spot!'),
]
REWARDS = ['ITEM_METRONOME', 'ITEM_RARE_CANDY, 2', 'ITEM_THROAT_SPRAY', 'ITEM_PP_UP, 2', 'ITEM_SHELL_BELL', 'ITEM_ABILITY_CAPSULE']
WHERE = ['down at SALTGATE\'s docks', 'in RUSTLINE\'s yard', 'in THE KILN', 'in the BRINEWORKS', 'in the OLD QUARTER',
         'up on the SKYWAY']
FLAG = 'FLAG_TEMP_1E'
HOME = 'Lanternrow'
PIM = ('OBJ_EVENT_GFX_GENTLEMAN', (31, 14))
VAR = 'VAR_ASHEN_BAND'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE BRASS BAND (tools/ashen/gen_band.py). VAR_ASHEN_BAND: 0-5 players found, 8-13 paid, 14 done, 15 started.
#define ASHEN_BAND_COUNT 6

static u32 CountBand(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_BAND_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

void AshenBandTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_BAND) >> gSpecialVar_0x8004) & 1;
}

void AshenBandSet(void)
{
    VarSet(VAR_ASHEN_BAND, VarGet(VAR_ASHEN_BAND) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = players found, VAR_0x8005 = the first one still missing (ASHEN_BAND_COUNT if none)
void AshenBandFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_BAND);
    gSpecialVar_Result = CountBand(v, 0);
    for (i = 0; i < ASHEN_BAND_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first player found but not paid for (marked now), ASHEN_BAND_COUNT if none; VAR_0x8005 = paid after
void AshenBandNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_BAND);
    for (i = 0; i < ASHEN_BAND_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_BAND, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountBand(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_ROUTE111_STATE\s+0x406A // Unused Var',
               '#define VAR_ASHEN_BAND                                   0x406A // Ashen Requiem: THE BRASS BAND (found 0-5, paid 8-13, done 14, started 15)', s)
    assert 'VAR_ASHEN_BAND' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE BRASS BAND .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenBandTest' not in s:
        s = s.replace('\tdef_special AshenExhibitNextReward\n', '\tdef_special AshenExhibitNextReward\n' + ''.join(
            '\tdef_special AshenBand%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenBandTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenBandTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    for i, m, target, gfx, name, inst, before, join in PLAYERS:
        S, T = '%s_EventScript_Band%d' % (m, i), '%s_Text_Band%d' % (m, i)
        lid = 'LOCALID_BAND_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, gfx, target, S)
        gs.set_flag(m, lid, FLAG)
        gs.add_transition(m, '%s_OnTransitionBand' % m)
        blk = '%s_OnTransitionBand::\n' % m + bit_test(i, if_false='%s_OnTransitionBandEnd' % m) + \
              '\tsetflag %s\n%s_OnTransitionBandEnd::\n\treturn\n\n' % (FLAG, m)
        blk += '%(S)s::\n\tlock\n\tfaceplayer\n' % {'S': S}
        blk += bit_test(15, if_true='%sAsk' % S)
        blk += '\tmsgbox %(T)sBefore, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'T': T}
        blk += '''%(S)sAsk::
	msgbox %(T)sAsk, MSGBOX_DEFAULT
	msgbox %(T)sJoin, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenBandSet
	playse SE_PIN
	msgbox %(T)sGone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject %(lid)s
	setflag %(F)s
	fadescreen FADE_FROM_BLACK
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid, 'F': FLAG}
        blk += text(T + 'Before', ['%s: %s' % (name, before)])
        blk += text(T + 'Ask', [BLUE + 'You tell %s that MAESTRO PIM in LANTERNROW is getting the CIVIC BAND back together.' % name])
        blk += text(T + 'Join', ['%s: %s' % (name, join)])
        blk += text(T + 'Gone', [BLUE + '%s went to dig out the %s.' % (name, inst)])
        gs.put_block(m, blk)
    # ---- MAESTRO PIM in Lanternrow
    m = HOME
    gfx, target = PIM
    S, T = '%s_EventScript_Pim' % m, '%s_Text_Pim' % m
    gl.place(m, 'LOCALID_BAND_PIM', gfx, target, S)
    blk = '%(S)s::\n\tlock\n\tfaceplayer\n' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += bit_test(15, if_false='%sIntro' % S)
    blk += '''%(S)sLoop::
	special AshenBandNextReward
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
	msgbox %(T)sIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(S)sIntroNo
	setvar VAR_0x8004, 15
	special AshenBandSet
	msgbox %(T)sIntroYes, MSGBOX_DEFAULT
	release
	end

%(S)sIntroNo::
	msgbox %(T)sIntroNo, MSGBOX_DEFAULT
	release
	end

%(S)sFinal::
	msgbox %(T)sFinal, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	playbgm MUS_ASHEN_VICTORY_LEADER, FALSE
	msgbox %(T)sConcert, MSGBOX_DEFAULT
	fadedefaultbgm
	fadescreen FADE_FROM_BLACK
	msgbox %(T)sAfter, MSGBOX_DEFAULT
	givemon SPECIES_ALTARIA, 40
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenBandSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotAltaria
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
	special AshenBandFound
	goto_if_eq VAR_RESULT, 0, %(S)sNone
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    blk += '%(S)sNone::\n\tmsgbox %(T)sNone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['PIM: Do you know what this square was, before? The bandstand. Every Founders\' Day, the CIVIC BAND played here till the lamps came on.',
                              'Nobody has played since the ASHFALL. Not one note. I don\'t blame them.',
                              'But the names deserve music. One concert. I need my six players back. Will you find them for me?'])
    blk += text(T + 'IntroYes', ['PIM: Bless you. They\'re scattered all over now. A tuba in SALTGATE, a cornet in RUSTLINE, a drummer in THE KILN...',
                                 'A trombone in the BRINEWORKS, a clarinet in the OLD QUARTER, and a glockenspiel up on the SKYWAY.',
                                 'Tell them PIM sent you. They\'ll know.'])
    blk += text(T + 'IntroNo', ['PIM: No. No, of course. It\'s a silly old man\'s idea.'])
    thanks = ['PIM: OLA wrote! He\'s bought the tuba back. Six notes in, the whole street opened its windows.',
              'PIM: RUSS is coming. His lip\'s gone, he says. It went the first time too. It came back.',
              'PIM: KIT! Our little drummer. Not little now, I expect.',
              'PIM: MAVIS opened the case. I know what that took. Her brother sat next to me for twenty years.',
              'PIM: EDDA. She played at my wife\'s funeral. She\'ll play at this. It isn\'t a funeral.',
              'PIM: BEA climbed the express for her bells! In this wind! Ha!']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'PIM: Here. The band fund. It\'s been sitting in a tin for eight years.'])
    blk += text(T + 'Count', ['PIM: {STR_VAR_1} of my six have said yes.'])
    blk += text(T + 'None', ['PIM: No word from any of them yet. Tell them PIM sent you.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['PIM: I haven\'t heard from the one %s.' % WHERE[k]])
    blk += text(T + 'Final', ['PIM: That\'s everyone. Everyone! Then there\'s only one thing for it.',
                              'PIM: Places, please!'])
    blk += text(T + 'Concert', [BLUE + 'The CIVIC BAND plays in the square for the first time in eight years. The tuba is flat. The cornet cracks on the high note. Nobody cares.',
                                BLUE + 'Windows open all down the road. Somebody starts to read the names over the music. Then everyone does.'])
    blk += text(T + 'After', ['PIM: ...Thank you. Truly.',
                              'PIM: The band had a mascot once. An ALTARIA that sang along, badly. Her grandchild still nests on the bandstand.',
                              'PIM: She heard the music and came down. I think she\'d rather sing for you now.'])
    blk += text(T + 'GotAltaria', [BLUE + 'The bandstand\'s ALTARIA joined you!'])
    blk += text(T + 'Bye', ['PIM: Founders\' Day is in the spring. We\'ll be here. Come and listen.'])
    blk += text(T + 'NoRoom', ['PIM: Ah, your team\'s full. She\'ll wait on the bandstand.'])
    blk += text(T + 'Done', ['PIM: We practise every evening now. The whole street complains. It\'s wonderful.'])
    gs.put_block(m, blk)
    print('the brass band written')


if __name__ == '__main__':
    main()
