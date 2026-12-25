"""SMELTOAD, the blast-pipe toad, STOKROAK's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='SMELTOAD', name='Smeltoad', folder='smeltoad', what='the blast-pipe toad (evolves from STOKROAK)',
    id=1603, dex=1056, evolves_from=('STOKROAK', 38),
    hp=110, attack=75, defense=85, speed=50, sp_attack=110, sp_defense=85,
    types=('FIRE', 'GROUND'), catch_rate=45, exp_yield=180, ev=(('HP', 1), ('SpAttack', 1)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_1', 'FIELD'), abilities=('FLASH_FIRE', 'WHITE_SMOKE', 'STEAM_ENGINE'),
    body_color='BROWN', category='Blast Pipe', height=13, weight=1180,
    description=("It blows through a brass pipe to bring a",
                 "furnace to white heat in one breath. The",
                 "KILN's smelters set their shifts by the",
                 "note it sounds at dawn."),
    pokemon_scale=256, pokemon_offset=1, trainer_scale=283, trainer_offset=2,
    front_size=(64, 56), front_y=3,
    front_frames=((0, 8), (1, 22), (0, 8), (1, 12), (0, 10)),    # it blows twice: the throat glows and sparks fly from the pipe
    front_anim='ANIM_GROW_VIBRATE', elevation=0,
    back_size=(64, 56), back_y=5, back_anim='BACK_ANIM_GROW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it minds a bigger fire now'),
    level_up=((0, 'SCORCHING_SANDS'), (1, 'SCORCHING_SANDS'), (1, 'EMBER'), (1, 'MUD_SLAP'), (1, 'SMOKESCREEN'),
              (9, 'STOCKPILE'), (9, 'SPIT_UP'), (9, 'SWALLOW'), (13, 'INCINERATE'), (17, 'MUD_SHOT'),
              (21, 'FIRE_SPIN'), (25, 'BULLDOZE'), (29, 'LAVA_PLUME'), (33, 'HYPER_VOICE'), (37, 'EARTH_POWER'),
              (43, 'HEAT_WAVE'), (48, 'NASTY_PLOT'), (53, 'FIRE_BLAST'), (58, 'EARTHQUAKE'), (63, 'ERUPTION'),
              (68, 'BOOMBURST')),
    teachable='''ATTRACT BELCH BODY_PRESS BODY_SLAM BOOMBURST BULLDOZE BURNING_JEALOUSY CONFIDE DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER
ECHOED_VOICE ENDURE FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_CHARGE FOCUS_BLAST FRUSTRATION GIGA_IMPACT
HEAT_WAVE HEAVY_SLAM HIDDEN_POWER HYPER_BEAM HYPER_VOICE INCINERATE LAVA_PLUME MUD_SHOT MUD_SLAP OVERHEAT PROTECT REST
RETURN ROAR ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SANDSTORM SCORCHING_SANDS SECRET_POWER SLEEP_TALK SNARL SNORE
STEALTH_ROCK STOMPING_TANTRUM STRENGTH SUBSTITUTE SUNNY_DAY SWAGGER TERA_BLAST TOXIC UPROAR WILL_O_WISP'''.split(),
    cry=(('seismitoad', 0.74, 0.00, 1.00, 20, 1400), ('torkoal', 0.90, 0.30, 0.45, 300, 2000)),   # a lower croak with the bellows behind it
)
