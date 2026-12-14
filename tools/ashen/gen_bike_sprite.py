#!/usr/bin/env python3
"""SCRAP BIKE overworld sprite: the Mach Bike frames (Brendan / May) with the red frame repainted as patched scrap,
rust tubes with grey welded patches and dark brown joints. Only the bike's own pixels change (rows 21+ of each 32x32
frame, indices 12/13 = the vanilla red frame); the rider and the wheels are left alone. Re-runnable: reads from git REV.

    python3 tools/ashen/gen_bike_sprite.py [--preview out.png]
"""
import io, subprocess, sys
from PIL import Image

REV = 'c54e470b'
SHEETS = {
    # sheet: {old index: (patch pattern indices), joint index}
    'graphics/object_events/pics/people/brendan/mach_bike.png': {12: (11, 11, 5), 13: (4,)},
    'graphics/object_events/pics/people/may/mach_bike.png':     {12: (13, 13, 11), 13: (5,)},
}

def from_git(path):
    return Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{REV}:{path}'])))

def repaint(im, rules):
    im = im.copy()
    w, h = im.size
    for y in range(21, h):
        for x in range(w):
            v = im.getpixel((x, y))
            if v in rules:
                pat = rules[v]
                im.putpixel((x, y), pat[((x % 32) // 3 + (y // 2)) % len(pat)])
    return im

def main():
    out = []
    for path, rules in SHEETS.items():
        im = repaint(from_git(path), rules)
        if '--preview' not in sys.argv:
            im.save(path)
        out.append(im)
    if '--preview' in sys.argv:
        prev = Image.new('RGB', (288, 64))
        for i, (im, pal) in enumerate(zip(out, ['brendan', 'may'])):
            p = [tuple(map(int, l.split())) for l in open(f'graphics/object_events/palettes/{pal}.pal').read().split('\n')[3:19]]
            for y in range(32):
                for x in range(288):
                    prev.putpixel((x, y + 32 * i), p[im.getpixel((x, y))])
        prev.resize((288 * 4, 256), Image.NEAREST).save(sys.argv[sys.argv.index('--preview') + 1])
    print('scrap bike frames written' if '--preview' not in sys.argv else 'preview only')

if __name__ == '__main__':
    main()
