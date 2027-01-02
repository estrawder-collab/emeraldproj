#!/usr/bin/env python3
"""Cinderhall forms' map sprites (follower / overworld POKeMON), re-runnable from the repo root.

Each form keeps its base's overworld.png frames; its palettes are the base overworld palette with every used colour
replaced by the form's battle colour at the same brightness rank (weighted by pixel count; near-black outline stays
the form's darkest colour). Writes graphics/pokemon/<base>/cinderhall/overworld_{normal,shiny}.pal, the
`// >>> ashen form overworld` block at the end of src/data/graphics/pokemon.h, and points each form's OVERWORLD()
palettes at them in ashen_families.h. --preview out.png draws base / normal / shiny / battle front."""
import re, sys
from PIL import Image
R = 'graphics/pokemon/'
FORMS = [('weezing', 'WEEZING', 'Weezing'), ('muk', 'MUK', 'Muk'), ('parasect', 'PARASECT', 'Parasect'),
         ('skarmory', 'SKARMORY', 'Skarmory'), ('lanturn', 'LANTURN', 'Lanturn'), ('marowak', 'MAROWAK', 'Marowak'),
         ('porygon_z', 'PORYGON_Z', 'PorygonZ'), ('tangrowth', 'TANGROWTH', 'Tangrowth'), ('grimer', 'GRIMER', 'Grimer'),
         ('tangela', 'TANGELA', 'Tangela'), ('chinchou', 'CHINCHOU', 'Chinchou'),
         ('koffing', 'KOFFING', 'Koffing'), ('paras', 'PARAS', 'Paras'), ('rookidee', 'ROOKIDEE', 'Rookidee'),
         ('cubone', 'CUBONE', 'Cubone'), ('porygon', 'PORYGON', 'Porygon'), ('porygon2', 'PORYGON2', 'Porygon2')]

def rpal(p):
    v = open(p).read().split()
    return [tuple(int(x) for x in v[3 + i * 3:6 + i * 3]) for i in range(16)]

def wpal(p, pal):
    open(p, 'w', newline='\r\n').write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in pal))

def lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]

def mapping(base):
    ow = Image.open(R + base + '/overworld.png'); op = rpal(R + base + '/overworld_normal.pal')
    fr = Image.open(R + base + '/cinderhall/front.png')
    fp = rpal(R + base + '/cinderhall/normal.pal'); fs = rpal(R + base + '/cinderhall/shiny.pal')
    cnt = {}
    for p in fr.getdata():
        if p: cnt[p] = cnt.get(p, 0) + 1
    fc = sorted(cnt, key=lambda i: lum(fp[i])); tot = sum(cnt.values()); acc = 0; q = []
    for i in fc: q.append(((acc + cnt[i] / 2) / tot, i)); acc += cnt[i]
    oc = {}
    for p in ow.getdata():
        if p: oc[p] = oc.get(p, 0) + 1
    od = sorted(oc, key=lambda i: lum(op[i])); ot = sum(oc.values()); a = 0
    nn, ns = list(op), list(op)
    for i in od:
        r = (a + oc[i] / 2) / ot; a += oc[i]
        j = fc[0] if lum(op[i]) < 30 else min(q, key=lambda t: abs(t[0] - r))[1]
        nn[i], ns[i] = fp[j], fs[j]
    return ow, op, nn, ns

def main():
    block = ['// >>> ashen form overworld (tools/ashen/species/cinderhall_forms/gen_overworld.py)',
             '#if OW_POKEMON_OBJECT_EVENTS && OW_PKMN_OBJECTS_SHARE_PALETTES == FALSE']
    fam = open('src/data/pokemon/species_info/ashen_families.h').read()
    tiles = []
    for base, const, sym in FORMS:
        ow, op, nn, ns = mapping(base)
        wpal(R + base + '/cinderhall/overworld_normal.pal', nn)
        wpal(R + base + '/cinderhall/overworld_shiny.pal', ns)
        s = sym + 'Cinderhall'
        block += ['    const u16 gOverworldPalette_%s[] = INCGFX_U16("graphics/pokemon/%s/cinderhall/overworld_normal.pal", ".gbapal");' % (s, base),
                  '    const u16 gShinyOverworldPalette_%s[] = INCGFX_U16("graphics/pokemon/%s/cinderhall/overworld_shiny.pal", ".gbapal");' % (s, base)]
        m = re.search(r'\[SPECIES_%s_CINDERHALL\] =.*?OVERWORLD\((.*?)\)' % const, fam, re.S)
        body = m.group(1)
        nb = re.sub(r'gOverworldPalette_\w+', 'gOverworldPalette_' + s, body)
        nb = re.sub(r'gShinyOverworldPalette_\w+', 'gShinyOverworldPalette_' + s, nb)
        fam = fam[:m.start(1)] + nb + fam[m.end(1):]
        tiles.append((ow, op, nn, ns, base))
    block += ['#endif', '// <<< ashen form overworld']
    open('src/data/pokemon/species_info/ashen_families.h', 'w').write(fam)
    g = open('src/data/graphics/pokemon.h').read()
    g = re.sub(r'\n// >>> ashen form overworld.*?// <<< ashen form overworld\n', '\n', g, flags=re.S)
    open('src/data/graphics/pokemon.h', 'w').write(g.rstrip('\n') + '\n\n' + '\n'.join(block) + '\n')
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        W = Image.new('RGBA', (4 * 36, len(tiles) * 36), (235, 228, 214, 255))
        for r, (ow, op, nn, ns, base) in enumerate(tiles):
            f = ow.crop((0, 0, 32, 32))
            for c, pal in enumerate((op, nn, ns)):
                im = f.copy(); im.putpalette(sum(pal, ()) + (0,) * (768 - 48)); im = im.convert('RGBA')
                W.paste(im, (c * 36 + 2, r * 36 + 2), f.point(lambda v: 255 if v else 0).convert('L'))
            fr = Image.open(R + base + '/cinderhall/front.png').convert('RGBA').resize((32, 32))
            W.paste(fr, (3 * 36 + 2, r * 36 + 2), fr)
        W.resize((W.width * 4, W.height * 4), Image.NEAREST).save(sys.argv[2])

main()
