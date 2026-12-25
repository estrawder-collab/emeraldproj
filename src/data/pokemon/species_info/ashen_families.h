#ifdef __INTELLISENSE__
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
            "MOURNAVEN perch on the chalked lists of\n"
            "the dead and will not leave them. The\n"
            "ember at its chest dims a little each\n"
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

    [SPECIES_PAPYRE] =
    {
        .baseHP        = 65,
        .baseAttack    = 45,
        .baseDefense   = 60,
        .baseSpeed     = 95,
        .baseSpAttack  = 100,
        .baseSpDefense = 90,
        .types = MON_TYPES(TYPE_BUG, TYPE_FIRE),
        .catchRate = 75,
        .expYield = 158,
        .evYield_SpAttack = 1,
        .evYield_Speed = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_BUG),
        .abilities = { ABILITY_FLAME_BODY, ABILITY_SHIELD_DUST, ABILITY_TINTED_LENS },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Papyre"),
        .cryId = CRY_PAPYRE,
        .natDexNum = NATIONAL_DEX_PAPYRE,
        .categoryName = _("Lantern"),
        .height = 5,
        .weight = 28,
        .description = COMPOUND_STRING(
            "PAPYRE's wings look like pages of old\n"
            "newsprint. At dusk they hang their\n"
            "glowing bellies in LANTERNROW's windows\n"
            "so the night shift can read the proofs."),
        .pokemonScale = 601,
        .pokemonOffset = 12,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Papyre,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 6),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 6),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 6),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_WOBBLE_SMALL,
        .enemyMonElevation = 8,
        .backPic = gMonBackPic_Papyre,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 5,
        .backAnimId = BACK_ANIM_TRIANGLE_DOWN,
        .palette = gMonPalette_Papyre,
        .shinyPalette = gMonShinyPalette_Papyre,
        .iconSprite = gMonIcon_Papyre,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(2, 14, SHADOW_SIZE_M)
        FOOTPRINT(Papyre)
        OVERWORLD(
            sPicTable_Papyre,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_NONE,
            sAnimTable_Following,
            gOverworldPalette_Papyre,
            gShinyOverworldPalette_Papyre
        )
        .overworldEncounterBehavior = OWE_APPROACH_PLAYER_SLOW, // a moth: it drifts towards your lantern
        .levelUpLearnset = sPapyreLevelUpLearnset,
        .teachableLearnset = sPapyreTeachableLearnset,
    },

    [SPECIES_EMBADGER] =
    {
        .baseHP        = 95,
        .baseAttack    = 100,
        .baseDefense   = 105,
        .baseSpeed     = 50,
        .baseSpAttack  = 55,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_GROUND, TYPE_FIRE),
        .catchRate = 60,
        .expYield = 162,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_STURDY, ABILITY_FLASH_FIRE, ABILITY_REGENERATOR },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Embadger"),
        .cryId = CRY_EMBADGER,
        .natDexNum = NATIONAL_DEX_EMBADGER,
        .categoryName = _("Hollow Log"),
        .height = 9,
        .weight = 480,
        .description = COMPOUND_STRING(
            "It wears a log the ASHFALL hollowed out.\n"
            "The bark still smoulders, yet EMBADGER\n"
            "waters the sprout on top every morning\n"
            "and growls at anyone who steps too near."),
        .pokemonScale = 343,
        .pokemonOffset = 9,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Embadger,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 28),
            ANIMCMD_FRAME(0, 12),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE_LOW_TWICE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Embadger,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 6,
        .backAnimId = BACK_ANIM_V_SHAKE_LOW,
        .palette = gMonPalette_Embadger,
        .shinyPalette = gMonShinyPalette_Embadger,
        .iconSprite = gMonIcon_Embadger,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(3, 7, SHADOW_SIZE_L)
        FOOTPRINT(Embadger)
        OVERWORLD(
            sPicTable_Embadger,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Embadger,
            gShinyOverworldPalette_Embadger
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // it guards its sprout: it comes at you, slowly
        .levelUpLearnset = sEmbadgerLevelUpLearnset,
        .teachableLearnset = sEmbadgerTeachableLearnset,
    },

    [SPECIES_PURRVEIL] =
    {
        .baseHP        = 75,
        .baseAttack    = 80,
        .baseDefense   = 90,
        .baseSpeed     = 90,
        .baseSpAttack  = 75,
        .baseSpDefense = 80,
        .types = MON_TYPES(TYPE_STEEL, TYPE_NORMAL),
        .catchRate = 60,
        .expYield = 166,
        .evYield_Defense = 1,
        .evYield_Speed = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_KEEN_EYE, ABILITY_FRISK, ABILITY_DOWNLOAD },
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Purrveil"),
        .cryId = CRY_PURRVEIL,
        .natDexNum = NATIONAL_DEX_PURRVEIL,
        .categoryName = _("Lens"),
        .height = 6,
        .weight = 95,
        .description = COMPOUND_STRING(
            "One eye is a HALCYON lens that never\n"
            "blinks. PURRVEIL sit on the SPIRE's\n"
            "ledges and watch the street. Nobody is\n"
            "sure who looks at the pictures any more."),
        .pokemonScale = 521,
        .pokemonOffset = 15,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Purrveil,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 30),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FLASH_YELLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Purrveil,
        .backPicSize = MON_COORDS_SIZE(48, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_SHAKE_FLASH_YELLOW,
        .palette = gMonPalette_Purrveil,
        .shinyPalette = gMonShinyPalette_Purrveil,
        .iconSprite = gMonIcon_Purrveil,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(1, 9, SHADOW_SIZE_M)
        FOOTPRINT(Purrveil)
        OVERWORLD(
            sPicTable_Purrveil,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Purrveil,
            gShinyOverworldPalette_Purrveil
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // it was built to watch: it turns to follow you
        .levelUpLearnset = sPurrveilLevelUpLearnset,
        .teachableLearnset = sPurrveilTeachableLearnset,
    },

    [SPECIES_BEACONCH] =
    {
        .baseHP        = 90,
        .baseAttack    = 50,
        .baseDefense   = 110,
        .baseSpeed     = 30,
        .baseSpAttack  = 95,
        .baseSpDefense = 90,
        .types = MON_TYPES(TYPE_WATER, TYPE_ELECTRIC),
        .catchRate = 75,
        .expYield = 160,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_SLOW,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_3, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_SHELL_ARMOR, ABILITY_ILLUMINATE, ABILITY_LIGHTNING_ROD },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Beaconch"),
        .cryId = CRY_BEACONCH,
        .natDexNum = NATIONAL_DEX_BEACONCH,
        .categoryName = _("Lighthouse"),
        .height = 11,
        .weight = 620,
        .description = COMPOUND_STRING(
            "The lamp in its shell turns all night.\n"
            "Bargemen on the FLOODGATE canal steer by\n"
            "the BEACONCH on the banks, and swear the\n"
            "light burns brighter before a storm."),
        .pokemonScale = 306,
        .pokemonOffset = 4,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Beaconch,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_GLOW_YELLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Beaconch,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_V_STRETCH,
        .palette = gMonPalette_Beaconch,
        .shinyPalette = gMonShinyPalette_Beaconch,
        .iconSprite = gMonIcon_Beaconch,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(2, 9, SHADOW_SIZE_L)
        FOOTPRINT(Beaconch)
        OVERWORLD(
            sPicTable_Beaconch,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_SLITHER,
            sAnimTable_Following,
            gOverworldPalette_Beaconch,
            gShinyOverworldPalette_Beaconch
        )
        .overworldEncounterBehavior = OWE_IGNORE_PLAYER, // a snail: it goes its own slow way
        .levelUpLearnset = sBeaconchLevelUpLearnset,
        .teachableLearnset = sBeaconchTeachableLearnset,
    },

    [SPECIES_STRAWISP] =
    {
        .baseHP        = 60,
        .baseAttack    = 60,
        .baseDefense   = 55,
        .baseSpeed     = 110,
        .baseSpAttack  = 95,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_GRASS, TYPE_FIRE),
        .catchRate = 90,
        .expYield = 152,
        .evYield_Speed = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_GRASS),
        .abilities = { ABILITY_CHLOROPHYLL, ABILITY_FLASH_FIRE, ABILITY_MAGICIAN },
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Strawisp"),
        .cryId = CRY_STRAWISP,
        .natDexNum = NATIONAL_DEX_STRAWISP,
        .categoryName = _("Chaff"),
        .height = 6,
        .weight = 42,
        .description = COMPOUND_STRING(
            "Farmers on WITHERED WALK swear nobody\n"
            "tied it: the last straw of the harvest\n"
            "got up and walked off. Its tail has\n"
            "smouldered ever since the ASHFALL."),
        .pokemonScale = 529,
        .pokemonOffset = 15,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Strawisp,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 24),
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_JUMPS,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Strawisp,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_H_SLIDE,
        .palette = gMonPalette_Strawisp,
        .shinyPalette = gMonShinyPalette_Strawisp,
        .iconSprite = gMonIcon_Strawisp,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_FAST,
        SHADOW(1, 8, SHADOW_SIZE_M)
        FOOTPRINT(Strawisp)
        OVERWORLD(
            sPicTable_Strawisp,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Strawisp,
            gShinyOverworldPalette_Strawisp
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // a fox: it keeps an eye on you from the stubble
        .levelUpLearnset = sStrawispLevelUpLearnset,
        .teachableLearnset = sStrawispTeachableLearnset,
        .evolutions = EVOLUTION({EVO_LEVEL, 34, SPECIES_STUBBLAZE}),
    },

    [SPECIES_VITRELK] =
    {
        .baseHP        = 80,
        .baseAttack    = 65,
        .baseDefense   = 100,
        .baseSpeed     = 50,
        .baseSpAttack  = 90,
        .baseSpDefense = 85,
        .types = MON_TYPES(TYPE_ROCK, TYPE_FAIRY),
        .catchRate = 75,
        .expYield = 158,
        .evYield_Defense = 1,
        .evYield_SpAttack = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_CLEAR_BODY, ABILITY_SAND_VEIL, ABILITY_MAGIC_BOUNCE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Vitrelk"),
        .cryId = CRY_VITRELK,
        .natDexNum = NATIONAL_DEX_VITRELK,
        .categoryName = _("Glass Antler"),
        .height = 11,
        .weight = 340,
        .description = COMPOUND_STRING(
            "Its antlers are glass the ASHFALL fused\n"
            "from the sand of the GLASSFIELDS. They\n"
            "ring in the wind, and herds find one\n"
            "another by the sound in an ash storm."),
        .pokemonScale = 299,
        .pokemonOffset = 4,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Vitrelk,
        .frontPicSize = MON_COORDS_SIZE(40, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 26),
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 10),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_GLOW_BLUE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Vitrelk,
        .backPicSize = MON_COORDS_SIZE(48, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_SHAKE_GLOW_BLUE,
        .palette = gMonPalette_Vitrelk,
        .shinyPalette = gMonShinyPalette_Vitrelk,
        .iconSprite = gMonIcon_Vitrelk,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(4, 9, SHADOW_SIZE_M)
        FOOTPRINT(Vitrelk)
        OVERWORLD(
            sPicTable_Vitrelk,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Vitrelk,
            gShinyOverworldPalette_Vitrelk
        )
        .overworldEncounterBehavior = OWE_FLEE_PLAYER_NORMAL, // a deer: it bolts when you come close
        .levelUpLearnset = sVitrelkLevelUpLearnset,
        .teachableLearnset = sVitrelkTeachableLearnset,
    },

    [SPECIES_OHMERON] =
    {
        .baseHP        = 75,
        .baseAttack    = 60,
        .baseDefense   = 80,
        .baseSpeed     = 80,
        .baseSpAttack  = 110,
        .baseSpDefense = 80,
        .types = MON_TYPES(TYPE_ELECTRIC, TYPE_FLYING),
        .catchRate = 60,
        .expYield = 168,
        .evYield_SpAttack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FLYING),
        .abilities = { ABILITY_STATIC, ABILITY_BIG_PECKS, ABILITY_VOLT_ABSORB },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Ohmeron"),
        .cryId = CRY_OHMERON,
        .natDexNum = NATIONAL_DEX_OHMERON,
        .categoryName = _("Pylon"),
        .height = 16,
        .weight = 415,
        .description = COMPOUND_STRING(
            "It roosts where the grid went dark, on\n"
            "legs like pylons. The spark it dangles\n"
            "from its beak lures prey, and is the only\n"
            "light PYLON WALK has had in eight years."),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 319,
        .trainerOffset = 3,
        .frontPic = gMonFrontPic_Ohmeron,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 12),
            ANIMCMD_FRAME(1, 8),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 8),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 18),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FLASH_YELLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Ohmeron,
        .backPicSize = MON_COORDS_SIZE(40, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_SHAKE_FLASH_YELLOW,
        .palette = gMonPalette_Ohmeron,
        .shinyPalette = gMonShinyPalette_Ohmeron,
        .iconSprite = gMonIcon_Ohmeron,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(7, 9, SHADOW_SIZE_M)
        FOOTPRINT(Ohmeron)
        OVERWORLD(
            sPicTable_Ohmeron,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Ohmeron,
            gShinyOverworldPalette_Ohmeron
        )
        .overworldEncounterBehavior = OWE_IGNORE_PLAYER, // a heron: it stands and fishes, whoever walks by
        .levelUpLearnset = sOhmeronLevelUpLearnset,
        .teachableLearnset = sOhmeronTeachableLearnset,
    },

    [SPECIES_VOLEMBER] =
    {
        .baseHP        = 75,
        .baseAttack    = 70,
        .baseDefense   = 60,
        .baseSpeed     = 95,
        .baseSpAttack  = 60,
        .baseSpDefense = 60,
        .types = MON_TYPES(TYPE_FIRE, TYPE_NORMAL),
        .catchRate = 190,
        .expYield = 104,
        .evYield_Speed = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 15,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_PICKUP, ABILITY_FLAME_BODY, ABILITY_CHEEK_POUCH },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Volember"),
        .cryId = CRY_VOLEMBER,
        .natDexNum = NATIONAL_DEX_VOLEMBER,
        .categoryName = _("Soot"),
        .height = 4,
        .weight = 60,
        .description = COMPOUND_STRING(
            "It nests under the sleepers of the OLD\n"
            "RAIL BRIDGE and keeps one coal alive on\n"
            "its tail. The signalmen used to let a\n"
            "VOLEMBER sleep by the stove in winter."),
        .pokemonScale = 793,
        .pokemonOffset = 20,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Volember,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 20),
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Volember,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_V_SHAKE,
        .palette = gMonPalette_Volember,
        .shinyPalette = gMonShinyPalette_Volember,
        .iconSprite = gMonIcon_Volember,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_FAST,
        SHADOW(-4, 10, SHADOW_SIZE_M)
        FOOTPRINT(Volember)
        OVERWORLD(
            sPicTable_Volember,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Volember,
            gShinyOverworldPalette_Volember
        )
        .overworldEncounterBehavior = OWE_APPROACH_PLAYER_SLOW, // it is drawn to anything warm: it comes up to you
        .levelUpLearnset = sVolemberLevelUpLearnset,
        .teachableLearnset = sVolemberTeachableLearnset,
        .evolutions = EVOLUTION({EVO_LEVEL, 28, SPECIES_MARMOLDER}),
    },

    [SPECIES_BOLLERMIT] =
    {
        .baseHP        = 65,
        .baseAttack    = 80,
        .baseDefense   = 100,
        .baseSpeed     = 45,
        .baseSpAttack  = 40,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_WATER, TYPE_STEEL),
        .catchRate = 150,
        .expYield = 110,
        .evYield_Defense = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 15,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_3),
        .abilities = { ABILITY_SHELL_ARMOR, ABILITY_STICKY_HOLD, ABILITY_TOUGH_CLAWS },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Bollermit"),
        .cryId = CRY_BOLLERMIT,
        .natDexNum = NATIONAL_DEX_BOLLERMIT,
        .categoryName = _("Mooring"),
        .height = 5,
        .weight = 380,
        .description = COMPOUND_STRING(
            "It moves into an iron bollard when its\n"
            "shell gets tight, rope and all. SALTGATE\n"
            "dockers moor small boats to the big ones\n"
            "and pay them in fish heads."),
        .pokemonScale = 590,
        .pokemonOffset = 18,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Bollermit,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Bollermit,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 8,
        .backAnimId = BACK_ANIM_H_SLIDE,
        .palette = gMonPalette_Bollermit,
        .shinyPalette = gMonShinyPalette_Bollermit,
        .iconSprite = gMonIcon_Bollermit,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(4, 6, SHADOW_SIZE_L)
        FOOTPRINT(Bollermit)
        OVERWORLD(
            sPicTable_Bollermit,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_BUG,
            sAnimTable_Following,
            gOverworldPalette_Bollermit,
            gShinyOverworldPalette_Bollermit
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // grumpy: it scuttles after whoever walks on its quay, and never fast
        .levelUpLearnset = sBollermitLevelUpLearnset,
        .teachableLearnset = sBollermitTeachableLearnset,
        .evolutions = EVOLUTION({EVO_LEVEL, 22, SPECIES_CAPSTANCER}),
    },

    [SPECIES_STOKROAK] =
    {
        .baseHP        = 100,
        .baseAttack    = 70,
        .baseDefense   = 80,
        .baseSpeed     = 45,
        .baseSpAttack  = 100,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_FIRE, TYPE_GROUND),
        .catchRate = 75,
        .expYield = 160,
        .evYield_HP = 1,
        .evYield_SpAttack = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_1, EGG_GROUP_FIELD),
        .abilities = { ABILITY_FLASH_FIRE, ABILITY_WHITE_SMOKE, ABILITY_STEAM_ENGINE },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Stokroak"),
        .cryId = CRY_STOKROAK,
        .natDexNum = NATIONAL_DEX_STOKROAK,
        .categoryName = _("Bellows"),
        .height = 9,
        .weight = 520,
        .description = COMPOUND_STRING(
            "One breath from its bellows belly brings\n"
            "coals to white heat. The KILN's furnace\n"
            "crews kept one by every hearth and paid\n"
            "it in warm slag to sleep on."),
        .pokemonScale = 328,
        .pokemonOffset = 8,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Stokroak,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 22),
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_GROW_VIBRATE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Stokroak,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 7,
        .backAnimId = BACK_ANIM_GROW,
        .palette = gMonPalette_Stokroak,
        .shinyPalette = gMonShinyPalette_Stokroak,
        .iconSprite = gMonIcon_Stokroak,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_SLOW,
        SHADOW(4, 7, SHADOW_SIZE_L)
        FOOTPRINT(Stokroak)
        OVERWORLD(
            sPicTable_Stokroak,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Stokroak,
            gShinyOverworldPalette_Stokroak
        )
        .overworldEncounterBehavior = OWE_IGNORE_PLAYER, // it sits by the heat and minds its fire
        .levelUpLearnset = sStokroakLevelUpLearnset,
        .teachableLearnset = sStokroakTeachableLearnset,
    },

    [SPECIES_NOCTALLY] =
    {
        .baseHP        = 70,
        .baseAttack    = 90,
        .baseDefense   = 70,
        .baseSpeed     = 105,
        .baseSpAttack  = 70,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_GHOST, TYPE_ROCK),
        .catchRate = 75,
        .expYield = 162,
        .evYield_Speed = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FLYING, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_LEVITATE, ABILITY_NONE, ABILITY_INFILTRATOR },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Noctally"),
        .cryId = CRY_NOCTALLY,
        .natDexNum = NATIONAL_DEX_NOCTALLY,
        .categoryName = _("Tally"),
        .height = 7,
        .weight = 31,
        .description = COMPOUND_STRING(
            "It keeps the count of the dead in chalk,\n"
            "one stroke each, on the CATACOMBS' walls.\n"
            "The tally under the OLD QUARTER stops at\n"
            "four hundred and twelve."),
        .pokemonScale = 374,
        .pokemonOffset = 13,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Noctally,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 8,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 14),
            ANIMCMD_FRAME(1, 30),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SLIDE_WOBBLE,
        .enemyMonElevation = 6,
        .backPic = gMonBackPic_Noctally,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 11,
        .backAnimId = BACK_ANIM_V_SHAKE_LOW,
        .palette = gMonPalette_Noctally,
        .shinyPalette = gMonShinyPalette_Noctally,
        .iconSprite = gMonIcon_Noctally,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 9, SHADOW_SIZE_M)
        FOOTPRINT(Noctally)
        OVERWORLD(
            sPicTable_Noctally,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_NONE,
            sAnimTable_Following,
            gOverworldPalette_Noctally,
            gShinyOverworldPalette_Noctally
        )
        .overworldEncounterBehavior = OWE_FLEE_PLAYER_NORMAL, // it flits off down the gallery when it is seen
        .levelUpLearnset = sNoctallyLevelUpLearnset,
        .teachableLearnset = sNoctallyTeachableLearnset,
    },

    [SPECIES_NEWTRON] =
    {
        .baseHP        = 105,
        .baseAttack    = 60,
        .baseDefense   = 80,
        .baseSpeed     = 60,
        .baseSpAttack  = 100,
        .baseSpDefense = 100,
        .types = MON_TYPES(TYPE_ICE, TYPE_POISON),
        .catchRate = 45,
        .expYield = 175,
        .evYield_HP = 1,
        .evYield_SpDefense = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_1, EGG_GROUP_AMORPHOUS),
        .abilities = { ABILITY_LIQUID_OOZE, ABILITY_ICE_BODY, ABILITY_REGENERATOR },
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Newtron"),
        .cryId = CRY_NEWTRON,
        .natDexNum = NATIONAL_DEX_NEWTRON,
        .categoryName = _("Coolant"),
        .height = 10,
        .weight = 280,
        .description = COMPOUND_STRING(
            "HALCYON drained the CORE's coolant into\n"
            "MIREWOOD, and within a year these pale\n"
            "newts were sitting in it. The water\n"
            "around one never warms, even in summer."),
        .pokemonScale = 284,
        .pokemonOffset = 6,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Newtron,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 24),
            ANIMCMD_FRAME(1, 26),
            ANIMCMD_FRAME(0, 12),
        ),
        .frontAnimId = ANIM_V_SQUISH_AND_BOUNCE_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Newtron,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 7,
        .backAnimId = BACK_ANIM_SHRINK_GROW,
        .palette = gMonPalette_Newtron,
        .shinyPalette = gMonShinyPalette_Newtron,
        .iconSprite = gMonIcon_Newtron,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_SLOW,
        SHADOW(2, 6, SHADOW_SIZE_L)
        FOOTPRINT(Newtron)
        OVERWORLD(
            sPicTable_Newtron,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Newtron,
            gShinyOverworldPalette_Newtron
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // it turns its head to follow you and does nothing else
        .levelUpLearnset = sNewtronLevelUpLearnset,
        .teachableLearnset = sNewtronTeachableLearnset,
    },

    [SPECIES_TREADILLO] =
    {
        .baseHP        = 70,
        .baseAttack    = 90,
        .baseDefense   = 110,
        .baseSpeed     = 70,
        .baseSpAttack  = 35,
        .baseSpDefense = 60,
        .types = MON_TYPES(TYPE_GROUND, TYPE_STEEL),
        .catchRate = 90,
        .expYield = 148,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_BULLETPROOF, ABILITY_BATTLE_ARMOR, ABILITY_SPEED_BOOST },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Treadillo"),
        .cryId = CRY_TREADILLO,
        .natDexNum = NATIONAL_DEX_TREADILLO,
        .categoryName = _("Tread"),
        .height = 6,
        .weight = 330,
        .description = COMPOUND_STRING(
            "It grew up inside a truck tyre left on\n"
            "the OLD HIGHWAY, and the two became one.\n"
            "Curled up it rolls downhill. The lamp on\n"
            "its tail lights whenever it brakes."),
        .pokemonScale = 445,
        .pokemonOffset = 15,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Treadillo,
        .frontPicSize = MON_COORDS_SIZE(64, 48),
        .frontPicYOffset = 7,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Treadillo,
        .backPicSize = MON_COORDS_SIZE(64, 48),
        .backPicYOffset = 10,
        .backAnimId = BACK_ANIM_H_SPRING,
        .palette = gMonPalette_Treadillo,
        .shinyPalette = gMonShinyPalette_Treadillo,
        .iconSprite = gMonIcon_Treadillo,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(1, 4, SHADOW_SIZE_L)
        FOOTPRINT(Treadillo)
        OVERWORLD(
            sPicTable_Treadillo,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Treadillo,
            gShinyOverworldPalette_Treadillo
        )
        .overworldEncounterBehavior = OWE_FLEE_PLAYER_NORMAL, // it curls up and rolls away when you come close
        .levelUpLearnset = sTreadilloLevelUpLearnset,
        .teachableLearnset = sTreadilloTeachableLearnset,
    },

    [SPECIES_KLAXOWL] =
    {
        .baseHP        = 85,
        .baseAttack    = 50,
        .baseDefense   = 75,
        .baseSpeed     = 80,
        .baseSpAttack  = 115,
        .baseSpDefense = 95,
        .types = MON_TYPES(TYPE_PSYCHIC, TYPE_FLYING),
        .catchRate = 45,
        .expYield = 172,
        .evYield_SpAttack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FLYING),
        .abilities = { ABILITY_FOREWARN, ABILITY_SOUNDPROOF, ABILITY_PUNK_ROCK },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Klaxowl"),
        .cryId = CRY_KLAXOWL,
        .natDexNum = NATIONAL_DEX_KLAXOWL,
        .categoryName = _("Siren"),
        .height = 10,
        .weight = 195,
        .description = COMPOUND_STRING(
            "Its horns sound before a fire, a flood or\n"
            "a cave-in, never after. On the night of\n"
            "the ASHFALL, people say, every one in the\n"
            "north called at once. No siren did."),
        .pokemonScale = 295,
        .pokemonOffset = 6,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Klaxowl,
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 12),
            ANIMCMD_FRAME(1, 16),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 16),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_VIBRATE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Klaxowl,
        .backPicSize = MON_COORDS_SIZE(48, 56),
        .backPicYOffset = 8,
        .backAnimId = BACK_ANIM_H_VIBRATE,
        .palette = gMonPalette_Klaxowl,
        .shinyPalette = gMonShinyPalette_Klaxowl,
        .iconSprite = gMonIcon_Klaxowl,
        .iconPalIndex = 2,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 6, SHADOW_SIZE_M)
        FOOTPRINT(Klaxowl)
        OVERWORLD(
            sPicTable_Klaxowl,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Klaxowl,
            gShinyOverworldPalette_Klaxowl
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // a lookout: it turns to keep you in sight
        .levelUpLearnset = sKlaxowlLevelUpLearnset,
        .teachableLearnset = sKlaxowlTeachableLearnset,
    },

    [SPECIES_SLAGAPACE] =
    {
        .baseHP        = 95,
        .baseAttack    = 85,
        .baseDefense   = 125,
        .baseSpeed     = 25,
        .baseSpAttack  = 75,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_FIRE, TYPE_ROCK),
        .catchRate = 75,
        .expYield = 162,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 25,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_MONSTER, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_MAGMA_ARMOR, ABILITY_SOLID_ROCK, ABILITY_DROUGHT },
        .bodyColor = BODY_COLOR_BLACK,
        .speciesName = _("Slagapace"),
        .cryId = CRY_SLAGAPACE,
        .natDexNum = NATIONAL_DEX_SLAGAPACE,
        .categoryName = _("Slag"),
        .height = 12,
        .weight = 2150,
        .description = COMPOUND_STRING(
            "Slag from the KILN crusted over its shell\n"
            "and it never noticed. The seams between\n"
            "the plates still glow. On a cold night\n"
            "travellers camp beside one for warmth."),
        .pokemonScale = 256,
        .pokemonOffset = 2,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Slagapace,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 16),
            ANIMCMD_FRAME(1, 30),
            ANIMCMD_FRAME(0, 12),
        ),
        .frontAnimId = ANIM_SHAKE_GLOW_RED_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Slagapace,
        .backPicSize = MON_COORDS_SIZE(56, 48),
        .backPicYOffset = 9,
        .backAnimId = BACK_ANIM_SHAKE_GLOW_RED,
        .palette = gMonPalette_Slagapace,
        .shinyPalette = gMonShinyPalette_Slagapace,
        .iconSprite = gMonIcon_Slagapace,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_SLOW,
        SHADOW(1, 7, SHADOW_SIZE_L)
        FOOTPRINT(Slagapace)
        OVERWORLD(
            sPicTable_Slagapace,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Slagapace,
            gShinyOverworldPalette_Slagapace
        )
        .overworldEncounterBehavior = OWE_IGNORE_PLAYER, // it plods on: nothing on this road has ever hurried it
        .levelUpLearnset = sSlagapaceLevelUpLearnset,
        .teachableLearnset = sSlagapaceTeachableLearnset,
    },

    [SPECIES_FERROCUR] =
    {
        .baseHP        = 80,
        .baseAttack    = 115,
        .baseDefense   = 100,
        .baseSpeed     = 95,
        .baseSpAttack  = 45,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_STEEL, TYPE_DARK),
        .catchRate = 45,
        .expYield = 174,
        .evYield_Attack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_GUARD_DOG, ABILITY_STRONG_JAW, ABILITY_STEELY_SPIRIT },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Ferrocur"),
        .cryId = CRY_FERROCUR,
        .natDexNum = NATIONAL_DEX_FERROCUR,
        .categoryName = _("Rail Hound"),
        .height = 11,
        .weight = 1400,
        .description = COMPOUND_STRING(
            "It was a yard dog once. Rail iron grew\n"
            "over it plate by plate, and it still\n"
            "walks the lines of OLD CINDERHALL each\n"
            "night, waiting for the last shuttle."),
        .pokemonScale = 268,
        .pokemonOffset = 1,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Ferrocur,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 2,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 14),
            ANIMCMD_FRAME(1, 8),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 24),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_BACK_AND_LUNGE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Ferrocur,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 6,
        .backAnimId = BACK_ANIM_JOLT_RIGHT,
        .palette = gMonPalette_Ferrocur,
        .shinyPalette = gMonShinyPalette_Ferrocur,
        .iconSprite = gMonIcon_Ferrocur,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_FAST,
        SHADOW(4, 9, SHADOW_SIZE_L)
        FOOTPRINT(Ferrocur)
        OVERWORLD(
            sPicTable_Ferrocur,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Ferrocur,
            gShinyOverworldPalette_Ferrocur
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // a yard dog: it sees you off its street, at a walk
        .levelUpLearnset = sFerrocurLevelUpLearnset,
        .teachableLearnset = sFerrocurTeachableLearnset,
    },

    [SPECIES_HEARTHULK] =
    {
        .baseHP        = 100,
        .baseAttack    = 120,
        .baseDefense   = 115,
        .baseSpeed     = 45,
        .baseSpAttack  = 55,
        .baseSpDefense = 80,
        .types = MON_TYPES(TYPE_ROCK, TYPE_FIGHTING),
        .catchRate = 45,
        .expYield = 178,
        .evYield_Attack = 1,
        .evYield_Defense = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 25,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_HUMAN_LIKE, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_IRON_FIST, ABILITY_STURDY, ABILITY_THERMAL_EXCHANGE },
        .bodyColor = BODY_COLOR_GRAY,
        .speciesName = _("Hearthulk"),
        .cryId = CRY_HEARTHULK,
        .natDexNum = NATIONAL_DEX_HEARTHULK,
        .categoryName = _("Core Warden"),
        .height = 19,
        .weight = 3200,
        .description = COMPOUND_STRING(
            "It stood guard on the CORE's furnace ring\n"
            "the night of the ASHFALL. Nobody came to\n"
            "relieve it. It carries the ring's last\n"
            "heat in its chest and still keeps watch."),
        .pokemonScale = 256,
        .pokemonOffset = 2,
        .trainerScale = 407,
        .trainerOffset = 10,
        .frontPic = gMonFrontPic_Hearthulk,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 40),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_SHAKE_LOW_TWICE_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Hearthulk,
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 5,
        .backAnimId = BACK_ANIM_V_SHAKE_LOW,
        .palette = gMonPalette_Hearthulk,
        .shinyPalette = gMonShinyPalette_Hearthulk,
        .iconSprite = gMonIcon_Hearthulk,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 7, SHADOW_SIZE_XL_BATTLE_ONLY)
        FOOTPRINT(Hearthulk)
        OVERWORLD(
            sPicTable_Hearthulk,
            SIZE_32x32,
            SHADOW_SIZE_L,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Hearthulk,
            gShinyOverworldPalette_Hearthulk
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // a warden: it walks you off its post
        .levelUpLearnset = sHearthulkLevelUpLearnset,
        .teachableLearnset = sHearthulkTeachableLearnset,
    },

    [SPECIES_TOPIARCHIN] =
    {
        .baseHP        = 85,
        .baseAttack    = 85,
        .baseDefense   = 100,
        .baseSpeed     = 40,
        .baseSpAttack  = 45,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_GRASS, TYPE_GROUND),
        .catchRate = 90,
        .expYield = 146,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_GRASS),
        .abilities = { ABILITY_ROUGH_SKIN, ABILITY_SAP_SIPPER, ABILITY_SEED_SOWER },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Topiarchin"),
        .cryId = CRY_TOPIARCHIN,
        .natDexNum = NATIONAL_DEX_TOPIARCHIN,
        .categoryName = _("Box Hedge"),
        .height = 5,
        .weight = 120,
        .description = COMPOUND_STRING(
            "The hedge on its back was clipped square\n"
            "by a gardener who never came home. It\n"
            "burned in the ASHFALL and keeps growing.\n"
            "It trims the new shoots itself, badly."),
        .pokemonScale = 668,
        .pokemonOffset = 18,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Topiarchin,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 16),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 16),
        ),
        .frontAnimId = ANIM_SHRINK_GROW_VIBRATE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Topiarchin,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 7,
        .backAnimId = BACK_ANIM_SHRINK_GROW_VIBRATE,
        .palette = gMonPalette_Topiarchin,
        .shinyPalette = gMonShinyPalette_Topiarchin,
        .iconSprite = gMonIcon_Topiarchin,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(1, 8, SHADOW_SIZE_M)
        FOOTPRINT(Topiarchin)
        OVERWORLD(
            sPicTable_Topiarchin,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Topiarchin,
            gShinyOverworldPalette_Topiarchin
        )
        .overworldEncounterBehavior = OWE_FLEE_PLAYER_NORMAL, // shy: it trundles off, hedge and all
        .levelUpLearnset = sTopiarchinLevelUpLearnset,
        .teachableLearnset = sTopiarchinTeachableLearnset,
        .evolutions = EVOLUTION({EVO_LEVEL, 36, SPECIES_MAZEQUILL}),
    },

    [SPECIES_SCARABLOOM] =
    {
        .baseHP        = 80,
        .baseAttack    = 65,
        .baseDefense   = 110,
        .baseSpeed     = 45,
        .baseSpAttack  = 95,
        .baseSpDefense = 90,
        .types = MON_TYPES(TYPE_BUG, TYPE_GRASS),
        .catchRate = 60,
        .expYield = 166,
        .evYield_Defense = 1,
        .evYield_SpAttack = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_BUG, EGG_GROUP_GRASS),
        .abilities = { ABILITY_SHELL_ARMOR, ABILITY_LEAF_GUARD, ABILITY_SOLAR_POWER },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Scarabloom"),
        .cryId = CRY_SCARABLOOM,
        .natDexNum = NATIONAL_DEX_SCARABLOOM,
        .categoryName = _("Bell Jar"),
        .height = 6,
        .weight = 185,
        .description = COMPOUND_STRING(
            "Under its glass grows a garden bed from\n"
            "before the ASHFALL. It carries it into\n"
            "the sun each morning and has never let\n"
            "one flake of ash fall on the flowers."),
        .pokemonScale = 501,
        .pokemonOffset = 16,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Scarabloom,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 5,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 18),
            ANIMCMD_FRAME(1, 12),
            ANIMCMD_FRAME(0, 18),
        ),
        .frontAnimId = ANIM_SHAKE_GLOW_GREEN_SLOW,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Scarabloom,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 8,
        .backAnimId = BACK_ANIM_SHAKE_GLOW_GREEN,
        .palette = gMonPalette_Scarabloom,
        .shinyPalette = gMonShinyPalette_Scarabloom,
        .iconSprite = gMonIcon_Scarabloom,
        .iconPalIndex = 4,
        .pokemonJumpType = PKMN_JUMP_TYPE_SLOW,
        SHADOW(-2, 6, SHADOW_SIZE_L)
        FOOTPRINT(Scarabloom)
        OVERWORLD(
            sPicTable_Scarabloom,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_BUG,
            sAnimTable_Following,
            gOverworldPalette_Scarabloom,
            gShinyOverworldPalette_Scarabloom
        )
        .overworldEncounterBehavior = OWE_APPROACH_PLAYER_SLOW, // curious: it trundles up to see whether you are a flower
        .levelUpLearnset = sScarabloomLevelUpLearnset,
        .teachableLearnset = sScarabloomTeachableLearnset,
    },

    [SPECIES_REDACRANE] =
    {
        .baseHP        = 70,
        .baseAttack    = 110,
        .baseDefense   = 65,
        .baseSpeed     = 105,
        .baseSpAttack  = 70,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_DARK, TYPE_FLYING),
        .catchRate = 45,
        .expYield = 172,
        .evYield_Attack = 1,
        .evYield_Speed = 1,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FLYING, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_SHARPNESS, ABILITY_UNBURDEN, ABILITY_WIND_RIDER },
        .bodyColor = BODY_COLOR_WHITE,
        .speciesName = _("Redacrane"),
        .cryId = CRY_REDACRANE,
        .natDexNum = NATIONAL_DEX_REDACRANE,
        .categoryName = _("Paper Trail"),
        .height = 9,
        .weight = 3,
        .description = COMPOUND_STRING(
            "It folds itself from files that HALCYON\n"
            "put through the shredder. Unfold one and\n"
            "lay its strips side by side: every word\n"
            "they wanted gone is there, in order."),
        .pokemonScale = 359,
        .pokemonOffset = 9,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Redacrane,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 8),
            ANIMCMD_FRAME(1, 6),
            ANIMCMD_FRAME(0, 6),
            ANIMCMD_FRAME(1, 6),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_FIGURE_8,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Redacrane,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 8,
        .backAnimId = BACK_ANIM_CONVEX_DOUBLE_ARC,
        .palette = gMonPalette_Redacrane,
        .shinyPalette = gMonShinyPalette_Redacrane,
        .iconSprite = gMonIcon_Redacrane,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_FAST,
        SHADOW(2, 8, SHADOW_SIZE_M)
        FOOTPRINT(Redacrane)
        OVERWORLD(
            sPicTable_Redacrane,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Redacrane,
            gShinyOverworldPalette_Redacrane
        )
        .overworldEncounterBehavior = OWE_FLEE_PLAYER_NORMAL, // paper in a draught: it is gone the moment you come close
        .levelUpLearnset = sRedacraneLevelUpLearnset,
        .teachableLearnset = sRedacraneTeachableLearnset,
    },

    [SPECIES_GASKEEL] =
    {
        .baseHP        = 80,
        .baseAttack    = 95,
        .baseDefense   = 85,
        .baseSpeed     = 70,
        .baseSpAttack  = 60,
        .baseSpDefense = 70,
        .types = MON_TYPES(TYPE_WATER, TYPE_POISON),
        .catchRate = 75,
        .expYield = 160,
        .evYield_Attack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_2, EGG_GROUP_AMORPHOUS),
        .abilities = { ABILITY_SUCTION_CUPS, ABILITY_STORM_DRAIN, ABILITY_CORROSION },
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Gaskeel"),
        .cryId = CRY_GASKEEL,
        .natDexNum = NATIONAL_DEX_GASKEEL,
        .categoryName = _("Pipe Elbow"),
        .height = 13,
        .weight = 240,
        .description = COMPOUND_STRING(
            "It moved into the canal's pipes when the\n"
            "pumps stopped. The red ring at its neck\n"
            "is a gasket. When it finds a leak it\n"
            "plugs the hole with itself and waits."),
        .pokemonScale = 356,
        .pokemonOffset = 9,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Gaskeel,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 20),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 20),
        ),
        .frontAnimId = ANIM_H_SLIDE_WOBBLE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Gaskeel,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 7,
        .backAnimId = BACK_ANIM_H_SLIDE,
        .palette = gMonPalette_Gaskeel,
        .shinyPalette = gMonShinyPalette_Gaskeel,
        .iconSprite = gMonIcon_Gaskeel,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(4, 8, SHADOW_SIZE_L)
        FOOTPRINT(Gaskeel)
        OVERWORLD(
            sPicTable_Gaskeel,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_SLITHER,
            sAnimTable_Following,
            gOverworldPalette_Gaskeel,
            gShinyOverworldPalette_Gaskeel
        )
        .overworldEncounterBehavior = OWE_APPROACH_PLAYER_SLOW, // nosy: it comes to see who is rafting past its pipe
        .levelUpLearnset = sGaskeelLevelUpLearnset,
        .teachableLearnset = sGaskeelTeachableLearnset,
    },

    [SPECIES_NETTLEBUOY] =
    {
        .baseHP        = 95,
        .baseAttack    = 45,
        .baseDefense   = 85,
        .baseSpeed     = 45,
        .baseSpAttack  = 90,
        .baseSpDefense = 110,
        .types = MON_TYPES(TYPE_WATER, TYPE_FAIRY),
        .catchRate = 60,
        .expYield = 165,
        .evYield_SpDefense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_3, EGG_GROUP_AMORPHOUS),
        .abilities = { ABILITY_TANGLING_HAIR, ABILITY_WATER_ABSORB, ABILITY_WATER_BUBBLE },
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Nettlebuoy"),
        .cryId = CRY_NETTLEBUOY,
        .natDexNum = NATIONAL_DEX_NETTLEBUOY,
        .categoryName = _("Glass Float"),
        .height = 8,
        .weight = 21,
        .description = COMPOUND_STRING(
            "A glass fishing float that slipped its\n"
            "net and woke up. It drifts in HALCYON\n"
            "BAY with the torn mesh trailing. Boat\n"
            "crews call a sighting good luck."),
        .pokemonScale = 410,
        .pokemonOffset = 11,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Nettlebuoy,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 24),
            ANIMCMD_FRAME(1, 16),
            ANIMCMD_FRAME(0, 24),
        ),
        .frontAnimId = ANIM_RISING_WOBBLE,
        .enemyMonElevation = 4,
        .backPic = gMonBackPic_Nettlebuoy,
        .backPicSize = MON_COORDS_SIZE(48, 64),
        .backPicYOffset = 6,
        .backAnimId = BACK_ANIM_V_STRETCH,
        .palette = gMonPalette_Nettlebuoy,
        .shinyPalette = gMonShinyPalette_Nettlebuoy,
        .iconSprite = gMonIcon_Nettlebuoy,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 12, SHADOW_SIZE_M)
        FOOTPRINT(Nettlebuoy)
        OVERWORLD(
            sPicTable_Nettlebuoy,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_NONE,
            sAnimTable_Following,
            gOverworldPalette_Nettlebuoy,
            gShinyOverworldPalette_Nettlebuoy
        )
        .overworldEncounterBehavior = OWE_IGNORE_PLAYER, // it drifts wherever the current takes it
        .levelUpLearnset = sNettlebuoyLevelUpLearnset,
        .teachableLearnset = sNettlebuoyTeachableLearnset,
    },

    [SPECIES_PINGLER] =
    {
        .baseHP        = 90,
        .baseAttack    = 105,
        .baseDefense   = 115,
        .baseSpeed     = 50,
        .baseSpAttack  = 60,
        .baseSpDefense = 80,
        .types = MON_TYPES(TYPE_WATER, TYPE_STEEL),
        .catchRate = 45,
        .expYield = 173,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 25,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_2, EGG_GROUP_MINERAL),
        .abilities = { ABILITY_STURDY, ABILITY_ANALYTIC, ABILITY_STRONG_JAW },
        .bodyColor = BODY_COLOR_RED,
        .speciesName = _("Pingler"),
        .cryId = CRY_PINGLER,
        .natDexNum = NATIONAL_DEX_PINGLER,
        .categoryName = _("Recorder"),
        .height = 10,
        .weight = 950,
        .description = COMPOUND_STRING(
            "Its body is a recorder case built to\n"
            "outlast any disaster. The lamp on its\n"
            "stalk pings once a second, and in the\n"
            "dark it replays the last voices it heard."),
        .pokemonScale = 301,
        .pokemonOffset = 8,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Pingler,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 6,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 12),
            ANIMCMD_FRAME(1, 8),
            ANIMCMD_FRAME(0, 22),
            ANIMCMD_FRAME(1, 8),
            ANIMCMD_FRAME(0, 12),
        ),
        .frontAnimId = ANIM_GLOW_RED,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Pingler,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 10,
        .backAnimId = BACK_ANIM_SHAKE_GLOW_RED,
        .palette = gMonPalette_Pingler,
        .shinyPalette = gMonShinyPalette_Pingler,
        .iconSprite = gMonIcon_Pingler,
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(-1, 5, SHADOW_SIZE_L)
        FOOTPRINT(Pingler)
        OVERWORLD(
            sPicTable_Pingler,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_NONE,
            sAnimTable_Following,
            gOverworldPalette_Pingler,
            gShinyOverworldPalette_Pingler
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // drawn to any light in dark water, and you are carrying one
        .levelUpLearnset = sPinglerLevelUpLearnset,
        .teachableLearnset = sPinglerTeachableLearnset,
    },

    [SPECIES_CAPSTANCER] =
    {
        .baseHP        = 85,
        .baseAttack    = 115,
        .baseDefense   = 130,
        .baseSpeed     = 45,
        .baseSpAttack  = 50,
        .baseSpDefense = 85,
        .types = MON_TYPES(TYPE_WATER, TYPE_STEEL),
        .catchRate = 60,
        .expYield = 178,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 15,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_WATER_3),
        .abilities = { ABILITY_SHELL_ARMOR, ABILITY_STICKY_HOLD, ABILITY_TOUGH_CLAWS },
        .bodyColor = BODY_COLOR_BLUE,
        .speciesName = _("Capstancer"),
        .cryId = CRY_CAPSTANCER,
        .natDexNum = NATIONAL_DEX_CAPSTANCER,
        .categoryName = _("Capstan"),
        .height = 11,
        .weight = 1650,
        .description = COMPOUND_STRING(
            "When a storm blows in, it ropes itself\n"
            "to the quay and holds SALTGATE's boats\n"
            "all night. One claw has rusted into the\n"
            "shape of an anchor. It likes that claw."),
        .pokemonScale = 290,
        .pokemonOffset = 4,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Capstancer,
        .frontPicSize = MON_COORDS_SIZE(64, 56),
        .frontPicYOffset = 4,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 12),
            ANIMCMD_FRAME(1, 18),
            ANIMCMD_FRAME(0, 12),
        ),
        .frontAnimId = ANIM_H_SLIDE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Capstancer,
        .backPicSize = MON_COORDS_SIZE(64, 56),
        .backPicYOffset = 6,
        .backAnimId = BACK_ANIM_H_SLIDE,
        .palette = gMonPalette_Capstancer,
        .shinyPalette = gMonShinyPalette_Capstancer,
        .iconSprite = gMonIcon_Capstancer,
        .iconPalIndex = 3,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(2, 7, SHADOW_SIZE_L)
        FOOTPRINT(Capstancer)
        OVERWORLD(
            sPicTable_Capstancer,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_BUG,
            sAnimTable_Following,
            gOverworldPalette_Capstancer,
            gShinyOverworldPalette_Capstancer
        )
        .overworldEncounterBehavior = OWE_CHASE_PLAYER_SLOW, // grumpier than BOLLERMIT, and no faster
        .levelUpLearnset = sCapstancerLevelUpLearnset,
        .teachableLearnset = sCapstancerTeachableLearnset,
    },

    [SPECIES_MARMOLDER] =
    {
        .baseHP        = 95,
        .baseAttack    = 95,
        .baseDefense   = 80,
        .baseSpeed     = 100,
        .baseSpAttack  = 70,
        .baseSpDefense = 75,
        .types = MON_TYPES(TYPE_FIRE, TYPE_NORMAL),
        .catchRate = 75,
        .expYield = 175,
        .evYield_Speed = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 15,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD),
        .abilities = { ABILITY_WHITE_SMOKE, ABILITY_FLAME_BODY, ABILITY_GUTS },
        .bodyColor = BODY_COLOR_BROWN,
        .speciesName = _("Marmolder"),
        .cryId = CRY_MARMOLDER,
        .natDexNum = NATIONAL_DEX_MARMOLDER,
        .categoryName = _("Stoker"),
        .height = 10,
        .weight = 380,
        .description = COMPOUND_STRING(
            "It banks a coal in its tail the way the\n"
            "rail stokers banked a firebox, and the\n"
            "coal has not gone out since the ASHFALL.\n"
            "It folds its arms at anyone it doubts."),
        .pokemonScale = 380,
        .pokemonOffset = 9,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Marmolder,
        .frontPicSize = MON_COORDS_SIZE(56, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 20),
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_V_JUMPS_SMALL,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Marmolder,
        .backPicSize = MON_COORDS_SIZE(56, 64),
        .backPicYOffset = 4,
        .backAnimId = BACK_ANIM_V_SHAKE,
        .palette = gMonPalette_Marmolder,
        .shinyPalette = gMonShinyPalette_Marmolder,
        .iconSprite = gMonIcon_Marmolder,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(-3, 10, SHADOW_SIZE_L)
        FOOTPRINT(Marmolder)
        OVERWORLD(
            sPicTable_Marmolder,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Marmolder,
            gShinyOverworldPalette_Marmolder
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // it stands its ground, arms folded, and looks you over
        .levelUpLearnset = sMarmolderLevelUpLearnset,
        .teachableLearnset = sMarmolderTeachableLearnset,
    },

    [SPECIES_STUBBLAZE] =
    {
        .baseHP        = 75,
        .baseAttack    = 65,
        .baseDefense   = 65,
        .baseSpeed     = 120,
        .baseSpAttack  = 120,
        .baseSpDefense = 85,
        .types = MON_TYPES(TYPE_GRASS, TYPE_FIRE),
        .catchRate = 45,
        .expYield = 184,
        .evYield_SpAttack = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_GRASS),
        .abilities = { ABILITY_CHLOROPHYLL, ABILITY_FLASH_FIRE, ABILITY_MAGICIAN },
        .bodyColor = BODY_COLOR_YELLOW,
        .speciesName = _("Stubblaze"),
        .cryId = CRY_STUBBLAZE,
        .natDexNum = NATIONAL_DEX_STUBBLAZE,
        .categoryName = _("Stubble Fire"),
        .height = 13,
        .weight = 210,
        .description = COMPOUND_STRING(
            "Farmers once burned the stubble after\n"
            "harvest. Nobody does now, so at dusk it\n"
            "walks the dead fields itself, and the\n"
            "fire follows its tail and never spreads."),
        .pokemonScale = 270,
        .pokemonOffset = 2,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Stubblaze,
        .frontPicSize = MON_COORDS_SIZE(48, 64),
        .frontPicYOffset = 1,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(1, 24),
            ANIMCMD_FRAME(0, 10),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_JUMPS,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Stubblaze,
        .backPicSize = MON_COORDS_SIZE(48, 64),
        .backPicYOffset = 3,
        .backAnimId = BACK_ANIM_H_SLIDE,
        .palette = gMonPalette_Stubblaze,
        .shinyPalette = gMonShinyPalette_Stubblaze,
        .iconSprite = gMonIcon_Stubblaze,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_FAST,
        SHADOW(2, 9, SHADOW_SIZE_M)
        FOOTPRINT(Stubblaze)
        OVERWORLD(
            sPicTable_Stubblaze,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Stubblaze,
            gShinyOverworldPalette_Stubblaze
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // it watches you across the field and does not come closer
        .levelUpLearnset = sStubblazeLevelUpLearnset,
        .teachableLearnset = sStubblazeTeachableLearnset,
    },

    [SPECIES_MAZEQUILL] =
    {
        .baseHP        = 105,
        .baseAttack    = 105,
        .baseDefense   = 125,
        .baseSpeed     = 40,
        .baseSpAttack  = 55,
        .baseSpDefense = 90,
        .types = MON_TYPES(TYPE_GRASS, TYPE_GROUND),
        .catchRate = 45,
        .expYield = 180,
        .evYield_HP = 1,
        .evYield_Defense = 2,
        .genderRatio = PERCENT_FEMALE(50),
        .eggCycles = 20,
        .friendship = STANDARD_FRIENDSHIP,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_FIELD, EGG_GROUP_GRASS),
        .abilities = { ABILITY_ROUGH_SKIN, ABILITY_SAP_SIPPER, ABILITY_SEED_SOWER },
        .bodyColor = BODY_COLOR_GREEN,
        .speciesName = _("Mazequill"),
        .cryId = CRY_MAZEQUILL,
        .natDexNum = NATIONAL_DEX_MAZEQUILL,
        .categoryName = _("Hedge Maze"),
        .height = 11,
        .weight = 950,
        .description = COMPOUND_STRING(
            "The burnt hedge on its back grew in\n"
            "again, and it clips the paths itself.\n"
            "Small creatures that lose their way in\n"
            "the maze are walked out, very politely."),
        .pokemonScale = 350,
        .pokemonOffset = 7,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_Mazequill,
        .frontPicSize = MON_COORDS_SIZE(56, 56),
        .frontPicYOffset = 3,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 16),
            ANIMCMD_FRAME(1, 14),
            ANIMCMD_FRAME(0, 16),
        ),
        .frontAnimId = ANIM_SHRINK_GROW_VIBRATE,
        .enemyMonElevation = 0,
        .backPic = gMonBackPic_Mazequill,
        .backPicSize = MON_COORDS_SIZE(56, 56),
        .backPicYOffset = 6,
        .backAnimId = BACK_ANIM_SHRINK_GROW_VIBRATE,
        .palette = gMonPalette_Mazequill,
        .shinyPalette = gMonShinyPalette_Mazequill,
        .iconSprite = gMonIcon_Mazequill,
        .iconPalIndex = 5,
        .pokemonJumpType = PKMN_JUMP_TYPE_NORMAL,
        SHADOW(1, 8, SHADOW_SIZE_L)
        FOOTPRINT(Mazequill)
        OVERWORLD(
            sPicTable_Mazequill,
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_Mazequill,
            gShinyOverworldPalette_Mazequill
        )
        .overworldEncounterBehavior = OWE_WATCH_PLAYER_NORMAL, // calm: it looks up from its clipping and goes back to it
        .levelUpLearnset = sMazequillLevelUpLearnset,
        .teachableLearnset = sMazequillTeachableLearnset,
    },

#ifdef __INTELLISENSE__
};
#endif
