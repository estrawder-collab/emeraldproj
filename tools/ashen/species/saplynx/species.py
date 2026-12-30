"""SAPLYNX, the bark-striped lynx: its game data (read by tools/ashen/species/add_species.py).
The BREEDERS' PRESERVE species (Dec 2026): the breeders brought it back; it lives nowhere else."""
SPECIES = dict(
    const='SAPLYNX', name='Saplynx', folder='saplynx', what='the bark-striped lynx',
    id=1623, dex=1068,
    hp=70, attack=115, defense=65, speed=120, sp_attack=55, sp_defense=65,   # 490
    types=('GRASS', 'DARK'), catch_rate=45, exp_yield=172, ev=(('Speed', 2),), item_rare='BLACK_GLASSES',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('FIELD', 'GRASS'), abilities=('SUPER_LUCK', 'SNIPER', 'INFILTRATOR'),
    body_color='BROWN', category='Bark', height=10, weight=320,
    description=('Its fur is striped like bark and its', 'ruff is moss. In the WILDWOOD it stands', 'so still against a trunk that the', 'breeders lose it for days at a time.'),
    pokemon_scale=305, pokemon_offset=7, trainer_scale=256, trainer_offset=0,
    front_size=(64, 48), front_y=6,
    front_frames=((0, 22), (1, 10), (0, 16)),
    front_anim='ANIM_H_SLIDE', elevation=0,
    back_size=(64, 56), back_y=5, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_FAST', shadow=(1, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'a hunter: it stalks anything that moves'),
    level_up=((1, 'SCRATCH'), (1, 'LEER'), (5, 'BITE'), (9, 'RAZOR_LEAF'), (13, 'QUICK_ATTACK'), (17, 'PURSUIT'), (21, 'BULLET_SEED'),
              (25, 'NIGHT_SLASH'), (29, 'HONE_CLAWS'), (33, 'LEAF_BLADE'), (37, 'SUCKER_PUNCH'), (41, 'CRUNCH'), (45, 'TRAILBLAZE'), (49, 'POWER_WHIP'),
              (53, 'KNOCK_OFF'), (57, 'FLOWER_TRICK')),
    teachable='''AERIAL_ACE ATTRACT BULLET_SEED CONFIDE CRUNCH DARK_PULSE DIG DOUBLE_TEAM ENDURE FACADE FAKE_OUT FOUL_PLAY
FRUSTRATION GIGA_IMPACT GRASS_KNOT HIDDEN_POWER HONE_CLAWS HYPER_BEAM IRON_TAIL KNOCK_OFF LEAF_BLADE NIGHT_SLASH PLAY_ROUGH PROTECT
REST RETURN ROUND SECRET_POWER SEED_BOMB SHADOW_CLAW SLASH SLEEP_TALK SNARL SNORE SOLAR_BLADE SUBSTITUTE
SUCKER_PUNCH SWAGGER SWORDS_DANCE TAUNT TERA_BLAST THIEF THROAT_CHOP TRAILBLAZE U_TURN X_SCISSOR'''.split(),
    home=('MAP_SAFARI_PRESERVE_WILDWOOD', 56, 57),
    cry_drive=1.6,
    cry=(('purrloin', 0.8, 0.0, 1.0, 10, 800), ('liepard', 1.0, 0.22, 0.55, 20, 900)),
)
