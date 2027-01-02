"""Ashen Requiem: the Cinderhall battle forms (forms.py): art and every source edit. Re-runnable.
    python3 tools/ashen/species/gimmick_forms/gen.py [REPO] [--preview=sheet.png] [--art-only]
Art: each form's front + back draft (src/) on one 15-colour palette -> graphics/pokemon/<base>/<mega|gmax>/
front.png, back.png, normal.pal, shiny.pal. The shiny palette follows the base species' shiny: each colour moves by the
difference between the nearest base colour and its shiny twin. A form borrows its base's menu icon, cry and footprint.
Source: species constants (after WEIRGEON), species data (a copy of the base's block with the form's numbers), form
tables, graphics lines, the Mega Stones (items 902-905), the G-Max moves (after G-Max Rapid Flow) and their line in the
G-Max table (battle_dynamax.c), the ids in the save layout lock. Every edit looks for its marker first."""
import sys, os, re, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cinderlib import *            # noqa: F401,F403  (REPO, load_rgb, quantize, index, save_png, save_pal, lab, gba, BG)
HERE = os.path.dirname(os.path.abspath(__file__))      # after the import: cinderlib has a HERE of its own
FORMS_FILE = next((x.split('=', 1)[1] for x in sys.argv[1:] if x.startswith('--forms=')), 'forms.py')
spec = importlib.util.spec_from_file_location('ashen_forms', os.path.join(HERE, FORMS_FILE))
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
FORMS, form_const = F.FORMS, F.form_const


def rd(p): return open(os.path.join(REPO, p), encoding='utf-8').read()
def wr(p, s):
    with open(os.path.join(REPO, p), 'w', encoding='utf-8', newline='') as fh: fh.write(s)
def edit(p, marker, fn):
    s = rd(p)
    if marker in s: print('  already:', p, marker[:40]); return
    t = fn(s); assert t != s and marker in t, (p, marker)
    wr(p, t); print('  edited :', p, marker[:40])
def once(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old))
    return s.replace(old, new)
def cap(c): return ''.join(w.capitalize() for w in c.split('_'))
def sym(f): return cap(f['base']) + ('Mega' if f['kind'] == 'mega' else 'Gmax')


# ------------------------------------------------------------------------------------------------ art
def read_pal(p):
    lines = open(p).read().split()
    return [tuple(int(v) for v in lines[3 + i * 3:6 + i * 3]) for i in range(16)]

def bottom(grid):
    rows = [y for y, r in enumerate(grid) if any(r)]
    return rows[-1]

def art(f):
    base = f['base'].lower()
    if f.get('art_done'):       # drawn by another tool (cinderhall_forms/gen_art.py): only read the rows
        d = os.path.join(REPO, 'graphics', 'pokemon', f['folder'])
        fr, bk = load_index_png(os.path.join(d, 'front.png')), load_index_png(os.path.join(d, 'back.png'))
        return dict(front=fr, back=bk, pal=[], shiny=[], front_bottom=bottom(fr), back_bottom=bottom(bk))
    fr = load_rgb(os.path.join(HERE, 'src', base + '_front.png'))
    bk = load_rgb(os.path.join(HERE, 'src', base + '_back.png'))
    assert len(fr) == 64 and len(fr[0]) == 64 and len(bk) == 64 and len(bk[0]) == 64
    pal, cmap = quantize([fr, bk], 15)
    front, back = index(fr, cmap), index(bk, cmap)
    bn = read_pal(os.path.join(REPO, 'graphics', 'pokemon', base, 'normal.pal'))[1:]
    bs = read_pal(os.path.join(REPO, 'graphics', 'pokemon', base, 'shiny.pal'))[1:]
    shiny = []
    for c in pal:
        if f.get('shiny_keep_light') and lab(c)[0] > f['shiny_keep_light']:      # foam and spray stay water-white
            shiny.append(c); continue
        j = min(range(15), key=lambda k: d2(lab(c), lab(bn[k])))
        shiny.append(gba(tuple(max(0, min(255, c[k] + bs[j][k] - bn[j][k])) for k in range(3))))
    out = os.path.join(REPO, 'graphics', 'pokemon', f['folder'])
    if '--preview-only' not in sys.argv:
        os.makedirs(out, exist_ok=True)
        P, S = [BG] + pal, [BG] + shiny
        save_png(front, os.path.join(out, 'front.png'), P)
        save_png(back, os.path.join(out, 'back.png'), P)
        save_pal(os.path.join(out, 'normal.pal'), P); save_pal(os.path.join(out, 'shiny.pal'), S)
    return dict(front=front, back=back, pal=pal, shiny=shiny, front_bottom=bottom(front), back_bottom=bottom(back))

def preview(arts, path):
    S4, G = 3, 8
    out = Image.new('RGB', (G + 4 * (64 * S4 + G), G + len(arts) * (64 * S4 + G)), (196, 188, 160))
    for r, (f, a) in enumerate(arts):
        for c, (g, pal) in enumerate(((a['front'], a['pal']), (a['back'], a['pal']), (a['front'], a['shiny']), (a['back'], a['shiny']))):
            im = rgba(g, [BG] + list(pal)); im = im.resize((64 * S4, 64 * S4), 0)
            out.paste(im, (G + c * (64 * S4 + G), G + r * (64 * S4 + G)), im)
    out.save(path); print('  preview:', path)


# ------------------------------------------------------------------------------------------------ source
def base_block(s, base):
    m = re.search(r'^    \[SPECIES_%s\] =[^\n]*\n' % base, s, re.M); a = m.start(); b = s.index('\n    },\n', a) + len('\n    },\n')
    return a, b, s[a:b]

def form_block(f, a, base_text):
    C, N = form_const(f), sym(f)
    t = base_text
    t = re.sub(r'^    \[SPECIES_%s\] =[^\n]*\n' % f['base'], '    [%s] =\n' % C, t, count=1)
    if f['kind'] == 'mega':
        for key, v in zip(('baseHP', 'baseAttack', 'baseDefense', 'baseSpeed', 'baseSpAttack', 'baseSpDefense'), f['stats']):
            t, n = re.subn(r'(\.%s\s*= )\d+' % key, r'\g<1>%d' % v, t); assert n == 1, key
        t, n = re.subn(r'\.abilities = \{[^}]*\}', '.abilities = { ABILITY_%s, ABILITY_%s, ABILITY_%s }' % ((f['ability'],) * 3), t); assert n == 1
        t, n = re.subn(r'(\.expYield = )(\d+),', lambda m: m.group(1) + str(int(m.group(2)) + 40) + ',', t); assert n <= 1
    t, n = re.subn(r'\.height = \d+', '.height = %d' % f['height'], t); assert n == 1
    t, n = re.subn(r'\.weight = \d+', '.weight = %d' % f['weight'], t); assert n == 1
    desc = '\n'.join('            "%s%s"' % (l, '\\n' if i < 3 else '') for i, l in enumerate(f['description']))
    t, n = re.subn(r'\.description = COMPOUND_STRING\(\n.*?\),\n', lambda m: '.description = COMPOUND_STRING(\n%s),\n' % desc, t, flags=re.S); assert n == 1
    t = re.sub(r'        \.item(Common|Rare) = \w+,\n', '', t)
    t = re.sub(r'        \.evolutions = [^\n]*\n', '', t)
    t = re.sub(r'        \.formSpeciesIdTable = [^\n]*\n|        \.formChangeTable = [^\n]*\n', '', t)
    base_n = cap(f['base'])
    for k in ('FrontPic', 'BackPic', 'Palette', 'ShinyPalette'):
        t, n = re.subn(r'gMon%s_%s\b' % (k, base_n), 'gMon%s_%s' % (k, N), t); assert n == 1, k
    t, n = re.subn(r'\.frontPicSize = MON_COORDS_SIZE\(\d+, \d+\)', '.frontPicSize = MON_COORDS_SIZE(64, 64)', t); assert n == 1
    t, n = re.subn(r'\.backPicSize = MON_COORDS_SIZE\(\d+, \d+\)', '.backPicSize = MON_COORDS_SIZE(64, 64)', t); assert n == 1
    t, n = re.subn(r'\.frontPicYOffset = \d+', '.frontPicYOffset = %d' % (63 - a['front_bottom']), t); assert n == 1
    m = re.search(r'\.backPicYOffset = (\d+)', t); base_back_y = int(m.group(1))
    bb = bottom(load_index_png(os.path.join(REPO, 'graphics', 'pokemon', f.get('gfx', f['base'].lower()), 'back.png')))
    push = max(0, base_back_y - (63 - bb))           # how far the base's back picture sits below its last row
    t = t.replace(m.group(0), '.backPicYOffset = %d' % min(12, 63 - a['back_bottom'] + push), 1)
    t = re.sub(r'(\.backPicYOffset = \d+,)[^\n]*', r'\1', t)
    t, n = re.subn(r'\.frontAnimFrames = ANIM_FRAMES\(\n.*?\n        \),\n', '.frontAnimFrames = sAnims_SingleFramePlaceHolder,\n', t, flags=re.S); assert n == 1 or 'sAnims_SingleFramePlaceHolder' in t
    t, n = re.subn(r'        OVERWORLD\(\n.*?\n        \)\n', '', t, flags=re.S); assert n <= 1
    t = re.sub(r'        \.overworldEncounterBehavior = [^\n]*\n', '', t)
    flag = '        .isMegaEvolution = TRUE,\n' if f['kind'] == 'mega' else '        .isGigantamax = TRUE,\n'
    tables = '        .formSpeciesIdTable = s%sFormSpeciesIdTable,\n        .formChangeTable = s%sFormChangeTable,\n' % (f.get('idtable', base_n), base_n)
    t, n = re.subn(r'(        \.levelUpLearnset = )', flag + r'\1', t); assert n == 1
    t = t[:-len('    },\n')] + tables + '    },\n'
    return t + '\n'

def load_index_png(p):
    im = Image.open(p); w, h = im.size; d = list(im.getdata())
    return [d[y * w:(y + 1) * w] for y in range(64)]

def source(arts):
    # 1. species constants, after WEIRGEON (the last Cinderhall species): nothing that exists moves
    def consts(s):
        add = ''.join('    %s, // Ashen Requiem: %s form of %s (battle only)\n' % (form_const(f), 'Mega' if f['kind'] == 'mega' else 'Gigantamax', f['base']) for f in FORMS)
        return once(s, '    SPECIES_CUSTOM_END,\n', add + '    SPECIES_CUSTOM_END,\n')
    edit('include/constants/species.h', form_const(FORMS[0]) + ',', consts)

    # 2. species data
    s = rd('src/data/pokemon/species_info/ashen_families.h')
    if '[%s] =' % form_const(FORMS[0]) not in s:
        blocks = ''
        for f, a in arts:
            _, _, bt = base_block(s, f['base'])
            blocks += form_block(f, a, bt)
        s = once(s, "#ifdef __INTELLISENSE__\n};\n#endif\n",
                 '    // Ashen Requiem: the battle forms (tools/ashen/species/gimmick_forms/)\n' + blocks + "#ifdef __INTELLISENSE__\n};\n#endif\n")
        wr('src/data/pokemon/species_info/ashen_families.h', s); print('  edited : ashen_families.h (form data)')
    else: print('  already: ashen_families.h (form data)')
    # 2b. the base species get their form tables
    s = rd('src/data/pokemon/species_info/ashen_families.h'); changed = False
    for f in FORMS:
        a, b, bt = base_block(s, f['base'])
        n = cap(f['base'])
        if 's%sFormChangeTable' % n in bt: continue
        if f.get('idtable'):    # a regional form: it already points at its family's form table
            nt = bt[:-len('    },\n')] + '        .formChangeTable = s%sFormChangeTable,\n    },\n' % n
        else:
            if 's%sFormSpeciesIdTable' % n in bt: continue
            nt = bt[:-len('    },\n')] + '        .formSpeciesIdTable = s%sFormSpeciesIdTable,\n        .formChangeTable = s%sFormChangeTable,\n    },\n' % (n, n)
        s = s[:a] + nt + s[b:]; changed = True
    if changed: wr('src/data/pokemon/species_info/ashen_families.h', s); print('  edited : ashen_families.h (base form tables)')

    # 3. form tables
    own = [f for f in FORMS if not f.get('idtable')]
    sp = ''.join('static const u16 s%sFormSpeciesIdTable[] = {\n    SPECIES_%s,\n    %s,\n    FORM_SPECIES_END,\n};\n\n' % (cap(f['base']), f['base'], form_const(f)) for f in own)
    if own:
        edit('src/data/pokemon/form_species_tables.h', 's%sFormSpeciesIdTable' % cap(own[0]['base']),
             lambda s: s.rstrip('\n') + '\n\n// Ashen Requiem: the Cinderhall battle forms (tools/ashen/species/gimmick_forms/)\n' + sp)
    s = rd('src/data/pokemon/form_species_tables.h'); ch0 = s
    for f in FORMS:
        if not f.get('idtable') or '    %s,\n' % form_const(f) in s: continue
        a = s.index('s%sFormSpeciesIdTable[]' % f['idtable']); b = s.index('    FORM_SPECIES_END,', a)
        s = s[:b] + '    %s,\n' % form_const(f) + s[b:]
    if s != ch0: wr('src/data/pokemon/form_species_tables.h', s); print('  edited : form_species_tables.h (family tables)')
    ch = ''
    for f in FORMS:
        how = ('{FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM,    %s, ITEM_%s},' % (form_const(f), f.get('trigger') or f['stone']) if f['kind'] == 'mega'
               else '{FORM_CHANGE_BATTLE_GIGANTAMAX, %s},' % form_const(f))
        ch += ('static const struct FormChange s%sFormChangeTable[] =\n{\n    %s\n    {FORM_CHANGE_FAINT,      SPECIES_%s},\n'
               '    {FORM_CHANGE_END_BATTLE, SPECIES_%s},\n    {FORM_CHANGE_TERMINATOR},\n};\n\n') % (cap(f['base']), how, f['base'], f['base'])
    edit('src/data/pokemon/form_change_tables.h', 's%sFormChangeTable' % cap(FORMS[0]['base']),
         lambda s: once(s, '#undef WHEN_LEARNED\n', '// Ashen Requiem: the Cinderhall battle forms (tools/ashen/species/gimmick_forms/)\n' + ch + '#undef WHEN_LEARNED\n'))

    # 4. graphics (the menu icon, cry and footprint are the base's)
    g = ''
    for f in FORMS:
        N, D = sym(f), f['folder']
        g += ('    const u32 gMonFrontPic_%s[] = INCGFX_U32("graphics/pokemon/%s/front.png", ".4bpp.smol");\n'
              '    const u16 gMonPalette_%s[] = INCGFX_U16("graphics/pokemon/%s/normal.pal", ".gbapal");\n'
              '    const u32 gMonBackPic_%s[] = INCGFX_U32("graphics/pokemon/%s/back.png", ".4bpp.smol");\n'
              '    const u16 gMonShinyPalette_%s[] = INCGFX_U16("graphics/pokemon/%s/shiny.pal", ".gbapal");\n\n') % (N, D, N, D, N, D, N, D)
    edit('src/data/graphics/pokemon.h', 'gMonFrontPic_%s[' % sym(FORMS[0]),
         lambda s: once(s, '    const u32 gMonFrontPic_Egg[]', g + '    const u32 gMonFrontPic_Egg[]'))

    # 5. Mega Stones
    megas = [f for f in FORMS if f['kind'] == 'mega' and f.get('stone')]
    def item_consts(s):
        add = ''.join('    ITEM_%s = %d, // Ashen Requiem: %s\'s Mega Stone (gimmick_forms)\n' % (f['stone'], f['stone_id'], cap(f['base'])) for f in megas)
        return once(s, '\n    ITEMS_COUNT,', add + '\n    ITEMS_COUNT,')
    if megas: edit('include/constants/items.h', 'ITEM_%s =' % megas[0]['stone'], item_consts)
    def items(s):
        add = ''
        for f in megas:
            add += ('\n    [ITEM_%s] =\n    {\n        .name = ITEM_NAME("%s"),\n        .price = 0,\n'
                    '        .holdEffect = HOLD_EFFECT_MEGA_STONE,\n        .description = COMPOUND_STRING(\n'
                    '            "This stone enables\\n"\n            "%s to Mega\\n"\n            "Evolve in battle."),\n'
                    '        .pocket = POCKET_ITEMS,\n        .sortType = ITEM_TYPE_MEGA_STONE,\n        .type = ITEM_USE_BAG_MENU,\n'
                    '        .fieldUseFunc = ItemUseOutOfBattle_CannotUse,\n        .flingPower = 80,\n'
                    '        .iconPic = gItemIcon_%s,\n        .iconPalette = gItemIconPalette_%s,\n    },\n') % (
                        f['stone'], f['stone_name'], cap(f['base']), f['stone_icon'], f['stone_icon'])
        i = s.index('\n};\n\n#undef ITEM_NAME')
        return s[:i] + add + s[i:]
    if megas: edit('src/data/items.h', '[ITEM_%s]' % megas[0]['stone'], items)

    # 6. G-Max moves: after G-Max Rapid Flow (Max Moves are never saved, so they may grow), copies of a vanilla one
    gmax = [f for f in FORMS if f['kind'] == 'gmax']
    def move_consts(s):
        add = ''.join('    MOVE_G_MAX_%s, // Ashen Requiem: %s\n' % (f['gmax'], f['gmax_name']) for f in gmax)
        m = re.search(r'    LAST_MAX_MOVE = (MOVE_\w+),', s)
        return s[:m.start()] + add + '    LAST_MAX_MOVE = MOVE_G_MAX_%s,' % gmax[-1]['gmax'] + s[m.end():]
    edit('include/constants/moves.h', 'MOVE_G_MAX_%s,' % gmax[0]['gmax'], move_consts)
    def moves(s):
        add = ''
        for f in gmax:
            m = re.search(r'\n    \[MOVE_G_MAX_%s\] =\n    \{\n.*?\n    \},\n' % f['like'], s, re.S); assert m, f['like']
            e = m.group(0).replace('[MOVE_G_MAX_%s]' % f['like'], '[MOVE_G_MAX_%s]' % f['gmax'], 1)
            e, n = re.subn(r'\.name = COMPOUND_STRING\("[^"]*"\)', '.name = COMPOUND_STRING("%s")' % f['gmax_name'], e); assert n == 1
            e, n = re.subn(r'\.description = COMPOUND_STRING\(\n\s*"[^"]*"\n\s*"[^"]*"\),[^\n]*',
                           lambda m: '.description = COMPOUND_STRING(\n            "%s\\n"\n            "%s"),' % f['gmax_desc'], e); assert n == 1, f['gmax']
            e, n = re.subn(r'\.type = TYPE_\w+', '.type = TYPE_%s' % f['gmax_type'], e); assert n == 1
            add += e
        last = 'MOVE_G_MAX_RAPID_FLOW' if FORMS_FILE == 'forms.py' else 'MOVE_G_MAX_FLOODGATE'   # after the last batch
        i = s.index('\n    [%s] =' % last)
        j = s.index('\n    },\n', i) + len('\n    },\n')
        return s[:j] + '\n    // Ashen Requiem: the Cinderhall G-Max moves (tools/ashen/species/gimmick_forms/)' + add + s[j:]
    edit('src/data/moves_info.h', '[MOVE_G_MAX_%s]' % gmax[0]['gmax'], moves)
    def table(s):
        add = ''.join('    {%-40s TYPE_%-12s MOVE_G_MAX_%s}, // Ashen Requiem\n' % (form_const(f) + ',', f['gmax_type'] + ',', f['gmax']) for f in gmax)
        i = s.index('static const struct GMaxMove sGMaxMoveTable[] =')
        j = s.index('\n};', i)
        return s[:j + 1] + add + s[j + 1:]
    edit('src/battle_dynamax.c', 'MOVE_G_MAX_%s}' % gmax[0]['gmax'], table)

    # 7. the save layout lock: the forms' ids (a form is never saved, but every id after it would move with it)
    def pin(s):
        ms = list(re.finditer(r'STATIC_ASSERT\(SPECIES_\w+ == \d+ && NATIONAL_DEX_\w+ == \d+, AshenSpeciesMoved_\w+\);\n', s))
        add = '// The battle forms (Mega / Gigantamax, Dec 2026): never saved, pinned so the ids after them stay put.\n'
        add += ''.join('STATIC_ASSERT(%s == %d, AshenSpeciesMoved_%s);\n' % (form_const(f), f['id'], sym(f)) for f in FORMS)
        add += ''.join('STATIC_ASSERT(ITEM_%s == %d, AshenItemMoved_%s);\n' % (f['stone'], f['stone_id'], f['stone_name']) for f in megas)
        return s[:ms[-1].end()] + add + s[ms[-1].end():]
    edit('src/save.c', 'AshenSpeciesMoved_%s)' % sym(FORMS[0]), pin)


def main():
    arts = [(f, art(f)) for f in FORMS]
    for f, a in arts:
        print('  %-26s front rows to %d, back rows to %d' % (form_const(f), a['front_bottom'], a['back_bottom']))
    path = next((x[len('--preview='):] for x in sys.argv[1:] if x.startswith('--preview=')), None)
    if path: preview(arts, path)
    if '--art-only' in sys.argv or '--preview-only' in sys.argv: return
    source(arts)
    print('done')


if __name__ == '__main__':
    main()
