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

#ifdef __INTELLISENSE__
};
#endif
