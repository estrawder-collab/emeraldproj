"""OHMERON, the pylon heron: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='OHMERON', name='Ohmeron', folder='ohmeron', what='the pylon heron',
    id=1580, dex=1033, evolves_from=('FUSELING', 46),                      # the first Pokedex number kept in SaveBlock2's extra flags (1033-1128)
    hp=75, attack=60, defense=80, speed=80, sp_attack=110, sp_defense=80,
    types=('ELECTRIC', 'FLYING'), catch_rate=60, exp_yield=168, ev=(('SpAttack', 2),), item_rare='CELL_BATTERY',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING',), abilities=('STATIC', 'BIG_PECKS', 'VOLT_ABSORB'),
    body_color='BLUE', category='Pylon', height=16, weight=415,
    description=("It roosts where the grid went dark, on",
                 "legs like pylons. The spark it dangles",
                 "from its beak lures prey, and is the only",
                 "light PYLON WALK has had in eight years."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=319, trainer_offset=3,
    front_size=(56, 64), front_y=2,
    front_frames=((0, 12), (1, 8), (0, 6), (1, 8), (0, 6), (1, 18), (0, 10)),    # the spark on its wire stutters, then bursts
    front_anim='ANIM_FLASH_YELLOW', elevation=0,
    back_size=(40, 64), back_y=4, back_anim='BACK_ANIM_SHAKE_FLASH_YELLOW',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(7, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'a heron: it stands and fishes, whoever walks by'),
    level_up=((1, 'PECK'), (1, 'CHARGE'), (5, 'THUNDER_SHOCK'), (9, 'LEER'), (13, 'PLUCK'), (17, 'SPARK'), (21, 'THUNDER_WAVE'),
              (25, 'AIR_CUTTER'), (29, 'ELECTRO_BALL'), (33, 'ROOST'), (37, 'AIR_SLASH'), (41, 'DISCHARGE'), (45, 'TAILWIND'),
              (49, 'DRILL_PECK'), (53, 'THUNDERBOLT'), (57, 'HURRICANE'), (61, 'THUNDER')),
    teachable='''ACROBATICS AERIAL_ACE AGILITY AIR_CUTTER AIR_SLASH ATTRACT BRAVE_BIRD CHARGE CHARGE_BEAM CONFIDE DEFOG DISCHARGE
DOUBLE_TEAM DRILL_PECK DUAL_WINGBEAT EERIE_IMPULSE ELECTRIC_TERRAIN ELECTRO_BALL ELECTROWEB ENDURE FACADE FLASH FLY GIGA_IMPACT
HURRICANE HYPER_BEAM LIGHT_SCREEN MAGNET_RISE PLUCK PROTECT RAIN_DANCE REST ROOST ROUND SHOCK_WAVE SLEEP_TALK SNORE STEEL_WING
SUBSTITUTE SWAGGER SWIFT TAILWIND TERA_BLAST THUNDER THUNDERBOLT THUNDER_WAVE TOXIC U_TURN UPROAR VOLT_SWITCH WILD_CHARGE
ZAP_CANNON'''.split(),
    home=('MAP_PYLON_WALK', 51, 52),
    cry=(('cramorant', 0.85, 0.00, 1.00, 20, 1000), ('magnemite', 1.05, 0.30, 0.40, 200, 1500)),
)
