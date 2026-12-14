#!/usr/bin/env python3
"""Ashen Requiem: the battle system's own lines in Cinderhall's voice (re-runnable: replaces by string id).
Prize money, the whiteout lines and getting away (src/battle_message.c)."""
import re

LINES = {
    'STRINGID_PLAYERGOTMONEY': 'You were paid ¥{B_BUFF1} for the win.\\p',
    'STRINGID_PLAYERWHITEOUT': 'None of your Pokémon can fight on!\\p',
    'STRINGID_PLAYERWHITEOUT2_WILD': 'You fled through the ash and lost ¥{B_BUFF1}…',
    'STRINGID_PLAYERWHITEOUT2_TRAINER': 'You handed over ¥{B_BUFF1}…',
    'STRINGID_PLAYERWHITEOUT3': 'The ash closed in around you…',
}


def main():
    p = 'src/battle_message.c'
    s = open(p).read()
    for sid, text in LINES.items():
        s, n = re.subn(r'(\[%s\]\s*= COMPOUND_STRING\(")[^"]*("\),)' % sid, lambda m: m.group(1) + text + m.group(2), s)
        assert n == 1, sid
    s, n = re.subn(r'(static const u8 sText_GotAwaySafely\[\] = _\("\{PLAY_SE SE_FLEE\})[^"]*("\);)',
                   lambda m: m.group(1) + 'You slipped away into the ash!\\p' + m.group(2), s)
    assert n == 1
    open(p, 'w').write(s)
    print('battle lines written')


if __name__ == '__main__':
    main()
