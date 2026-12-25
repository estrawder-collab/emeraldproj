"""CHARBROCK, the old-growth badger, EMBADGER's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='CHARBROCK', name='Charbrock', folder='charbrock', what='the old-growth badger (evolves from EMBADGER)',
    id=1609, dex=1062, evolves_from=('EMBADGER', 50),
    hp=105, attack=115, defense=115, speed=50, sp_attack=55, sp_defense=80,
    types=('GROUND', 'FIRE'), catch_rate=45, exp_yield=182, ev=(('Attack', 1), ('Defense', 1)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('FIELD',), abilities=('STURDY', 'FLASH_FIRE', 'REGENERATOR'),
    body_color='BLACK', category='Old Growth', height=14, weight=1320,
    description=("The sprout it watered for years is now a",
                 "sapling. CHARBROCK digs a firebreak",
                 "round HOLLOW WOOD each summer and lets",
                 "nothing burn there that it did not light."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=275, trainer_offset=1,
    front_size=(56, 64), front_y=2,
    front_frames=((1, 28), (0, 12), (1, 12), (0, 10)),    # the embers in the log flare twice and the sapling stirs
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(56, 64), back_y=5, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'it guards a whole wood now'),
    level_up=((0, 'SUPERPOWER'), (1, 'SUPERPOWER'), (1, 'SCRATCH'), (1, 'DEFENSE_CURL'), (1, 'MUD_SLAP'),
              (1, 'EMBER'), (13, 'ROLLOUT'), (17, 'FLAME_WHEEL'), (21, 'BULLDOZE'), (25, 'SLASH'), (29, 'INGRAIN'),
              (33, 'DIG'), (37, 'FIRE_LASH'), (41, 'STOMPING_TANTRUM'), (45, 'CRUNCH'), (49, 'EARTHQUAKE'),
              (55, 'FLARE_BLITZ'), (60, 'WOOD_HAMMER'), (66, 'SWORDS_DANCE')),
    teachable='''AMNESIA ATTRACT BODY_PRESS BODY_SLAM BULK_UP BULLDOZE BULLET_SEED BURNING_JEALOUSY CONFIDE CRUNCH CURSE CUT
DEFENSE_CURL DIG DOUBLE_EDGE DOUBLE_TEAM EARTHQUAKE EARTH_POWER EMBER ENDURE FACADE FIRE_BLAST FIRE_FANG FIRE_LASH
FIRE_PUNCH FIRE_SPIN FLAMETHROWER FLAME_CHARGE FLAME_WHEEL FLARE_BLITZ GIGA_IMPACT GRASSY_GLIDE GROWTH HEADBUTT
HEAT_CRASH HEAVY_SLAM HIGH_HORSEPOWER HONE_CLAWS HYPER_BEAM INCINERATE INGRAIN IRON_DEFENSE LAVA_PLUME LEECH_SEED
MUD_SHOT MUD_SLAP OVERHEAT PROTECT REST ROAR ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT ROUND SANDSTORM SAND_ATTACK
SCORCHING_SANDS SCRATCH SEED_BOMB SHADOW_CLAW SLASH SLEEP_TALK SMACK_DOWN SNORE STEALTH_ROCK STOMPING_TANTRUM
STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SUPERPOWER SUPER_FANG SWAGGER SWORDS_DANCE TAKE_DOWN TEMPER_FLARE TERA_BLAST
THROAT_CHOP TOXIC TRAILBLAZE WILL_O_WISP WOOD_HAMMER YAWN'''.split(),
    cry=(('ursaring', 0.80, 0.00, 1.00, 20, 1400), ('torkoal', 0.60, 0.32, 0.50, 300, 2500)),   # a full-grown growl, the log still hissing
)
