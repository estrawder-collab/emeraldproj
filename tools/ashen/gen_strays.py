#!/usr/bin/env python3
"""Ashen Requiem: THE STRAYS, a mid-game side quest (re-runnable; run after the town/route generators, gen_static.py
and gen_letters.py, since it places people the same way and avoids theirs).

The evacuation buses of the ASHFALL took no animals. Eight years on, KENNEL KEEPER BRIGID runs a shelter yard in SALTGATE
DOCKS. She gives you a roll of shelter tags; six pets still wander the roads, each with its old collar tag:
  0 BISCUIT the Lillipup, Withered Walk     1 MOTH the Skitty, Glassfields      2 DUCKY the Psyduck, Floodgate Road
  3 PIP the Eevee, Hollow Wood              4 VOLT the Pikachu, Pylon Walk      5 DUCHESS the Meowth, Spire Road
Talking to one (after Brigid) clips a shelter tag on it and it heads for Saltgate: it leaves the road and shows up in
Brigid's yard. Brigid pays once per stray that came home (Rare Candy x2, Ability Capsule, PP Up x2, Bottle Cap,
EXP. CHARM, Gold Bottle Cap) and with all six gives you PIP (nobody is left at PIP's address), lv 30 with a Soothe Bell.
State is one var, VAR_ASHEN_STRAYS (0x40FB): bits 0-5 found, 8-13 paid, 14 done, 15 started (src/ashen_letters.c
specials AshenStrayTest / Set / Found / NextReward). Route strays hide with FLAG_TEMP_1E, yard strays with
FLAG_TEMP_18-1D, both set in the map's ON_TRANSITION. Scripts sit between `@ >>> strays` / `@ <<< strays`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl

text, BLUE = gl.text, gl.BLUE
TAG = 'strays'
# index, map, name, species, target, tag line, sight line, yard line
STRAYS = [
    (0, 'WitheredWalk', 'BISCUIT', 'LILLIPUP', (30, 15),
     'BISCUIT. If found, the HALE family, 12 Orchard Lane, GARDENSHADE.',
     'A LILLIPUP with a frayed red collar. It wags once, then remembers to be wary.',
     'BISCUIT is asleep on BRIGID\'s boot.'),
    (1, 'Glassfields', 'MOTH', 'SKITTY', (20, 40),
     'MOTH. Indoor cat! If found, the VANCE family, Kiln Row 3.',
     'A SKITTY, grey with dust, licking glass grit out of its paws.',
     'MOTH has claimed the warmest stone in the yard and will not discuss it.'),
    (2, 'FloodgateRoad', 'DUCKY', 'PSYDUCK', (50, 10),
     'DUCKY. Gets headaches in storms. The ORTIZ family, Sluice Cottages.',
     'A PSYDUCK holding its head and staring at the canal. Its collar has a little bell.',
     'DUCKY is staring at the sea now instead of the canal. It seems happier.'),
    (3, 'HollowWood', 'PIP', 'EEVEE', (20, 30),
     'PIP. If found, the KESTREL family, house 4, OLD CINDERHALL.',
     'An EEVEE, thin, its tail matted with ash. It looks at you like it has been waiting for someone.',
     'PIP watches the gate. Every time it opens, PIP stands up.'),
    (4, 'PylonWalk', 'VOLT', 'PIKACHU', (30, 15),
     'VOLT. Do NOT let him chew cables. The DRAYTON family, Pylon Cottages.',
     'A PIKACHU gnawing on a loose cable end. Sparks. It looks pleased with itself.',
     'VOLT has found the yard\'s one light bulb. BRIGID has given up.'),
    (5, 'SpireRoad', 'DUCHESS', 'MEOWTH', (30, 30),
     'DUCHESS. Reward offered. Return to M. THANE, the HALCYON SPIRE.',
     'A MEOWTH with a jewelled collar, gone scruffy. It acts like the forest owes it rent.',
     'DUCHESS sits apart from the others. She was somebody\'s, once, up in the Spire.'),
]
REWARDS = ['ITEM_RARE_CANDY, 2', 'ITEM_ABILITY_CAPSULE', 'ITEM_PP_UP, 2', 'ITEM_BOTTLE_CAP', 'ITEM_EXP_CHARM',
           'ITEM_GOLD_BOTTLE_CAP']
WHERE = ['on the WITHERED WALK', 'out in the GLASSFIELDS', 'along FLOODGATE ROAD', 'in HOLLOW WOOD', 'on PYLON WALK',
         'on SPIRE ROAD']
HOME = 'SaltgateDocks'
BRIGID = ('KENNEL KEEPER BRIGID', 'OBJ_EVENT_GFX_OLD_WOMAN', (14, 26))


def lid_of(m): return 'LOCALID_STRAY_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def put_block(m, blk):
    p = 'data/maps/%s/scripts.inc' % m
    s = open(p).read()
    s = re.sub(r'\n*@ >>> %s[^\n]*\n.*?@ <<< %s\n' % (TAG, TAG), '\n', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n\n@ >>> %s (tools/ashen/gen_strays.py)\n' % TAG + blk + '@ <<< %s\n' % TAG)


def add_transition(m, label):
    """makes sure the map runs `label` on transition (adds the header entry, or a call into an existing script)"""
    p = 'data/maps/%s/scripts.inc' % m
    s = open(p).read()
    hdr = re.search(r'%s_MapScripts::\n(.*?)\t\.byte 0' % m, s, flags=re.S)
    assert hdr, m
    tr = re.search(r'map_script MAP_SCRIPT_ON_TRANSITION, (\w+)', hdr.group(1))
    if tr and tr.group(1) != label:
        own = tr.group(1)
        if '\tcall %s\n' % label not in s:
            colon = '::' if '%s::\n' % own in s else ':'
            s = s.replace('%s%s\n' % (own, colon), '%s%s\n\tcall %s\n' % (own, colon, label), 1)
    elif not tr:
        s = s.replace('%s_MapScripts::\n' % m, '%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s\n' % (m, label), 1)
    open(p, 'w').write(s)


def set_flag(m, lid, flag):
    j = json.load(open('data/maps/%s/map.json' % m))
    for o in j['object_events']:
        if o.get('local_id') == lid: o['flag'] = flag
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    cr._maps[m] = j


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenStrayTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    # ---- the strays on the roads
    for i, m, name, sp, target, tag, sight, yard in STRAYS:
        S, T, lid = '%s_EventScript_Stray' % m, '%s_Text_Stray' % m, lid_of(m)
        gl.place(m, lid, 'OBJ_EVENT_GFX_SPECIES(%s)' % sp, target, S)
        set_flag(m, lid, 'FLAG_TEMP_1E')
        add_transition(m, '%s_OnTransitionStray' % m)
        blk = '%s_OnTransitionStray::\n' % m + bit_test(i, if_false='%s_OnTransitionStrayEnd' % m) + \
              '\tsetflag FLAG_TEMP_1E\n%s_OnTransitionStrayEnd::\n\treturn\n\n' % m
        blk += '''%(S)s::
	lock
	faceplayer
	playmoncry SPECIES_%(sp)s, CRY_MODE_NORMAL
	msgbox %(T)sSight, MSGBOX_DEFAULT
	waitmoncry
	msgbox %(T)sTag, MSGBOX_DEFAULT
''' % {'S': S, 'T': T, 'sp': sp}
        blk += bit_test(15, if_false='%sNoTags' % S)
        blk += '''	msgbox %(T)sClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject %(lid)s
	msgbox %(T)sGone, MSGBOX_DEFAULT
	release
	end

%(S)sNoTags::
	msgbox %(T)sNoTags, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Sight', [BLUE + sight])
        blk += text(T + 'Tag', [BLUE + 'There\'s a tag on its collar: "%s"' % tag])
        blk += text(T + 'Clip', [BLUE + 'You clip one of BRIGID\'s shelter tags beside the old one. SALTGATE DOCKS, KENNEL YARD.'])
        blk += text(T + 'Gone', [BLUE + '%s sniffs the tag, looks at you, and sets off down the road toward SALTGATE.' % name])
        blk += text(T + 'NoTags', [BLUE + 'It backs away when you reach for it. Whoever finds it a home will need a way to get it there.'])
        put_block(m, blk)
    # ---- Brigid and the yard in Saltgate
    m = HOME
    name, gfx, target = BRIGID
    S, T = '%s_EventScript_Brigid' % m, '%s_Text_Brigid' % m
    gl.place(m, 'LOCALID_STRAY_BRIGID', gfx, target, S)
    bx, by = [(o['x'], o['y']) for o in cr.map_json(m)['object_events'] if o.get('local_id') == 'LOCALID_STRAY_BRIGID'][0]
    yard_ids = []
    for i, mm, sname, sp, *_r in STRAYS:
        lid = 'LOCALID_STRAY_HOME_%d' % i
        gl.place(m, lid, 'OBJ_EVENT_GFX_SPECIES(%s)' % sp, (bx + (i % 3) * 3 - 3, by + 3 + (i // 3) * 3),
                 '%s_EventScript_StrayHome%d' % (m, i))
        set_flag(m, lid, 'FLAG_TEMP_%X' % (0x18 + i))
        yard_ids.append(lid)
    add_transition(m, '%s_OnTransitionStrays' % m)
    blk = '%s_OnTransitionStrays::\n' % m
    for i in range(6):
        blk += bit_test(i, if_false='%s_OnTransitionStrayHide%d' % (m, i))
        if i == 3: blk += bit_test(14, if_true='%s_OnTransitionStrayHide%d' % (m, i))
        blk += '\tgoto %s_OnTransitionStrayNext%d\n%s_OnTransitionStrayHide%d:\n\tsetflag FLAG_TEMP_%X\n%s_OnTransitionStrayNext%d:\n' % (
            m, i, m, i, 0x18 + i, m, i)
    blk += '\treturn\n\n'
    for i, mm, sname, sp, target, tag, sight, yard in STRAYS:
        blk += '''%(m)s_EventScript_StrayHome%(i)d::
	lock
	playmoncry SPECIES_%(sp)s, CRY_MODE_NORMAL
	msgbox %(m)s_Text_StrayHome%(i)d, MSGBOX_DEFAULT
	waitmoncry
	release
	end

''' % {'m': m, 'i': i, 'sp': sp}
        blk += text('%s_Text_StrayHome%d' % (m, i), [BLUE + yard])
    blk += '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(15, if_false='%sIntro' % S) + bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenStrayNextReward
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
	givemon SPECIES_EEVEE, 30, ITEM_SOOTHE_BELL
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenStraySet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotPip
	waitmessage
	waitfanfare
	removeobject LOCALID_STRAY_HOME_3
	setflag FLAG_TEMP_1B
	msgbox %(T)sPipBye, MSGBOX_DEFAULT
	release
	end

%(S)sNoRoom::
	msgbox %(T)sNoRoom, MSGBOX_DEFAULT
	release
	end

%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStraySet
	playfanfare MUS_OBTAIN_ITEM
	msgbox %(T)sGotTags, MSGBOX_DEFAULT
	waitfanfare
	msgbox %(T)sGo, MSGBOX_DEFAULT
	release
	end

%(S)sCount::
	goto_if_eq VAR_0x8005, 6, %(S)sFinal
	special AshenStrayFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox %(T)sCount, MSGBOX_DEFAULT
''' % {'S': S, 'T': T}
    for k in range(6): blk += '\tgoto_if_eq VAR_0x8005, %d, %sHint%d\n' % (k, S, k)
    blk += '\trelease\n\tend\n\n'
    for k in range(6):
        blk += '%sHint%d::\n\tmsgbox %sHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, k, T, k)
    blk += '%(S)sDone::\n\tmsgbox %(T)sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % {'S': S, 'T': T}
    blk += text(T + 'Intro', ['BRIGID: The night of the ASHFALL the buses came for the people. Not the animals. "No room," they said.',
                              'Families tied their POKéMON to the fences with notes. Address, name, "back soon."',
                              'Nobody came back soon. Eight years I\'ve been taking in whoever walks into SALTGATE.',
                              'Six of them are still out there. I know their names from the posters. My legs won\'t do the roads any more.',
                              'You\'re heading into the burn zone anyway. Take some of my tags.'])
    blk += text(T + 'GotTags', [BLUE + 'You got a roll of shelter tags.'])
    blk += text(T + 'Go', ['BRIGID: Clip a tag on, and they\'ll find their way here. Animals know the sea smell.',
                           'Come and see me when one turns up. I\'ve got things put by to say thank you.'])
    for i, mm, sname, sp, *_r in STRAYS:
        line = {0: 'BRIGID: BISCUIT! The HALE girl drew pictures of him on every poster. He walked in this morning, bold as brass.',
                1: 'BRIGID: MOTH came in with glass in her paws. Indoor cat, the tag says. Not any more, love.',
                2: 'BRIGID: DUCKY! Hasn\'t stopped holding his head since he got here, but he ate two bowls.',
                3: 'BRIGID: PIP came in. KESTREL... OLD CINDERHALL. I checked the lists. There\'s nobody left at that address.',
                4: 'BRIGID: VOLT walked in sparking and chewed through my kettle lead. He\'s perfect.',
                5: 'BRIGID: DUCHESS. M. THANE, the Spire. THE Thane. Well. A cat\'s a cat, whoever fed it.'}[i]
        blk += text(T + 'Thank%d' % i, [line])
    blk += text(T + 'Count', ['BRIGID: {STR_VAR_1} of the six are home in the yard.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['BRIGID: Still missing: %s, the %s, last seen %s.' % (STRAYS[k][2], STRAYS[k][3], WHERE[k])])
    blk += text(T + 'Final', ['BRIGID: That\'s all six. All of them home, or as near home as there is.',
                              'PIP won\'t settle. Sits by the gate and waits. There\'s nobody coming for that one.',
                              'But PIP keeps looking at you. I think PIP has decided.'])
    blk += text(T + 'GotPip', [BLUE + 'PIP the EEVEE joined you!'])
    blk += text(T + 'PipBye', ['BRIGID: Look after each other. That\'s all any of us can do now.'])
    blk += text(T + 'NoRoom', ['BRIGID: You haven\'t got room for PIP. Make some, and come back. PIP will wait. PIP\'s good at waiting.'])
    blk += text(T + 'Done', ['BRIGID: Five in the yard and one on the road with you. Not bad for an old woman and a roll of tags.'])
    put_block(m, blk)
    print('the strays written')


if __name__ == '__main__':
    main()
