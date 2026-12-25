"""CHALKULA, the reckoning bat, NOCTALLY's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='CHALKULA', name='Chalkula', folder='chalkula', what='the reckoning bat (evolves from NOCTALLY)',
    id=1610, dex=1063, evolves_from=('NOCTALLY', 50),
    hp=75, attack=112, defense=78, speed=105, sp_attack=70, sp_defense=75,
    types=('GHOST', 'ROCK'), catch_rate=45, exp_yield=180, ev=(('Attack', 1), ('Speed', 1)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING', 'MINERAL'), abilities=('LEVITATE', 'NONE', 'INFILTRATOR'),
    body_color='BLACK', category='Reckoning', height=12, weight=142,
    description=("It wears the count on its cloak now, in",
                 "strokes of five. When a name is copied",
                 "from a wall, one stroke fades, and it",
                 "nods to whoever held the pencil."),
    pokemon_scale=269, pokemon_offset=1, trainer_scale=256, trainer_offset=0,
    front_size=(48, 64), front_y=2,
    front_frames=((0, 14), (1, 30), (0, 10)),    # the strokes on its cloak and its eyes light up
    front_anim='ANIM_V_SLIDE_WOBBLE', elevation=4,
    back_size=(40, 64), back_y=4, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 13, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it stops counting and looks at you'),
    level_up=((0, 'LEECH_LIFE'), (1, 'LEECH_LIFE'), (1, 'ASTONISH'), (1, 'SUPERSONIC'), (1, 'ROCK_THROW'),
              (1, 'CONFUSE_RAY'), (13, 'SHADOW_SNEAK'), (17, 'ROCK_TOMB'), (21, 'MEAN_LOOK'), (25, 'HEX'),
              (29, 'ANCIENT_POWER'), (33, 'ROCK_SLIDE'), (37, 'SHADOW_CLAW'), (41, 'CURSE'), (45, 'POWER_GEM'),
              (49, 'PHANTOM_FORCE'), (55, 'STONE_EDGE'), (60, 'DESTINY_BOND'), (65, 'HEAD_SMASH'),
              (70, 'POLTERGEIST')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER ANCIENT_POWER ATTRACT CALM_MIND CONFIDE CURSE DARK_PULSE DOUBLE_TEAM DREAM_EATER
DUAL_WINGBEAT ENDURE FACADE FLASH FRUSTRATION GIGA_IMPACT HEX HIDDEN_POWER HYPER_BEAM LEECH_LIFE METEOR_BEAM
NIGHT_SHADE OMINOUS_WIND PAIN_SPLIT PHANTOM_FORCE POLTERGEIST POWER_GEM PROTECT PSYCHIC_FANGS PSYCH_UP REST RETURN
ROCK_POLISH ROCK_SLIDE ROCK_TOMB ROUND SANDSTORM SECRET_POWER SHADOW_BALL SHADOW_CLAW SLEEP_TALK SMACK_DOWN SNATCH
SNORE SPITE STEALTH_ROCK STONE_EDGE SUBSTITUTE SUCKER_PUNCH SWAGGER SWORDS_DANCE TAUNT TERA_BLAST THIEF TORMENT TOXIC
TRICK U_TURN WILL_O_WISP'''.split(),
    cry=(('swoobat', 0.92, 0.00, 1.00, 20, 1000), ('duskull', 0.85, 0.16, 0.40, 200, 2000)),   # a longer squeak and a hollow moan
)
