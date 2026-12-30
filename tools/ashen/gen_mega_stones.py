#!/usr/bin/env python3
"""Ashen Requiem: the four Cinderhall Mega Stones lie near their species' homes (Dec 2026; re-runnable; after
tools/ashen/species/gimmick_forms/gen.py, which adds the items).

Each stone is a HALCYON specimen case (item-ball satchel, LOCALID_MEGASTONE_<MAP>, hidden with a FLAG_TEMP once taken):
LAMENTALONITE on HOLLOW ROAD (MOURNAVEN), CHARBROCKITE in HOLLOW WOOD (EMBADGER), TREADNOUGHTITE on the OLD HIGHWAY
(TREADILLO), PHAROPODITE on FLOODGATE ROAD (BEACONCH). Taken = VAR_ASHEN_TOGGLES bit 5-8.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text, BLUE = gl.text, gl.BLUE
gs.TAG = 'megastones'
VAR = 'VAR_ASHEN_TOGGLES'
# bit, map, target cell, temp flag free on that map, item, species, what the case's tag says
STONES = [
    (5, 'HollowRoad', (24, 40), 'FLAG_TEMP_13', 'LAMENTALONITE', 'LAMENTALON', 'OLD QUARTER corvid. Reacts at funerals.'),
    (6, 'HollowWood', (24, 30), 'FLAG_TEMP_13', 'CHARBROCKITE', 'CHARBROCK', 'burn-zone mustelid. Stone runs hot.'),
    (7, 'OldHighway', (52, 15), 'FLAG_TEMP_13', 'TREADNOUGHTITE', 'TREADNOUGHT', 'highway armadillo. Do not stand in front.'),
    (8, 'FloodgateRoad', (30, 4), 'FLAG_TEMP_14', 'PHAROPODITE', 'PHAROPOD', 'canal snail. Keep away from storms.'),
]


def lid(m):
    return 'LOCALID_MEGASTONE_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper()


def bit(b, t=None, f=None):
    s = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n' % (VAR, b)
    if t: s += '\tgoto_if_eq VAR_RESULT, TRUE, %s\n' % t
    if f: s += '\tgoto_if_eq VAR_RESULT, FALSE, %s\n' % f
    return s


def setbit(b):
    return '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitSet\n' % (VAR, b)


def main():
    for b, m, target, flag, item, species, tag in STONES:
        L = lid(m)
        gl.place(m, L, 'OBJ_EVENT_GFX_ITEM_BALL', target, '%s_EventScript_MegaStone' % m)
        gs.set_flag(m, L, flag)
        P, T = '%s_EventScript_MegaStone' % m, '%s_Text_MegaStone' % m
        s = '%s_OnTransitionMegaStone::\n' % m + bit(b, '%s_OnTransitionMegaStoneHide' % m)
        s += '\tclearflag %s\n\treturn\n%s_OnTransitionMegaStoneHide::\n\tsetflag %s\n\treturn\n\n' % (flag, m, flag)
        s += P + '::\n\tlock\n\tmsgbox %s, MSGBOX_DEFAULT\n\tgiveitem ITEM_%s\n' % (T, item)
        s += '\tgoto_if_eq VAR_RESULT, FALSE, %sFull\n' % P
        s += setbit(b) + '\tremoveobject %s\n\tsetflag %s\n\trelease\n\tend\n' % (L, flag)
        s += '%sFull::\n\tcall Common_EventScript_BagIsFull\n\trelease\n\tend\n\n' % P
        s += text(T, [BLUE + 'A HALCYON specimen case, dented and full of ash. The tag reads: "MEGA STONE - %s, %s"' % (species, tag)])
        gs.put_block(m, s)
        gs.add_transition(m, '%s_OnTransitionMegaStone' % m)
        print('%-14s %s at %s' % (m, item, [(o['x'], o['y']) for o in json.load(open('data/maps/%s/map.json' % m))['object_events'] if o.get('local_id') == L]))
    # the four bits in the var's note
    p = 'include/constants/vars.h'; s = open(p).read()
    a = 'bit 4 = OPTION > NAMES Title (text.c)'
    if 'bits 5-8 = the Mega Stones' not in s:
        s = s.replace(a, a + ', bits 5-8 = the Mega Stones taken (gen_mega_stones.py)', 1); open(p, 'w').write(s)


if __name__ == '__main__':
    main()
