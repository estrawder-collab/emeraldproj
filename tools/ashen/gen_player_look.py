#!/usr/bin/env python3
"""Ashen Requiem: the player's own colours (re-runnable from git REV).

Both players' overworld palettes (walking/running/bike/surf/field move/fishing all share them), their reflection
palettes and the battle palettes (front picture = trainer card / intro / Hall of Fame, and the back picture) are recoloured
by index from the vanilla files (and the shared underwater palette, tinted the way vanilla tints it):
  BRENDAN  ash-grey cap, charcoal jacket and trousers, ember-orange strap and band, mustard shirt.
  MAY      ash-grey bandana, ember-orange top, dark brown shorts.
"""
import subprocess

REV = '0314b67f'
G = 'graphics/'
LOOK = {
    'brendan': {9: (156, 150, 150), 5: (116, 114, 122), 6: (86, 84, 94), 7: (60, 58, 68), 8: (36, 34, 42),
                10: (244, 152, 72), 11: (196, 98, 44), 12: (232, 192, 92), 13: (180, 132, 50)},
    'may': {10: (196, 190, 188), 11: (134, 128, 126), 12: (242, 142, 64), 13: (190, 88, 40), 5: (92, 74, 66), 6: (54, 44, 40)},
}


def readpal_text(t):
    l = t.replace('\r', '').split('\n'); n = int(l[2])
    return [tuple(int(x) for x in l[3 + i].split()) for i in range(n)]


def writepal(p, cols):
    open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def vanilla(path):
    return readpal_text(subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, text=True, check=True).stdout)


def reflect(c):
    # the vanilla reflection palettes are the colours lifted towards a pale water blue
    return tuple(min(255, int(round(v + (t - v) * 0.45))) for v, t in zip(c, (236, 240, 255)))


def main():
    for who, m in LOOK.items():
        for path in (G + 'object_events/palettes/%s.pal' % who, G + 'trainers/palettes/%s.pal' % who):
            if path == G + 'trainers/palettes/brendan.pal':
                continue    # the male battle pictures have their own palette: tools/ashen/player_sprites/install_front.py
            cols = vanilla(path)
            for i, c in m.items():
                cols[i] = c
            writepal(path, cols)
        path = G + 'object_events/palettes/%s_reflection.pal' % who
        cols = vanilla(path)
        for i, c in m.items():
            cols[i] = reflect(c)
        writepal(path, cols)
    # diving (both players share this palette): the same outfit, pulled towards the vanilla deep-water blue
    path = G + 'object_events/palettes/player_underwater.pal'
    cols = vanilla(path)
    under = {9: (156, 150, 150), 5: (116, 114, 122), 6: (86, 84, 94), 7: (60, 58, 68), 8: (36, 34, 42),
             10: (244, 152, 72), 11: (196, 98, 44), 12: (232, 160, 80), 13: (180, 96, 44)}
    for i, c in under.items():
        cols[i] = tuple(int(round(v * 0.72 + t * 0.28)) for v, t in zip(c, (40, 80, 150)))
    writepal(path, cols)
    print('player palettes written')


if __name__ == '__main__':
    main()
