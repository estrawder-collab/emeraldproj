"""Add Cinderhall species to the source from their data files (tools/ashen/species/<name>/species.py): constants, data,
learnsets, graphics lines, map-sprite table, Pokedex orders, their wild places, cries and their lines in the save
layout lock. Re-runnable: every edit looks for its own marker first, so a species that is already in is left alone.
    python3 tools/ashen/species/add_species.py [REPO] [name ...]        (no names = every folder with a species.py)
    python3 tools/ashen/species/add_species.py [REPO] --refresh [--check] [name ...]
An evolved form says `evolves_from=(BASE, level)` and needs no home; its base gets the evolution line.
--refresh rewrites what a species that is already in may change without touching a save: its data block (stats, catch
rate, Exp., EV yield, held items, text, picture placement, the level it evolves at), its level-up moves and its
teachable list, all from species.py. Ids, Pokedex numbers and wild places are never touched. --check only reports.
Before it: <name>/art.py (graphics) and make_cries.py (cry sample). MOURNAVEN, the first one, was added by its own
script (mournaven/apply_species.py); every later species goes AFTER the ones already there: ids and Pokedex numbers
are inside saved POKeMON, so nothing that has been played may move (docs/ashen_requiem/save_layout.md)."""
import sys, os, re, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
def is_repo(d): return os.path.isfile(os.path.join(d, 'include', 'constants', 'species.h'))   # a species name can be a folder too
REPO = args[0] if args and is_repo(args[0]) else os.path.abspath(os.path.join(HERE, '..', '..', '..'))
NAMES = [a for a in args if not is_repo(a)]

def rd(p): return open(os.path.join(REPO, p), encoding='utf-8').read()
def wr(p, s):
    with open(os.path.join(REPO, p), 'w', encoding='utf-8', newline='') as f: f.write(s)
def edit(p, marker, fn):
    s = rd(p)
    if marker in s: print('  already:', p); return
    t = fn(s); assert t != s and marker in t, (p, marker)
    wr(p, t); print('  edited :', p)
def once(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old))
    return s.replace(old, new)
def px_width(text):
    """a line's width in FONT_NORMAL, as the Pokedex page draws it (224 at most: test "Species dex entries fit")"""
    if not hasattr(px_width, 'w'):
        px_width.w = [int(v) for v in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\};', rd('src/fonts.c'), re.S).group(1))]
        px_width.cm = {}
        for line in rd('charmap.txt').split('\n'):
            m = re.match(r"'(.+)'\s*=\s*([0-9A-Fa-f]{2})\s*$", line.strip())
            if m: px_width.cm.setdefault("'" if m.group(1) == "\\'" else m.group(1), int(m.group(2), 16))
    return sum(px_width.w[px_width.cm[c]] if c in px_width.cm else 6 for c in text)
def load(name):
    spec = importlib.util.spec_from_file_location('species_' + name, os.path.join(HERE, name, 'species.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.SPECIES

def all_names():
    return [d for d in sorted(os.listdir(HERE)) if os.path.exists(os.path.join(HERE, d, 'species.py'))]
def grown_forms(const):
    """[(level, CONST)] of the forms that say evolves_from=(const, level), in id order"""
    out = []
    for n in all_names():
        sp = load(n); e = sp.get('evolves_from')
        if e and e[0] == const: out.append((sp['id'], e[1], sp['const']))
    return [(lv, c) for _, lv, c in sorted(out)]
def battle_forms(const):
    """the Mega / Gigantamax forms of a species (gimmick_forms/forms.py, added by gimmick_forms/gen.py)"""
    p = os.path.join(HERE, 'gimmick_forms', 'forms.py')
    if not os.path.isfile(p): return []
    spec = importlib.util.spec_from_file_location('ashen_forms', p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.of_base(const)
def level_up_text(sp):
    return ('\nstatic const struct LevelUpMove s%sLevelUpLearnset[] = {\n' % sp['name']
            + ''.join('    LEVEL_UP_MOVE(%2d, MOVE_%s),\n' % lm for lm in sp['level_up']) + '    LEVEL_UP_END\n};\n')
def teachable_text(sp):
    return '  "%s": [\n' % sp['const'] + ',\n'.join('    "MOVE_%s"' % m for m in sorted(set(sp['teachable']))) + '\n  ]'

def data_block(sp):
    C, N = sp['const'], sp['name']
    ev = ''.join('        .evYield_%s = %d,\n' % e for e in sp['ev'])
    frames = ''.join('            ANIMCMD_FRAME(%d, %d),\n' % f for f in sp['front_frames'])
    desc = '\n'.join('            "%s%s"' % (l, '\\n' if i < 3 else '') for i, l in enumerate(sp['description']))
    items = ''.join('        .item%s = ITEM_%s,\n' % (k, sp[f]) for k, f in (('Common', 'item_common'), ('Rare', 'item_rare')) if sp.get(f))
    note = ' // ' + sp['back_y_note'] if sp.get('back_y_note') else ''
    evos = grown_forms(C)
    evo = '        .evolutions = EVOLUTION(%s),\n' % ', '.join('{EVO_LEVEL, %d, SPECIES_%s}' % e for e in evos) if evos else ''
    if battle_forms(C):        # a Mega / Gigantamax form (gimmick_forms/forms.py): the base carries the form tables
        evo += '        .formSpeciesIdTable = s%sFormSpeciesIdTable,\n        .formChangeTable = s%sFormChangeTable,\n' % (N, N)
    return f'''    [SPECIES_{C}] =
    {{
        .baseHP        = {sp['hp']},
        .baseAttack    = {sp['attack']},
        .baseDefense   = {sp['defense']},
        .baseSpeed     = {sp['speed']},
        .baseSpAttack  = {sp['sp_attack']},
        .baseSpDefense = {sp['sp_defense']},
        .types = MON_TYPES({', '.join('TYPE_' + t for t in sp['types'])}),
        .catchRate = {sp['catch_rate']},
        .expYield = {sp['exp_yield']},
{ev}{items}        .genderRatio = PERCENT_FEMALE({sp['female']}),
        .eggCycles = {sp['egg_cycles']},
        .friendship = {sp['friendship']},
        .growthRate = {sp['growth']},
        .eggGroups = MON_EGG_GROUPS({', '.join('EGG_GROUP_' + g for g in sp['egg_groups'])}),
        .abilities = {{ {', '.join('ABILITY_' + a for a in sp['abilities'])} }},
        .bodyColor = BODY_COLOR_{sp['body_color']},
        .speciesName = _("{N}"),
        .cryId = CRY_{C},
        .natDexNum = NATIONAL_DEX_{C},
        .categoryName = _("{sp['category']}"),
        .height = {sp['height']},
        .weight = {sp['weight']},
        .description = COMPOUND_STRING(
{desc}),
        .pokemonScale = {sp['pokemon_scale']},
        .pokemonOffset = {sp['pokemon_offset']},
        .trainerScale = {sp['trainer_scale']},
        .trainerOffset = {sp['trainer_offset']},
        .frontPic = gMonFrontPic_{N},
        .frontPicSize = MON_COORDS_SIZE({sp['front_size'][0]}, {sp['front_size'][1]}),
        .frontPicYOffset = {sp['front_y']},
        .frontAnimFrames = ANIM_FRAMES(
{frames}        ),
        .frontAnimId = {sp['front_anim']},
        .enemyMonElevation = {sp['elevation']},
        .backPic = gMonBackPic_{N},
        .backPicSize = MON_COORDS_SIZE({sp['back_size'][0]}, {sp['back_size'][1]}),
        .backPicYOffset = {sp['back_y']},{note}
        .backAnimId = {sp['back_anim']},
        .palette = gMonPalette_{N},
        .shinyPalette = gMonShinyPalette_{N},
        .iconSprite = gMonIcon_{N},
        .iconPalIndex = {sp['icon_pal']},
        .pokemonJumpType = {sp['jump']},
        SHADOW({sp['shadow'][0]}, {sp['shadow'][1]}, {sp['shadow'][2]})
        FOOTPRINT({N})
        OVERWORLD(
            sPicTable_{N},
            SIZE_32x32,
            {sp['ow_shadow']},
            {sp['tracks']},
            sAnimTable_Following,
            gOverworldPalette_{N},
            gShinyOverworldPalette_{N}
        )
        .overworldEncounterBehavior = {sp['behaviour'][0]}, // {sp['behaviour'][1]}
        .levelUpLearnset = s{N}LevelUpLearnset,
        .teachableLearnset = s{N}TeachableLearnset,
{evo}    }},

'''

def add(name):
    sp = load(name)
    C, N, F = sp['const'], sp['name'], sp['folder']
    print('%s (SPECIES_%s)' % (N, C))
    # ---- checks before anything is touched
    moves_h = rd('include/constants/moves.h')
    wanted = [m for _, m in sp['level_up']] + list(sp['teachable'])
    missing = sorted(set(m for m in wanted if not re.search(r'\bMOVE_%s\b' % m, moves_h)))
    assert not missing, ('no such move', missing)
    assert any(l == 1 for l, _ in sp['level_up']), 'needs a move at level 1 (a wild one must never be left with none)'
    evo = sp.get('evolves_from')              # (base species, level): an evolved form, added like any other species
    if evo: assert os.path.exists(os.path.join(HERE, evo[0].lower(), 'species.py')), ('no such base species', evo[0])
    assert len(sp['description']) == 4 and all(len(l) <= 42 for l in sp['description']), [len(l) for l in sp['description']]
    assert all(px_width(l) <= 224 for l in sp['description']), ('a Pokedex line is wider than the page', [px_width(l) for l in sp['description']])
    assert len(N) <= 12 and len(sp['category']) <= 12
    for f in ('anim_front.png', 'back.png', 'normal.pal', 'shiny.pal', 'icon.png', 'footprint.png', 'overworld.png',
              'overworld_normal.pal', 'overworld_shiny.pal'):
        assert os.path.exists(os.path.join(REPO, 'graphics', 'pokemon', F, f)), 'run %s/art.py first: no %s' % (F, f)
    assert os.path.exists(os.path.join(REPO, 'sound', 'direct_sound_samples', 'cries', F + '.wav')), 'run make_cries.py first'

    # 1. species constant: the last one before SPECIES_CUSTOM_END, so no id that exists moves
    edit('include/constants/species.h', 'SPECIES_%s,' % C, lambda s: once(s,
        "    SPECIES_CUSTOM_END,\n", "    SPECIES_%s, // Ashen Requiem: %s (Cinderhall original)\n    SPECIES_CUSTOM_END,\n" % (C, sp['what'])))

    # 2. Pokedex number: after the last one; NATIONAL_DEX_COUNT follows
    def dex(s):
        m = re.search(r'    (NATIONAL_DEX_\w+), // Ashen Requiem\n\};', s); assert m, 'no Ashen entry closes the Pokedex list'
        last = m.group(1)
        s = s[:m.start()] + '    %s, // Ashen Requiem\n    NATIONAL_DEX_%s, // Ashen Requiem\n};' % (last, C) + s[m.end():]
        return once(s, '    #define NATIONAL_DEX_COUNT  %s // Ashen Requiem: was PECHARUNT' % last,
                    '    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_%s // Ashen Requiem: was PECHARUNT' % C)
    edit('include/constants/pokedex.h', 'NATIONAL_DEX_%s,' % C, dex)

    # 3. species data: appended to the Cinderhall family file
    edit('src/data/pokemon/species_info/ashen_families.h', '[SPECIES_%s]' % C, lambda s: once(s,
        "#ifdef __INTELLISENSE__\n};\n#endif\n", data_block(sp) + "#ifdef __INTELLISENSE__\n};\n#endif\n"))

    # 4. level-up moves
    lvl = level_up_text(sp)
    edit('src/data/pokemon/level_up_learnsets/ashen.h', 's%sLevelUpLearnset' % N, lambda s: s.rstrip('\n') + '\n' + lvl)

    # 5. every move it may be taught (TMs / tutors are picked from this list at build time)
    def learn(s):
        body = s.rstrip(); assert body.endswith('}')
        body = body[:-1].rstrip(); assert body.endswith(']')
        return body + ',\n' + teachable_text(sp) + '\n}'
    edit('src/data/pokemon/all_learnables.json', '"%s"' % C, learn)
    json.loads(rd('src/data/pokemon/all_learnables.json'))

    # 6. graphics
    gfx = f'''    const u32 gMonFrontPic_{N}[] = INCGFX_U32("graphics/pokemon/{F}/anim_front.png", ".4bpp.smol");
    const u16 gMonPalette_{N}[] = INCGFX_U16("graphics/pokemon/{F}/normal.pal", ".gbapal");
    const u32 gMonBackPic_{N}[] = INCGFX_U32("graphics/pokemon/{F}/back.png", ".4bpp.smol");
    const u16 gMonShinyPalette_{N}[] = INCGFX_U16("graphics/pokemon/{F}/shiny.pal", ".gbapal");
    const u8 gMonIcon_{N}[] = INCGFX_U8("graphics/pokemon/{F}/icon.png", ".4bpp.rlfast");  // 1.18: icons are rl-fast compressed
#if P_FOOTPRINTS
    const u8 gMonFootprint_{N}[] = INCGFX_U8("graphics/pokemon/{F}/footprint.png", ".1bpp");
#endif //P_FOOTPRINTS
#if OW_POKEMON_OBJECT_EVENTS
    const u32 gObjectEventPic_{N}[] = INCGFX_COMP("graphics/pokemon/{F}/overworld.png", ".4bpp", "-mwidth 4 -mheight 4");
#if OW_PKMN_OBJECTS_SHARE_PALETTES == FALSE
    const u16 gOverworldPalette_{N}[] = INCGFX_U16("graphics/pokemon/{F}/overworld_normal.pal", ".gbapal");
    const u16 gShinyOverworldPalette_{N}[] = INCGFX_U16("graphics/pokemon/{F}/overworld_shiny.pal", ".gbapal");
#endif //OW_PKMN_OBJECTS_SHARE_PALETTES
#endif //OW_POKEMON_OBJECT_EVENTS

'''
    edit('src/data/graphics/pokemon.h', 'gMonFrontPic_%s[' % N, lambda s: once(s,
        '    const u32 gMonFrontPic_Egg[]', gfx + '    const u32 gMonFrontPic_Egg[]'))
    pic = 'static const struct SpriteFrameImage sPicTable_%s[] = {\n    overworld_ascending_frames(gObjectEventPic_%s, 4, 4),\n};\n\n' % (N, N)
    def pics(s):
        i = s.rindex('#endif //OW_POKEMON_OBJECT_EVENTS')
        return s[:i] + pic + s[i:]
    edit('src/data/object_events/object_event_pic_tables_followers.h', 'sPicTable_%s[' % N, pics)

    # 7. Pokedex sort orders: by name, and into the weight / height group it belongs to
    def orders(s):
        lines = s.split('\n')
        def bounds(name):
            a = next(i for i, l in enumerate(lines) if l.startswith('const ') and (' ' + name + '[') in l)   # 1.18: const enum NationalDexOrder
            return a, next(i for i in range(a, len(lines)) if lines[i].startswith('};'))
        entry = '    NATIONAL_DEX_%s,' % C
        # alphabetical: before the first name that sorts after it
        a, b = bounds('gPokedexOrder_Alphabetical')
        for i in range(a + 2, b):
            m = re.match(r'\s*NATIONAL_DEX_(\w+),', lines[i])
            if m and m.group(1) > C: lines.insert(i, entry); break
        else: lines.insert(b, entry)
        # weight (kg) and height (m): the end of the last group that is not above it
        for name, value, pat in (('gPokedexOrder_Weight', sp['weight'] / 10.0, r'\s*// .*?([\d.]+) kg\s*$'),
                                 ('gPokedexOrder_Height', sp['height'] / 10.0, r'\s*// .*?([\d.]+)m\s*$')):
            a, b = bounds(name)
            groups = [(i, float(re.match(pat, lines[i]).group(1))) for i in range(a, b) if re.match(pat, lines[i]) and ' - ' not in lines[i]]
            nxt = next((i for i, v in groups if v > value + 1e-9), b)      # the first group above it
            lines.insert(nxt, entry)
        return '\n'.join(lines)
    edit('src/data/pokemon/pokedex_orders.h', 'NATIONAL_DEX_%s,' % C, orders)

    # 8. where it lives: the first two free places of its home's NEW ROW of land places (it takes nobody's place, the
    #    classic twelve stay as they are: docs/ashen_requiem/cinderhall_species.md). A list's first Cinderhall
    #    species gets places 12 and 13 (4% + 4%), its second one places 14 and 15 (2% + 2%: half as common)
    #    `home` = (map, lowest level, highest level); `homes` = several of them, for a species that lives on two
    #    floors of one place or in a postgame area whose list changes with the ending (the SEAL ending reads the
    #    unused Route 115 / 119 / 116 entries for North Reach / Mirewood / Old Cinderhall, src/wild_encounter.c)
    #    `water_homes` = the same for a species that lives in the water: it takes the two new places of that map's
    #    WATER list (places 5 and 6, 4% + 4%; a water list has room for one Cinderhall species)
    land = sp.get('homes') or ((sp['home'],) if sp.get('home') else ())
    water = sp.get('water_homes') or ()
    assert land or water or evo, 'a species needs a home: home= / homes= (land) or water_homes= (or evolves_from=)'
    for kind, homes, lo_n, hi_n in (('land_mons', land, 12, 16), ('water_mons', water, 5, 5)):
        for home, lo, hi in homes:
            s = rd('src/data/wild_encounters.json')
            assert '"classic_slots"' in s[s.index('"type": "%s"' % kind):s.index('"encounter_rates"', s.index('"type": "%s"' % kind))], 'this build has no new places in ' + kind
            # a route's night list (gen_night_wild.py, label *_Night) is skipped: re-run gen_night_wild.py afterwards
            day = [m.start() for m in re.finditer(r'"map": "%s",\s*"base_label": "(?![^"]*_Night")' % home, s)]
            assert len(day) == 1, (home, 'is in the wild lists %d times' % len(day))
            a = day[0]; nxt = s.find('"map":', a + 1); nxt = len(s) if nxt < 0 else nxt
            k = s.find('"%s"' % kind, a)
            assert 0 <= k < nxt, (home, 'has no', kind)
            b = s.index(']', s.index('"mons"', k))
            if 'SPECIES_%s"' % C in s[k:b]: print('  already: src/data/wild_encounters.json (%s, %s)' % (home, kind)); continue
            n = s[k:b].count('"species"'); assert lo_n <= n <= hi_n, (home, kind, n, 'places: no room for another Cinderhall species')
            e = ',\n              {\n                "min_level": %d,\n                "max_level": %d,\n                "species": "SPECIES_%s"\n              }' % (lo, hi, C)
            end = s.rindex('}', k, b) + 1
            wr('src/data/wild_encounters.json', s[:end] + e * 2 + s[end:]); print('  edited : src/data/wild_encounters.json (%s, %s)' % (home, kind))
    json.loads(rd('src/data/wild_encounters.json'))

    # 9. its cry (sample: sound/direct_sound_samples/cries/<folder>.wav, made by make_cries.py)
    edit('include/constants/cries.h', 'CRY_%s,' % C, lambda s: once(s, "    CRY_COUNT,", "    CRY_%s, // Ashen Requiem\n    CRY_COUNT," % C))
    def cry_tables(s):
        for kind in ('cry', 'cry_reverse'):
            ms = list(re.finditer(r'\t%s Cry_\w+ @ Ashen Requiem\n' % kind, s)); assert ms, kind
            s = s[:ms[-1].end()] + '\t%s Cry_%s @ Ashen Requiem\n' % (kind, N) + s[ms[-1].end():]
        return s
    edit('sound/cry_tables.inc', 'Cry_%s ' % N, cry_tables)
    def cry_data(s):
        ms = list(re.finditer(r'Cry_\w+:: @ Ashen Requiem\n\.if TESTING == FALSE\n\t\.incbin "[^"]+"\n\.endif\n', s)); assert ms
        add = '\n\t.align 2\nCry_%s:: @ Ashen Requiem\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/%s.bin"\n.endif\n' % (N, F)
        return s[:ms[-1].end()] + add + s[ms[-1].end():]
    edit('sound/direct_sound_data.inc', 'Cry_%s::' % N, cry_data)

    # 9b. an evolved form: its base form learns to evolve (one line in the base's data block)
    if evo:
        base = load(evo[0].lower())
        line = '        .evolutions = EVOLUTION({EVO_LEVEL, %d, SPECIES_%s}),\n' % (evo[1], C)
        anchor = '        .teachableLearnset = s%sTeachableLearnset,\n' % base['name']
        edit('src/data/pokemon/species_info/ashen_families.h', 'EVO_LEVEL, %d, SPECIES_%s}' % (evo[1], C), lambda s: once(s, anchor, anchor + line))

    # 10. the save layout lock: its id and Pokedex number, one line, never edited afterwards
    def pin(s):
        ms = list(re.finditer(r'STATIC_ASSERT\(SPECIES_\w+ == \d+ && NATIONAL_DEX_\w+ == \d+, AshenSpeciesMoved_\w+\);\n', s)); assert ms
        return s[:ms[-1].end()] + 'STATIC_ASSERT(SPECIES_%s == %d && NATIONAL_DEX_%s == %d, AshenSpeciesMoved_%s);\n' % (C, sp['id'], C, sp['dex'], N) + s[ms[-1].end():]
    edit('src/save.c', 'AshenSpeciesMoved_%s)' % N, pin)

def checks(sp):
    """what must hold for any species' data, new or refreshed"""
    moves_h = rd('include/constants/moves.h'); items_h = rd('include/constants/items.h')
    wanted = [m for _, m in sp['level_up']] + list(sp['teachable'])
    missing = sorted(set(m for m in wanted if not re.search(r'\bMOVE_%s\b' % m, moves_h)))
    assert not missing, ('no such move', missing)
    for f in ('item_common', 'item_rare'):
        assert not sp.get(f) or re.search(r'\bITEM_%s\b' % sp[f], items_h), ('no such item', sp[f])
    assert any(l == 1 for l, _ in sp['level_up']), 'needs a move at level 1 (a wild one must never be left with none)'
    assert len(sp['description']) == 4 and all(len(l) <= 42 for l in sp['description']), [len(l) for l in sp['description']]
    assert all(px_width(l) <= 224 for l in sp['description']), ('a Pokedex line is wider than the page', [px_width(l) for l in sp['description']])
    assert len(sp['name']) <= 12 and len(sp['category']) <= 12
    assert sum(n for _, n in sp['ev']) <= 3

def refresh(name, check_only=False):
    """rewrite the data block, the level-up list and the teachable list of a species that is already in"""
    sp = load(name); C, N = sp['const'], sp['name']
    checks(sp)
    changed = []
    def put(p, s, t, what):
        if s == t: return
        changed.append(what)
        if not check_only: wr(p, t)
    p = 'src/data/pokemon/species_info/ashen_families.h'; s = rd(p)
    a = s.index('    [SPECIES_%s] =\n' % C); b = s.index('\n    },\n\n', a) + len('\n    },\n\n')
    put(p, s, s[:a] + data_block(sp) + s[b:], 'data')
    p = 'src/data/pokemon/level_up_learnsets/ashen.h'; s = rd(p)
    m = re.search(r'\nstatic const struct LevelUpMove s%sLevelUpLearnset\[\] = \{\n.*?\n\};\n' % N, s, re.S); assert m, N
    put(p, s, s[:m.start()] + level_up_text(sp) + s[m.end():], 'level-up moves')
    p = 'src/data/pokemon/all_learnables.json'; s = rd(p)
    m = re.search(r'  "%s": \[\n.*?\n  \]' % C, s, re.S); assert m, C
    put(p, s, s[:m.start()] + teachable_text(sp) + s[m.end():], 'teachable moves')
    if not check_only and 'teachable moves' in changed: json.loads(rd(p))
    print('%-12s %s' % (N, ('would change: ' if check_only else 'changed: ') + ', '.join(changed) if changed else 'as it is'))
    return changed

if __name__ == '__main__':
    if '--refresh' in sys.argv:
        names = NAMES or all_names()
        n = sum(1 for nm in sorted(names, key=lambda n: load(n)['id']) if refresh(nm, '--check' in sys.argv))
        print('%d of %d species %s' % (n, len(names), 'differ from their species.py' if '--check' in sys.argv else 'rewritten'))
        sys.exit(1 if n and '--check' in sys.argv else 0)
    names = NAMES or all_names()
    for n in sorted(names, key=lambda n: load(n)['id']):      # in id order: each goes after the one before
        add(n)
    # HAWSER on SALTGATE's quay tells the player about every Cinderhall original: a new one needs its rumour
    hawser = rd('tools/ashen/gen_newcomers.py') if os.path.isfile(os.path.join(REPO, 'tools/ashen/gen_newcomers.py')) else ''
    quiet = [load(n)['const'] for n in names if "('%s'," % load(n)['const'] not in hawser and not load(n).get('evolves_from')]   # an evolved form is its base's kind
    if hawser and quiet:
        print('NEXT: HAWSER has no rumour for %s: add a row to KINDS in tools/ashen/gen_newcomers.py and re-run it' % ', '.join(quiet))
    print('done')
