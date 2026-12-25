"""MORAYDUCT, the water-main moray, GASKEEL's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='MORAYDUCT', name='Morayduct', folder='morayduct', what='the water-main moray (evolves from GASKEEL)',
    id=1607, dex=1060, evolves_from=('GASKEEL', 48),
    hp=95, attack=115, defense=90, speed=70, sp_attack=60, sp_defense=80,
    types=('WATER', 'POISON'), catch_rate=45, exp_yield=178, ev=(('Attack', 2),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_2', 'AMORPHOUS'), abilities=('SUCTION_CUPS', 'STORM_DRAIN', 'CORROSION'),
    body_color='GREEN', category='Water Main', height=24, weight=890,
    description=("It has grown through a whole junction of",
                 "pipes and wears them like armour. When",
                 "it turns in its sleep, taps run brown",
                 "from the BRINEWORKS to the FLOODGATE."),
    pokemon_scale=256, pokemon_offset=2, trainer_scale=385, trainer_offset=8,
    front_size=(64, 56), front_y=4,
    front_frames=((0, 20), (1, 14), (0, 20)),    # a slow blink
    front_anim='ANIM_H_SLIDE_WOBBLE', elevation=0,
    back_size=(56, 56), back_y=7, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_SLITHER',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'still nosy, and now it fills the whole pipe'),
    level_up=((0, 'POISON_JAB'), (1, 'POISON_JAB'), (1, 'WATER_GUN'), (1, 'WRAP'), (1, 'POISON_STING'), (1, 'BITE'),
              (13, 'ACID'), (17, 'AQUA_JET'), (21, 'SCREECH'), (25, 'POISON_FANG'), (29, 'AQUA_RING'),
              (33, 'SLUDGE'), (37, 'AQUA_TAIL'), (41, 'COIL'), (45, 'CRUNCH'), (51, 'TOXIC'), (56, 'LIQUIDATION'),
              (61, 'GUNK_SHOT'), (66, 'WAVE_CRASH')),
    teachable='''AQUA_TAIL ATTRACT BODY_PRESS BODY_SLAM BRINE CONFIDE CRUNCH DIVE DOUBLE_TEAM DRAGON_TAIL ENDURE FACADE FLIP_TURN
FRUSTRATION GIGA_IMPACT GUNK_SHOT HIDDEN_POWER HYDRO_PUMP HYPER_BEAM ICE_BEAM ICE_FANG ICY_WIND INFESTATION IRON_HEAD
IRON_TAIL LIQUIDATION MUDDY_WATER MUD_SHOT POISON_JAB POISON_TAIL PROTECT PSYCHIC_FANGS RAIN_DANCE REST RETURN ROUND
SCALD SECRET_POWER SLEEP_TALK SLUDGE_BOMB SLUDGE_WAVE SNORE SUBSTITUTE SURF SWAGGER TAUNT TERA_BLAST THIEF TOXIC
TOXIC_SPIKES VENOSHOCK WATERFALL WATER_PULSE WHIRLPOOL'''.split(),
    cry=(('tynamo', 0.62, 0.00, 1.00, 20, 1300), ('trubbish', 0.72, 0.24, 0.40, 200, 2000, 0.80)),   # GASKEEL's wet squeak, slowed to a gulp from far down the main
)
