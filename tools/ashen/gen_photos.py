#!/usr/bin/env python3
"""Ashen Requiem: BEFORE, a mid-game side quest (re-runnable; run after gen_static / gen_letters / gen_strays / gen_jobs,
since it places people the same way and avoids theirs).

PHOTOGRAPHER INES ran the LANTERN PRESS photo desk before the ASHFALL. The week before, she shot "CINDERHALL, A YEAR IN
PICTURES" for the Press; the prints went out with the evacuation buses in a courier's satchels and never came back. Six
satchels still lie where the buses dumped their loads (the satchel sprite is the item-ball one):
  0 OLD RAIL BRIDGE  the morning commuter on the high line     1 GARDENSHADE  the Bloom Fair in the flower fields
  2 THE KILN         foundry crews on the roof at sunset       3 OLD HIGHWAY  Friday traffic on the north road
  4 BRINEWORKS       children diving off the sea wall          5 SKYWAY       the cable cars strung with lanterns
Reading a satchel takes the print (any time; INES just tells you what they are). INES (Lanternrow, by the Press) pays once
per print (Nugget, PP Up x2, Rare Candy x3, Ability Capsule, Big Nugget, Bottle Cap) and with all six hangs the exhibit
BEFORE and gives you her SMEARGLE (lv 30, "it wants to paint the new city").
State: VAR_ASHEN_PHOTOS (0x40FD): bits 0-5 prints found, 8-13 paid, 14 done (src/ashen_letters.c specials AshenPhotoTest /
Set / Found / NextReward). Satchels hide with FLAG_TEMP_1F, set in the map's ON_TRANSITION once that print is found.
Scripts sit between `@ >>> photos` / `@ <<< photos`.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
TAG = 'photos'
gs.TAG = TAG
# index, map, target cell, what the print shows, caption
PHOTOS = [
    (0, 'OldRailBridge', (8, 48), 'The 06:10 commuter crossing the high line, every window lit, steam hanging over the canal.',
     'MORNING SHIFT, THE HIGH LINE'),
    (1, 'Gardenshade', (6, 18), 'The fields behind the gym in full bloom, a striped tent, children with flower crowns.',
     'THE BLOOM FAIR, GARDENSHADE'),
    (2, 'TheKiln', (24, 18), 'Foundry crews sitting on a roof at sunset, sharing one flask, faces black with soot and grinning.',
     'KILN ROW, END OF SHIFT'),
    (3, 'OldHighway', (76, 14), 'Four lanes of Friday traffic heading north. A school bus with a banner: SUMMER CAMP!',
     'THE NORTH ROAD, FRIDAY'),
    (4, 'Brineworks', (34, 38), 'Children diving off the sea wall into water so clear you can see their shadows on the sand.',
     'SUMMER, THE BRINEWORKS'),
    (5, 'Skyway', (34, 20), 'The cable cars strung with paper lanterns over the ravine, fireworks behind the pylons.',
     'NEW YEAR\'S EVE, THE SKYWAY'),
]
REWARDS = ['ITEM_NUGGET', 'ITEM_PP_UP, 2', 'ITEM_RARE_CANDY, 3', 'ITEM_ABILITY_CAPSULE', 'ITEM_BIG_NUGGET', 'ITEM_BOTTLE_CAP']
WHERE = ['on the OLD RAIL BRIDGE', 'in GARDENSHADE', 'in THE KILN', 'on the OLD HIGHWAY', 'in the BRINEWORKS', 'on the SKYWAY']
HOME = 'Lanternrow'
INES = ('OBJ_EVENT_GFX_WOMAN_2', (6, 13))
VAR = 'VAR_ASHEN_PHOTOS'

C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: BEFORE (tools/ashen/gen_photos.py). VAR_ASHEN_PHOTOS: bits 0-5 prints found, 8-13 paid for, 14 done.
#define ASHEN_PHOTO_COUNT 6

static u32 CountPhotos(u32 v, u32 shift)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_PHOTO_COUNT; i++)
        n += (v >> (i + shift)) & 1;
    return n;
}

// VAR_0x8004 = bit -> VAR_RESULT = TRUE if set
void AshenPhotoTest(void)
{
    gSpecialVar_Result = (VarGet(VAR_ASHEN_PHOTOS) >> gSpecialVar_0x8004) & 1;
}

// VAR_0x8004 = bit -> sets it
void AshenPhotoSet(void)
{
    VarSet(VAR_ASHEN_PHOTOS, VarGet(VAR_ASHEN_PHOTOS) | (1 << gSpecialVar_0x8004));
}

// VAR_RESULT = prints found, VAR_0x8005 = the first one still out (ASHEN_PHOTO_COUNT if none)
void AshenPhotoFound(void)
{
    u32 i, v = VarGet(VAR_ASHEN_PHOTOS);
    gSpecialVar_Result = CountPhotos(v, 0);
    for (i = 0; i < ASHEN_PHOTO_COUNT && ((v >> i) & 1); i++)
        ;
    gSpecialVar_0x8005 = i;
}

// VAR_RESULT = the first print found but not paid for (marked paid now), ASHEN_PHOTO_COUNT if none;
// VAR_0x8005 = how many are paid for after this
void AshenPhotoNextReward(void)
{
    u32 i, v = VarGet(VAR_ASHEN_PHOTOS);
    for (i = 0; i < ASHEN_PHOTO_COUNT; i++)
    {
        if (((v >> i) & 1) && !((v >> (i + 8)) & 1))
        {
            v |= 1 << (i + 8);
            VarSet(VAR_ASHEN_PHOTOS, v);
            break;
        }
    }
    gSpecialVar_Result = i;
    gSpecialVar_0x8005 = CountPhotos(v, 8);
}
'''


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_UNUSED_0x40FD\s+0x40FD // Unused Var',
               '#define VAR_ASHEN_PHOTOS                                 0x40FD // Ashen Requiem: BEFORE (prints 0-5, paid 8-13, done 14)', s)
    assert 'VAR_ASHEN_PHOTOS' in s; open(p, 'w').write(s)
    p = 'src/ashen_letters.c'; s = open(p).read()
    s = re.sub(r'\n// -+\n// Ashen Requiem: BEFORE .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + C)
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenPhotoTest' not in s:
        s = s.replace('\tdef_special AshenStrayNextReward\n', '\tdef_special AshenStrayNextReward\n' + ''.join(
            '\tdef_special AshenPhoto%s\n' % n for n in ('Test', 'Set', 'Found', 'NextReward')), 1)
        assert 'AshenPhotoTest' in s
    open(p, 'w').write(s)


def bit_test(bit, if_true=None, if_false=None):
    s = '\tsetvar VAR_0x8004, %d\n\tspecial AshenPhotoTest\n' % bit
    if if_true: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % if_true
    if if_false: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % if_false
    return s


def main():
    plumbing()
    for i, m, target, shows, caption in PHOTOS:
        S, T, lid = '%s_EventScript_Photo' % m, '%s_Text_Photo' % m, 'LOCALID_PHOTO_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()
        gl.place(m, lid, 'OBJ_EVENT_GFX_ITEM_BALL', target, S)
        gs.set_flag(m, lid, 'FLAG_TEMP_1F')
        gs.add_transition(m, '%s_OnTransitionPhoto' % m)
        blk = '%s_OnTransitionPhoto::\n' % m + bit_test(i, if_false='%s_OnTransitionPhotoEnd' % m) + \
              '\tsetflag FLAG_TEMP_1F\n%s_OnTransitionPhotoEnd::\n\treturn\n\n' % m
        blk += '''%(S)s::
	lock
	msgbox %(T)sOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox %(T)sShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, %(i)d
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject %(lid)s
	msgbox %(T)sTaken, MSGBOX_DEFAULT
	release
	end

''' % {'S': S, 'T': T, 'i': i, 'lid': lid}
        blk += text(T + 'Open', [BLUE + 'A courier\'s satchel, split at the seams. LANTERN PRESS is stamped on the flap. Inside, one photograph, sealed in a sleeve.'])
        blk += text(T + 'Shows', [BLUE + shows, BLUE + 'On the back, in pencil: "%s. INES, for the PRESS."' % caption])
        blk += text(T + 'Taken', [BLUE + 'You put the print away carefully.'])
        gs.put_block(m, blk)
    # ---- INES in Lanternrow
    m = HOME
    gfx, target = INES
    S, T = '%s_EventScript_Ines' % m, '%s_Text_Ines' % m
    gl.place(m, 'LOCALID_PHOTO_INES', gfx, target, S)
    blk = '''%(S)s::
	lock
	faceplayer
''' % {'S': S}
    blk += bit_test(14, if_true='%sDone' % S)
    blk += '''%(S)sLoop::
	special AshenPhotoNextReward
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
	givemon SPECIES_SMEARGLE, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, %(S)sNoRoom
	setvar VAR_0x8004, 14
	special AshenPhotoSet
	playfanfare MUS_OBTAIN_ITEM
	message %(T)sGotSmeargle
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
	special AshenPhotoFound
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
    blk += text(T + 'Intro', ['INES: I ran the PRESS photo desk. Before.',
                              'The week of the ASHFALL I printed a whole year of CINDERHALL for a special edition. Weddings, markets, the fair, the trains.',
                              'The prints went out on the evacuation buses in courier satchels. The buses dumped their loads to fit more people.',
                              'I don\'t blame them. But the satchels are still out there somewhere, in the burn zone.',
                              'If you find one, bring me the print. I want people to remember the city had a face.'])
    thanks = ['INES: The high line, six in the morning. My husband\'s on that train, fourth window. He always waved.',
              'INES: The Bloom Fair! FERN judged the roses that year. She gave everyone first prize.',
              'INES: KILN ROW. Look at them laughing. BRAM\'s the tall one with the flask. He\'ll deny it.',
              'INES: The north road on a Friday. That bus was full of kids going to camp. They got back on Sunday. They were lucky.',
              'INES: The sea wall. You could see the bottom then. The twins are in this one, I think. Somewhere in the splash.',
              'INES: New Year on the SKYWAY. Everyone said it was going to be a good year.']
    for i in range(6): blk += text(T + 'Thank%d' % i, [thanks[i], 'INES: Thank you. Take this. It\'s not much against what this is worth to me.'])
    blk += text(T + 'Count', ['INES: {STR_VAR_1} of the six prints are back on my desk.'])
    for k in range(6):
        blk += text(T + 'Hint%d' % k, ['INES: One of the buses went %s. There may be a satchel there.' % WHERE[k]])
    blk += text(T + 'Final', ['INES: That\'s all six. I\'m going to hang them in the PRESS window. One word above them: BEFORE.',
                              'So people walking past remember what we\'re building back to.',
                              'My SMEARGLE kept my darkroom company for twenty years. It wants to paint the new city. I think it should go with you.'])
    blk += text(T + 'GotSmeargle', [BLUE + 'INES\'s SMEARGLE joined you!'])
    blk += text(T + 'Bye', ['INES: Show it everything. Even the ugly parts. Especially those.'])
    blk += text(T + 'NoRoom', ['INES: You\'ve no room for my SMEARGLE. Make some, and come back.'])
    blk += text(T + 'Done', ['INES: People stop at the window every day. Some of them cry. Most of them point and say, "That was my street."'])
    gs.put_block(m, blk)
    print('before (photos) written')


if __name__ == '__main__':
    main()
