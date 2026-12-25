"""SLAGAPACE, the slag tortoise: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='SLAGAPACE', name='Slagapace', folder='slagapace', what='the slag tortoise',
    id=1588, dex=1041,
    hp=70, attack=62, defense=98, speed=20, sp_attack=55, sp_defense=55,
    types=('FIRE', 'ROCK'), catch_rate=120, exp_yield=72, ev=(('Defense', 1),), item_rare='HEAT_ROCK',
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('MONSTER', 'MINERAL'), abilities=('MAGMA_ARMOR', 'SOLID_ROCK', 'DROUGHT'),
    body_color='BLACK', category='Slag', height=12, weight=2150,
    description=("Slag from the KILN crusted over its shell",
                 "and it never noticed. The seams between",
                 "the plates still glow. On a cold night",
                 "travellers camp beside one for warmth."),
    pokemon_scale=256, pokemon_offset=2, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=4,
    front_frames=((0, 16), (1, 30), (0, 12)),                    # the seams flare once, slowly, and sparks lift off
    front_anim='ANIM_SHAKE_GLOW_RED_SLOW', elevation=0,
    back_size=(56, 48), back_y=9, back_anim='BACK_ANIM_SHAKE_GLOW_RED',
    icon_pal=5, jump='PKMN_JUMP_TYPE_SLOW', shadow=(1, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it plods on: nothing on this road has ever hurried it'),
    level_up=((1, 'TACKLE'), (1, 'WITHDRAW'), (4, 'EMBER'), (8, 'ROCK_THROW'), (12, 'SMOKESCREEN'), (16, 'INCINERATE'),
              (20, 'ROCK_TOMB'), (24, 'IRON_DEFENSE'), (28, 'LAVA_PLUME'), (32, 'ANCIENT_POWER'), (36, 'ROCK_SLIDE'),
              (40, 'BODY_PRESS'), (44, 'EARTH_POWER'), (48, 'HEAT_CRASH'), (52, 'SHELL_SMASH'), (56, 'STONE_EDGE'), (60, 'EXPLOSION')),
    teachable='''ANCIENT_POWER ATTRACT BODY_PRESS BODY_SLAM BULLDOZE CONFIDE DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER ENDURE EXPLOSION
FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FRUSTRATION GIGA_IMPACT GYRO_BALL HEAT_CRASH HEAT_WAVE HEAVY_SLAM HIDDEN_POWER
HYPER_BEAM INCINERATE IRON_DEFENSE IRON_HEAD LAVA_PLUME OVERHEAT POWER_GEM PROTECT REST RETURN ROCK_BLAST ROCK_SLIDE
ROCK_SMASH ROCK_TOMB ROUND SANDSTORM SCORCHING_SANDS SECRET_POWER SLEEP_TALK SMACK_DOWN SNORE SOLAR_BEAM STEALTH_ROCK
STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SWAGGER TERA_BLAST TOXIC WILL_O_WISP YAWN'''.split(),
    homes=(('MAP_GLASSFIELDS', 27, 28),),
    cry=(('golem', 0.80, 0.00, 1.00, 20, 1200), ('magcargo', 0.85, 0.30, 0.45, 300, 2500)),   # a grind of stone, then a hiss
)
