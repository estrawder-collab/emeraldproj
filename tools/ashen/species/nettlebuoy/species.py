"""NETTLEBUOY, the float jelly: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='NETTLEBUOY', name='Nettlebuoy', folder='nettlebuoy', what='the float jelly',
    id=1595, dex=1048,
    hp=95, attack=45, defense=85, speed=45, sp_attack=90, sp_defense=110,
    types=('WATER', 'FAIRY'), catch_rate=60, exp_yield=165, ev=(('SpDefense', 2),), item_rare='MYSTIC_WATER',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_3', 'AMORPHOUS'), abilities=('TANGLING_HAIR', 'WATER_ABSORB', 'WATER_BUBBLE'),
    body_color='GREEN', category='Glass Float', height=8, weight=21,
    description=("A glass fishing float that slipped its",
                 "net and woke up. It drifts in HALCYON",
                 "BAY with the torn mesh trailing. Boat",
                 "crews call a sighting good luck."),
    pokemon_scale=410, pokemon_offset=11, trainer_scale=256, trainer_offset=0,
    front_size=(48, 64), front_y=3,
    front_frames=((0, 24), (1, 16), (0, 24)),    # its eyes close and the rope tentacles sway
    front_anim='ANIM_RISING_WOBBLE', elevation=4,
    back_size=(48, 64), back_y=6, back_anim='BACK_ANIM_V_STRETCH',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 12, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_IGNORE_PLAYER', 'it drifts wherever the current takes it'),
    level_up=((1, 'WATER_GUN'), (1, 'CONSTRICT'), (5, 'DISARMING_VOICE'), (9, 'BUBBLE_BEAM'), (13, 'AQUA_RING'), (17, 'DRAINING_KISS'),
              (21, 'WATER_PULSE'), (25, 'REFLECT'), (29, 'LIGHT_SCREEN'), (33, 'BRINE'), (37, 'MISTY_TERRAIN'), (41, 'DAZZLING_GLEAM'),
              (45, 'LIFE_DEW'), (49, 'SCALD'), (53, 'WISH'), (57, 'MOONBLAST'), (61, 'ACID_ARMOR'), (65, 'HYDRO_PUMP')),
    teachable='''ATTRACT BLIZZARD BRINE BUBBLE_BEAM CALM_MIND CHARM CONFIDE DAZZLING_GLEAM DIVE DOUBLE_TEAM DRAINING_KISS ENDURE FACADE
FRUSTRATION GIGA_IMPACT HAIL HELPING_HAND HIDDEN_POWER HYDRO_PUMP HYPER_BEAM ICE_BEAM ICY_WIND LIGHT_SCREEN MISTY_TERRAIN
MUDDY_WATER PLAY_ROUGH PROTECT RAIN_DANCE REFLECT REST RETURN ROUND SAFEGUARD SCALD SECRET_POWER SHADOW_BALL SLEEP_TALK
SNORE SUBSTITUTE SURF SWAGGER TERA_BLAST THUNDER_WAVE TOXIC WATERFALL WATER_PULSE WHIRLPOOL'''.split(),
    water_homes=(('MAP_HALCYON_BAY', 64, 66),),     # the bay: the two new places of the water list
    cry=(('frillish', 1.05, 0.00, 1.00, 20, 900), ('chimecho', 0.95, 0.20, 0.40, 200, 2000, 0.60)),   # a bubble, then glass ringing
)
