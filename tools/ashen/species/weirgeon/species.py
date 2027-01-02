"""WEIRGEON, the spillway sturgeon: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='WEIRGEON', name='Weirgeon', folder='weirgeon', what='the spillway sturgeon',
    id=1611, dex=1064,
    hp=100, attack=100, defense=110, speed=55, sp_attack=60, sp_defense=80,
    types=('WATER', 'DRAGON'), catch_rate=45, exp_yield=177, ev=(('Defense', 2),), item_rare='DRAGON_SCALE',
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_2', 'DRAGON'), abilities=('BATTLE_ARMOR', 'LEAD_LINED', 'HYDRO_TURBINE'),
    body_color='GRAY', category='Outflow', height=21, weight=1480,
    description=("It is older than the CORE. Its plates",
                 "are as dull and as heavy as lead. Every",
                 "year it climbs the SPILLWAY's falls to",
                 "the sealed tunnel and waits there."),
    pokemon_scale=256, pokemon_offset=1, trainer_scale=310, trainer_offset=4,
    front_size=(64, 64), front_y=3,
    front_frames=((0, 22), (1, 12), (0, 18), (1, 12), (0, 10)),    # a slow blink and a flick of the tail, twice
    front_anim='ANIM_SWING_CONVEX', elevation=0,
    back_size=(64, 64), back_y=3, back_anim='BACK_ANIM_CONVEX_DOUBLE_ARC',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_IGNORE_PLAYER', 'it has outlived the CORE and takes no notice of a raft'),
    level_up=((1, 'WATER_GUN'), (1, 'HARDEN'), (5, 'TWISTER'), (9, 'MUD_SHOT'), (13, 'AQUA_JET'), (17, 'DRAGON_BREATH'),
              (21, 'IRON_DEFENSE'), (25, 'AQUA_TAIL'), (29, 'DRAGON_TAIL'), (33, 'BODY_SLAM'), (37, 'RAIN_DANCE'), (41, 'DIVE'),
              (45, 'BODY_PRESS'), (49, 'SCALE_SHOT'), (53, 'WATERFALL'), (57, 'DRAGON_DANCE'), (61, 'DRAGON_RUSH'),
              (65, 'LIQUIDATION'), (69, 'OUTRAGE'), (73, 'WAVE_CRASH')),
    teachable='''AQUA_TAIL ATTRACT BODY_PRESS BODY_SLAM BRINE BULLDOZE CONFIDE DIVE DOUBLE_TEAM DRAGON_CLAW DRAGON_DANCE
DRAGON_PULSE DRAGON_TAIL EARTHQUAKE ENDURE FACADE FRUSTRATION GIGA_IMPACT HEAVY_SLAM HIDDEN_POWER HYDRO_PUMP HYPER_BEAM
ICE_BEAM ICY_WIND IRON_DEFENSE IRON_HEAD IRON_TAIL LIQUIDATION MUD_SHOT MUDDY_WATER OUTRAGE PROTECT RAIN_DANCE REST RETURN
ROAR ROUND SCALD SCALE_SHOT SECRET_POWER SLEEP_TALK SNORE SUBSTITUTE SURF SWAGGER TERA_BLAST WATERFALL WATER_PULSE WHIRLPOOL
ZEN_HEADBUTT'''.split(),
    water_homes=(('MAP_SPILLWAY', 64, 66),),     # the CORE's cooling outflow: the two new places of the water list
    cry=(('relicanth', 0.62, 0.00, 1.00, 30, 1200), ('dragonair', 0.55, 0.18, 0.45, 300, 1800, 0.70)),   # a deep old note with a long tail
)
