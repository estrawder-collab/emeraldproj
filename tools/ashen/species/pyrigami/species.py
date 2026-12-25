"""PYRIGAMI, the folded-paper moth, PAPYRE's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='PYRIGAMI', name='Pyrigami', folder='pyrigami', what='the folded-paper moth (evolves from PAPYRE)',
    id=1604, dex=1057, evolves_from=('PAPYRE', 42),
    hp=75, attack=45, defense=65, speed=100, sp_attack=115, sp_defense=100,
    types=('BUG', 'FIRE'), catch_rate=45, exp_yield=175, ev=(('SpAttack', 2),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('BUG',), abilities=('FLAME_BODY', 'SHIELD_DUST', 'TINTED_LENS'),
    body_color='GRAY', category='Late Edition', height=11, weight=64,
    description=("It folds its newsprint wings a new way",
                 "each night. LANTERNROW reads tomorrow's",
                 "weather in the creases, and the Press",
                 "holds the front page until it has flown."),
    pokemon_scale=293, pokemon_offset=4, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=2,
    front_frames=((0, 12), (1, 20), (0, 10), (1, 14), (0, 10)),    # the lantern brightens twice and its tassel sways
    front_anim='ANIM_V_SLIDE_WOBBLE_SMALL', elevation=6,
    back_size=(64, 64), back_y=2, back_anim='BACK_ANIM_TRIANGLE_DOWN',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 15, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'it still comes to a lantern'),
    level_up=((0, 'AIR_SLASH'), (1, 'AIR_SLASH'), (1, 'EMBER'), (1, 'STRING_SHOT'), (1, 'GUST'), (1, 'STRUGGLE_BUG'),
              (13, 'CONFUSE_RAY'), (17, 'INCINERATE'), (21, 'STUN_SPORE'), (25, 'SILVER_WIND'), (29, 'WILL_O_WISP'),
              (33, 'FLAME_BURST'), (37, 'BUG_BUZZ'), (41, 'MOONLIGHT'), (46, 'FLAMETHROWER'), (51, 'QUIVER_DANCE'),
              (56, 'HEAT_WAVE'), (61, 'HURRICANE'), (66, 'BURN_UP')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER AIR_SLASH ATTRACT BUG_BITE BUG_BUZZ CALM_MIND CONFIDE CONFUSE_RAY DAZZLING_GLEAM
DEFOG DOUBLE_TEAM EMBER ENDURE ENERGY_BALL FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_BURST FLAME_CHARGE FLASH
GIGA_DRAIN GIGA_IMPACT GUST HEAT_WAVE HURRICANE HYPER_BEAM INCINERATE LEECH_LIFE LIGHT_SCREEN LUNGE MOONLIGHT
MORNING_SUN MYSTICAL_FIRE OMINOUS_WIND OVERHEAT POLLEN_PUFF POUNCE PROTECT PSYBEAM PSYCHIC QUIVER_DANCE REST ROOST
ROUND SAFEGUARD SHADOW_BALL SIGNAL_BEAM SILVER_WIND SKILL_SWAP SKITTER_SMACK SLEEP_TALK SNORE SOLAR_BEAM STRING_SHOT
STRUGGLE_BUG STUN_SPORE SUBSTITUTE SUNNY_DAY SWAGGER SWIFT TAILWIND TERA_BLAST TOXIC TWISTER U_TURN WHIRLWIND
WILL_O_WISP'''.split(),
    cry=(('mothim', 0.95, 0.00, 1.00, 20, 1100), ('chimecho', 0.66, 0.28, 0.50, 200, 2600)),   # PAPYRE's flutter and chime, a step lower
    cry_drive=1.5,
)
