"""VITRIARCH, the rose-window stag, VITRELK's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='VITRIARCH', name='Vitriarch', folder='vitriarch', what='the rose-window stag (evolves from VITRELK)',
    id=1601, dex=1054, evolves_from=('VITRELK', 38),
    hp=85, attack=70, defense=112, speed=48, sp_attack=105, sp_defense=100,
    types=('ROCK', 'FAIRY'), catch_rate=45, exp_yield=182, ev=(('Defense', 1), ('SpAttack', 1)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('CLEAR_BODY', 'SAND_VEIL', 'MAGIC_BOUNCE'),
    body_color='BROWN', category='Rose Window', height=16, weight=780,
    description=("Its antlers closed into a wheel of glass",
                 "like the cathedral's lost rose window.",
                 "A herd follows the one whose crown rings",
                 "the clearest when the ash wind rises."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=319, trainer_offset=3,
    front_size=(48, 64), front_y=2,
    front_frames=((0, 10), (1, 26), (0, 10), (1, 10), (0, 10)),    # the crown catches the light and throws three stars
    front_anim='ANIM_GLOW_BLUE', elevation=0,
    back_size=(40, 64), back_y=4, back_anim='BACK_ANIM_SHAKE_GLOW_BLUE',
    icon_pal=2, jump='PKMN_JUMP_TYPE_NONE', shadow=(4, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it stands between you and the herd and watches'),
    level_up=((0, 'MIRROR_SHOT'), (1, 'MIRROR_SHOT'), (1, 'TACKLE'), (1, 'SAND_ATTACK'), (1, 'FAIRY_WIND'),
              (1, 'ROCK_THROW'), (13, 'REFLECT'), (17, 'DRAINING_KISS'), (21, 'ANCIENT_POWER'), (25, 'LIGHT_SCREEN'),
              (29, 'DAZZLING_GLEAM'), (33, 'ROCK_POLISH'), (37, 'POWER_GEM'), (43, 'MOONLIGHT'), (48, 'MIRROR_COAT'),
              (53, 'MOONBLAST'), (58, 'STONE_EDGE'), (63, 'METEOR_BEAM'), (68, 'PRISMATIC_LASER')),
    teachable='''ANCIENT_POWER ATTRACT BODY_PRESS BODY_SLAM BULLDOZE CALM_MIND CHARM CONFIDE DAZZLING_GLEAM DISARMING_VOICE DOUBLE_EDGE
DOUBLE_TEAM DRAINING_KISS EARTH_POWER ENDURE FACADE FLASH FLASH_CANNON GIGA_IMPACT GRAVITY HEADBUTT HIGH_HORSEPOWER
HYPER_BEAM IRON_DEFENSE IRON_HEAD LIGHT_SCREEN MAGIC_ROOM METEOR_BEAM MIRROR_SHOT MISTY_TERRAIN MOONBLAST PLAY_ROUGH
POWER_GEM PROTECT PSYCHIC PSYSHOCK REFLECT REST ROCK_BLAST ROCK_POLISH ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SAFEGUARD
SANDSTORM SLEEP_TALK SMACK_DOWN SNORE SOLAR_BEAM STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE SUBSTITUTE SWAGGER TAKE_DOWN
TERA_BLAST TOXIC TRICK_ROOM WILD_CHARGE ZEN_HEADBUTT'''.split(),
    cry=(('sawsbuck', 1.00, 0.00, 0.70, 20, 1400), ('chimecho', 1.05, 0.20, 1.00, 200, 3000), ('chimecho', 1.40, 0.55, 0.60, 100, 2500)),   # a deeper call, then the glass rings twice
)
