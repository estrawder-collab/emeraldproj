"""TREADNOUGHT, the half-track armadillo, TREADILLO's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='TREADNOUGHT', name='Treadnought', folder='treadnought', what='the half-track armadillo (evolves from TREADILLO)',
    id=1605, dex=1058, evolves_from=('TREADILLO', 42),
    hp=85, attack=105, defense=135, speed=70, sp_attack=40, sp_defense=70,
    types=('GROUND', 'STEEL'), catch_rate=45, exp_yield=177, ev=(('Defense', 2),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('BULLETPROOF', 'BATTLE_ARMOR', 'SPEED_BOOST'),
    body_color='GRAY', category='Half-Track', height=15, weight=2850,
    description=("It wore its tyre through, so it grew a",
                 "track of steel links. Convoys on the OLD",
                 "HIGHWAY follow its headlamp through the",
                 "ash, since it has never left the road."),
    pokemon_scale=256, pokemon_offset=5, trainer_scale=353, trainer_offset=6,
    front_size=(64, 56), front_y=7,
    front_frames=((0, 10), (1, 12), (0, 8), (1, 12), (0, 10)),    # the headlamp flashes twice
    front_anim='ANIM_H_VIBRATE', elevation=0,
    back_size=(64, 56), back_y=7, back_anim='BACK_ANIM_H_VIBRATE',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 4, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_BIKE_TIRE',
    behaviour=('OWE_IGNORE_PLAYER', 'it keeps to its lane'),
    level_up=((0, 'HIGH_HORSEPOWER'), (1, 'HIGH_HORSEPOWER'), (1, 'TACKLE'), (1, 'DEFENSE_CURL'), (1, 'SAND_ATTACK'),
              (1, 'ROLLOUT'), (13, 'RAPID_SPIN'), (17, 'MUD_SHOT'), (21, 'METAL_CLAW'), (25, 'BULLDOZE'),
              (29, 'IRON_DEFENSE'), (33, 'DIG'), (37, 'IRON_HEAD'), (41, 'SPIN_OUT'), (46, 'BODY_PRESS'),
              (51, 'SHIFT_GEAR'), (56, 'EARTHQUAKE'), (61, 'HEAVY_SLAM'), (66, 'HEADLONG_RUSH')),
    teachable='''AERIAL_ACE ATTRACT BODY_PRESS BODY_SLAM BRICK_BREAK BULLDOZE CONFIDE CUT DIG DOUBLE_TEAM DRILL_RUN EARTHQUAKE
EARTH_POWER ENDURE FACADE FLASH_CANNON FOCUS_PUNCH FRUSTRATION GIGA_IMPACT GYRO_BALL HEAVY_SLAM HIDDEN_POWER
HIGH_HORSEPOWER HYPER_BEAM IRON_DEFENSE IRON_HEAD IRON_TAIL KNOCK_OFF MUD_SHOT MUD_SLAP PROTECT RAPID_SPIN REST RETURN
ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT ROUND SANDSTORM SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK STEEL_ROLLER
STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SUPERPOWER SWAGGER TERA_BLAST TOXIC'''.split(),
    cry=(('sandslash', 0.70, 0.00, 1.00, 20, 1200), ('revavroom', 0.85, 0.14, 0.40, 200, 2000, 0.80)),   # a gruffer squeak over a bigger engine
    cry_drive=1.5,
)
