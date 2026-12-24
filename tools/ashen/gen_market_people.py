#!/usr/bin/env python3
"""Ashen Requiem: THE MARKET COMES BACK (round 19; re-runnable; run after gen_market_stalls.py and gen_band.py).

Saltgate's market square stood empty since the ASHFALL. As the story turns, people come back to it in three waves:
  wave 1 (story 10, after Fern's badge): BRYONY the fishwife, OTTO with fruit off the last ferry
  wave 2 (story 23, after the twins' badge): WEN the potter, SALIM with rugs, a shopper
  wave 3 (story 39, after the Requiem): LIESL with flowers, GRAM the toolmaker, two more shoppers
Each person has a line for the time they turn up and a Burn / Seal line after the Requiem. Waves hide with FLAG_TEMP_11 /
12 / 13 (set in ON_TRANSITION from VAR_ASHEN_STORY). Scripts between `@ >>> market` / `@ <<< market`.
"""
import json, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs
import mapedit

text, BLUE = gl.text, gl.BLUE
M = 'SaltgateDocks'
gs.TAG = 'market'
WAVES = [(10, 'FLAG_TEMP_11'), (23, 'FLAG_TEMP_12'), (39, 'FLAG_TEMP_13')]
# key, wave, gfx, target, name, line before the Requiem (None for wave 3), Burn line, Seal line
PEOPLE = [
    ('BRYONY', 0, 'OBJ_EVENT_GFX_WOMAN_3', (30, 26), 'BRYONY',
     'First catch I\'ve sold here in eight years. Mackerel. Nothing glows. I checked them twice with a borrowed counter.',
     'The Covenant buys my fish now and burns the bones at the hearth. Odd, but they pay in coin.',
     'The harbour master says the bay\'s clean down to the seabed. My nets came up full this morning!'),
    ('OTTO', 0, 'OBJ_EVENT_GFX_MAN_2', (37, 26), 'OTTO',
     'Oranges off the morning ferry! Don\'t ask what they cost me. Ask how good they smell.',
     'Fruit still comes in on the ferry. People say it tastes of smoke now. Maybe it\'s the air.',
     'I\'ve planted an orange tree in Gardenshade. FERN says the soil will take it. Ten years and it\'s Saltgate fruit.'),
    ('WEN', 1, 'OBJ_EVENT_GFX_EXPERT_F', (29, 30), 'WEN',
     'Pots from the Kiln\'s clay. BRAM fires them for me in the gym\'s furnace when no one\'s battling.',
     'I make urns now, mostly. For the hearth up north. It\'s honest work.',
     'Planters! Everyone wants planters. The whole city wants something green on the windowsill.'),
    ('SALIM', 1, 'OBJ_EVENT_GFX_GENTLEMAN', (36, 30), 'SALIM',
     'Rugs from the Brineworks looms. The twins\' grandmother still weaves. Feel that. Not a single scorch mark.',
     'Ash-grey wool is the fashion now. I dye nothing. I simply leave it out overnight.',
     'I\'m weaving a rug of the old city map. Every street, every name. For the Lantern Press.'),
    ('SHOPPER1', 1, 'OBJ_EVENT_GFX_WOMAN_1', (35, 28), 'SHOPPER',
     'I came down from Rustline just to walk round a market again. I didn\'t even bring money.',
     'The square\'s busy on hearth days. People come to talk more than to buy.',
     'I bought a planter, a rug AND a fish. I\'ve no idea how I\'ll carry them home.'),
    ('LIESL', 2, 'OBJ_EVENT_GFX_TWIN', (28, 34), 'LIESL',
     None,
     'Ash lilies! They only grow where something burned. Mum says that makes them lucky.',
     'Flowers from Gardenshade! Real ones! FERN let me pick them myself.'),
    ('GRAM', 2, 'OBJ_EVENT_GFX_OLD_MAN', (36, 34), 'GRAM',
     None,
     'Hammers and chisels. The Covenant builds with stone now. Good customers. Strange songs.',
     'Hammers and chisels. Half the Spire district is being rebuilt by hand. I can\'t make them fast enough.'),
    ('SHOPPER2', 2, 'OBJ_EVENT_GFX_FAT_MAN', (33, 35), 'SHOPPER',
     None,
     'Eight years nobody came here. Now look at it. Fire or no fire.',
     'Eight years nobody came here. Now look at it.'),
    ('SHOPPER3', 2, 'OBJ_EVENT_GFX_BOY_1', (31, 21), 'BOY',
     None,
     'Mum said I could have one thing. I want ALL the things.',
     'Mum said I could have one thing. I want ALL the things.'),
]


def place(lid, gfx, xy, script, vendor):
    """fixed spots: vendors stand in front of their stall's counter facing the aisle (under an awning they'd be hidden)"""
    p = 'data/maps/%s/map.json' % M
    j = json.load(open(p))
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
    L = mapedit.Layout(j['layout'])
    j['object_events'].append({'local_id': lid, 'graphics_id': gfx, 'x': xy[0], 'y': xy[1], 'elevation': L.get(*xy)[2],
        'movement_type': 'MOVEMENT_TYPE_FACE_DOWN' if vendor else 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0,
        'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
        'script': script, 'flag': '0'})
    open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def main():
    blk = '%s_OnTransitionMarket::\n' % M
    for story, flag in WAVES:
        blk += '\tsetflag %s\n' % flag
    for i, (story, flag) in enumerate(WAVES):
        blk += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %s_OnTransitionMarketEnd\n\tclearflag %s\n' % (story, M, flag)
    blk += '%s_OnTransitionMarketEnd::\n\treturn\n\n' % M
    for key, wave, gfx, target, name, before, burn, seal in PEOPLE:
        lid = 'LOCALID_MARKET_' + key
        S, T = '%s_EventScript_Market%s' % (M, key.title()), '%s_Text_Market%s' % (M, key.title())
        place(lid, gfx, target, S, 'SHOPPER' not in key)
        gs.set_flag(M, lid, WAVES[wave][1])
        blk += '%s::\n\tlock\n\tfaceplayer\n' % S
        blk += '\tgoto_if_set FLAG_REQUIEM_BURN, %sBurn\n\tgoto_if_set FLAG_REQUIEM_SEAL, %sSeal\n' % (S, S)
        blk += '\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (T + ('Before' if before else 'Seal'))
        blk += '%sBurn::\n\tmsgbox %sBurn, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        blk += '%sSeal::\n\tmsgbox %sSeal, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (S, T)
        if before:
            blk += text(T + 'Before', ['%s: %s' % (name, before)])
        blk += text(T + 'Burn', ['%s: %s' % (name, burn)])
        blk += text(T + 'Seal', ['%s: %s' % (name, seal)])
    gs.add_transition(M, '%s_OnTransitionMarket' % M)
    gs.put_block(M, blk)
    print('market people written')


if __name__ == '__main__':
    main()
