"""TOPIARCHIN, the hedge hog: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='TOPIARCHIN', name='Topiarchin', folder='topiarchin', what='the hedge hog',
    id=1591, dex=1044,
    hp=65, attack=68, defense=82, speed=35, sp_attack=35, sp_defense=55,
    types=('GRASS', 'GROUND'), catch_rate=120, exp_yield=68, ev=(('Defense', 1),), item_rare='STICKY_BARB',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('ROUGH_SKIN', 'SAP_SIPPER', 'SEED_SOWER'),
    body_color='BROWN', category='Box Hedge', height=5, weight=120,
    description=("The hedge on its back was clipped square",
                 "by a gardener who never came home. It",
                 "burned in the ASHFALL and keeps growing.",
                 "It trims the new shoots itself, badly."),
    pokemon_scale=668, pokemon_offset=18, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=3,
    front_frames=((0, 16), (1, 14), (0, 16)),    # a blink, and the embers in the hedge flare
    front_anim='ANIM_SHRINK_GROW_VIBRATE', elevation=0,
    back_size=(56, 64), back_y=7, back_anim='BACK_ANIM_SHRINK_GROW_VIBRATE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(1, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'shy: it trundles off, hedge and all'),
    level_up=((1, 'TACKLE'), (1, 'DEFENSE_CURL'), (4, 'ABSORB'), (7, 'SAND_ATTACK'), (10, 'ROLLOUT'), (13, 'PIN_MISSILE'), (16, 'LEECH_SEED'),
              (19, 'BULLDOZE'), (22, 'NEEDLE_ARM'), (25, 'SPIKES'), (28, 'SYNTHESIS'), (31, 'SEED_BOMB'), (35, 'SPIKY_SHIELD'),
              (39, 'STOMPING_TANTRUM'), (43, 'CURSE'), (47, 'WOOD_HAMMER'), (51, 'EARTHQUAKE'), (55, 'GRASSY_TERRAIN')),
    teachable='''ATTRACT BODY_SLAM BULLDOZE BULLET_SEED CONFIDE CUT DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER ENDURE ENERGY_BALL FACADE
FRUSTRATION GIGA_DRAIN GRASS_KNOT GRASSY_GLIDE GRASSY_TERRAIN GYRO_BALL HELPING_HAND HIDDEN_POWER HIGH_HORSEPOWER IRON_DEFENSE
MAGICAL_LEAF MUD_SHOT MUD_SLAP NATURE_POWER PIN_MISSILE POISON_JAB PROTECT REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT
ROUND SANDSTORM SECRET_POWER SEED_BOMB SLEEP_TALK SNORE SOLAR_BEAM SPIKES STEALTH_ROCK STOMPING_TANTRUM STRENGTH SUBSTITUTE
SUNNY_DAY SWAGGER SWORDS_DANCE SYNTHESIS TERA_BLAST TOXIC TRAILBLAZE WORRY_SEED ZEN_HEADBUTT'''.split(),
    homes=(('MAP_WITHERED_WALK', 20, 21),),
    cry=(('sandshrew', 1.05, 0.00, 1.00, 20, 800), ('whimsicott', 0.90, 0.16, 0.35, 200, 1500, 0.70)),   # a squeak, then a rustle of leaves
)
