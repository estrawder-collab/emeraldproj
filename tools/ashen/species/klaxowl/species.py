"""KLAXOWL, the siren owl: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='KLAXOWL', name='Klaxowl', folder='klaxowl', what='the siren owl',
    id=1587, dex=1040,
    hp=85, attack=50, defense=75, speed=80, sp_attack=115, sp_defense=95,
    types=('PSYCHIC', 'FLYING'), catch_rate=45, exp_yield=172, ev=(('SpAttack', 2),), item_rare='THROAT_SPRAY',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING',), abilities=('FOREWARN', 'SOUNDPROOF', 'PUNK_ROCK'),
    body_color='GRAY', category='Siren', height=10, weight=195,
    description=("Its horns sound before a fire, a flood or",
                 "a cave-in, never after. On the night of",
                 "the ASHFALL, people say, every one in the",
                 "north called at once. No siren did."),
    pokemon_scale=295, pokemon_offset=6, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=5,
    front_frames=((0, 12), (1, 16), (0, 6), (1, 16), (0, 10)),   # two blasts of its sirens, pupils wide
    front_anim='ANIM_H_VIBRATE', elevation=0,
    back_size=(48, 56), back_y=8, back_anim='BACK_ANIM_H_VIBRATE',
    icon_pal=2, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 6, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'a lookout: it turns to keep you in sight'),
    level_up=((1, 'PECK'), (1, 'GROWL'), (5, 'CONFUSION'), (9, 'ECHOED_VOICE'), (13, 'HYPNOSIS'), (17, 'AIR_CUTTER'),
              (21, 'UPROAR'), (25, 'PSYBEAM'), (29, 'ROOST'), (33, 'AIR_SLASH'), (37, 'EXTRASENSORY'), (41, 'HYPER_VOICE'),
              (45, 'FUTURE_SIGHT'), (49, 'PSYCHIC'), (53, 'TAILWIND'), (57, 'HURRICANE'), (61, 'PSYCHIC_NOISE'), (65, 'BOOMBURST')),
    teachable='''AERIAL_ACE AIR_CUTTER AIR_SLASH ATTRACT CALM_MIND CONFIDE DEFOG DOUBLE_TEAM DREAM_EATER ECHOED_VOICE ENDURE
FACADE FLASH FLY FRUSTRATION FUTURE_SIGHT GIGA_IMPACT HEAT_WAVE HIDDEN_POWER HURRICANE HYPER_BEAM HYPER_VOICE LIGHT_SCREEN
MAGIC_COAT PROTECT PSYCHIC PSYCHIC_NOISE PSYCH_UP PSYSHOCK RAIN_DANCE REFLECT REST RETURN ROAR ROOST ROUND SECRET_POWER
SHADOW_BALL SKILL_SWAP SKY_ATTACK SLEEP_TALK SNORE STEEL_WING SUBSTITUTE SUNNY_DAY SWAGGER SWIFT TAILWIND TAUNT TERA_BLAST
THIEF TORMENT TOXIC UPROAR U_TURN ZEN_HEADBUTT'''.split(),
    homes=(('MAP_NORTH_REACH', 67, 68), ('MAP_ROUTE115', 67, 68)),   # the Burn ending's list and the Seal ending's (the unused Route 115 entry)
    cry=(('noctowl', 0.90, 0.00, 1.00, 20, 1200), ('magneton', 0.85, 0.25, 0.45, 300, 2000, 0.80)),   # a hoot, then the klaxon
)
