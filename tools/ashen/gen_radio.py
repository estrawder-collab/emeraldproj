#!/usr/bin/env python3
"""Ashen Requiem: THE PIRATE SET, a mid-game side quest (re-runnable; run after gen_barter.py, then gen_item_icons.py).

RADIO HAM CROFT in RUSTLINE listens to LANTERN 88, the PRESS's pirate station, on a set that finally died. He sends you
for five parts, each from someone along the road ring who wants something different:
  VALVE    LINEMAN ROSS     OLD RAIL BRIDGE  just hands it over (it came off the signal box)
  COIL     WINDER ESME      THE KILN         asks ¥1500 for the copper
  DIAL     TINKER WYN       LANTERNROW       wants to see an ELECTRIC POKéMON first
  BATTERY  DOCKHAND BRUNO   BRINEWORKS       trades it for two SUPER POTIONS
  AERIAL   SIGNALMAN TEO    THE SKYWAY       unbolts it from a dead pylon
With all five, CROFT builds you the PIRATE RADIO (key item 896, ITEM_PIRATE_RADIO): use it from the bag or SELECT to
hear LANTERN 88's latest broadcast, which follows the story (VAR_ASHEN_STORY) and the Requiem (Burn / Seal).
State lives in VAR_ASHEN_RETURN's free bits (THE RETURN uses 0-5, 14, 15): 6 started, 7-11 parts, 12 radio built.
Specials AshenRadioParts (VAR_RESULT = parts, VAR_0x8005 = first missing) + the existing AshenReturnTest / AshenReturnSet.
Scripts sit between `@ >>> radio` / `@ <<< radio`; data/scripts/ashen_radio.inc holds the radio itself.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'radio'
gs.TAG = TAG
STARTED, DONE, PART0 = 6, 12, 7
ITEM = 'ITEM_PIRATE_RADIO'
ITEM_ID = 896

CROFT = ('Rustline', 'CROFT', 'RADIO HAM CROFT', 'OBJ_EVENT_GFX_OLD_MAN', (16, 18))
# part, map, key, name, gfx, target, kind, pitch, after
PARTS = [
    ('VALVE', 'OldRailBridge', 'ROSS', 'LINEMAN ROSS', 'OBJ_EVENT_GFX_MAN_4', (10, 50), 'give',
     ['ROSS: A radio valve? CROFT\'s set died again? Here, this came off SIGNAL BOX 3. The signals don\'t need it. Nothing runs on this line now.']),
    ('COIL', 'TheKiln', 'ESME', 'WINDER ESME', 'OBJ_EVENT_GFX_WOMAN_5', (10, 21), 'money',
     ['ESME: A tuning coil, wound by hand. Copper\'s dear since HALCYON took the yards. ¥1500 and it\'s yours.']),
    ('DIAL', 'Lanternrow', 'WYN', 'TINKER WYN', 'OBJ_EVENT_GFX_MAN_3', (30, 18), 'electric',
     ['WYN: I\'ve got a dial, glass face and all. But I want something first. Show me an ELECTRIC POKéMON. I haven\'t seen a spark that wasn\'t a fire in eight years.']),
    ('BATTERY', 'Brineworks', 'BRUNO', 'DOCKHAND BRUNO', 'OBJ_EVENT_GFX_SAILOR', (12, 40), 'potions',
     ['BRUNO: A dry cell, still charged. I\'ll swap it. My crew keeps getting burned on the pipes. Two SUPER POTIONS.']),
    ('AERIAL', 'Skyway', 'TEO', 'SIGNALMAN TEO', 'OBJ_EVENT_GFX_MAN_5', (33, 12), 'give',
     ['TEO: An aerial? The pylon by the lookout still has one. Hold on. ...There. It\'s bent, but it\'ll pull in LANTERN 88 from the top of the CORE.']),
]

# (story at least, flag or None, paragraphs). The last match wins.
BROADCASTS = [
    (0, None, ['...this is LANTERN 88, the station HALCYON says doesn\'t exist.', 'Tonight, RUSTLINE: eviction notices on every car by the depot. If they knock, you don\'t have to open.']),
    (8, None, ['LANTERN 88. Farmers on the WITHERED WALK say HALCYON crews are scraping the topsoil into sealed trucks.', 'Ask yourself why anyone seals dirt.']),
    (11, None, ['LANTERN 88. Somebody in GARDENSHADE finally ran the soil. It isn\'t burnt.', 'Look the word up yourselves: RADIATION.']),
    (14, None, ['LANTERN 88. THE KILN\'s furnaces burned all night again. A listener counted forty crates.', 'HALCYON says old furniture. Furniture doesn\'t need a lead lining.']),
    (17, None, ['LANTERN 88. The PRESS has a manifest. Dates, crates, signatures. We\'re printing it.', 'If this station goes quiet, you\'ll know why.']),
    (21, None, ['LANTERN 88. BRINEWORKS, the tower water tastes of metal again. Boil it. Then boil it again.', 'And stay off the PURIFICATION TOWER\'s stairs. The COVENANT has been up there.']),
    (24, None, ['LANTERN 88. The OLD QUARTER bells rang 412 times last night. One for each name.', 'Some of you counted along. We know. We did too.']),
    (27, None, ['LANTERN 88. The Director\'s car came off the SKYWAY line. HALCYON calls it a maintenance error.', 'Funny. That\'s what they called the ASHFALL.']),
    (31, None, ['LANTERN 88. Somebody walked into the SPIRE today and walked out with papers.', 'We don\'t say names on air. But thank you.']),
    (35, None, ['LANTERN 88. The CORE road is closed and the cement trucks are lined up to the rim.', 'Whoever\'s up there tonight: we\'re listening.']),
    (37, None, ['LANTERN 88. No news tonight. The CHAMPION\'s room heard enough for one year.', 'Just music. For the 412.']),
    (39, 'FLAG_REQUIEM_BURN', ['LANTERN 88. The fire\'s lit. Some of you are cheering and some of you are crying, and both are allowed.', 'This station stays on air either way. That\'s the only promise we make.']),
    (39, 'FLAG_REQUIEM_SEAL', ['LANTERN 88. The CORE is under the stone. For the first time in eight years, the counters in GARDENSHADE read low.', 'Go outside tonight. The sky is just the sky.']),
]


def plumbing():
    p = 'include/constants/items.h'; s = open(p).read()
    if ITEM not in s:
        s = s.replace('    ITEM_SIGNAL_FLARE = 895, // Ashen Requiem: Fly without a POKéMON (ashen_field_tools.c)\n',
                      '    ITEM_SIGNAL_FLARE = 895, // Ashen Requiem: Fly without a POKéMON (ashen_field_tools.c)\n'
                      '    %s = %d, // Ashen Requiem: LANTERN 88 broadcasts (tools/ashen/gen_radio.py)\n' % (ITEM, ITEM_ID), 1)
        assert ITEM in s; open(p, 'w').write(s)
    p = 'src/data/items.h'; s = open(p).read()
    if '[%s]' % ITEM not in s:
        blk = '''
    [ITEM_PIRATE_RADIO] =
    {
        .name = ITEM_NAME("Pirate Radio"),
        .price = 0,
        .description = COMPOUND_STRING(
            "CROFT's rebuilt set.\\n"
            "Tunes in LANTERN 88,\\n"
            "the PRESS's station."),
        .importance = 1,
        .pocket = POCKET_KEY_ITEMS,
        .type = ITEM_USE_BAG_MENU,
        .fieldUseFunc = ItemUseOutOfBattle_PirateRadio,
        .iconPic = gItemIcon_AshenFieldJournal,
        .iconPalette = gItemIconPalette_AshenFieldJournal,
    },
'''
        a = '        .fieldUseFunc = ItemUseOutOfBattle_SignalFlare,\n'
        i = s.index(a); j = s.index('    },\n', i) + len('    },\n')
        s = s[:j] + blk + s[j:]
        open(p, 'w').write(s)
    p = 'include/item_use.h'; s = open(p).read()
    if 'ItemUseOutOfBattle_PirateRadio' not in s:
        s = s.replace('void ItemUseOutOfBattle_FieldJournal(u8 taskId);\n',
                      'void ItemUseOutOfBattle_FieldJournal(u8 taskId);\nvoid ItemUseOutOfBattle_PirateRadio(u8 taskId);\n', 1)
        open(p, 'w').write(s)
    p = 'include/event_scripts.h'; s = open(p).read()
    if 'EventScript_AshenRadio' not in s:
        s = s.replace('extern const u8 EventScript_AshenJournal[];\n',
                      'extern const u8 EventScript_AshenJournal[];\nextern const u8 EventScript_AshenRadio[];\n', 1)
        open(p, 'w').write(s)
    p = 'src/item_use.c'; s = open(p).read()
    if 'ItemUseOutOfBattle_PirateRadio' not in s:
        s = s.replace('''// Ashen Requiem: the SIGNAL FLARE opens the fly map''', '''// Ashen Requiem: the PIRATE RADIO plays LANTERN 88's latest broadcast (data/scripts/ashen_radio.inc).
static void ItemUseOnFieldCB_PirateRadio(u8 taskId)
{
    LockPlayerFieldControls();
    ScriptContext_SetupScript(EventScript_AshenRadio);
    DestroyTask(taskId);
}

void ItemUseOutOfBattle_PirateRadio(u8 taskId)
{
    if (!gTasks[taskId].tUsingRegisteredKeyItem)
    {
        sItemUseOnFieldCB = ItemUseOnFieldCB_PirateRadio;
        gFieldCallback = FieldCB_UseItemOnField;
        gBagMenu->newScreenCallback = CB2_ReturnToField;
        Task_FadeAndCloseBagMenu(taskId);
    }
    else
    {
        gTasks[taskId].func = ItemUseOnFieldCB_PirateRadio;
    }
}

// Ashen Requiem: the SIGNAL FLARE opens the fly map''', 1)
        assert 'ItemUseOutOfBattle_PirateRadio' in s
        open(p, 'w').write(s)
    # C helper
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: THE PIRATE SET .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    s = s.rstrip('\n') + '''

// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: THE PIRATE SET (tools/ashen/gen_radio.py). VAR_ASHEN_RETURN bits 7-11 = radio parts.
// VAR_RESULT = parts found, VAR_0x8005 = first missing part (5 if none).
void AshenRadioParts(void)
{
    u32 i, n = 0, v = VarGet(VAR_ASHEN_RETURN), first = 5;
    for (i = 0; i < 5; i++)
    {
        if ((v >> (7 + i)) & 1)
            n++;
        else if (first == 5)
            first = i;
    }
    gSpecialVar_Result = n;
    gSpecialVar_0x8005 = first;
}
'''
    open(p, 'w').write(s)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenRadioParts' not in s:
        s = s.replace('\tdef_special AshenReturnNextReward\n', '\tdef_special AshenReturnNextReward\n\tdef_special AshenRadioParts\n', 1)
        assert 'AshenRadioParts' in s; open(p, 'w').write(s)


def bit_test(b, label, jump='FALSE'):
    return '\tsetvar VAR_0x8004, %d\n\tspecial AshenReturnTest\n\tgoto_if_eq VAR_RESULT, %s, %s\n' % (b, jump, label)


def bit_set(b):
    return '\tsetvar VAR_0x8004, %d\n\tspecial AshenReturnSet\n' % b


def radio_script():
    s = '@ Ashen Requiem: the PIRATE RADIO (tools/ashen/gen_radio.py).\nEventScript_AshenRadio::\n\tlockall\n'
    s += '\tplayse SE_PC_LOGIN\n\tmsgbox AshenRadio_Text_Tune, MSGBOX_DEFAULT\n'
    # last match wins: test from the latest down
    for k in reversed(range(len(BROADCASTS))):
        st, fl, _ = BROADCASTS[k]
        skip = 'AshenRadio_Skip%d' % k
        s += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %s\n' % (st, skip)
        if fl:
            s += '\tgoto_if_unset %s, %s\n' % (fl, skip)
        s += '\tmsgbox AshenRadio_Text_B%d, MSGBOX_DEFAULT\n\tgoto AshenRadio_End\n%s:\n' % (k, skip)
    s += 'AshenRadio_End:\n\tmsgbox AshenRadio_Text_Off, MSGBOX_DEFAULT\n\treleaseall\n\tend\n\n'
    s += text('AshenRadio_Text_Tune', [BLUE + 'You turn the dial through the static...'])
    s += text('AshenRadio_Text_Off', [BLUE + 'The broadcast dissolves back into static.'])
    for k, (_, _, paras) in enumerate(BROADCASTS):
        s += text('AshenRadio_Text_B%d' % k, paras)
    open('data/scripts/ashen_radio.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/scripts/ashen_radio.inc"\n'
    if inc not in es:
        a = '\t.include "data/scripts/ashen_journal.inc"\n'
        assert a in es
        es = es.replace(a, a + inc); open('data/event_scripts.s', 'w').write(es)


def croft_block():
    m, key, name, gfx, target = CROFT
    S, T = '%s_EventScript_Radio%s' % (m, key.title()), '%s_Text_Radio%s' % (m, key.title())
    gl.place(m, 'LOCALID_RADIO_%s' % key, gfx, target, S)
    b = '%s::\n\tlock\n\tfaceplayer\n' % S
    b += bit_test(DONE, S + 'Done', 'TRUE')
    b += bit_test(STARTED, S + 'Intro')
    b += '\tspecial AshenRadioParts\n\tgoto_if_lt VAR_RESULT, 5, %sHint\n' % S
    b += '\tmsgbox %sBuild, MSGBOX_DEFAULT\n\tgiveitem %s\n\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n' % (T, ITEM, S)
    b += bit_set(DONE)
    b += '\tgiveitem ITEM_PP_UP, 2\n\tmsgbox %sBuilt, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%sIntro::\n\tmsgbox %sIntro, MSGBOX_DEFAULT\n' % (S, T) + bit_set(STARTED) + '\trelease\n\tend\n\n'
    b += '%sHint::\n\tbuffernumberstring STR_VAR_1, VAR_RESULT\n' % S
    for i in range(5):
        b += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (i, S, i)
    b += '\trelease\n\tend\n\n'
    for i, (part, pm, pk, pname, *_r) in enumerate(PARTS):
        b += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, i, T, i)
    b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += '%sFull::\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += text(T + 'Intro', [
        'CROFT: Hear that? Nothing. That\'s LANTERN 88, the PRESS\'s pirate station, coming through a dead set.',
        'Valve\'s cracked, coil\'s burnt, dial\'s gone, battery\'s flat, and some fool used my aerial as a washing line.',
        'Bring me a VALVE, a COIL, a DIAL, a BATTERY and an AERIAL, and I\'ll build you a set of your own.',
        'Folks along the road have bits. Ask around RUSTLINE\'s neighbours. Start at the OLD RAIL BRIDGE.'])
    where = ['LINEMAN ROSS on the OLD RAIL BRIDGE has a VALVE.', 'WINDER ESME in THE KILN winds coils.',
             'TINKER WYN in LANTERNROW keeps dials.', 'DOCKHAND BRUNO in the BRINEWORKS had a dry cell.',
             'SIGNALMAN TEO on the SKYWAY can get an AERIAL.']
    for i in range(5):
        b += text(T + 'Hint%d' % i, ['CROFT: {STR_VAR_1} of the 5 parts so far. ' + where[i]])
    b += text(T + 'Build', ['CROFT: All five! Give me a minute. ...Solder. ...Hush. ...There.',
                            BLUE + 'CROFT turns the dial. A voice comes through the hiss: "...LANTERN 88..."',
                            'CROFT: Ha! She lives! That one\'s yours. I\'ve still got my old cabinet set.'])
    b += text(T + 'Built', ['CROFT: Keep it tuned. LANTERN 88 changes its tune as things change out there. They always know first.'])
    b += text(T + 'Done', ['CROFT: Heard tonight\'s broadcast? The PRESS never sleeps. Neither do I, these days.'])
    b += text(T + 'Full', ['CROFT: No room in your bag for it. Make some space and come back.'])
    return m, b


def part_block(i, part, m, key, name, gfx, target, kind, pitch):
    bit = PART0 + i
    S, T = '%s_EventScript_Radio%s' % (m, key.title()), '%s_Text_Radio%s' % (m, key.title())
    gl.place(m, 'LOCALID_RADIO_%s' % key, gfx, target, S)
    short = name.split(' ', 1)[1]
    b = '%s::\n\tlock\n\tfaceplayer\n' % S
    b += bit_test(bit, S + 'Done', 'TRUE')
    b += bit_test(STARTED, S + 'Idle')
    b += '\tmsgbox %sPitch, MSGBOX_DEFAULT\n' % T
    if kind == 'money':
        b += '\tcheckmoney 1500\n\tgoto_if_eq VAR_RESULT, FALSE, %sWant\n' % S
        b += '\tmsgbox %sAsk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sNo\n\tremovemoney 1500\n' % (T, S)
    elif kind == 'electric':
        b += '\tsetvar VAR_0x8004, TYPE_ELECTRIC\n\tspecial AshenPartyHasType\n\tgoto_if_eq VAR_RESULT, FALSE, %sWant\n' % S
    elif kind == 'potions':
        b += '\tcheckitem ITEM_SUPER_POTION, 2\n\tgoto_if_eq VAR_RESULT, FALSE, %sWant\n' % S
        b += '\tmsgbox %sAsk, MSGBOX_YESNO\n\tgoto_if_eq VAR_RESULT, NO, %sNo\n\tremoveitem ITEM_SUPER_POTION, 2\n' % (T, S)
    b += '\tplayfanfare MUS_OBTAIN_ITEM\n\tmsgbox %sGot, MSGBOX_DEFAULT\n\twaitfanfare\n' % T + bit_set(bit)
    b += '\tmsgbox %sAfter, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % T
    b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += '%sIdle::\n\tmsgbox %sIdle, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    if kind != 'give':
        b += '%sWant::\n\tmsgbox %sWant, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    if kind in ('money', 'potions'):
        b += '%sNo::\n\tmsgbox %sNo, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
    b += text(T + 'Pitch', pitch)
    if kind != 'electric':
        b += text(T + 'Got', [BLUE + 'You got the %s for CROFT\'s radio!' % part])
    b += text(T + 'After', ['%s: Tell CROFT I want to hear LANTERN 88 again before I die. No pressure.' % short])
    b += text(T + 'Done', ['%s: CROFT\'s set working yet? The PRESS needs every ear it can get.' % short])
    idle = {'give': '%s: Radio parts? Nobody\'s asked me for those since the PRESS went quiet.',
            'money': '%s: Copper wire, hand wound. Nobody buys it now. Nobody\'s building anything.',
            'electric': '%s: I fix things. Clocks, lamps. Not much left that\'s worth fixing.',
            'potions': '%s: The pipes burn the crew\'s hands raw. We get by.'}[kind] % short
    b += text(T + 'Idle', [idle])
    if kind == 'money':
        b += text(T + 'Ask', ['Pay ¥1500 for the COIL?'])
        b += text(T + 'Want', ['%s: ¥1500. Not a coin less. Come back when you have it.' % short])
        b += text(T + 'No', ['%s: Suit yourself. It\'s not going anywhere. Neither am I.' % short])
    elif kind == 'electric':
        b += text(T + 'Want', ['%s: No ELECTRIC POKéMON with you? Then no dial. Bring one by. I just want to look.' % short])
        b += text(T + 'Got', [BLUE + 'WYN watches your POKéMON spark for a long moment.', BLUE + 'You got the DIAL for CROFT\'s radio!'])
    elif kind == 'potions':
        b += text(T + 'Ask', ['Hand over two SUPER POTIONS for the BATTERY?'])
        b += text(T + 'Want', ['%s: Two SUPER POTIONS and the cell\'s yours. The MART up the road has them.' % short])
        b += text(T + 'No', ['%s: Fair enough. Offer stands.' % short])
    return m, b


def main():
    plumbing()
    radio_script()
    blocks = {}
    m, b = croft_block(); blocks[m] = blocks.get(m, '') + b
    for i, (part, pm, key, name, gfx, target, kind, pitch) in enumerate(PARTS):
        m, b = part_block(i, part, pm, key, name, gfx, target, kind, pitch)
        blocks[m] = blocks.get(m, '') + b
    for m, b in blocks.items():
        gs.put_block(m, b)
    print('pirate set: CROFT +', len(PARTS), 'part holders, radio with', len(BROADCASTS), 'broadcasts')


if __name__ == '__main__':
    main()
