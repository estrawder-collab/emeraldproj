"""NECTRILL, the petal-crested hummingbird: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='NECTRILL', name='Nectrill', folder='nectrill', what='the petal-crested hummingbird',
    id=1624, dex=1069,
    hp=60, attack=55, defense=55, speed=135, sp_attack=100, sp_defense=80,   # 485
    types=('FAIRY', 'FLYING'), catch_rate=60, exp_yield=170, ev=(('Speed', 2),), item_rare='HONEY',
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_FAST',
    egg_groups=('FLYING', 'FAIRY'), abilities=('SWEET_VEIL', 'TRIAGE', 'SERENE_GRACE'),
    body_color='PINK', category='Nectar', height=3, weight=8,
    description=('It carries pollen from bloom to bloom', 'faster than the eye can follow. The', "PRESERVE's flowers set seed again the", 'first spring a NECTRILL came back.'),
    pokemon_scale=530, pokemon_offset=13, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=7,
    front_frames=((0, 8), (1, 8), (0, 8), (1, 8), (0, 10)),
    front_anim='ANIM_H_VIBRATE', elevation=8,
    back_size=(64, 56), back_y=3, back_anim='BACK_ANIM_SHRINK_GROW',
    icon_pal=1, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 8, 'SHADOW_SIZE_S'),
    ow_shadow='SHADOW_SIZE_S', tracks='TRACKS_NONE',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'it darts away from anything bigger than a flower'),
    level_up=((1, 'PECK'), (1, 'SWEET_SCENT'), (5, 'FAIRY_WIND'), (9, 'QUICK_ATTACK'), (13, 'DRAINING_KISS'), (17, 'AIR_CUTTER'), (21, 'POLLEN_PUFF'),
              (25, 'AGILITY'), (29, 'AIR_SLASH'), (33, 'ROOST'), (37, 'DAZZLING_GLEAM'), (41, 'TAILWIND'), (45, 'MOONBLAST'), (49, 'QUIVER_DANCE'),
              (53, 'HURRICANE'), (57, 'FLOATY_FALL')),
    teachable='''ACROBATICS AERIAL_ACE AIR_SLASH ATTRACT BRAVE_BIRD CHARM CONFIDE DAZZLING_GLEAM DOUBLE_TEAM DRAINING_KISS DUAL_WINGBEAT ENDURE
FACADE FLY FRUSTRATION GIGA_IMPACT HELPING_HAND HIDDEN_POWER HURRICANE HYPER_BEAM MISTY_TERRAIN MOONBLAST PLAY_ROUGH POLLEN_PUFF
PROTECT REST RETURN ROOST ROUND SECRET_POWER SLEEP_TALK SNORE STEEL_WING SUBSTITUTE SUNNY_DAY SWAGGER
SWIFT TAILWIND TERA_BLAST U_TURN'''.split(),
    home=('MAP_SAFARI_PRESERVE_WILDWOOD', 56, 57),
    cry=(('ribombee', 1.05, 0.0, 1.0, 10, 500), ('cutiefly', 1.3, 0.12, 0.5, 10, 700)),
)
