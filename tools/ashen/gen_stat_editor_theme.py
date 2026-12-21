#!/usr/bin/env python3
"""STAT EDITOR in ash and ember (re-runnable from git REV).

The ported Emerald Imperium editor kept its teal table, purple side panel and navy title bar. Its background palette is
remapped index by index to the summary screen's look (charcoal title bar, ember side panel, warm-ash table, parchment
picture frame), and the selector arrows go from violet to ember. Text colours come from the standard menu palette and
are not touched (white text needs the panels to stay mid-dark).

    python3 tools/ashen/gen_stat_editor_theme.py [--preview SHOT.ppm out.png]
"""
import struct, subprocess, sys
from PIL import Image

REV = '13d7acc4'
D = 'graphics/ashen_stat_editor/'
BG = {0: (236, 226, 206), 1: (226, 206, 176),          # picture frame and its stripes: parchment
      2: (146, 122, 104), 3: (126, 106, 92), 4: (116, 98, 86),   # the table (teal) -> warm ash
      5: (200, 96, 48), 7: (150, 64, 34),               # side panel rows / panel (purple) -> ember
      6: (84, 70, 64), 8: (62, 50, 44),                 # table frame, outer frame
      9: (66, 52, 46), 10: (50, 40, 36), 11: (34, 28, 26)}       # title bar (navy) -> charcoal
SEL = {1: (248, 170, 92), 2: (222, 108, 40)}            # selector arrows (violet) -> ember


def git_bytes(path):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True).stdout


def readpal(text):
    l = text.replace('\r', '').split('\n')
    return [tuple(int(v) for v in l[3 + i].split()) for i in range(int(l[2]))]


def gba(cols):
    return b''.join(struct.pack('<H', (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)) for r, g, b in cols)


def main():
    old = readpal(git_bytes(D + 'background_pal.pal').decode())
    new = list(old)
    for i, c in BG.items():
        new[i] = c
    open(D + 'background_pal.pal', 'w', newline='\r\n').write(
        'JASC-PAL\n0100\n%d\n' % len(new) + ''.join('%d %d %d\n' % c for c in new))
    open(D + 'background_pal.gbapal', 'wb').write(gba(new))
    open('/tmp/_sel.png', 'wb').write(git_bytes(D + 'selector.png'))
    im = Image.open('/tmp/_sel.png')
    pal = im.getpalette()
    for i, c in SEL.items():
        pal[i * 3:i * 3 + 3] = list(c)
    im.putpalette(pal)
    im.save(D + 'selector.png')
    sel = [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
    open(D + 'selector.gbapal', 'wb').write(gba(sel))
    print('stat editor palettes written')
    if '--preview' in sys.argv:
        k = sys.argv.index('--preview')
        shot = Image.open(sys.argv[k + 1]).convert('RGB')
        px = shot.load()
        m = {old[i]: new[i] for i in BG}
        for y in range(shot.height):
            for x in range(shot.width):
                if px[x, y] in m:
                    px[x, y] = m[px[x, y]]
        shot.resize((shot.width * 3, shot.height * 3), Image.NEAREST).save(sys.argv[k + 2])


if __name__ == '__main__':
    main()
