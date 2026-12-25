"""SONANGLER, the recorder angler: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='SONANGLER', name='Sonangler', folder='sonangler', what='the recorder angler',
    id=1596, dex=1049,
    hp=90, attack=105, defense=115, speed=50, sp_attack=60, sp_defense=80,
    types=('WATER', 'STEEL'), catch_rate=45, exp_yield=173, ev=(('Defense', 2),), item_rare='DEEP_SEA_TOOTH',
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_2', 'MINERAL'), abilities=('STURDY', 'ANALYTIC', 'STRONG_JAW'),
    body_color='RED', category='Recorder', height=10, weight=950,
    description=("Its body is a recorder case built to",
                 "outlast any disaster. The lamp on its",
                 "stalk pings once a second, and in the",
                 "dark it replays the last voices it heard."),
    pokemon_scale=301, pokemon_offset=8, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=6,
    front_frames=((0, 12), (1, 8), (0, 22), (1, 8), (0, 12)),    # the lamp pings twice
    front_anim='ANIM_GLOW_RED', elevation=0,
    back_size=(56, 56), back_y=10, back_anim='BACK_ANIM_SHAKE_GLOW_RED',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(-1, 5, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'drawn to any light in dark water, and you are carrying one'),
    level_up=((1, 'WATER_GUN'), (1, 'LEER'), (5, 'BITE'), (9, 'SUPERSONIC'), (13, 'CONFUSE_RAY'), (17, 'AQUA_JET'), (21, 'METAL_SOUND'),
              (25, 'ICE_FANG'), (29, 'DIVE'), (33, 'IRON_DEFENSE'), (37, 'CRUNCH'), (41, 'IRON_HEAD'), (45, 'ECHOED_VOICE'),
              (49, 'LIQUIDATION'), (53, 'PSYCHIC_FANGS'), (57, 'HEAVY_SLAM'), (61, 'WAVE_CRASH'), (65, 'GYRO_BALL')),
    teachable='''AQUA_TAIL ATTRACT BLIZZARD BODY_PRESS BODY_SLAM BRINE CONFIDE CRUNCH DIVE DOUBLE_TEAM ENDURE FACADE FLASH_CANNON
FLIP_TURN FRUSTRATION GIGA_IMPACT GYRO_BALL HEAVY_SLAM HIDDEN_POWER HYDRO_PUMP HYPER_BEAM ICE_BEAM ICE_FANG ICY_WIND
IRON_DEFENSE IRON_HEAD LIQUIDATION MUDDY_WATER PROTECT PSYCHIC_FANGS RAIN_DANCE REST RETURN ROUND SCALD SCARY_FACE
SECRET_POWER SLEEP_TALK SNORE STEEL_BEAM SUBSTITUTE SURF SWAGGER TERA_BLAST THUNDER_WAVE TOXIC WATERFALL WATER_PULSE
WHIRLPOOL'''.split(),
    water_homes=(('MAP_HALCYON_BAY_UNDERWATER', 64, 66), ('MAP_SUNKEN_INTAKE', 64, 66)),   # the seabed and the intake's pool
    cry=(('lanturn', 0.80, 0.00, 1.00, 20, 1000), ('chimecho', 1.60, 0.10, 0.40, 10, 500, 0.15), ('chimecho', 1.60, 0.55, 0.40, 10, 500, 0.15)),   # a low note and two pings
)
