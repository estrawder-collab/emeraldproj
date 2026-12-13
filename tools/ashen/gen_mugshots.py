#!/usr/bin/env python3
"""Ashen Requiem: VS screens (the slide-in mugshot before big battles) for the whole story cast (re-runnable).

Vanilla gives the mugshot only to the Elite Four and the Champion, on purple / green / pink / blue / yellow bands. Here:
- the five band palettes become ASH (was purple), VERDIGRIS (green), FROST (pink), STORM (blue), BRONZE (yellow), and two
  more are added: EMBER and TEAL (MUGSHOT_COLOR_EMBER / _TEAL in include/battle_transition.h; mugshotColor is 3 bits, so
  7 is the last one). The player's band (brendan_bg / may_bg) is charcoal / ember.
- every trainer named below gets a `Mugshot:` line in src/data/trainers.party (rematches too, they share the name), so the
  ten leaders, Corin, Calloway, Maelis and Wren slide in like the Elites. Trainer generators rewrite their blocks: re-run
  this after them (and gen_npc_portraits.py).
Band palettes: entry 0 and 1-4 are the frame and greys, 5-9 the band from dark to light, 10-15 are overwritten by the
player's band colours at run time.
"""
import re

T = 'graphics/battle_transitions/'
HEAD = [(40, 28, 26), (92, 86, 82), (124, 118, 112), (160, 152, 144), (196, 188, 178)]
BANDS = {
    'purple': [(46, 42, 44), (62, 56, 58), (80, 72, 74), (100, 92, 92), (124, 116, 114)],     # ASH
    'green': [(30, 64, 54), (40, 84, 70), (54, 104, 86), (72, 126, 104), (96, 150, 124)],     # VERDIGRIS
    'pink': [(96, 128, 150), (120, 152, 172), (146, 176, 194), (172, 200, 214), (204, 226, 236)],  # FROST
    'blue': [(28, 32, 58), (38, 44, 76), (50, 58, 96), (66, 76, 118), (86, 98, 142)],         # STORM
    'yellow': [(104, 70, 28), (132, 92, 36), (162, 118, 48), (194, 148, 64), (224, 182, 90)],  # BRONZE
    'ember': [(96, 28, 16), (132, 42, 20), (172, 60, 26), (212, 86, 34), (244, 124, 50)],     # EMBER
    'teal': [(16, 58, 62), (22, 78, 82), (30, 100, 102), (44, 124, 124), (66, 150, 146)],     # TEAL
}
PLAYER = {'brendan': [(52, 46, 44), (70, 62, 58), (90, 80, 74), (112, 100, 92), (136, 122, 112), (230, 222, 210)],
          'may': [(120, 46, 26), (150, 60, 32), (178, 78, 40), (206, 100, 52), (232, 128, 70), (250, 236, 220)]}
CAST = {'DEX': 'Blue', 'NADIA': 'Ember', 'FERN': 'Green', 'BRAM': 'Ember', 'VESPER': 'Teal', 'JUNO & TAL': 'Yellow',
        'OSRIC': 'Purple', 'SKYE': 'Blue', 'MARA': 'Teal', 'ILSE': 'Blue', 'CORIN': 'Purple', 'CALLOWAY': 'Teal',
        'MAELIS': 'Ember', 'WREN': 'Ember',
        'SABLE': 'Purple', 'MOIRA': 'Green', 'VERA': 'Pink', 'VARRICK': 'Blue', 'AUREL': 'Yellow'}


def jasc(path, cols):
    cols = list(cols) + [(0, 0, 0)] * (16 - len(cols))
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))


def palettes():
    for name, band in BANDS.items():
        jasc(T + name + '_bg.pal', HEAD + band)
    for name, cols in PLAYER.items():
        jasc(T + name + '_bg.pal', cols)


def code():
    h = 'include/battle_transition.h'
    s = open(h).read()
    if 'MUGSHOT_COLOR_EMBER' not in s:
        s = s.replace('    MUGSHOT_COLOR_YELLOW,\n    MUGSHOT_COLOR_COUNT', '    MUGSHOT_COLOR_YELLOW,\n'
                      '    MUGSHOT_COLOR_EMBER, // Ashen Requiem (tools/ashen/gen_mugshots.py); mugshotColor is 3 bits\n'
                      '    MUGSHOT_COLOR_TEAL,\n    MUGSHOT_COLOR_COUNT')
        open(h, 'w').write(s)
    c = 'src/battle_transition.c'
    s = open(c).read()
    if 'sMugshotPal_Ember' not in s:
        s = s.replace('static const u16 sMugshotPal_Yellow[] = INCGFX_U16("graphics/battle_transitions/yellow_bg.pal", ".gbapal");\n',
                      'static const u16 sMugshotPal_Yellow[] = INCGFX_U16("graphics/battle_transitions/yellow_bg.pal", ".gbapal");\n'
                      'static const u16 sMugshotPal_Ember[]  = INCGFX_U16("graphics/battle_transitions/ember_bg.pal", ".gbapal");\n'
                      'static const u16 sMugshotPal_Teal[]   = INCGFX_U16("graphics/battle_transitions/teal_bg.pal", ".gbapal");\n')
        s = s.replace('    [MUGSHOT_COLOR_YELLOW] = sMugshotPal_Yellow\n',
                      '    [MUGSHOT_COLOR_YELLOW] = sMugshotPal_Yellow,\n    [MUGSHOT_COLOR_EMBER]  = sMugshotPal_Ember,\n'
                      '    [MUGSHOT_COLOR_TEAL]   = sMugshotPal_Teal,\n')
        assert 'sMugshotPal_Teal,' in s
        open(c, 'w').write(s)


def trainers():
    p = 'src/data/trainers.party'
    s = open(p).read()
    blocks = re.split(r'(?m)^(?==== )', s)
    n = 0
    for i, b in enumerate(blocks):
        m = re.search(r'(?m)^Name: (.*)$', b)
        if not m or m.group(1).strip() not in CAST: continue
        col = CAST[m.group(1).strip()]
        b = re.sub(r'(?m)^Mugshot: .*\n', '', b)
        b = re.sub(r'(?m)^(Pic: .*\n)', r'\1Mugshot: %s\n' % col, b, count=1)
        assert 'Mugshot:' in b, b[:80]
        blocks[i] = b
        n += 1
    open(p, 'w').write(''.join(blocks))
    return n


if __name__ == '__main__':
    palettes()
    code()
    print('mugshots: %d trainers' % trainers())
