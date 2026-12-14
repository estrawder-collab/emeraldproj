#!/usr/bin/env python3
"""BATTLE MENUS: the action menu (BATTLE / BAG / POKeMON / RUN), the move list, the PP / type box, YES/NO and the
level-up stat window were Emerald's white boxes with a grey frame. Their frame tiles draw with the battle textbox's
palette 1 (graphics/battle_interface/textbox_1.pal: 5 = fill, 6/7 = frame greys) and the text windows inside fill with
text.pal entry 14 (shadow 15, ink 13); the PP numbers take their ink/shadow pairs from text_pp.pal. This turns them into
parchment with a warm-brown frame and charcoal ink, like the field message boxes. Entries 5-10 of text.pal (the move
names' effectiveness colours) are left alone.
Run after gen_ui_theme.py (it rewrites textbox_*.pal). Re-runnable: it only sets fixed entries.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, 'graphics/battle_interface/')
PARCH, SHADOW, INK = (240, 226, 196), (206, 186, 150), (64, 50, 42)
SET = {
    'textbox_1.pal': {5: PARCH, 7: (214, 190, 150), 6: (120, 92, 70)},
    'text.pal': {13: INK, 14: PARCH, 15: SHADOW},
    'text_pp.pal': {6: INK, 7: SHADOW},
    # the ability pop-up's palette, which the L MOVE INFO and R last-ball tabs borrow: purple greys -> warm browns,
    # white body (and the battler name drawn in 7) -> parchment
    'ability_pop_up.pal': {1: (150, 120, 100), 2: (110, 84, 68), 3: (80, 60, 50), 4: (70, 34, 30), 5: (108, 82, 66),
                           6: (222, 204, 170), 7: PARCH, 10: (120, 92, 70), 11: (70, 56, 48), 13: SHADOW,
                           14: (160, 128, 96)},
}


def main():
    for f, ents in SET.items():
        p = D + f
        raw = open(p, newline='').read()
        nl = '\r\n' if '\r\n' in raw else '\n'
        lines = raw.split(nl)
        assert lines[0].strip() == 'JASC-PAL'
        for i, rgb in ents.items():
            lines[3 + i] = '%d %d %d' % rgb
        open(p, 'w', newline='').write(nl.join(lines))
        print(f, sorted(ents))


if __name__ == '__main__':
    main()
