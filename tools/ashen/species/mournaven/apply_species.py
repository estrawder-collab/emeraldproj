"""Add MOURNAVEN, the mourning crow (SPECIES_MOURNAVEN), to the source: constants, data, learnsets, graphics lines,
follower table, Pokedex orders, its wild spot, its cry and its line in the save layout lock.
Re-runnable: every edit checks for its own marker first (already applied in this repo). The species after it are added
from data files by tools/ashen/species/add_species.py (see docs/ashen_requiem/cinderhall_species.md).
    python3 tools/ashen/species/mournaven/apply_species.py [REPO]"""
import sys, os, re, json
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
def rd(p): return open(os.path.join(REPO, p), encoding='utf-8').read()
def wr(p, s):
    with open(os.path.join(REPO, p), 'w', encoding='utf-8', newline='') as f: f.write(s)
def edit(p, marker, fn):
    s = rd(p)
    if marker in s: print('  already:', p); return
    t = fn(s); assert t != s and marker in t, p
    wr(p, t); print('  edited :', p)
def once(s, old, new):
    assert s.count(old) == 1, (old[:60], s.count(old))
    return s.replace(old, new)

# 1. species constant (custom range, so no existing id moves)
edit('include/constants/species.h', 'SPECIES_MOURNAVEN', lambda s: once(s,
    "    // Add any custom species between here and SPECIES_CUSTOM_END\n",
    "    // Add any custom species between here and SPECIES_CUSTOM_END\n"
    "    SPECIES_MOURNAVEN, // Ashen Requiem: the mourning crow (Cinderhall original)\n"))

# 2. Pokedex number
def dex(s):
    s = once(s, "    NATIONAL_DEX_PECHARUNT,\n};", "    NATIONAL_DEX_PECHARUNT,\n    NATIONAL_DEX_MOURNAVEN, // Ashen Requiem\n};")
    s = once(s, "    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_PECHARUNT", "    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_MOURNAVEN // Ashen Requiem: was PECHARUNT")
    return s
edit('include/constants/pokedex.h', 'NATIONAL_DEX_MOURNAVEN', dex)

# 3. species data
FAM = '''#ifdef __INTELLISENSE__
const struct SpeciesInfo gSpeciesInfoAshen[] =
{
#endif

// Ashen Requiem: original Cinderhall species. Graphics in graphics/pokemon/<name>/,
// built by tools/ashen/species/<name>/ (docs/ashen_requiem/cinderhall_species.md).

    [SPECIES_MOURNAVEN] =
    {
        .baseHP        = 72,
        .baseAttack    = 58,
        .baseDefense   = 66,
        .baseSpeed     = 90,
        .baseSpAttack  = 98,
        .baseSpDefense = 86,
        .types = MON_TYPES(TYPE_GHOST, TYPE_FLYING),
        .catchRate = 75,
        .expYield = 165,
        .evYield_SpAttack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = 35,
        .growthRate = GROWTH_MEDIUM_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FLYING, EGG_GROUP_AMORPHOUS),
        .abilities = { ABILITY_CURSED_BODY, ABILITY_INSOMNIA, ABILITY_FLAME_BODY },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Mournaven"),
        .cryId = CRY_MOURNAVEN,
        .natDexNum = NATIONAL_DEX_MOURNAVEN,
        .categoryName = _("Vigil"),
        .height = 6,
        .weight = 34,
        .description = COMPOUND_STRING(
            "MOURNAVEN perch on the chalked lists of\\n"
            "the dead and will not leave them. The\\n"
            "ember at its chest dims a little each\\n"
            "time a name is washed away by rain."),
        .pokemonScale = 512,
        .pokemonOffset = 15,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Mournaven,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 32),
            ANIMCMD_FRAME(0, 20),
        ),
        .frontAnimId = ANIM_GLOW_ORANGE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Mournaven,
        .backPicSize = MON_COORDS_SIZE(48, 56),
        .backPicYOffset = 9, // the legs stand behind the message box
        .backAnimId = BACK_ANIM_SHRINK_GROW,
        .palette = gMonPalette_Mournaven,
        .shinyPalette = gMonShinyPalette_Mournaven,
        .iconSprite = gMonIcon_Mournaven,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(11, 7, SHADOW_SIZE_M)
        FOOTPRINT(Mournaven)
        OVERWORLD(
            sPicTable_Mournaven,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Mournaven,
            gShinyOverworldPalette_Mournaven
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // it keeps vigil: it watches you
        .levelUpLearnset = sMournavenLevelUpLearnset,
        .teachableLearnset = sMournavenTeachableLearnset,
    },

#ifdef __INTELLISENSE__
};
#endif
'''
p = 'src/data/pokemon/species_info/ashen_families.h'
if not os.path.exists(os.path.join(REPO, p)): wr(p, FAM); print('  wrote  :', p)
else: assert '[SPECIES_MOURNAVEN]' in rd(p), p + ' exists without the crow'; print('  already:', p)   # later species are appended to it (add_species.py)
edit('src/data/pokemon/species_info.h', 'species_info/ashen_families.h', lambda s: once(s,
    '    #include "species_info/gen_9_families.h"\n',
    '    #include "species_info/gen_9_families.h"\n    #include "species_info/ashen_families.h" // Ashen Requiem: Cinderhall originals\n'))

# 4. level-up moves
LVL = '''// Ashen Requiem: level-up moves of the original Cinderhall species.
// Included from src/pokemon.c after the generation's own learnset file.

static const struct LevelUpMove sMournavenLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_PECK),
    LEVEL_UP_MOVE( 1, MOVE_ASTONISH),
    LEVEL_UP_MOVE( 1, MOVE_LEER),
    LEVEL_UP_MOVE( 5, MOVE_GUST),
    LEVEL_UP_MOVE( 9, MOVE_CONFUSE_RAY),
    LEVEL_UP_MOVE(13, MOVE_AIR_CUTTER),
    LEVEL_UP_MOVE(17, MOVE_HEX),
    LEVEL_UP_MOVE(21, MOVE_SPITE),
    LEVEL_UP_MOVE(25, MOVE_WILL_O_WISP),
    LEVEL_UP_MOVE(29, MOVE_ROOST),
    LEVEL_UP_MOVE(33, MOVE_AIR_SLASH),
    LEVEL_UP_MOVE(37, MOVE_OMINOUS_WIND),
    LEVEL_UP_MOVE(41, MOVE_TAILWIND),
    LEVEL_UP_MOVE(45, MOVE_SHADOW_BALL),
    LEVEL_UP_MOVE(49, MOVE_MYSTICAL_FIRE),
    LEVEL_UP_MOVE(53, MOVE_HURRICANE),
    LEVEL_UP_MOVE(57, MOVE_PERISH_SONG),
    LEVEL_UP_MOVE(61, MOVE_DESTINY_BOND),
    LEVEL_UP_END
};
'''
p = 'src/data/pokemon/level_up_learnsets/ashen.h'
if not os.path.exists(os.path.join(REPO, p)): wr(p, LVL); print('  wrote  :', p)
else: assert 'sMournavenLevelUpLearnset' in rd(p), p + ' exists without the crow'; print('  already:', p)
edit('src/pokemon.c', 'level_up_learnsets/ashen.h', lambda s: once(s,
    '#include "data/pokemon/teachable_learnsets.h"\n',
    '#include "data/pokemon/level_up_learnsets/ashen.h" // Ashen Requiem: Cinderhall originals\n\n#include "data/pokemon/teachable_learnsets.h"\n'))

# 5. every move it may be taught (TMs / tutors are picked from this list at build time)
LEARN = sorted('''AERIAL_ACE AIR_CUTTER AIR_SLASH ACROBATICS ASTONISH ATTRACT BRAVE_BIRD BURNING_JEALOUSY CALM_MIND CAPTIVATE
CONFIDE CONFUSE_RAY CURSE DARK_PULSE DEFOG DESTINY_BOND DOUBLE_TEAM DREAM_EATER DUAL_WINGBEAT EMBARGO ENDURE FACADE
FLASH FLY FOUL_PLAY GIGA_IMPACT GUST HAZE HEAT_WAVE HEX HURRICANE HYPER_BEAM ICY_WIND INCINERATE LEER MEAN_LOOK
MUD_SLAP MYSTICAL_FIRE NASTY_PLOT NIGHT_SHADE OMINOUS_WIND PAIN_SPLIT PAYBACK PECK PERISH_SONG PHANTOM_FORCE PLUCK
POLTERGEIST PROTECT PSYCHIC PSYCH_UP RAIN_DANCE REST ROOST ROUND SHADOW_BALL SHADOW_CLAW SHADOW_SNEAK SKILL_SWAP
SKY_ATTACK SLEEP_TALK SNARL SNATCH SNORE SPITE STEEL_WING SUNNY_DAY SWAGGER SWIFT TAILWIND TAUNT THIEF THUNDER_WAVE
TORMENT TOXIC TRICK TWISTER UPROAR U_TURN WHIRLWIND WILL_O_WISP'''.split())
moves_h = rd('include/constants/moves.h')
missing = [m for m in LEARN if not re.search(r'\bMOVE_%s\b' % m, moves_h)]
assert not missing, missing
def learn(s):
    assert s.rstrip().endswith(']\n}') or s.rstrip().endswith(']\n}'.rstrip()), repr(s[-20:])
    body = s.rstrip()
    assert body.endswith('}')
    body = body[:-1].rstrip()            # ends with ']'
    add = ',\n  "MOURNAVEN": [\n' + ',\n'.join('    "MOVE_%s"' % m for m in LEARN) + '\n  ]\n}'
    return body + add
edit('src/data/pokemon/all_learnables.json', '"MOURNAVEN"', learn)
json.loads(rd('src/data/pokemon/all_learnables.json'))      # still valid JSON

# 6. graphics
GFX = '''
    // Ashen Requiem: Cinderhall originals
    const u32 gMonFrontPic_Mournaven[] = INCGFX_U32("graphics/pokemon/mournaven/anim_front.png", ".4bpp.smol");
    const u16 gMonPalette_Mournaven[] = INCGFX_U16("graphics/pokemon/mournaven/normal.pal", ".gbapal");
    const u32 gMonBackPic_Mournaven[] = INCGFX_U32("graphics/pokemon/mournaven/back.png", ".4bpp.smol");
    const u16 gMonShinyPalette_Mournaven[] = INCGFX_U16("graphics/pokemon/mournaven/shiny.pal", ".gbapal");
    const u8 gMonIcon_Mournaven[] = INCGFX_U8("graphics/pokemon/mournaven/icon.png", ".4bpp.rlfast");  // 1.18: icons are rl-fast compressed
#if P_FOOTPRINTS
    const u8 gMonFootprint_Mournaven[] = INCGFX_U8("graphics/pokemon/mournaven/footprint.png", ".1bpp");
#endif //P_FOOTPRINTS
#if OW_POKEMON_OBJECT_EVENTS
    const u32 gObjectEventPic_Mournaven[] = INCGFX_COMP("graphics/pokemon/mournaven/overworld.png", ".4bpp", "-mwidth 4 -mheight 4");
#if OW_PKMN_OBJECTS_SHARE_PALETTES == FALSE
    const u16 gOverworldPalette_Mournaven[] = INCGFX_U16("graphics/pokemon/mournaven/overworld_normal.pal", ".gbapal");
    const u16 gShinyOverworldPalette_Mournaven[] = INCGFX_U16("graphics/pokemon/mournaven/overworld_shiny.pal", ".gbapal");
#endif //OW_PKMN_OBJECTS_SHARE_PALETTES
#endif //OW_POKEMON_OBJECT_EVENTS
'''
edit('src/data/graphics/pokemon.h', 'gMonFrontPic_Mournaven', lambda s: once(s,
    '#endif //P_FAMILY_PECHARUNT\n\n    const u32 gMonFrontPic_Egg[]',
    '#endif //P_FAMILY_PECHARUNT\n' + GFX + '\n    const u32 gMonFrontPic_Egg[]'))
PIC = '''// Ashen Requiem: Cinderhall originals
static const struct SpriteFrameImage sPicTable_Mournaven[] = {
    overworld_ascending_frames(gObjectEventPic_Mournaven, 4, 4),
};

'''
edit('src/data/object_events/object_event_pic_tables_followers.h', 'sPicTable_Mournaven', lambda s: once(s,
    '#endif //P_FAMILY_PECHARUNT\n\n#endif //OW_POKEMON_OBJECT_EVENTS',
    '#endif //P_FAMILY_PECHARUNT\n\n' + PIC + '#endif //OW_POKEMON_OBJECT_EVENTS'))

# 7. Pokedex sort orders (name, weight, height)
def orders(s):
    lines = s.split('\n')
    def bounds(name):
        a = next(i for i, l in enumerate(lines) if l.startswith('const u16 ' + name))
        b = next(i for i in range(a, len(lines)) if lines[i].startswith('};'))
        return a, b
    def after(name, entry):
        a, b = bounds(name)
        i = next(i for i in range(a, b) if lines[i].strip().startswith(entry + ','))
        lines.insert(i + 1, '    NATIONAL_DEX_MOURNAVEN,')
    after('gPokedexOrder_Alphabetical', 'NATIONAL_DEX_MOTHIM')
    after('gPokedexOrder_Weight', 'NATIONAL_DEX_HATENNA')      # 3.4 kg
    after('gPokedexOrder_Height', 'NATIONAL_DEX_MURKROW')      # 0.5 m -> 0.6 m
    return '\n'.join(lines)
edit('src/data/pokemon/pokedex_orders.h', 'NATIONAL_DEX_MOURNAVEN', orders)

# 8. where it lives: Hollow Road, the first two places of the land list's NEW ROW (slots 12 and 13, 4% + 4%).
#    It takes nobody's place: the classic twelve stay as they are (docs/ashen_requiem/cinderhall_species.md).
def wild(s):
    assert '"classic_slots"' in s, 'this build has no new row of land slots'
    a = s.index('"map": "MAP_HOLLOW_ROAD"'); b = s.index(']', s.index('"mons"', s.index('"land_mons"', a)))
    assert s[a:b].count('"species"') == 12, 'Hollow Road should list the classic twelve'
    entry = ',\n              {\n                "min_level": 44,\n                "max_level": 45,\n                "species": "SPECIES_MOURNAVEN"\n              }'
    end = s.rindex('}', a, b) + 1
    return s[:end] + entry * 2 + s[end:]
edit('src/data/wild_encounters.json', 'SPECIES_MOURNAVEN', wild)
json.loads(rd('src/data/wild_encounters.json'))
print('done')

# 9. a cry of its own (sample: sound/direct_sound_samples/cries/mournaven.wav, made by make_cry.py)
edit('include/constants/cries.h', 'CRY_MOURNAVEN', lambda s: once(s,
    "#endif //P_FAMILY_PECHARUNT\n    CRY_COUNT,", "#endif //P_FAMILY_PECHARUNT\n    CRY_MOURNAVEN, // Ashen Requiem\n    CRY_COUNT,"))
def cry_tables(s):
    s = once(s, "\tcry Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n", "\tcry Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n\tcry Cry_Mournaven @ Ashen Requiem\n")
    s = once(s, "\tcry_reverse Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n", "\tcry_reverse Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n\tcry_reverse Cry_Mournaven @ Ashen Requiem\n")
    return s
edit('sound/cry_tables.inc', 'Cry_Mournaven', cry_tables)
def cry_data(s):
    i = s.index('Cry_Pecharunt::'); j = s.index('.endif @ P_FAMILY_PECHARUNT', i) + len('.endif @ P_FAMILY_PECHARUNT\n')
    add = ('\n\t.align 2\nCry_Mournaven:: @ Ashen Requiem\n.if TESTING == FALSE\n'
           '\t.incbin "sound/direct_sound_samples/cries/mournaven.bin"\n.endif\n')
    return s[:j] + add + s[j:]
edit('sound/direct_sound_data.inc', 'Cry_Mournaven', cry_data)
print('cry done')

# ---- save layout lock (src/save.c): pin the crow's id and Pokedex number
if 'SAVE LAYOUT LOCK' in rd('src/save.c'):
    def pin(s):
        a = "STATIC_ASSERT(NUM_SPECIES - ASHEN_LEGACY_SPECIES_COUNT <= ASHEN_CUSTOM_SPECIES_SLOTS, AshenCustomSpeciesFull);\n"
        return once(s, a, a + """// Cinderhall species that are in a build someone has played: one line each, never edited afterwards (their ids and
// Pokedex numbers are inside saved POKeMON and Pokedex flags). New species go AFTER the last one in species.h and pokedex.h.
STATIC_ASSERT(SPECIES_MOURNAVEN == 1573 && NATIONAL_DEX_MOURNAVEN == 1026, AshenSpeciesMoved_Mournaven);
""")
    edit('src/save.c', 'AshenSpeciesMoved_Mournaven', pin)
else:
    print('  (no save layout lock in src/save.c: the crow is not pinned)')
