#!/usr/bin/env python3
"""Ashen Requiem: the Hall of Fame record (after the Champion, and the PC's viewer) as a memorial (re-runnable from REV).

Vanilla washes the team in mint green (RGB(16, 29, 24) blends in src/hall_of_fame.c), draws a mint/red backdrop
(graphics/misc/japanese_hof.png) and throws rainbow confetti. Here: a warm bronze wash, a gold/ochre/ember backdrop, and
the confetti (graphics/misc/confetti.png, also used by the contest results) becomes drifting embers and ash.
"""
import io, re, subprocess
from PIL import Image

REV = 'c54e470b'


def png(path):
    return Image.open(io.BytesIO(subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True).stdout))


def main():
    im = png('graphics/misc/japanese_hof.png')
    p = im.getpalette()
    for i, c in {2: (238, 196, 130), 3: (200, 70, 40), 4: (214, 160, 96)}.items(): p[i * 3:i * 3 + 3] = c
    im.putpalette(p[:48]); im.save('graphics/misc/japanese_hof.png')
    im = png('graphics/misc/confetti.png')
    p = im.getpalette()
    embers = [(255, 196, 96), (240, 132, 48), (204, 82, 34), (150, 52, 26), (196, 190, 182), (150, 144, 136),
              (104, 98, 92), (255, 228, 168)]
    n = len(p) // 3
    for i in range(1, min(16, n)):
        p[i * 3:i * 3 + 3] = embers[(i - 1) % len(embers)]
    im.putpalette(p[:48]); im.save('graphics/misc/confetti.png')
    # the PC viewer's top bar (HALL OF FAME No. / PICK CANCEL) filled with entry 15 (vanilla green), blues 11-14
    t = subprocess.run(['git', 'show', '%s:graphics/interface/hof_pc_topbar.pal' % REV], capture_output=True, check=True, text=True).stdout.split('\n')
    for i, c in {11: (238, 196, 130), 12: (214, 160, 96), 13: (150, 72, 40), 14: (200, 70, 40), 15: (92, 46, 30)}.items():
        t[3 + i] = '%d %d %d' % c
    open('graphics/interface/hof_pc_topbar.pal', 'w').write('\r\n'.join(l.rstrip('\r') for l in t))
    s = open('src/hall_of_fame.c').read()
    s = s.replace('RGB(16, 29, 24)', 'RGB(29, 22, 12)')   # Ashen Requiem: bronze wash (was mint)
    open('src/hall_of_fame.c', 'w').write(s)
    print('hall of fame record written')


if __name__ == '__main__':
    main()
