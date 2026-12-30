"""BLOSSALOPE, the blossom-antler jackalope: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='BLOSSALOPE', name='Blossalope', folder='blossalope', what='the blossom-antler jackalope',
    id=1620, dex=1065,
    hp=75, attack=70, defense=70, speed=100, sp_attack=100, sp_defense=95,   # 510
    types=('GRASS', 'FAIRY'), catch_rate=45, exp_yield=178, ev=(('SpAttack', 1), ('Speed', 1)), item_rare='MIRACLE_SEED',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'FAIRY'), abilities=('CHLOROPHYLL', 'FLOWER_VEIL', 'NATURAL_CURE'),
    body_color='BROWN', category='Blossom', height=9, weight=240,
    description=('Its antlers flower again each spring.', 'The farmhouse breeders raised a herd', 'from three hares that hid out the ash in', 'a cold frame. It thumps when it is glad.'),
    pokemon_scale=338, pokemon_offset=8, trainer_scale=256, trainer_offset=0,
    front_size=(40, 64), front_y=2,
    front_frames=((0, 20), (1, 14), (0, 16)),
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(40, 64), back_y=3, back_anim='BACK_ANIM_V_STRETCH',
    icon_pal=2, jump='PKMN_JUMP_TYPE_FAST', shadow=(0, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'a hare first: it bolts if you come straight at it'),
    level_up=((1, 'TACKLE'), (1, 'GROWTH'), (5, 'FAIRY_WIND'), (9, 'QUICK_ATTACK'), (13, 'MAGICAL_LEAF'), (17, 'DRAINING_KISS'), (21, 'AROMATHERAPY'),
              (25, 'BOUNCE'), (29, 'ENERGY_BALL'), (33, 'SWEET_SCENT'), (37, 'MOONBLAST'), (41, 'SYNTHESIS'), (45, 'PETAL_BLIZZARD'), (49, 'CALM_MIND'),
              (53, 'PETAL_DANCE'), (57, 'SOLAR_BEAM')),
    teachable='''ATTRACT BOUNCE BULLET_SEED CALM_MIND CHARM CONFIDE DAZZLING_GLEAM DIG DOUBLE_TEAM DRAINING_KISS ENDURE ENERGY_BALL
FACADE FRUSTRATION GIGA_DRAIN GIGA_IMPACT GRASSY_TERRAIN GRASS_KNOT HELPING_HAND HIDDEN_POWER HYPER_BEAM IRON_TAIL LEAF_STORM MAGICAL_LEAF
MISTY_TERRAIN MOONBLAST PLAY_ROUGH PROTECT REST RETURN ROUND SECRET_POWER SEED_BOMB SLEEP_TALK SNORE SOLAR_BEAM
SUBSTITUTE SUNNY_DAY SWAGGER SWIFT SYNTHESIS TERA_BLAST TRAILBLAZE U_TURN WORK_UP'''.split(),
    home=('MAP_SAFARI_PRESERVE_MEADOW', 55, 56),
    cry=(('buneary', 0.85, 0.0, 1.0, 10, 600), ('deerling', 1.05, 0.2, 0.55, 20, 900)),
)
