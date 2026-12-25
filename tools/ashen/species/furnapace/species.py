"""FURNAPACE, the crucible tortoise, SLAGAPACE's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='FURNAPACE', name='Furnapace', folder='furnapace', what='the crucible tortoise (evolves from SLAGAPACE)',
    id=1602, dex=1055, evolves_from=('SLAGAPACE', 40),
    hp=100, attack=90, defense=135, speed=25, sp_attack=80, sp_defense=85,
    types=('FIRE', 'ROCK'), catch_rate=45, exp_yield=180, ev=(('Defense', 2),),
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('MONSTER', 'MINERAL'), abilities=('MAGMA_ARMOR', 'SOLID_ROCK', 'DROUGHT'),
    body_color='BLACK', category='Crucible', height=19, weight=4200,
    description=("It carries a crucible of melt that never",
                 "cools. The KILN's founders dip a ladle,",
                 "bow, and leave it scrap iron in thanks.",
                 "It has not spilled a drop in eight years."),
    pokemon_scale=256, pokemon_offset=2, trainer_scale=422, trainer_offset=10,
    front_size=(56, 56), front_y=4,
    front_frames=((0, 16), (1, 30), (0, 12)),    # the melt shimmers and a drip runs down the side
    front_anim='ANIM_SHAKE_GLOW_RED_SLOW', elevation=0,
    back_size=(56, 56), back_y=7, back_anim='BACK_ANIM_SHAKE_GLOW_RED',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it will not spill a drop for you'),
    level_up=((0, 'HEAT_CRASH'), (1, 'HEAT_CRASH'), (1, 'TACKLE'), (1, 'WITHDRAW'), (1, 'EMBER'), (1, 'ROCK_THROW'),
              (12, 'SMOKESCREEN'), (16, 'INCINERATE'), (20, 'ROCK_TOMB'), (24, 'IRON_DEFENSE'), (28, 'LAVA_PLUME'),
              (32, 'ANCIENT_POWER'), (36, 'ROCK_SLIDE'), (40, 'BODY_PRESS'), (45, 'EARTH_POWER'),
              (50, 'SHELL_SMASH'), (55, 'STONE_EDGE'), (60, 'HEAVY_SLAM'), (66, 'EXPLOSION')),
    teachable='''ANCIENT_POWER ATTRACT BODY_PRESS BODY_SLAM BULLDOZE BURNING_JEALOUSY CONFIDE DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER
ENDURE EXPLOSION FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLASH_CANNON FRUSTRATION GIGA_IMPACT GYRO_BALL HEAT_CRASH
HEAT_WAVE HEAVY_SLAM HIDDEN_POWER HYPER_BEAM INCINERATE IRON_DEFENSE IRON_HEAD LAVA_PLUME OVERHEAT POWER_GEM PROTECT
REST RETURN ROCK_BLAST ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SANDSTORM SCORCHING_SANDS SECRET_POWER SLEEP_TALK
SMACK_DOWN SNORE SOLAR_BEAM STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SWAGGER
TEMPER_FLARE TERA_BLAST TOXIC WILL_O_WISP YAWN'''.split(),
    cry=(('golem', 0.68, 0.00, 1.00, 20, 1500), ('magcargo', 0.72, 0.36, 0.50, 300, 3000)),   # SLAGAPACE's grind and hiss, lower and slower
    cry_drive=1.5,
)
