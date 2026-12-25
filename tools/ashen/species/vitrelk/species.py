"""VITRELK, the glass stag: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='VITRELK', name='Vitrelk', folder='vitrelk', what='the glass stag',
    id=1579, dex=1032,
    hp=60, attack=50, defense=82, speed=45, sp_attack=68, sp_defense=65,
    types=('ROCK', 'FAIRY'), catch_rate=120, exp_yield=74, ev=(('Defense', 1),), item_rare='HARD_STONE',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('CLEAR_BODY', 'SAND_VEIL', 'MAGIC_BOUNCE'),
    body_color='BROWN', category='Glass Antler', height=11, weight=340,
    description=("Its antlers are glass the ASHFALL fused",
                 "from the sand of the GLASSFIELDS. They",
                 "ring in the wind, and herds find one",
                 "another by the sound in an ash storm."),
    pokemon_scale=299, pokemon_offset=4, trainer_scale=256, trainer_offset=0,
    front_size=(40, 64), front_y=2,
    front_frames=((0, 10), (1, 26), (0, 10), (1, 10), (0, 10)),  # the antlers catch the light
    front_anim='ANIM_GLOW_BLUE', elevation=0,
    back_size=(48, 64), back_y=4, back_anim='BACK_ANIM_SHAKE_GLOW_BLUE',
    icon_pal=2, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(4, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'a deer: it bolts when you come close'),
    level_up=((1, 'TACKLE'), (1, 'SAND_ATTACK'), (5, 'FAIRY_WIND'), (9, 'ROCK_THROW'), (13, 'REFLECT'), (17, 'DRAINING_KISS'),
              (21, 'ANCIENT_POWER'), (25, 'LIGHT_SCREEN'), (29, 'DAZZLING_GLEAM'), (33, 'ROCK_POLISH'), (37, 'POWER_GEM'),
              (41, 'MOONLIGHT'), (45, 'MIRROR_COAT'), (49, 'MOONBLAST'), (53, 'STONE_EDGE'), (57, 'METEOR_BEAM')),
    teachable='''ANCIENT_POWER ATTRACT BODY_SLAM BULLDOZE CALM_MIND CHARM CONFIDE DAZZLING_GLEAM DISARMING_VOICE DOUBLE_EDGE
DOUBLE_TEAM DRAINING_KISS EARTH_POWER ENDURE FACADE FLASH FLASH_CANNON GIGA_IMPACT GRAVITY HEADBUTT HIGH_HORSEPOWER HYPER_BEAM
IRON_DEFENSE IRON_HEAD LIGHT_SCREEN MAGIC_ROOM METEOR_BEAM MISTY_TERRAIN MOONBLAST PLAY_ROUGH POWER_GEM PROTECT PSYSHOCK
REFLECT REST ROCK_BLAST ROCK_POLISH ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SAFEGUARD SANDSTORM SLEEP_TALK SMACK_DOWN SNORE
STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE SUBSTITUTE SWAGGER TAKE_DOWN TERA_BLAST TOXIC TRICK_ROOM WILD_CHARGE ZEN_HEADBUTT'''.split(),
    home=('MAP_GLASSFIELDS', 27, 28),
    cry=(('deerling', 0.92, 0.00, 1.00, 20, 1000), ('chimecho', 1.25, 0.22, 0.45, 200, 2500)),
)
