"""STOKROAK, the bellows toad: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='STOKROAK', name='Stokroak', folder='stokroak', what='the bellows toad',
    id=1583, dex=1036,
    hp=78, attack=50, defense=58, speed=40, sp_attack=78, sp_defense=56,
    types=('FIRE', 'GROUND'), catch_rate=120, exp_yield=72, ev=(('HP', 1),), item_rare='SOFT_SAND',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_1', 'FIELD'), abilities=('FLASH_FIRE', 'WHITE_SMOKE', 'STEAM_ENGINE'),
    body_color='BROWN', category='Bellows', height=9, weight=520,
    description=("One breath from its bellows belly brings",
                 "coals to white heat. The KILN's furnace",
                 "crews kept one by every hearth and paid",
                 "it in warm slag to sleep on."),
    pokemon_scale=328, pokemon_offset=8, trainer_scale=256, trainer_offset=0,
    front_size=(64, 56), front_y=4,
    front_frames=((0, 8), (1, 22), (0, 8), (1, 12), (0, 10)),    # the bellows blow twice: the pipe glows, sparks burst
    front_anim='ANIM_GROW_VIBRATE', elevation=0,
    back_size=(56, 56), back_y=7, back_anim='BACK_ANIM_GROW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_SLOW', shadow=(4, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it sits by the heat and minds its fire'),
    level_up=((1, 'EMBER'), (1, 'MUD_SLAP'), (5, 'SMOKESCREEN'), (9, 'STOCKPILE'), (9, 'SPIT_UP'), (9, 'SWALLOW'),
              (13, 'INCINERATE'), (17, 'MUD_SHOT'), (21, 'FIRE_SPIN'), (25, 'BULLDOZE'), (29, 'LAVA_PLUME'), (33, 'HYPER_VOICE'),
              (37, 'EARTH_POWER'), (41, 'HEAT_WAVE'), (45, 'SCORCHING_SANDS'), (49, 'NASTY_PLOT'), (53, 'FIRE_BLAST'),
              (57, 'EARTHQUAKE'), (61, 'ERUPTION')),
    teachable='''ATTRACT BELCH BODY_SLAM BULLDOZE BURNING_JEALOUSY CONFIDE DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER ECHOED_VOICE ENDURE
FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_CHARGE FRUSTRATION GIGA_IMPACT HEAT_WAVE HIDDEN_POWER HYPER_BEAM HYPER_VOICE
INCINERATE LAVA_PLUME MUD_SHOT MUD_SLAP OVERHEAT PROTECT REST RETURN ROAR ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SANDSTORM
SCORCHING_SANDS SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK STOMPING_TANTRUM STRENGTH SUBSTITUTE SUNNY_DAY SWAGGER TERA_BLAST
TOXIC UPROAR WILL_O_WISP'''.split(),
    homes=(('MAP_FURNACE_TUNNELS', 27, 28),),
    cry=(('seismitoad', 0.90, 0.00, 1.00, 20, 1000), ('torkoal', 1.10, 0.25, 0.40, 300, 1500)),
)
