"""PAPYRE, the lantern moth: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='PAPYRE', name='Papyre', folder='papyre', what='the lantern moth',
    id=1574, dex=1027,                      # pinned in src/save.c once a build with it has been played
    hp=55, attack=35, defense=50, speed=80, sp_attack=80, sp_defense=70,
    types=('BUG', 'FIRE'), catch_rate=120, exp_yield=74, ev=(('SpAttack', 1),), item_rare='SILVER_POWDER',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('BUG',), abilities=('FLAME_BODY', 'SHIELD_DUST', 'TINTED_LENS'),
    body_color='GRAY', category='Lantern', height=5, weight=28,
    description=("PAPYRE's wings look like pages of old",
                 "newsprint. At dusk they hang their",
                 "glowing bellies in LANTERNROW's windows",
                 "so the night shift can read the proofs."),
    pokemon_scale=601, pokemon_offset=12, trainer_scale=256, trainer_offset=0,
    front_size=(64, 56), front_y=5,
    front_frames=((1, 6), (0, 6), (1, 6), (0, 6), (1, 6), (0, 6), (1, 14), (0, 10)),      # a flutter, then the lantern glows
    front_anim='ANIM_V_SLIDE_WOBBLE_SMALL', elevation=8,
    back_size=(64, 56), back_y=5, back_anim='BACK_ANIM_TRIANGLE_DOWN',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 14, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'a moth: it drifts towards your lantern'),
    level_up=((1, 'EMBER'), (1, 'STRING_SHOT'), (5, 'GUST'), (9, 'STRUGGLE_BUG'), (13, 'CONFUSE_RAY'), (17, 'INCINERATE'),
              (21, 'STUN_SPORE'), (25, 'SILVER_WIND'), (29, 'WILL_O_WISP'), (33, 'FLAME_BURST'), (37, 'BUG_BUZZ'),
              (41, 'MOONLIGHT'), (45, 'FLAMETHROWER'), (49, 'QUIVER_DANCE'), (53, 'HEAT_WAVE'), (57, 'HURRICANE')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER AIR_SLASH ATTRACT BUG_BITE BUG_BUZZ CALM_MIND CONFIDE CONFUSE_RAY
DAZZLING_GLEAM DEFOG DOUBLE_TEAM EMBER ENDURE FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_BURST FLAME_CHARGE FLASH
GIGA_DRAIN GIGA_IMPACT GUST HEAT_WAVE HURRICANE HYPER_BEAM INCINERATE LEECH_LIFE LIGHT_SCREEN LUNGE MOONLIGHT MORNING_SUN
MYSTICAL_FIRE OMINOUS_WIND OVERHEAT POLLEN_PUFF POUNCE PROTECT PSYBEAM PSYCHIC QUIVER_DANCE REST ROOST ROUND SAFEGUARD
SIGNAL_BEAM SILVER_WIND SKITTER_SMACK SLEEP_TALK SNORE SOLAR_BEAM STRING_SHOT STRUGGLE_BUG STUN_SPORE SUBSTITUTE SUNNY_DAY
SWAGGER SWIFT TAILWIND TERA_BLAST TOXIC TWISTER U_TURN WHIRLWIND WILL_O_WISP'''.split(),
    home=('MAP_OLD_HIGHWAY', 32, 33),       # two places of the land list's new row (4% + 4%)
    # the cry: stock samples reworked (make_cries.py): (sample, speed, start s, volume, fade in, fade out) ...
    cry=(('mothim', 1.15, 0.00, 1.00, 20, 900), ('chimecho', 0.80, 0.26, 0.45, 200, 2200)),
    cry_drive=1.5,       # it measured quiet beside the stock cries (make_cries.py)
)
