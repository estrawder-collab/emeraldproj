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

#ifdef __INTELLISENSE__
};
#endif
