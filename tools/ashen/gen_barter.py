#!/usr/bin/env python3
"""Ashen Requiem: THE LONG TRADE, a mid-game barter chain (re-runnable; run after the other people placers, gen_toys and
gen_townsfolk2 included). Seven people along the road ring, each with one thing they can't get since the ASHFALL and one thing
they can spare. Start in Saltgate; each trade hands you what the next town needs:
  0 SALTGATE    OYSTERMAN CULL                -> PEARL        (his last oyster bed survived)
  1 RUSTLINE    SCRAPPER NIX     PEARL        -> METAL COAT   (plating cut from a depot car)
  2 THE KILN    APPRENTICE TEG   METAL COAT   -> CHARCOAL     (from the night furnace)
  3 LANTERNROW  INKMAKER SOREL   CHARCOAL     -> SILK SCARF   (the Press's old typesetting cloth)
  4 BRINEWORKS  NETMENDER IDA    SILK SCARF   -> MYSTIC WATER (a flask from the one clean spring)
  5 OLD QUARTER APOTHECARY VANCE MYSTIC WATER -> MIRACLE SEED (kept dry in a reliquary since the fire)
  6 GARDENSHADE OLD MAREN        MIRACLE SEED -> she plants it; ABILITY PATCH + BIG NUGGET, and from then on a single
                                                 green sprout in her bed (her line changes)
Any copy of the wanted item works (removeitem). State: VAR_ASHEN_BARTER (0x40BB) = the next trade (0-7).
Scripts sit between `@ >>> barter` / `@ <<< barter`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text = gl.text
TAG = 'barter'
gs.TAG = TAG
VAR = 'VAR_ASHEN_BARTER'
# step, map, key, display name, gfx, target, wants, gives, pitch (before), thanks (after the trade), done line
CHAIN = [
    (0, 'SaltgateDocks', 'CULL', 'OYSTERMAN CULL', 'OBJ_EVENT_GFX_FISHERMAN', (6, 36), None, 'ITEM_PEARL',
     ['CULL: One oyster bed survived the ash, out past the breakwater. One.',
      'This PEARL came out of it this morning. I can\'t eat a pearl. You take it. Somebody up the line will want it.'],
     None, 'CULL: Still one bed. Still one pearl a week. It\'s enough to keep going out.'),
    (1, 'Rustline', 'NIX', 'SCRAPPER NIX', 'OBJ_EVENT_GFX_MAN_4', (34, 18), 'ITEM_PEARL', 'ITEM_METAL_COAT',
     ['NIX: Everything in this yard is rust. I\'d trade a whole car for one thing that shines.',
      'A PEARL? You\'re joking. For my girl\'s birthday? Take this METAL COAT. I cut it off a depot car, it\'s the best plate left.'],
     ['NIX: Look at that. Eight years and the sea still makes something pretty.'],
     'NIX: She wears it on a string. Says it\'s the only clean thing in RUSTLINE. She\'s right.'),
    (2, 'TheKiln', 'TEG', 'APPRENTICE TEG', 'OBJ_EVENT_GFX_BOY_1', (24, 14), 'ITEM_METAL_COAT', 'ITEM_CHARCOAL',
     ['TEG: BRAM won\'t let me work the anvil till I make my own tongs. I need good plate. There\'s none.',
      'A METAL COAT! That\'ll make three pairs. Here, CHARCOAL from the night furnace. Burns hotter than anything.'],
     ['TEG: BRAM\'s going to pretend he\'s not impressed. I can tell already.'],
     'TEG: First tongs: bent. Second: bent. Third: BRAM used them himself. That counts.'),
    (3, 'Lanternrow', 'SOREL', 'INKMAKER SOREL', 'OBJ_EVENT_GFX_WOMAN_3', (14, 13), 'ITEM_CHARCOAL', 'ITEM_SILK_SCARF',
     ['SOREL: The PRESS runs on my ink and my ink runs on soot. Good soot. Not ash. Ash makes grey ink.',
      'CHARCOAL? From the KILN? That\'s black for a month of editions. Take this SILK SCARF, it\'s the old typesetting cloth.'],
     ['SOREL: Tomorrow\'s front page will be the blackest thing in CINDERHALL.'],
     'SOREL: Read the PRESS lately? You can read it from across the street now. My ink.'),
    (4, 'Brineworks', 'IDA', 'NETMENDER IDA', 'OBJ_EVENT_GFX_OLD_WOMAN', (8, 34), 'ITEM_SILK_SCARF', 'ITEM_MYSTIC_WATER',
     ['IDA: Nets rot in this water. Twine rots. I need something that won\'t, to mend the fine mesh.',
      'Silk! Real silk. That\'ll mend the whole harbour. Here, MYSTIC WATER. From the one spring the pipes never reached.'],
     ['IDA: Tell nobody where the spring is. Not even WREN. Especially not WREN.'],
     'IDA: The fine nets are catching again. Small fish. Clean ones. The children count them.'),
    (5, 'OldQuarter', 'VANCE', 'APOTHECARY VANCE', 'OBJ_EVENT_GFX_OLD_MAN', (20, 26), 'ITEM_MYSTIC_WATER', 'ITEM_MIRACLE_SEED',
     ['VANCE: My tinctures need clean water. Everything here tastes of the CORE, even the rain.',
      'Spring water? Bless you. Then this should go back into the ground: a MIRACLE SEED. I kept it dry in a reliquary since the ASHFALL.'],
     ['VANCE: A seed is a prayer you can hold. Someone should finally answer it.'],
     'VANCE: The tinctures are working. Coughs in the OLD QUARTER are down. Clean water does more than prayer.'),
    (6, 'Gardenshade', 'MAREN', 'OLD MAREN', 'OBJ_EVENT_GFX_OLD_WOMAN', (12, 20), 'ITEM_MIRACLE_SEED', None,
     ['MAREN: Nothing I plant comes up. FERN says the soil is getting better. I say show me.',
      'Is that... a MIRACLE SEED? Where did you... No. Don\'t tell me. Give it here before I cry on it.'],
     ['MAREN: I\'ll plant it in my mother\'s bed. Come back and look at it some day.'],
     'MAREN: Look. LOOK. Green. One green thing in GARDENSHADE, and it\'s mine. Well. It\'s ours.'),
]
WHERE = ['in SALTGATE', 'in RUSTLINE', 'in THE KILN', 'in LANTERNROW', 'in the BRINEWORKS', 'in the OLD QUARTER', 'in GARDENSHADE']


def plumbing():
    p = 'include/constants/vars.h'; s = open(p).read()
    s = re.sub(r'#define VAR_UNUSED_0x40BB\s+0x40BB // Unused Var',
               '#define VAR_ASHEN_BARTER                                 0x40BB // Ashen Requiem: THE LONG TRADE (next trade 0-7)', s)
    assert VAR in s; open(p, 'w').write(s)


def main():
    plumbing()
    blocks = {}
    for i, m, key, name, gfx, target, wants, gives, pitch, thanks, done in CHAIN:
        lid = 'LOCALID_BARTER_%s' % key
        S, T = '%s_EventScript_Barter%s' % (m, key.title()), '%s_Text_Barter%s' % (m, key.title())
        gl.place(m, lid, gfx, target, S)
        b = '%s::\n\tlock\n\tfaceplayer\n' % S
        b += '\tgoto_if_gt %s, %d, %sDone\n' % (VAR, i, S)
        b += '\tgoto_if_lt %s, %d, %sWaiting\n' % (VAR, i, S)
        if wants:
            b += '\tcheckitem %s\n\tgoto_if_eq VAR_RESULT, FALSE, %sWant\n' % (wants, S)
            b += '\tmsgbox %sPitch, MSGBOX_DEFAULT\n\tremoveitem %s\n' % (T, wants)
        else:
            b += '\tmsgbox %sPitch, MSGBOX_DEFAULT\n' % T
        if gives:
            b += '\tgiveitem %s\n\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n' % (gives, S)
        else:
            b += '\tgiveitem ITEM_ABILITY_PATCH\n\tgiveitem ITEM_BIG_NUGGET\n'
        b += '\tsetvar %s, %d\n' % (VAR, i + 1)
        if thanks: b += '\tmsgbox %sThanks, MSGBOX_DEFAULT\n' % T
        b += '\trelease\n\tend\n\n'
        b += '%sDone::\n\tmsgbox %sDone, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        b += '%sWaiting::\n\tmsgbox %sWaiting, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        if wants:
            b += '%sWant::\n\tmsgbox %sWant, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        if gives:
            b += '%sFull::\n\tsetvar %s, %d\n\tmsgbox %sFull, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, VAR, i, T)
        b += text(T + 'Pitch', pitch)
        if thanks: b += text(T + 'Thanks', thanks)
        b += text(T + 'Done', [done])
        short = name.split(' ', 1)[1]
        b += text(T + 'Waiting', ['%s: Trade? I don\'t need much. But what I need, nobody %s has had since the ASHFALL.' % (short, WHERE[i])])
        if wants:
            nice = {'ITEM_PEARL': 'a PEARL', 'ITEM_METAL_COAT': 'a METAL COAT', 'ITEM_CHARCOAL': 'CHARCOAL',
                    'ITEM_SILK_SCARF': 'a SILK SCARF', 'ITEM_MYSTIC_WATER': 'MYSTIC WATER', 'ITEM_MIRACLE_SEED': 'a MIRACLE SEED'}[wants]
            b += text(T + 'Want', ['%s: What I need is %s. Bring me one and I\'ll make it worth your while.' % (short, nice)])
        if gives:
            b += text(T + 'Full', ['%s: Your bag\'s full. Make room and come back.' % short])
        blocks[m] = blocks.get(m, '') + b
    for m, b in blocks.items():
        gs.put_block(m, b)
    print('long trade:', len(CHAIN), 'people')


if __name__ == '__main__':
    main()
