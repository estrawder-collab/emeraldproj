#!/usr/bin/env python3
"""Ashen Requiem: battle pictures for the leaders, the Elites and the postgame bosses (re-runnable, run from the repo root).

Same method as gen_cast_portraits.py: each character starts from a Gen 3 trainer picture that ISN'T the one it used to
borrow (and that no other character of ours uses), recoloured by palette index (`ramp` = a group of indices, sorted by
brightness, spread between a light and a dark colour), plus small pixel edits. Adds TRAINER_PIC_ASHEN_<NAME> for each one
(enum, graphics, table row; each guarded on its own, so new entries can be added later) and points every trainer whose
Name matches at it. `--preview out.png` writes a sheet without touching the repo.
"""
import colorsys, re, sys
from PIL import Image

SRC = 'graphics/trainers/front_pics/%s.png'
PIC_REV = '716f1639'


def vanilla_pic(base):
    import io, subprocess
    data = subprocess.run(['git', 'show', '%s:%s' % (PIC_REV, SRC % base)], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(data))
OUT = 'graphics/trainers/front_pics/ashen_%s.png'

# key: (base picture, [(indices, light rgb, dark rgb) or (index, rgb)], trainer Names that use it)
PEOPLE = {
    # --- gym leaders
    'DEX': ('fisherman', [((12, 13), (252, 220, 72), (210, 156, 34)), (10, (128, 86, 22)),
                          ((7, 8), (92, 108, 160), (60, 70, 116)), ((5, 6), (120, 150, 160), (72, 98, 112))], ['DEX']),
    'NADIA': ('pokemon_breeder_f', [((7, 5, 10, 6), (250, 176, 124), (150, 64, 34)),
                                    ((11, 13, 12), (160, 170, 186), (70, 80, 100))], ['NADIA']),
    'FERN': ('painter_frlg', [((5, 6, 7, 8), (196, 188, 128), (70, 72, 40)), ((12, 13), (150, 98, 64), (96, 58, 36)),
                              (11, (90, 170, 80))], ['FERN']),
    'BRAM': ('hiker', [((5, 6), (176, 114, 72), (118, 70, 42)), (11, (72, 48, 34)), ((7, 8), (118, 108, 104), (80, 72, 68)),
                       ((12, 13), (250, 146, 62), (200, 82, 32))], ['BRAM']),
    'VESPER': ('hex_maniac_frlg', [((5, 6, 7, 8), (110, 176, 176), (20, 50, 62)), ((11, 12, 13), (240, 204, 96), (130, 84, 30))],
               ['VESPER']),
    'TWINS': ('cool_couple_frlg', [((11, 12, 13), (252, 222, 84), (150, 100, 22)), ((8, 9, 10), (130, 206, 226), (40, 92, 140))],
              ['JUNO & TAL']),
    'OSRIC': ('expert_m', [((6, 7), (82, 78, 94), (40, 36, 48)), (9, (214, 210, 224)), ((12, 13), (150, 90, 200), (96, 52, 140))],
              ['OSRIC']),
    'SKYE': ('pokemon_ranger_f', [((11, 12, 13), (196, 136, 84), (100, 60, 36)), (10, (240, 200, 90)),
                                  ((6, 7, 8), (110, 120, 150), (40, 46, 70))], ['SKYE']),
    # --- the Elites
    'SABLE': ('rocket_grunt_m_frlg', [((12, 13), (82, 92, 146), (50, 58, 104)), ((8, 9, 10), (250, 212, 92), (160, 110, 30))],
              ['SABLE']),
    'MOIRA': ('parasol_lady', [((10, 8, 9, 11), (150, 144, 160), (40, 36, 46)), ((12, 13), (104, 86, 120), (62, 50, 76)),
                               ((5, 6, 7), (96, 96, 126), (32, 32, 52))], ['MOIRA']),
    'VERA': ('psychic_f', [(7, (120, 232, 252)), ((9, 10, 11), (232, 242, 252), (122, 142, 192)),
                           ((5, 6), (206, 224, 242), (110, 140, 184)), (8, (58, 80, 122))], ['VERA']),
    'VARRICK': ('dragon_tamer', [((5, 6), (112, 132, 172), (70, 86, 128)), ((8, 9), (70, 80, 120), (40, 46, 80)), (11, (40, 44, 54))],
                ['VARRICK']),
    # --- villains and postgame bosses
    'CALLOWAY': ('rich_boy_frlg', [((5, 6, 7, 8), (176, 74, 84), (50, 20, 28)), ((10, 11), (116, 84, 62), (78, 54, 38))], ['CALLOWAY']),
    'HERALD': ('magma_admin', [((12, 13), (204, 196, 188), (152, 146, 140)), (10, (98, 90, 86)),
                               ((5, 6), (76, 70, 74), (46, 42, 46)), (11, (240, 140, 60))], ['HERALD']),
    'HOLLIS': ('gentleman_frlg', [((5, 6, 7), (112, 118, 142), (48, 52, 70)), ((12, 13), (92, 192, 182), (40, 120, 120))], ['HOLLIS']),
    'HASK': ('super_nerd_frlg', [((7, 8), (80, 136, 136), (46, 92, 98)), (12, (52, 52, 62))], ['HASK']),
    'ODO': ('bird_keeper', [((12, 13), (244, 146, 64), (200, 90, 40)), (10, (128, 50, 24))], ['ODO']),
    'VARN': ('black_belt', [((14, 9, 11), (242, 176, 136), (150, 70, 50)), ((12, 13), (242, 204, 84), (190, 140, 40)),
                            ((5, 6), (120, 112, 108), (80, 74, 72))], ['VARN']),
    'QUENT': ('sailor_frlg', [((2, 3, 4), (118, 128, 168), (78, 88, 128)), ((5, 6, 7, 8), (70, 80, 120), (28, 32, 56)),
                              ((10, 11), (244, 200, 80), (180, 130, 40))], ['QUENT']),
    'PELL': ('hiker_frlg', [((7, 8), (252, 156, 64), (210, 102, 40))], ['PELL']),
    'VOSS': ('engineer_frlg', [((13, 14, 10, 15), (238, 246, 242), (96, 124, 124))], ['VOSS']),
    'KINDLE': ('aroma_lady', [((14, 9), (252, 214, 120), (250, 150, 56)), ((12, 13), (204, 82, 60), (150, 50, 40)),
                              ((10, 11), (64, 56, 60), (40, 34, 38)), ((5, 6), (214, 206, 202), (170, 164, 160))], ['KINDLE']),
    'EMBRY': ('expert_f_frlg', [((6, 7), (196, 74, 52), (140, 44, 34)), ((12, 13), (184, 178, 172), (130, 126, 122))], ['EMBRY']),
    'REIN': ('lady', [((11, 12, 13), (112, 132, 192), (40, 52, 100)), (5, (24, 30, 60)), ((7, 8), (222, 222, 228), (170, 170, 180)),
                      (9, (80, 180, 176))], ['REIN']),
    'SELWYN': ('psychic_m', [(7, (250, 150, 60)), ((9, 10, 11), (200, 196, 196), (96, 92, 98)),
                             ((5, 6, 8), (200, 96, 72), (90, 34, 28))], ['SELWYN']),
    'VALE': ('gentleman', [((5, 6, 7), (132, 142, 132), (64, 70, 64)), ((12, 13), (92, 192, 182), (40, 120, 120))], ['VALE']),
    'LIORA': ('beauty', [((11, 12, 13), (242, 204, 92), (130, 90, 30)), ((9, 10), (72, 62, 72), (40, 32, 40))], ['LIORA']),
}


def edit(key, o):
    """Pixel edits after the recolour (o = pixel access)."""
    def px(x, y, i): o[x, y] = i
    def swap(x0, y0, x1, y1, frm, to):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if o[x, y] in frm: o[x, y] = to
    if key == 'SABLE':                       # the chest letter becomes a police shield
        swap(26, 22, 37, 31, (7, 8, 9, 10), 12)
        for y, row in enumerate(('8aaa8', '8a9a8', '8aaa8', '.8a8.', '..8..')):
            for x, ch in enumerate(row):
                if ch != '.': px(29 + x, 24 + y, int(ch, 16))
    if key == 'HERALD':                      # the old emblem is painted out; an ember sits on the chest
        swap(32, 22, 39, 27, (15, 12), 13)
        for x, y, i in ((35, 23, 11), (34, 24, 11), (35, 24, 2), (36, 24, 11), (34, 25, 11), (35, 25, 11), (36, 25, 11), (35, 26, 10)):
            px(x, y, i)


def lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def build(key):
    base, rules, _ = PEOPLE[key]
    im = vanilla_pic(base)          # the vanilla picture: gen_trainer_pics.py recolours the files in place
    assert im.mode == 'P', base
    pal = im.getpalette()[:48]
    cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
    new = list(cols)
    for r in rules:
        if isinstance(r[0], int):
            new[r[0]] = r[1]
            continue
        idx, a, b = r
        order = sorted(idx, key=lambda i: -lum(cols[i]))
        for k, i in enumerate(order):
            t = k / max(1, len(order) - 1)
            new[i] = tuple(int(round(a[j] + (b[j] - a[j]) * t)) for j in range(3))
    out = im.copy()
    edit(key, out.load())
    flat = []
    for c in new: flat += list(c)
    out.putpalette(flat + [0] * (768 - 48))
    return out


def camel(k): return ''.join(w.capitalize() for w in k.split('_'))


def wire():
    keys = list(PEOPLE)
    p = 'include/constants/trainers.h'; s = open(p).read()
    add = ''.join('    TRAINER_PIC_ASHEN_%s,\n' % k for k in keys if 'TRAINER_PIC_ASHEN_%s,' % k not in s)
    if add:
        s = s.replace('    TRAINER_PIC_COUNT,\n', add + '    TRAINER_PIC_COUNT,\n', 1); open(p, 'w').write(s)
    p = 'src/data/graphics/trainers.h'; s = open(p).read()
    decl = rows = ''
    for k in keys:
        if 'gTrainerFrontPic_Ashen%s[]' % camel(k) in s: continue
        decl += ('const u32 gTrainerFrontPic_Ashen%s[] = INCGFX_U32("graphics/trainers/front_pics/ashen_%s.png", ".4bpp.smol");\n'
                 'const u16 gTrainerPalette_Ashen%s[] = INCGFX_U16("graphics/trainers/front_pics/ashen_%s.png", ".gbapal");\n'
                 % (camel(k), k.lower(), camel(k), k.lower()))
        rows += ('    [TRAINER_PIC_ASHEN_%s] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_Ashen%s, gTrainerPalette_Ashen%s),\n    },\n'
                 % (k, camel(k), camel(k)))
    if decl:
        a = 'const u32 gTrainerFrontPic_SalonMaidenAnabel[]'
        assert s.count(a) == 1
        s = s.replace(a, '// Ashen Requiem: leaders, Elites, bosses (tools/ashen/gen_npc_portraits.py)\n' + decl + a)
        a = '    [TRAINER_PIC_SALON_MAIDEN_ANABEL] =\n'
        assert s.count(a) == 1
        s = s.replace(a, rows + a)
        open(p, 'w').write(s)
    # trainers
    p = 'src/data/trainers.party'; s = open(p).read()
    names = {n: k for k, v in PEOPLE.items() for n in v[2]}
    count = [0]
    def fix(m):
        k = names.get(m.group(2))
        if not k: return m.group(0)
        count[0] += 1
        return m.group(1) + 'Pic: Ashen %s' % camel(k).replace('Ashen', '')
    s = re.sub(r'(=== \w+ ===\nName: ([^\n]+)\nClass: [^\n]*\n)Pic: [^\n]*', fix, s)
    open(p, 'w').write(s)
    print('trainers pointed:', count[0])


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        keys = list(PEOPLE); cols = 9
        sheet = Image.new('RGB', (cols * 136, ((len(keys) + cols - 1) // cols) * 136), (200, 194, 180))
        for n, k in enumerate(keys):
            im = build(k); rgb = im.convert('RGB'); p = im.load()
            bg = Image.new('RGB', (64, 64), (200, 194, 180))
            for y in range(64):
                for x in range(64):
                    if p[x, y]: bg.putpixel((x, y), rgb.getpixel((x, y)))
            sheet.paste(bg.resize((128, 128), Image.NEAREST), ((n % cols) * 136, (n // cols) * 136))
        sheet.save(sys.argv[2])
    else:
        for k in PEOPLE:
            build(k).save(OUT % k.lower())
        wire()
