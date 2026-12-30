"""MANAGROVE, the mangrove manatee: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='MANAGROVE', name='Managrove', folder='managrove', what='the mangrove manatee',
    id=1622, dex=1067,
    hp=130, attack=60, defense=85, speed=30, sp_attack=85, sp_defense=100,   # 490
    types=('WATER', 'GRASS'), catch_rate=45, exp_yield=172, ev=(('HP', 2),), item_rare='BIG_ROOT',
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_SLOW',
    egg_groups=('WATER_1', 'GRASS'), abilities=('WATER_ABSORB', 'GRASS_PELT', 'REGENERATOR'),
    body_color='BLUE', category='Mangrove', height=28, weight=3900,
    description=('A grove takes root on its back while it', 'dozes in the shallows. Small POKeMON', 'nest there. The breeders count the', "LAKESIDE's young by its passengers."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=300, trainer_offset=0,
    front_size=(56, 56), front_y=4,
    front_frames=((0, 26), (1, 18), (0, 12)),
    front_anim='ANIM_V_SLIDE_WOBBLE_SMALL', elevation=0,
    back_size=(56, 56), back_y=4, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=4, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_L', tracks='TRACKS_NONE',
    behaviour=('OWE_IGNORE_PLAYER', 'it drifts on, garden and all'),
    level_up=((1, 'WATER_GUN'), (1, 'ABSORB'), (5, 'GROWTH'), (9, 'BUBBLE_BEAM'), (13, 'MEGA_DRAIN'), (17, 'AQUA_RING'), (21, 'BODY_SLAM'),
              (25, 'GIGA_DRAIN'), (29, 'INGRAIN'), (33, 'SURF'), (37, 'LEECH_SEED'), (41, 'AMNESIA'), (45, 'ENERGY_BALL'), (49, 'HYDRO_PUMP'),
              (53, 'WOOD_HAMMER'), (57, 'LIFE_DEW')),
    teachable='''AQUA_TAIL ATTRACT BODY_PRESS BODY_SLAM BULLDOZE BULLET_SEED CONFIDE DIVE DOUBLE_TEAM ENDURE ENERGY_BALL FACADE
FRUSTRATION GIGA_DRAIN GIGA_IMPACT GRASSY_TERRAIN GRASS_KNOT HEAVY_SLAM HIDDEN_POWER HYDRO_PUMP HYPER_BEAM ICE_BEAM ICY_WIND IRON_DEFENSE
LIQUIDATION MUDDY_WATER PROTECT RAIN_DANCE REST RETURN ROUND SCALD SECRET_POWER SEED_BOMB SLEEP_TALK SNORE
SOLAR_BEAM SUBSTITUTE SURF SWAGGER TERA_BLAST TRAILBLAZE WATERFALL WATER_PULSE WHIRLPOOL YAWN'''.split(),
    water_homes=(('MAP_SAFARI_PRESERVE_LAKESIDE', 57, 58),),
    cry=(('lapras', 0.7, 0.0, 1.0, 30, 1400), ('wailmer', 0.9, 0.25, 0.5, 40, 1200)),
)
