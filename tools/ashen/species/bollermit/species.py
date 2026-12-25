"""BOLLERMIT, the bollard crab: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='BOLLERMIT', name='Bollermit', folder='bollermit', what='the bollard crab',
    id=1582, dex=1035,
    hp=50, attack=65, defense=90, speed=35, sp_attack=30, sp_defense=55,
    types=('WATER', 'STEEL'), catch_rate=150, exp_yield=65, ev=(('Defense', 1),), item_rare='METAL_COAT',
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_3',), abilities=('SHELL_ARMOR', 'STICKY_HOLD', 'TOUGH_CLAWS'),
    body_color='BLUE', category='Mooring', height=5, weight=380,
    description=("It moves into an iron bollard when its",
                 "shell gets tight, rope and all. SALTGATE",
                 "dockers moor small boats to the big ones",
                 "and pay them in fish heads."),
    pokemon_scale=590, pokemon_offset=18, trainer_scale=256, trainer_offset=0,
    front_size=(64, 56), front_y=5,
    front_frames=((0, 10), (1, 14), (0, 8), (1, 14), (0, 10)),   # the hook claw snaps twice
    front_anim='ANIM_H_SLIDE', elevation=0,
    back_size=(64, 56), back_y=8, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(4, 6, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_BUG',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'grumpy: it scuttles after whoever walks on its quay, and never fast'),
    level_up=((1, 'VISE_GRIP'), (1, 'HARDEN'), (4, 'WATER_GUN'), (8, 'METAL_CLAW'), (12, 'BUBBLE_BEAM'), (16, 'KNOCK_OFF'),
              (20, 'IRON_DEFENSE'), (24, 'RAZOR_SHELL'), (28, 'BULLET_PUNCH'), (32, 'IRON_HEAD'), (36, 'CRABHAMMER'),
              (40, 'SWORDS_DANCE'), (44, 'LIQUIDATION'), (48, 'ANCHOR_SHOT'), (52, 'HEAVY_SLAM'), (56, 'GUILLOTINE')),
    teachable='''AQUA_JET ATTRACT BLIZZARD BODY_PRESS BRICK_BREAK BRINE BULLDOZE CONFIDE CUT DIG DIVE DOUBLE_TEAM ENDURE FACADE
FALSE_SWIPE FLASH_CANNON FLIP_TURN FRUSTRATION GIGA_IMPACT GYRO_BALL HAIL HEAVY_SLAM HIDDEN_POWER HYPER_BEAM ICE_BEAM ICY_WIND
IRON_DEFENSE IRON_HEAD KNOCK_OFF LIQUIDATION METAL_CLAW MUD_SHOT PROTECT RAIN_DANCE RAZOR_SHELL REST RETURN ROCK_SLIDE ROCK_SMASH
ROCK_TOMB ROUND SCALD SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK STRENGTH SUBSTITUTE SURF SWAGGER SWORDS_DANCE TERA_BLAST THIEF
TOXIC WATERFALL WATER_PULSE WHIRLPOOL X_SCISSOR'''.split(),
    homes=(('MAP_SALTGATE_DOCKS', 5, 6),),
    cry=(('krabby', 0.92, 0.00, 1.00, 20, 900), ('klink', 0.85, 0.14, 0.32, 200, 1200, 0.55)),
)
