"""DERRICLAW, the harbour crane crab, CAPSTANCER's evolution: its game data (read by tools/ashen/species/add_species.py).
The third stages (Jan 2027): BOLLERMIT -> CAPSTANCER (Lv 20) -> DERRICLAW (Lv 38)."""
SPECIES = dict(
    const='DERRICLAW', name='Derriclaw', folder='derriclaw', what='the harbour crane crab (evolves from CAPSTANCER)',
    id=1626, dex=1071, evolves_from=('CAPSTANCER', 38),
    hp=95, attack=130, defense=140, speed=45, sp_attack=45, sp_defense=80,   # 535
    types=('WATER', 'STEEL'), catch_rate=45, exp_yield=241, ev=(('Attack', 1), ('Defense', 2)),
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_3',), abilities=('SHELL_ARMOR', 'STICKY_HOLD', 'TOUGH_CLAWS'),
    body_color='BLUE', category='Harbor Crane', height=19, weight=3200,
    description=("Its great claw grew into a crane arm,",
                 "and it swings whole cargo crates off",
                 "the wrecks in SALTGATE's harbour. The",
                 "dockers still shout orders at it."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=1,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_H_SLIDE', elevation=0,
    back_size=(64, 64), back_y=4, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_BUG',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'it swings round at you, slowly'),
    level_up=((0, 'HEAVY_SLAM'), (1, 'HEAVY_SLAM'), (1, 'ANCHOR_SHOT'), (1, 'VISE_GRIP'), (1, 'HARDEN'), (1, 'WATER_GUN'), (1, 'METAL_CLAW'),
              (12, 'BUBBLE_BEAM'), (16, 'KNOCK_OFF'), (20, 'IRON_DEFENSE'), (26, 'RAZOR_SHELL'), (31, 'BULLET_PUNCH'),
              (36, 'IRON_HEAD'), (42, 'CRABHAMMER'), (47, 'SWORDS_DANCE'), (52, 'LIQUIDATION'), (58, 'SUPERPOWER'),
              (63, 'BODY_PRESS'), (68, 'GUILLOTINE')),
    teachable='''AQUA_JET ATTRACT BLIZZARD BODY_PRESS BRICK_BREAK BRINE BULK_UP BULLDOZE CONFIDE CUT DIG DIVE DOUBLE_TEAM EARTHQUAKE
ENDURE FACADE FALSE_SWIPE FLASH_CANNON FLIP_TURN FRUSTRATION GIGA_IMPACT GYRO_BALL HAIL HAMMER_ARM HEAVY_SLAM HIDDEN_POWER
HYPER_BEAM ICE_BEAM ICY_WIND IRON_DEFENSE IRON_HEAD KNOCK_OFF LIQUIDATION METAL_CLAW MUD_SHOT PROTECT RAIN_DANCE
RAZOR_SHELL REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SCALD SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK
STONE_EDGE STRENGTH SUBSTITUTE SUPERPOWER SURF SWAGGER SWORDS_DANCE TERA_BLAST THIEF TOXIC WATERFALL WATER_PULSE
WHIRLPOOL X_SCISSOR'''.split(),
    cry=(('kingler', 0.72, 0.00, 1.00, 20, 1400), ('klang', 0.65, 0.22, 0.45, 200, 1800, 0.80)),   # a slow snap, then a winch grinding
)
