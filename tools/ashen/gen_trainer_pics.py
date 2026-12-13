#!/usr/bin/env python3
"""Ashen Requiem: the regular trainer classes' battle pictures in ash-and-ember colours (re-runnable from git REV).

Every vanilla trainer picture that one of OUR trainers uses (scanned from trainers.party + our scripts) has its palette
recoloured by colour family, so the drawings stay Gen 3 but the outfits belong to Cinderhall:
  townsfolk  reds -> ember orange, yellows -> ochre, greens -> moss/olive, blues -> slate ash, purples -> maroon.
  HALCYON    (Rocket grunts, scientists, engineers) blues/greens -> Halcyon teal, reds -> teal-dark; the grunts'
             chest letter is painted out and gets a small teal emblem.
  COVENANT   (hex maniacs, kindlers, channelers, psychics) robes -> ash grey, accents -> ember.
Skin (warm, mid-saturated, bright), near-greys, white and black keep their colours. The kitbash portraits
(gen_cast_portraits / gen_npc_portraits) read the vanilla pictures from git, so the order doesn't matter.
`--preview out.png` draws before/after without writing.
"""
import colorsys, glob, io, json, re, subprocess, sys
from PIL import Image

REV = '716f1639'
HALCYON = {'ROCKET_GRUNT_M_FRLG', 'ROCKET_GRUNT_F_FRLG', 'SCIENTIST_FRLG', 'ENGINEER_FRLG', 'SCIENTIST_M', 'SCIENTIST_F'}
COVENANT = {'HEX_MANIAC', 'HEX_MANIAC_FRLG', 'KINDLER', 'CHANNELER_FRLG', 'PSYCHIC_M', 'PSYCHIC_F', 'PSYCHIC_M_FRLG',
            'PSYCHIC_F_FRLG'}
# grunts' chest letter: box to paint over (x0, y0, x1, y1), the indices the letter uses, the cloth index to paint with
LETTERS = {'ROCKET_GRUNT_M_FRLG': ((26, 22, 37, 31), (7, 8, 9, 10), 12, (30, 25)),
           'ROCKET_GRUNT_F_FRLG': ((30, 24, 38, 30), (8, 9, 10), 7, (33, 26))}


def git_bytes(path):
    return subprocess.run(['git', 'show', '%s:%s' % (REV, path)], capture_output=True, check=True).stdout


def pic_table():
    """TRAINER_PIC_X -> (png path, palette path)."""
    s = open('src/data/graphics/trainers.h').read()
    files = dict(re.findall(r'const u32 (gTrainerFrontPic_\w+)\[\] = INCGFX_U32\("([^"]+)\.png"', s))
    pals = dict(re.findall(r'const u16 (gTrainerPalette_\w+)\[\] = INCGFX_U16\("([^"]+)"', s))
    out = {}
    for pic, fp, pp in re.findall(r'\[(TRAINER_PIC_\w+)\] =\s*\{\s*\.frontPic = TRAINER_FRONT_PIC\((\w+), (\w+)\)', s):
        if fp in files and pp in pals:
            out[pic[len('TRAINER_PIC_'):]] = (files[fp] + '.png', pals[pp])
    return out


def used_pics():
    s = open('src/data/trainers.party').read()
    blocks = re.findall(r'=== (\w+) ===\nName: [^\n]*\nClass: [^\n]*\nPic: ([^\n]*)', s)
    mg = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    ours = ''.join(open(f).read() for m in mg for f in glob.glob('data/maps/%s/scripts.inc' % m))
    ours += open('src/data/ashen_circuit.h').read() + ''.join(open(f).read() for f in glob.glob('data/scripts/ashen_*.inc'))
    op = open('include/constants/opponents.h').read()
    alias = {}
    for a, b in re.findall(r'#define (TRAINER_\w+)\s+(TRAINER_\w+)', op):
        alias.setdefault(b, []).append(a)
    used = set()
    words = set(re.findall(r'\bTRAINER_\w+', ours))
    for t, p in blocks:
        if p.startswith('Ashen'): continue
        if t in words or any(a in words for a in alias.get(t, [])):
            used.add(p.strip().upper().replace(' ', '_'))
    return sorted(used)


def hsv(c): return colorsys.rgb_to_hsv(*(v / 255 for v in c))
def rgb(h, s, v): return tuple(int(round(x * 255)) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))


def is_skin(c):
    h, s, v = hsv(c)
    return h <= 0.11 and 0.08 <= s <= 0.45 and v >= 0.5


def remap(c, faction):
    h, s, v = hsv(c)
    if s < 0.14 or v < 0.12 or is_skin(c):
        return c
    deg = h * 360
    if faction == 'halcyon':
        if 60 <= deg < 300: return rgb(176 / 360, min(s, 0.62) * 0.9, v)          # corporate teal
        return rgb(176 / 360, s * 0.55, v * 0.7)                                 # reds/yellows -> dark teal trim
    if faction == 'covenant':
        if 20 <= deg < 60: return rgb(36 / 360, s * 0.8, v)                       # gold stays as old brass
        if deg < 20 or deg >= 330: return rgb(18 / 360, min(s, 0.8), v)           # ember
        return rgb(20 / 360, s * 0.12, v * 0.92)                                 # robes: ash grey, a warm cast
    if deg < 20 or deg >= 340: return rgb(18 / 360, min(s, 0.78), v)              # ember orange
    if deg < 65: return rgb(40 / 360, s * 0.8, v * 0.96)                          # ochre
    if deg < 170: return rgb(72 / 360, s * 0.55, v * 0.88)                        # moss / olive
    if deg < 260: return rgb(212 / 360, s * 0.38, v * 0.88)                       # slate ash
    return rgb(352 / 360, s * 0.62, v * 0.82)                                    # maroon


def faction(key):
    return 'halcyon' if key in HALCYON else 'covenant' if key in COVENANT else 'town'


def read_pal(path):
    data = git_bytes(path)
    if path.endswith('.png'):
        im = Image.open(io.BytesIO(data)); p = im.getpalette()[:48]
        return [tuple(p[i * 3:i * 3 + 3]) for i in range(16)]
    l = data.decode().replace('\r', '').split('\n')
    return [tuple(int(x) for x in l[3 + i].split()) for i in range(int(l[2]))]


def build(key, table):
    png, pal = table[key]
    cols = read_pal(pal)
    new = [cols[0]] + [remap(c, faction(key)) for c in cols[1:]]
    im = Image.open(io.BytesIO(git_bytes(png)))
    if key in LETTERS:
        (x0, y0, x1, y1), idx, cloth, (ex, ey) = LETTERS[key]
        o = im.load()
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if o[x, y] in idx: o[x, y] = cloth
        for y, row in enumerate(('.f.', 'fdf', '.f.')):      # a small diamond emblem
            for x, ch in enumerate(row):
                if ch != '.': o[ex + x, ey + y] = 14 if ch == 'd' else 13
    return im, png, pal, new


def write(key, table):
    im, png, pal, new = build(key, table)
    if pal.endswith('.png') and pal == png:
        flat = []
        for c in new: flat += list(c)
        im.putpalette(flat + [0] * (768 - 48)); im.save(png)
        return
    if key in LETTERS: im.save(png)
    if pal.endswith('.png'):
        p = Image.open(pal); flat = []
        for c in new: flat += list(c)
        p.putpalette(flat + [0] * (768 - 48)); p.save(pal)
    else:
        open(pal, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(new) + ''.join('%d %d %d\n' % c for c in new))


def show(im, pal):
    rgbim = Image.new('RGB', (64, 64), (200, 194, 180)); o = im.load()
    for y in range(64):
        for x in range(64):
            if o[x, y]: rgbim.putpixel((x, y), pal[o[x, y]])
    return rgbim


if __name__ == '__main__':
    table = pic_table()
    keys = [k for k in used_pics() if k in table]
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        cols = 5
        sheet = Image.new('RGB', (cols * 264, ((len(keys) + cols - 1) // cols) * 132), (200, 194, 180))
        for n, k in enumerate(keys):
            im, png, pal, new = build(k, table)
            old = Image.open(io.BytesIO(git_bytes(png)))
            cell = Image.new('RGB', (128, 64), (200, 194, 180))
            cell.paste(show(old, read_pal(pal)), (0, 0)); cell.paste(show(im, new), (64, 0))
            sheet.paste(cell.resize((256, 128), Image.NEAREST), ((n % cols) * 264, (n // cols) * 132))
        sheet.save(sys.argv[2])
        print(len(keys), 'pictures:', ' '.join(keys))
    else:
        for k in keys:
            write(k, table)
        print('recoloured', len(keys))
