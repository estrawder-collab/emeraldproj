#!/usr/bin/env python3
"""Ashen Requiem: graphics folders + INCGFX data for the planned Cinderhall forms (owner's wiring spec, 1 Jan 2027).

For every form in FORMS: a folder graphics/pokemon/<base>/<sub>/ with front.png (64x64), back.png, normal.pal,
shiny.pal and icon.png, and the gMonFrontPic_ / gMonBackPic_ / gMonPalette_ / gMonShinyPalette_ / gMonIcon_ arrays in
src/data/graphics/pokemon.h (block between '// >>> ashen forms' / '// <<< ashen forms').

A file that is missing is filled with a PLACEHOLDER copied from the base species (first frame of its front picture,
its back, palettes and icon); a file already there (real art) is never overwritten. Re-runnable.

Forms follow the repo's layout: subfolders like the vanilla regional forms (weezing/galar), INCGFX of the .png itself
(1.18 builds .4bpp.smol / .gbapal / .4bpp.rlfast from it), no externs (species_info includes this file directly).
A form reuses its base species' footprint (FOOTPRINT(Base)); Mournaven and Weirgeon already have theirs.
"""
import os
import shutil
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GFX = os.path.join(ROOT, 'graphics', 'pokemon')
DATA = os.path.join(ROOT, 'src', 'data', 'graphics', 'pokemon.h')
BEGIN, END = '// >>> ashen forms', '// <<< ashen forms'

# (base folder, subfolder, symbol suffix)
FORMS = [
    ('mournaven', 'mega', 'MournavenMega'),
    ('weirgeon', 'mega', 'WeirgeonMega'),
    ('weezing', 'cinderhall', 'WeezingCinderhall'),
    ('weezing', 'cinderhall_mega', 'WeezingCinderhallMega'),
    ('grimer', 'cinderhall', 'GrimerCinderhall'),
    ('muk', 'cinderhall', 'MukCinderhall'),
    ('muk', 'cinderhall_gmax', 'MukCinderhallGmax'),
    ('parasect', 'cinderhall', 'ParasectCinderhall'),
    ('parasect', 'cinderhall_gmax', 'ParasectCinderhallGmax'),
    ('rookidee', 'cinderhall', 'RookideeCinderhall'),
    ('skarmory', 'cinderhall', 'SkarmoryCinderhall'),
    ('tangela', 'cinderhall', 'TangelaCinderhall'),
    ('tangrowth', 'cinderhall', 'TangrowthCinderhall'),
    ('tangrowth', 'cinderhall_gmax', 'TangrowthCinderhallGmax'),
    ('chinchou', 'cinderhall', 'ChinchouCinderhall'),
    ('lanturn', 'cinderhall', 'LanturnCinderhall'),
    ('lanturn', 'cinderhall_gmax', 'LanturnCinderhallGmax'),
    ('marowak', 'cinderhall', 'MarowakCinderhall'),
    ('marowak', 'cinderhall_mega', 'MarowakCinderhallMega'),
    ('porygon_z', 'cinderhall', 'PorygonZCinderhall'),
    # round 3 first stages (2 Jan 2027)
    ('koffing', 'cinderhall', 'KoffingCinderhall'),
    ('paras', 'cinderhall', 'ParasCinderhall'),
    ('cubone', 'cinderhall', 'CuboneCinderhall'),
    ('porygon', 'cinderhall', 'PorygonCinderhall'),
    ('porygon2', 'cinderhall', 'Porygon2Cinderhall'),
]


def placeholder(base, sub):
    src, dst = os.path.join(GFX, base), os.path.join(GFX, base, sub)
    os.makedirs(dst, exist_ok=True)
    made = []
    if not os.path.exists(os.path.join(dst, 'front.png')):
        im = Image.open(os.path.join(src, 'anim_front.png'))
        im.crop((0, 0, 64, 64)).save(os.path.join(dst, 'front.png'))
        made.append('front')
    for f in ('back.png', 'normal.pal', 'shiny.pal', 'icon.png'):
        if not os.path.exists(os.path.join(dst, f)):
            shutil.copy(os.path.join(src, f), os.path.join(dst, f))
            made.append(f.split('.')[0])
    return made


def block():
    out = [BEGIN + ' (tools/ashen/gen_form_gfx.py)\n']
    for base, sub, sym in FORMS:
        p = 'graphics/pokemon/%s/%s/' % (base, sub)
        out.append('    const u32 gMonFrontPic_%s[] = INCGFX_U32("%sfront.png", ".4bpp.smol");\n' % (sym, p))
        out.append('    const u16 gMonPalette_%s[] = INCGFX_U16("%snormal.pal", ".gbapal");\n' % (sym, p))
        out.append('    const u32 gMonBackPic_%s[] = INCGFX_U32("%sback.png", ".4bpp.smol");\n' % (sym, p))
        out.append('    const u16 gMonShinyPalette_%s[] = INCGFX_U16("%sshiny.pal", ".gbapal");\n' % (sym, p))
        out.append('    const u8 gMonIcon_%s[] = INCGFX_U8("%sicon.png", ".4bpp.rlfast");\n\n' % (sym, p))
    out.append(END + '\n')
    return ''.join(out)


def main():
    for base, sub, sym in FORMS:
        made = placeholder(base, sub)
        print('%-24s %s' % (base + '/' + sub, ('placeholder: ' + ', '.join(made)) if made else 'art kept'))
    s = open(DATA).read()
    if BEGIN in s:
        a = s.index(BEGIN)
        b = s.index(END) + len(END) + 1
        s = s[:a] + block() + s[b:]
    else:
        s = s.rstrip('\n') + '\n\n' + block()
    open(DATA, 'w').write(s)


if __name__ == '__main__':
    main()
