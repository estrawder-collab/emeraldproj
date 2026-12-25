"""EMBADGER, the hollow-log badger: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='EMBADGER', name='Embadger', folder='embadger', what='the hollow-log badger',
    id=1575, dex=1028,
    hp=80, attack=85, defense=90, speed=50, sp_attack=45, sp_defense=60,
    types=('GROUND', 'FIRE'), catch_rate=90, exp_yield=82, ev=(('Defense', 1),), item_rare='CHARCOAL',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('FIELD',), abilities=('STURDY', 'FLASH_FIRE', 'REGENERATOR'),
    body_color='BLACK', category='Hollow Log', height=9, weight=480,
    description=("It wears a log the ASHFALL hollowed out.",
                 "The bark still smoulders, yet EMBADGER",
                 "waters the sprout on top every morning",
                 "and growls at anyone who steps too near."),
    pokemon_scale=343, pokemon_offset=9, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=4,
    front_frames=((1, 28), (0, 12), (1, 12), (0, 10)),          # the embers in the bark flare twice
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(56, 56), back_y=6, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(3, 7, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'it guards its sprout: it comes at you, slowly'),
    level_up=((1, 'SCRATCH'), (1, 'DEFENSE_CURL'), (5, 'MUD_SLAP'), (9, 'EMBER'), (13, 'ROLLOUT'), (17, 'FLAME_WHEEL'),
              (21, 'BULLDOZE'), (25, 'SLASH'), (29, 'INGRAIN'), (33, 'DIG'), (37, 'FIRE_LASH'), (41, 'STOMPING_TANTRUM'),
              (45, 'CRUNCH'), (49, 'EARTHQUAKE'), (53, 'FLARE_BLITZ'), (57, 'WOOD_HAMMER')),
    teachable='''AMNESIA ATTRACT BODY_PRESS BODY_SLAM BULK_UP BULLDOZE BULLET_SEED BURNING_JEALOUSY CONFIDE CRUNCH CURSE CUT
DEFENSE_CURL DIG DOUBLE_EDGE DOUBLE_TEAM EARTHQUAKE EARTH_POWER EMBER ENDURE FACADE FIRE_BLAST FIRE_FANG FIRE_LASH FIRE_SPIN
FLAMETHROWER FLAME_CHARGE FLAME_WHEEL FLARE_BLITZ GIGA_IMPACT GRASSY_GLIDE GROWTH HEADBUTT HEAT_CRASH HEAVY_SLAM
HIGH_HORSEPOWER HONE_CLAWS HYPER_BEAM INCINERATE INGRAIN IRON_DEFENSE LAVA_PLUME LEECH_SEED MUD_SHOT MUD_SLAP OVERHEAT
PROTECT REST ROAR ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT ROUND SANDSTORM SAND_ATTACK SCORCHING_SANDS SCRATCH SEED_BOMB
SHADOW_CLAW SLASH SLEEP_TALK SMACK_DOWN SNORE STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY
SUPER_FANG SWAGGER SWORDS_DANCE TAKE_DOWN TEMPER_FLARE TERA_BLAST THROAT_CHOP TOXIC WILL_O_WISP WOOD_HAMMER YAWN'''.split(),
    home=('MAP_HOLLOW_WOOD', 44, 45),
    cry=(('teddiursa', 0.72, 0.00, 1.00, 20, 1200), ('torkoal', 0.70, 0.30, 0.50, 300, 2000)),
)
