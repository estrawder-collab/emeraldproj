"""LOAMOLE, the tilling mole: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='LOAMOLE', name='Loamole', folder='loamole', what='the tilling mole',
    id=1621, dex=1066,
    hp=100, attack=110, defense=95, speed=60, sp_attack=45, sp_defense=80,   # 490
    types=('GROUND', 'NORMAL'), catch_rate=60, exp_yield=172, ev=(('Attack', 2),), item_rare='SOFT_SAND',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('HARVEST', 'TOUGH_CLAWS', 'SAP_SIPPER'),
    body_color='BROWN', category='Tilling', height=8, weight=410,
    description=('It turns the soil as it digs. The', 'breeders let LOAMOLE loose in the', "PRESERVE's beds first: where it has", 'tunnelled, the seed comes up green.'),
    pokemon_scale=366, pokemon_offset=7, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=4,
    front_frames=((0, 24), (1, 12), (0, 12)),
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(56, 56), back_y=5, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_SLOW', shadow=(1, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'nose in the dirt, it barely looks up'),
    level_up=((1, 'SCRATCH'), (1, 'MUD_SLAP'), (5, 'DIG'), (9, 'FURY_SWIPES'), (13, 'BULLDOZE'), (17, 'HEADBUTT'), (21, 'MUD_SHOT'),
              (25, 'SLASH'), (29, 'STOMPING_TANTRUM'), (33, 'BODY_SLAM'), (37, 'HIGH_HORSEPOWER'), (41, 'SWORDS_DANCE'), (45, 'CRUSH_CLAW'), (49, 'EARTHQUAKE'),
              (53, 'DOUBLE_EDGE'), (57, 'HEADLONG_RUSH')),
    teachable='''ATTRACT BODY_SLAM BRICK_BREAK BULLDOZE CONFIDE DIG DOUBLE_EDGE DOUBLE_TEAM DRILL_RUN EARTHQUAKE EARTH_POWER ENDURE
FACADE FRUSTRATION FURY_CUTTER GIGA_IMPACT HEAVY_SLAM HIDDEN_POWER HIGH_HORSEPOWER HYPER_BEAM IRON_DEFENSE IRON_TAIL MUD_SHOT POISON_JAB
PROTECT REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SANDSTORM SECRET_POWER SHADOW_CLAW SLASH SLEEP_TALK
SNORE STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SWAGGER SWORDS_DANCE TERA_BLAST'''.split(),
    home=('MAP_SAFARI_PRESERVE_MEADOW', 55, 56),
    cry=(('diglett', 0.8, 0.0, 1.0, 10, 700), ('drilbur', 0.75, 0.18, 0.6, 20, 900)),
)
