"""CAPSTANCER, the capstan crab, BOLLERMIT's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='CAPSTANCER', name='Capstancer', folder='capstancer', what='the capstan crab (evolves from BOLLERMIT)',
    id=1597, dex=1050, evolves_from=('BOLLERMIT', 20),
    hp=75, attack=100, defense=115, speed=40, sp_attack=40, sp_defense=80,   # 450 (the third-stages pass, Jan 2027)
    types=('WATER', 'STEEL'), catch_rate=90, exp_yield=158, ev=(('Defense', 2),),
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_3',), abilities=('SHELL_ARMOR', 'STICKY_HOLD', 'TOUGH_CLAWS'),
    body_color='BLUE', category='Capstan', height=11, weight=1650,
    description=("When a storm blows in, it ropes itself",
                 "to the quay and holds SALTGATE's boats",
                 "all night. One claw has rusted into the",
                 "shape of an anchor. It likes that claw."),
    pokemon_scale=290, pokemon_offset=4, trainer_scale=256, trainer_offset=0,
    front_size=(64, 56), front_y=4,
    front_frames=((0, 12), (1, 18), (0, 12)),                    # it settles its weight on its legs
    front_anim='ANIM_H_SLIDE', elevation=0,
    back_size=(64, 56), back_y=6, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_BUG',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'grumpier than BOLLERMIT, and no faster'),
    level_up=((0, 'ANCHOR_SHOT'), (1, 'ANCHOR_SHOT'), (1, 'VISE_GRIP'), (1, 'HARDEN'), (1, 'WATER_GUN'), (1, 'METAL_CLAW'),
              (12, 'BUBBLE_BEAM'), (16, 'KNOCK_OFF'), (20, 'IRON_DEFENSE'), (26, 'RAZOR_SHELL'), (31, 'BULLET_PUNCH'),
              (36, 'IRON_HEAD'), (41, 'CRABHAMMER'), (46, 'SWORDS_DANCE'), (51, 'LIQUIDATION'), (56, 'HEAVY_SLAM'),
              (61, 'BODY_PRESS'), (66, 'GUILLOTINE')),
    teachable='''AQUA_JET ATTRACT BLIZZARD BODY_PRESS BRICK_BREAK BRINE BULK_UP BULLDOZE CONFIDE CUT DIG DIVE DOUBLE_TEAM EARTHQUAKE
ENDURE FACADE FALSE_SWIPE FLASH_CANNON FLIP_TURN FRUSTRATION GIGA_IMPACT GYRO_BALL HAIL HEAVY_SLAM HIDDEN_POWER
HYPER_BEAM ICE_BEAM ICY_WIND IRON_DEFENSE IRON_HEAD KNOCK_OFF LIQUIDATION METAL_CLAW MUD_SHOT PROTECT RAIN_DANCE
RAZOR_SHELL REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SCALD SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK
STONE_EDGE STRENGTH SUBSTITUTE SUPERPOWER SURF SWAGGER SWORDS_DANCE TERA_BLAST THIEF TOXIC WATERFALL WATER_PULSE
WHIRLPOOL X_SCISSOR'''.split(),
    cry=(('kingler', 0.85, 0.00, 1.00, 20, 1200), ('klang', 0.80, 0.18, 0.35, 200, 1500, 0.70)),   # a deeper snap, then a slow clank
)
