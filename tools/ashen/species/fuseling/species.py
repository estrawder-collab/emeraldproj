"""FUSELING, the pylon chick, OHMERON's first form: its game data (read by tools/ashen/species/add_species.py).
The baby forms (Jan 2027): FUSELING -> OHMERON (Lv 46)."""
SPECIES = dict(
    const='FUSELING', name='Fuseling', folder='fuseling', what='the pylon chick (evolves into OHMERON)',
    id=1632, dex=1077,
    hp=50, attack=40, defense=55, speed=60, sp_attack=85, sp_defense=60,   # 350
    types=('ELECTRIC', 'FLYING'), catch_rate=120, exp_yield=70, ev=(('SpAttack', 1),), item_rare='CELL_BATTERY',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING',), abilities=('STATIC', 'BIG_PECKS', 'VOLT_ABSORB'),
    body_color='BLUE', category='Fuse Chick', height=4, weight=35,
    description=("It wears a broken insulator cap like",
                 "a helmet. Flocks of them perch on the",
                 "dead power lines over FLOODGATE ROAD,",
                 "waiting for the current to come back."),
    pokemon_scale=430, pokemon_offset=16, trainer_scale=256, trainer_offset=0,
    front_size=(40, 64), front_y=3,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(40, 56), back_y=7, back_anim='BACK_ANIM_V_SHAKE',
    icon_pal=0, jump='PKMN_JUMP_TYPE_FAST', shadow=(1, 4, 'SHADOW_SIZE_S'),
    ow_shadow='SHADOW_SIZE_S', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'it hops away, crackling'),
    level_up=((1, 'PECK'), (1, 'CHARGE'), (5, 'THUNDER_SHOCK'), (9, 'LEER'), (13, 'PLUCK'), (17, 'SPARK'), (21, 'THUNDER_WAVE'),
              (25, 'AIR_CUTTER'), (29, 'ELECTRO_BALL'), (33, 'ROOST'), (37, 'AIR_SLASH'), (41, 'DISCHARGE'), (45, 'TAILWIND')),
    teachable='''ACROBATICS AERIAL_ACE AGILITY AIR_CUTTER AIR_SLASH ATTRACT CHARGE CHARGE_BEAM CONFIDE DEFOG DISCHARGE DOUBLE_TEAM
DUAL_WINGBEAT EERIE_IMPULSE ELECTRIC_TERRAIN ELECTROWEB ELECTRO_BALL ENDURE FACADE FLASH FLY LIGHT_SCREEN MAGNET_RISE PLUCK
PROTECT RAIN_DANCE REST ROOST ROUND SHOCK_WAVE SLEEP_TALK SNORE STEEL_WING SUBSTITUTE SWAGGER SWIFT TAILWIND TERA_BLAST
THUNDER THUNDERBOLT THUNDER_WAVE TOXIC UPROAR U_TURN VOLT_SWITCH'''.split(),
    home=('MAP_FLOODGATE_ROAD', 38, 39),
    cry_drive=1.8,
    cry=(('wattrel', 1.05, 0.00, 1.00, 20, 800), ('magnemite', 1.30, 0.22, 0.35, 100, 1000, 0.30)),   # a cheep, then a fizz
)
