"""BEVELDAM, the dam-builder beaver: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='BEVELDAM', name='Beveldam', folder='beveldam', what='the dam-builder beaver',
    id=1625, dex=1070,
    hp=90, attack=120, defense=100, speed=70, sp_attack=45, sp_defense=70,   # 495
    types=('WATER', 'FIGHTING'), catch_rate=45, exp_yield=173, ev=(('Attack', 2),), item_rare='MYSTIC_WATER',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_1', 'FIELD'), abilities=('SWIFT_SWIM', 'STURDY', 'IRON_FIST'),
    body_color='BROWN', category='Dam', height=12, weight=620,
    description=('It wraps its fists in bark strips and', 'fells a sapling with three blows. The', "LAKESIDE's pond is held back by a dam", 'that a single BEVELDAM built in a week.'),
    pokemon_scale=282, pokemon_offset=4, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=2,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(56, 64), back_y=3, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(1, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'it comes over to see what you are building'),
    level_up=((1, 'TACKLE'), (1, 'WATER_GUN'), (5, 'ROCK_SMASH'), (9, 'AQUA_JET'), (13, 'BITE'), (17, 'BRICK_BREAK'), (21, 'WATER_PULSE'),
              (25, 'BULK_UP'), (29, 'HAMMER_ARM'), (33, 'AQUA_TAIL'), (37, 'DRAIN_PUNCH'), (41, 'SUPER_FANG'), (45, 'LIQUIDATION'), (49, 'CLOSE_COMBAT'),
              (53, 'WAVE_CRASH'), (57, 'WOOD_HAMMER')),
    teachable='''AQUA_TAIL ATTRACT BODY_SLAM BRICK_BREAK BULK_UP BULLDOZE CLOSE_COMBAT CONFIDE CRUNCH DIG DIVE DOUBLE_TEAM
DRAIN_PUNCH ENDURE FACADE FRUSTRATION GIGA_IMPACT HIDDEN_POWER HYPER_BEAM ICE_PUNCH IRON_HEAD IRON_TAIL LIQUIDATION LOW_KICK
PROTECT RAIN_DANCE REST RETURN ROCK_SLIDE ROCK_SMASH ROUND SECRET_POWER SLEEP_TALK SNORE STRENGTH SUBSTITUTE
SUPER_FANG SURF SWAGGER SWORDS_DANCE TERA_BLAST TRAILBLAZE WATERFALL WATER_PULSE'''.split(),
    home=('MAP_SAFARI_PRESERVE_LAKESIDE', 57, 58),
    cry=(('bibarel', 0.85, 0.0, 1.0, 10, 800), ('bidoof', 0.75, 0.2, 0.5, 20, 900)),
)
