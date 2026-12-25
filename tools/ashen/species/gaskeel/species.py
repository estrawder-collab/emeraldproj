"""GASKEEL, the pipe eel: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='GASKEEL', name='Gaskeel', folder='gaskeel', what='the pipe eel',
    id=1594, dex=1047,
    hp=70, attack=80, defense=70, speed=70, sp_attack=45, sp_defense=60,
    types=('WATER', 'POISON'), catch_rate=90, exp_yield=79, ev=(('Attack', 1),), item_rare='BLACK_SLUDGE',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_2', 'AMORPHOUS'), abilities=('SUCTION_CUPS', 'STORM_DRAIN', 'CORROSION'),
    body_color='GREEN', category='Pipe Elbow', height=13, weight=240,
    description=("It moved into the canal's pipes when the",
                 "pumps stopped. The red ring at its neck",
                 "is a gasket. When it finds a leak it",
                 "plugs the hole with itself and waits."),
    pokemon_scale=356, pokemon_offset=9, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=3,
    front_frames=((0, 20), (1, 14), (0, 20)),    # a slow blink
    front_anim='ANIM_H_SLIDE_WOBBLE', elevation=0,
    back_size=(56, 56), back_y=7, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(4, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_SLITHER',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'nosy: it comes to see who is rafting past its pipe'),
    level_up=((1, 'WATER_GUN'), (1, 'WRAP'), (5, 'POISON_STING'), (9, 'BITE'), (13, 'ACID'), (17, 'AQUA_JET'), (21, 'SCREECH'),
              (25, 'POISON_FANG'), (29, 'AQUA_RING'), (33, 'SLUDGE'), (37, 'AQUA_TAIL'), (41, 'COIL'), (45, 'CRUNCH'),
              (49, 'TOXIC'), (53, 'LIQUIDATION'), (57, 'GUNK_SHOT'), (61, 'WAVE_CRASH')),
    teachable='''AQUA_TAIL ATTRACT BODY_SLAM BRINE CONFIDE CRUNCH DIVE DOUBLE_TEAM DRAGON_TAIL ENDURE FACADE FLIP_TURN FRUSTRATION
GIGA_IMPACT GUNK_SHOT HIDDEN_POWER HYDRO_PUMP HYPER_BEAM ICE_BEAM ICY_WIND INFESTATION IRON_TAIL LIQUIDATION MUD_SHOT
MUDDY_WATER POISON_JAB POISON_TAIL PROTECT RAIN_DANCE REST RETURN ROUND SCALD SECRET_POWER SLEEP_TALK SLUDGE_BOMB SLUDGE_WAVE
SNORE SUBSTITUTE SURF SWAGGER TAUNT TERA_BLAST THIEF TOXIC TOXIC_SPIKES VENOSHOCK WATERFALL WATER_PULSE WHIRLPOOL'''.split(),
    water_homes=(('MAP_FLOODGATE_ROAD', 41, 43),),     # the canal: the two new places of the water list
    cry=(('tynamo', 0.80, 0.00, 1.00, 20, 900), ('trubbish', 0.90, 0.20, 0.35, 200, 1500, 0.60)),   # a wet squeak, somewhere down a pipe
)
