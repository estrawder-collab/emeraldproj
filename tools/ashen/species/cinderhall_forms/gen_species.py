"""Ashen Requiem: the eight Cinderhall regional forms as species (Jan 2027). Re-runnable (every edit looks for its marker).
    python3 tools/ashen/species/cinderhall_forms/gen_species.py
Numbers from the owner's implementation spec (project doc "implementation specs (owner)"); learnsets from "regional form
learnset drafts" (moves that don't exist yet are dropped and listed); art from gen_art.py (graphics wired by
tools/ashen/gen_form_gfx.py). A form shares its base's Pokedex number, cry, footprint, teachable list and map sprite
(follower / overworld wild POKeMON look like the base until map sprites are drawn). Not yet: the pre-evolution forms
(Koffing, Grimer, Paras, Rookidee, Tangela, Chinchou, Cubone, Porygon), the custom hidden abilities (FALLOUT AURA,
MYCELIAL NETWORK, SLAG SCATTER, CHERENKOV GLOW, BIT ROT: written Jan 2027), the Megas / G-Max forms.
Ids after the Cinderhall originals, pinned in src/save.c (a form is saved by its species id)."""
import os, re, sys
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
def rd(p): return open(os.path.join(REPO, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(REPO, p), 'w', encoding='utf-8').write(s)
def once(s, old, new):
    assert s.count(old) == 1, old[:60]
    return s.replace(old, new)

FIRST_ID = 1634
# base, symbol, stats HP/Atk/Def/Spe/SpA/SpD, types, abilities, rare item, colour, category, height, weight, description
FORMS = [
    dict(base='WEEZING', sym='Weezing', stats=(70, 85, 120, 55, 95, 75), types=('POISON', 'STEEL'),
         abil=('LEVITATE', 'FALLOUT_AURA', 'NEUTRALIZING_GAS'), item='DIM_CORE_SHARD', color='GRAY', cat='Reactor Leak',
         h=13, w=420, desc=("Melted lab glass and hazard plating", "fused into its shell near THE KILN.",
                            "The isotopes venting from its cracked", "core eat through solid steel.")),
    dict(base='MUK', sym='Muk', stats=(105, 80, 85, 50, 95, 85), types=('POISON', 'WATER'),
         abil=('STORM_DRAIN', 'CORROSION', 'VOLT_ABSORB'), item=None, color='BLACK', cat='Oil Slick',
         h=12, w=520, desc=("It pools in the BRINEWORKS' drains.", "Copper wire and glowing algae ride",
                            "in its slick, and it throws sparks", "whenever rain falls on it.")),
    dict(base='PARASECT', sym='Parasect', stats=(75, 95, 85, 35, 70, 90), types=('BUG', 'GHOST'),
         abil=('EFFECT_SPORE', 'ILLUMINATE', 'MYCELIAL_NETWORK'), item=None, color='BLUE', cat='Lantern Cap',
         h=10, w=300, desc=("The bug beneath died long ago. Its", "hollow cap glows blue-green at night",
                            "and walks on, carried by the spores", "that grew through MIREWOOD's dead.")),
    dict(base='SKARMORY', sym='Skarmory', stats=(65, 95, 125, 75, 40, 65), types=('STEEL', 'FIRE'),
         abil=('WEAK_ARMOR', 'HEATPROOF', 'SLAG_SCATTER'), item=None, color='BROWN', cat='Rebar Bird',
         h=17, w=560, desc=("Its feathers are rebar and sheet", "metal from RUSTLINE's yards. Each", "beat of its wings sheds embers and",
                            "a fine rain of rust dust.")),
    dict(base='LANTURN', sym='Lanturn', stats=(115, 55, 65, 72, 88, 65), types=('WATER', 'DARK'),
         abil=('PRESSURE', 'DAZZLING', 'CHERENKOV_GLOW'), item=None, color='PURPLE', cat='Deep Angler',
         h=12, w=240, desc=("It grew in the reactor runoff under", "HALCYON BAY. Its ribs glow violet",
                            "through its skin, and its cracked lures", "shine like floodlights in the deep.")),
    dict(base='MAROWAK', sym='Marowak', stats=(65, 85, 110, 50, 50, 85), types=('GROUND', 'GHOST'),
         abil=('CURSED_BODY', 'ROCK_HEAD', 'PERISH_BODY'), item='THICK_CLUB', color='GRAY', cat='Vigil Keeper',
         h=10, w=450, desc=("It wears a cracked gas-mask skull and", "carries a club of charred beam that",
                            "never stops smouldering. It keeps watch", "over OLD CINDERHALL's empty houses.")),
    dict(base='PORYGON_Z', sym='PorygonZ', stats=(85, 80, 70, 95, 135, 70), types=('ELECTRIC', 'GHOST'),
         abil=('DOWNLOAD', 'TRACE', 'BIT_ROT'), item=None, color='BLACK', cat='Corrupt Data',
         h=9, w=340, desc=("Corrupted surveillance data from", "HALCYON's sealed terminals. It is",
                           "a shard of glitching polygons that", "makes any GEIGER COUNTER nearby scream.")),
    dict(base='TANGROWTH', sym='Tangrowth', stats=(100, 105, 130, 45, 85, 70), types=('GRASS', 'STEEL'),
         abil=('IRON_BARBS', 'REGENERATOR', 'FILTER'), item=None, color='GREEN', cat='Barbed Vine',
         h=20, w=1286, desc=("Vines swallowed the HOLDING CAMP's", "fence and the barbed wire came too.",
                            "At night it shifts in the dark, and", "its wire rattles like chains.")),
]
LEARN = {
    'WEEZING': [(1, 'SMOG'), (1, 'TACKLE'), (8, 'POISON_GAS'), (12, 'CLEAR_SMOG'), (16, 'IRON_DEFENSE'), (20, 'SLUDGE'),
                (24, 'MIRROR_SHOT'), (28, 'TOXIC'), (32, 'SLUDGE_BOMB'), (35, 'ISOTOPE_VENT'), (40, 'FLASH_CANNON'),
                (46, 'STRANGE_STEAM'), (52, 'EXPLOSION')],
    'MUK': [(1, 'POUND'), (1, 'POISON_GAS'), (7, 'WATER_GUN'), (12, 'MUD_SLAP'), (17, 'SLUDGE'), (22, 'WATER_PULSE'),
            (27, 'ACID_ARMOR'), (32, 'MUDDY_WATER'), (38, 'BRINE_SURGE'), (43, 'SLUDGE_WAVE'), (49, 'DISCHARGE'), (55, 'GUNK_SHOT')],
    'PARASECT': [(1, 'SCRATCH'), (1, 'ASTONISH'), (6, 'STUN_SPORE'), (11, 'POISON_POWDER'), (16, 'BUG_BITE'),
                 (20, 'SHADOW_SNEAK'), (24, 'SPORE_LANTERN'), (29, 'HEX'), (35, 'X_SCISSOR'), (41, 'SPORE'),
                 (47, 'SHADOW_BALL'), (53, 'LEECH_LIFE')],
    'SKARMORY': [(1, 'PECK'), (1, 'LEER'), (6, 'METAL_CLAW'), (11, 'EMBER'), (16, 'AIR_CUTTER'), (21, 'FLAME_CHARGE'),
                 (26, 'REBAR_DIVE'), (31, 'IRON_DEFENSE'), (36, 'DRILL_PECK'), (41, 'FLARE_BLITZ'), (46, 'ROOST'), (52, 'BRAVE_BIRD')],
    'TANGROWTH': [(1, 'CONSTRICT'), (1, 'VINE_WHIP'), (8, 'GROWTH'), (14, 'MEGA_DRAIN'), (20, 'METAL_SOUND'), (25, 'GIGA_DRAIN'),
                  (30, 'RAZOR_SNARE'), (36, 'IRON_HEAD'), (42, 'SYNTHESIS'), (48, 'POWER_WHIP'), (54, 'HEAVY_SLAM')],
    'LANTURN': [(1, 'BUBBLE'), (1, 'SUPERSONIC'), (6, 'ASTONISH'), (12, 'WATER_PULSE'), (17, 'CONFUSE_RAY'), (22, 'SNARL'),
                (27, 'ABYSSAL_PULSE'), (33, 'SCALD'), (39, 'DARK_PULSE'), (45, 'AQUA_RING'), (51, 'HYDRO_PUMP')],
    'MAROWAK': [(1, 'GROWL'), (1, 'BONE_CLUB'), (7, 'ASTONISH'), (13, 'MUD_SLAP'), (18, 'HEADBUTT'), (23, 'SHADOW_BONE'),
                (28, 'CINDER_TOLL'), (34, 'BONEMERANG'), (40, 'WILL_O_WISP'), (46, 'EARTHQUAKE'), (52, 'POLTERGEIST')],
    'PORYGON_Z': [(1, 'TACKLE'), (1, 'CONVERSION'), (7, 'THUNDER_SHOCK'), (12, 'SHADOW_SNEAK'), (18, 'PSYBEAM'),
                  (24, 'SHOCK_WAVE'), (30, 'RECOVER'), (36, 'PACKET_LOSS'), (42, 'DISCHARGE'), (48, 'SHADOW_BALL'),
                  (54, 'NASTY_PLOT'), (60, 'ZAP_CANNON')],
}

# Round 2 (1 Jan 2027): three first stages, numbers from the owner's "species data drafts 3" (Ash Candy -> the Dim tier;
# Chinchou's hidden CHERENKOV GLOW is not written yet). Their level-up lists are the evolved form's moves below the
# evolution level (Tangela keeps RAZOR SNARE at 30: it evolves by knowing it). Ids 1642-1644.
FIRST_ID_2 = 1642
FORMS_2 = [
    dict(base='GRIMER', sym='Grimer', stats=(80, 55, 60, 25, 65, 40), types=('POISON', 'WATER'),
         abil=('STORM_DRAIN', 'CORROSION', 'VOLT_ABSORB'), item='DIM_ASH_CANDY', color='BLACK', cat='Oil Slick',
         h=9, w=320, evo='{EVO_LEVEL, 38, SPECIES_MUK_CINDERHALL}', learn_from='MUK', below=38,
         desc=("Runoff and corroded copper wire", "mixed in the BRINEWORKS' drains and",
               "made it. It leaves oily puddles that", "crackle with static on the grates.")),
    dict(base='TANGELA', sym='Tangela', stats=(65, 75, 115, 40, 75, 65), types=('GRASS', 'STEEL'),
         abil=('IRON_BARBS', 'REGENERATOR', 'FILTER'), item='DIM_ASH_CANDY', color='GREEN', cat='Barbed Vine',
         h=10, w=480, evo='{EVO_LEVEL, 0, SPECIES_TANGROWTH_CINDERHALL, CONDITIONS({IF_KNOWS_MOVE, MOVE_RAZOR_SNARE})}',
         learn_from='TANGROWTH', below=31,
         desc=("Rusty barbed wire tangled in its vines", "by the HOLDING CAMP's fence. The",
               "strands it snags snap off, and by", "morning they have grown back.")),
    dict(base='CHINCHOU', sym='Chinchou', stats=(70, 35, 45, 67, 66, 47), types=('WATER', 'DARK'),
         abil=('PRESSURE', 'DAZZLING', 'CHERENKOV_GLOW'), item='DIM_ASH_CANDY', color='BLACK', cat='Sunken Bulb',
         h=5, w=140, evo='{EVO_LEVEL, 27, SPECIES_LANTURN_CINDERHALL}', learn_from='LANTURN', below=27,
         desc=("Its antennae flash violet-white in", "the pitch-black depths of HALCYON",
               "BAY. Its ribs glow through its skin", "like an X-ray of the reactor runoff.")),
]
for _f in FORMS_2:
    LEARN[_f['base']] = [m for m in LEARN[_f['learn_from']] if m[0] < _f['below']]
# Round 3 (2 Jan 2027): the first stages of the Weezing, Parasect, Skarmory, Marowak and Porygon lines (art picked by the
# owner; ROOKIDEE's numbers are his "species data drafts 3", the rest first drafts). ROOKIDEE goes straight to SKARMORY:
# no CORVISQUIRE form. Ids 1651-1656.
FIRST_ID_3 = 1651
FORMS_3 = [
    dict(base='KOFFING', sym='Koffing', stats=(45, 60, 100, 35, 70, 50), types=('POISON', 'STEEL'),
         abil=('LEVITATE', 'FALLOUT_AURA', 'NEUTRALIZING_GAS'), item='DIM_CORE_SHARD', color='RED', cat='Boiler',
         h=6, w=95, evo='{EVO_LEVEL, 35, SPECIES_WEEZING_CINDERHALL}', learn_from='WEEZING', below=35,
         desc=("A boiler shell welded shut round a", "hot core. It grins while its vents",
               "cough black smoke, and it rolls off", "THE KILN's slag heaps after dark.")),
    dict(base='PARAS', sym='Paras', stats=(35, 70, 55, 25, 45, 55), types=('BUG', 'GHOST'),
         abil=('EFFECT_SPORE', 'ILLUMINATE', 'MYCELIAL_NETWORK'), item='DIM_ASH_CANDY', color='BLUE', cat='Lantern Cap',
         h=3, w=50, evo='{EVO_LEVEL, 24, SPECIES_PARASECT_CINDERHALL}', learn_from='PARASECT', below=24,
         desc=("The pale cap on its back glows in", "the dark and drips cold spores. It",
               "creeps out of MIREWOOD's mud at", "night to feed on the roots of the dead.")),
    dict(base='ROOKIDEE', sym='Rookidee', stats=(38, 52, 45, 57, 28, 25), types=('STEEL', 'FIRE'),
         abil=('WEAK_ARMOR', 'HEATPROOF', 'SLAG_SCATTER'), item='DIM_ASH_CANDY', color='RED', cat='Cinder Bird',
         h=2, w=35, evo='{EVO_LEVEL, 26, SPECIES_SKARMORY_CINDERHALL}', learn_from='SKARMORY', below=26,
         desc=("It nested in the rusting boilers of", "the RUSTLINE yards, and iron dust",
               "coats its down. It pecks at scrap", "to throw sparks when it is scared.")),
    dict(base='CUBONE', sym='Cubone', stats=(50, 55, 95, 35, 40, 50), types=('GROUND', 'GHOST'),
         abil=('CURSED_BODY', 'ROCK_HEAD', 'PERISH_BODY'), item='THICK_CLUB', color='GRAY', cat='Ash Mourner',
         h=4, w=65, evo='{EVO_LEVEL, 28, SPECIES_MAROWAK_CINDERHALL}', learn_from='MAROWAK', below=28,
         desc=("It wears a cracked skull mask and", "drags a charred beam from the houses",
               "of OLD CINDERHALL. On the night of", "the vigil it will not stop crying.")),
    dict(base='PORYGON', sym='Porygon', stats=(65, 60, 70, 40, 85, 75), types=('ELECTRIC', 'GHOST'),
         abil=('DOWNLOAD', 'TRACE', 'BIT_ROT'), item='UPGRADE', color='GREEN', cat='Redacted',
         h=8, w=365, evo='{EVO_ITEM, ITEM_UPGRADE, SPECIES_PORYGON2_CINDERHALL}', learn_from='PORYGON_Z', below=37,
         desc=("Surveillance data that HALCYON wiped", "came back as this. Green static runs",
               "through its cracks, and a GEIGER", "COUNTER crackles when it is close.")),
    dict(base='PORYGON2', sym='Porygon2', stats=(85, 80, 90, 60, 105, 95), types=('ELECTRIC', 'GHOST'),
         abil=('DOWNLOAD', 'TRACE', 'BIT_ROT'), item='DUBIOUS_DISC', color='GREEN', cat='Redacted',
         h=6, w=325, evo='{EVO_ITEM, ITEM_DUBIOUS_DISC, SPECIES_PORYGON_Z_CINDERHALL}', learn_from='PORYGON_Z', below=55,
         desc=("An UP-GRADE patched the holes in its", "code, but the old logs still leak",
               "out as glowing lines. It plays back", "the last words a terminal recorded.")),
]
for _f in FORMS_3:
    LEARN[_f['base']] = [m for m in LEARN[_f['learn_from']] if m[0] < _f['below']]
def const(f): return 'SPECIES_%s_CINDERHALL' % f['base']
def sym(f): return f['sym'] + 'Cinderhall'

def base_block(base):
    for gen in range(1, 10):
        p = 'src/data/pokemon/species_info/gen_%d_families.h' % gen
        s = rd(p)
        k = '    [SPECIES_%s] =\n' % base
        if k in s:
            a = s.index(k); b = s.index('\n    },\n', a) + len('\n    },\n')
            return p, a, b, s[a:b]
    raise KeyError(base)

FIELD_DEFAULTS = {'backAnimId': 'BACK_ANIM_CONVEX_DOUBLE_ARC', 'frontAnimId': 'ANIM_V_SQUISH_AND_BOUNCE'}  # ROOKIDEE has none
def field(t, name):
    m = re.search(r'\n        \.%s = ([^\n]*),\n' % name, t)
    if not m and name in FIELD_DEFAULTS: return FIELD_DEFAULTS[name]
    assert m, name
    return m.group(1)

def bottom(path):
    im = Image.open(os.path.join(REPO, path)); w, h = im.size; d = list(im.getdata())
    return max(y for y in range(64) for x in range(w) if d[y * w + x])

def block(f, bt, fid):
    B = f['base']; N = sym(f); st = f['stats']
    ow = re.search(r'        OVERWORLD\(\n.*?\n        \)\n', bt, re.S)
    sh = re.search(r'        SHADOW\([^\n]*\)\n', bt)
    fb = bottom('graphics/pokemon/%s/cinderhall/front.png' % f['sym'].lower().replace('porygonz', 'porygon_z'))
    folder = f['sym'].lower().replace('porygonz', 'porygon_z')
    bb = bottom('graphics/pokemon/%s/cinderhall/back.png' % folder)
    abil = ', '.join('ABILITY_' + a for a in f['abil'])
    types = ', '.join('TYPE_' + t for t in f['types'])
    desc = '\n'.join('            "%s%s"' % (l, '\\n' if i < 3 else '') for i, l in enumerate(f['desc']))
    item = '        .itemRare = ITEM_%s,\n' % f['item'] if f['item'] else ''
    return ('    [%s] = // Ashen Requiem: Cinderhall form (tools/ashen/species/cinderhall_forms/)\n    {\n'
            '        .baseHP        = %d,\n        .baseAttack    = %d,\n        .baseDefense   = %d,\n'
            '        .baseSpeed     = %d,\n        .baseSpAttack  = %d,\n        .baseSpDefense = %d,\n'
            '        .types = MON_TYPES(%s),\n        .catchRate = %s,\n        .expYield = %s,\n%s'
            '%s        .genderRatio = %s,\n        .eggCycles = %s,\n        .friendship = STANDARD_FRIENDSHIP,\n'
            '        .growthRate = %s,\n        .eggGroups = %s,\n        .abilities = { %s },\n'
            '        .bodyColor = BODY_COLOR_%s,\n        .speciesName = %s,\n        .cryId = %s,\n        .natDexNum = %s,\n'
            '        .categoryName = _("%s"),\n        .height = %d,\n        .weight = %d,\n'
            '        .description = COMPOUND_STRING(\n%s),\n'
            '        .pokemonScale = %s,\n        .pokemonOffset = %s,\n        .trainerScale = %s,\n        .trainerOffset = %s,\n'
            '        .frontPic = gMonFrontPic_%s,\n        .frontPicSize = MON_COORDS_SIZE(64, 64),\n        .frontPicYOffset = %d,\n'
            '        .frontAnimFrames = sAnims_SingleFramePlaceHolder,\n        .frontAnimId = %s,\n%s'
            '        .backPic = gMonBackPic_%s,\n        .backPicSize = MON_COORDS_SIZE(64, 64),\n        .backPicYOffset = %d,\n'
            '        .backAnimId = %s,\n        .palette = gMonPalette_%s,\n        .shinyPalette = gMonShinyPalette_%s,\n'
            '        .iconSprite = gMonIcon_%s,\n        .iconPalIndex = %s,\n%s        FOOTPRINT(%s)\n%s'
            '        .levelUpLearnset = s%sLevelUpLearnset,\n        .teachableLearnset = %s,\n'
            '        .formSpeciesIdTable = s%sFormSpeciesIdTable,\n%s    },\n\n') % (
        const(f), st[0], st[1], st[2], st[3], st[4], st[5], types, field(bt, 'catchRate'), field(bt, 'expYield'),
        ''.join(re.findall(r'        \.evYield_\w+ = [^\n]*\n', bt)), item, field(bt, 'genderRatio'), field(bt, 'eggCycles'),
        field(bt, 'growthRate'), field(bt, 'eggGroups'), abil, f['color'], field(bt, 'speciesName'), field(bt, 'cryId'),
        field(bt, 'natDexNum'), f['cat'], f['h'], f['w'], desc, field(bt, 'pokemonScale'), field(bt, 'pokemonOffset'),
        field(bt, 'trainerScale'), field(bt, 'trainerOffset'), N, 63 - fb, field(bt, 'frontAnimId'),
        ('        .enemyMonElevation = %s,\n' % field(bt, 'enemyMonElevation')) if '.enemyMonElevation' in bt else '',
        N, max(0, min(12, 63 - bb)), field(bt, 'backAnimId'), N, N, N, field(bt, 'iconPalIndex'),
        sh.group(0) if sh else '', field_footprint(bt), ow.group(0) if ow else '', N, field(bt, 'teachableLearnset'),
        table_name(B), ('        .evolutions = EVOLUTION(%s),\n' % f['evo']) if f.get('evo') else '')

def field_footprint(bt):
    return re.search(r'FOOTPRINT\((\w+)\)', bt).group(1)

def table_name(base):
    return {'PORYGON_Z': 'PorygonZ'}.get(base, base.capitalize())

def moves_known():
    s = rd('include/constants/moves.h')
    return set(re.findall(r'^\s+(MOVE_\w+)', s, re.M))

def main(FORMS=FORMS, FIRST_ID=FIRST_ID, label='(Jan 2027)'):
    known = moves_known(); dropped = []
    # 1. constants after the last Cinderhall original
    s = rd('include/constants/species.h')
    if const(FORMS[0]) not in s:
        add = ''.join('    %s, // Ashen Requiem: Cinderhall form of %s\n' % (const(f), f['base']) for f in FORMS)
        s = once(s, '    SPECIES_CUSTOM_END,\n', add + '    SPECIES_CUSTOM_END,\n'); wr('include/constants/species.h', s)
    # 2. level-up learnsets (next to the originals' lists)
    p = 'src/data/pokemon/level_up_learnsets/ashen.h' if os.path.exists(os.path.join(REPO, 'src/data/pokemon/level_up_learnsets/ashen.h')) else None
    if p is None:
        cands = [x for x in os.popen('grep -rl "sMournavenLevelUpLearnset\\[\\]" %s/src/data' % REPO).read().split()]
        p = os.path.relpath(cands[0], REPO)
    s = rd(p)
    if 's%sLevelUpLearnset[]' % sym(FORMS[0]) not in s:
        ls = '\n// Ashen Requiem: the Cinderhall regional forms (tools/ashen/species/cinderhall_forms/gen_species.py)\n'
        for f in FORMS:
            ls += 'static const struct LevelUpMove s%sLevelUpLearnset[] = {\n' % sym(f)
            for lv, mvn in LEARN[f['base']]:
                if 'MOVE_' + mvn not in known: dropped.append((f['base'], mvn)); continue
                ls += '    LEVEL_UP_MOVE(%2d, MOVE_%s),\n' % (lv, mvn)
            ls += '    LEVEL_UP_END\n};\n\n'
        s = s.rstrip('\n') + '\n' + ls; wr(p, s)
    # 3. form tables: add to the base's table, or make one
    s = rd('src/data/pokemon/form_species_tables.h'); new_tables = []
    for f in FORMS:
        tn = 's%sFormSpeciesIdTable[]' % table_name(f['base'])
        if const(f) in s: continue
        if tn in s:
            a = s.index(tn); b = s.index('    FORM_SPECIES_END,', a)
            s = s[:b] + '    %s,\n' % const(f) + s[b:]
        else:
            s = s.rstrip('\n') + '\n\n// Ashen Requiem: Cinderhall regional form\nstatic const u16 %s = {\n    SPECIES_%s,\n    %s,\n    FORM_SPECIES_END,\n};\n' % (tn, f['base'], const(f))
            new_tables.append(f)
    wr('src/data/pokemon/form_species_tables.h', s)
    for f in new_tables:   # the base block points at its new table
        path, a, b, bt = base_block(f['base'])
        if '.formSpeciesIdTable' in bt: continue
        nt = bt[:-len('    },\n')] + '        .formSpeciesIdTable = s%sFormSpeciesIdTable,\n    },\n' % table_name(f['base'])
        t = rd(path); wr(path, t[:a] + nt + t[b:])
    # 4. species data
    p = 'src/data/pokemon/species_info/ashen_families.h'; s = rd(p)
    if '[%s] =' % const(FORMS[0]) not in s:
        blocks = ''.join(block(f, base_block(f['base'])[3], FIRST_ID + i) for i, f in enumerate(FORMS))
        s = once(s, "#ifdef __INTELLISENSE__\n};\n#endif\n", blocks + "#ifdef __INTELLISENSE__\n};\n#endif\n"); wr(p, s)
    # 5. pin the ids
    s = rd('src/save.c')
    if 'AshenSpeciesMoved_%s)' % sym(FORMS[0]) not in s:
        ms = list(re.finditer(r'STATIC_ASSERT\(SPECIES_\w+ == \d+[^\n]*AshenSpeciesMoved_\w+\);\n', s))
        add = '// The Cinderhall regional forms %s: saved by species id.\n' % label
        add += ''.join('STATIC_ASSERT(%s == %d, AshenSpeciesMoved_%s);\n' % (const(f), FIRST_ID + i, sym(f)) for i, f in enumerate(FORMS))
        s = s[:ms[-1].end()] + add + s[ms[-1].end():]; wr('src/save.c', s)
    for d in dropped: print('  dropped (no such move yet): %s %s' % d)
    print('done')

if __name__ == '__main__':
    main()
    main(FORMS_2, FIRST_ID_2, '(round 2, first stages)')
    main(FORMS_3, FIRST_ID_3, '(round 3, first stages)')
