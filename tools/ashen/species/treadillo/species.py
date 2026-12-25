"""TREADILLO, the tread armadillo: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='TREADILLO', name='Treadillo', folder='treadillo', what='the tread armadillo',
    id=1586, dex=1039,
    hp=60, attack=72, defense=92, speed=58, sp_attack=30, sp_defense=48,
    types=('GROUND', 'STEEL'), catch_rate=120, exp_yield=72, ev=(('Defense', 1),), item_rare='SOFT_SAND',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('BULLETPROOF', 'BATTLE_ARMOR', 'SPEED_BOOST'),
    body_color='BLACK', category='Tread', height=6, weight=330,
    description=("It grew up inside a truck tyre left on",
                 "the OLD HIGHWAY, and the two became one.",
                 "Curled up it rolls downhill. The lamp on",
                 "its tail lights whenever it brakes."),
    pokemon_scale=445, pokemon_offset=15, trainer_scale=256, trainer_offset=0,
    front_size=(64, 48), front_y=7,
    front_frames=((0, 10), (1, 12), (0, 8), (1, 12), (0, 10)),   # the tail light flashes twice and it blinks
    front_anim='ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL', elevation=0,
    back_size=(64, 48), back_y=10, back_anim='BACK_ANIM_H_SPRING',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(1, 4, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'it curls up and rolls away when you come close'),
    level_up=((1, 'TACKLE'), (1, 'DEFENSE_CURL'), (5, 'SAND_ATTACK'), (9, 'ROLLOUT'), (13, 'RAPID_SPIN'), (17, 'MUD_SHOT'),
              (21, 'METAL_CLAW'), (25, 'BULLDOZE'), (29, 'IRON_DEFENSE'), (33, 'DIG'), (37, 'IRON_HEAD'), (41, 'SPIN_OUT'),
              (45, 'HIGH_HORSEPOWER'), (49, 'BODY_PRESS'), (53, 'SHIFT_GEAR'), (57, 'EARTHQUAKE'), (61, 'HEAVY_SLAM')),
    teachable='''AERIAL_ACE ATTRACT BODY_PRESS BODY_SLAM BRICK_BREAK BULLDOZE CONFIDE CUT DIG DOUBLE_TEAM DRILL_RUN EARTHQUAKE
EARTH_POWER ENDURE FACADE FOCUS_PUNCH FRUSTRATION GIGA_IMPACT GYRO_BALL HEAVY_SLAM HIDDEN_POWER HIGH_HORSEPOWER HYPER_BEAM
IRON_DEFENSE IRON_HEAD IRON_TAIL KNOCK_OFF MUD_SHOT MUD_SLAP PROTECT RAPID_SPIN REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB
ROLLOUT ROUND SANDSTORM SECRET_POWER SLEEP_TALK SNORE STEALTH_ROCK STEEL_ROLLER STOMPING_TANTRUM STRENGTH SUBSTITUTE
SUNNY_DAY SWAGGER TERA_BLAST TOXIC'''.split(),
    homes=(('MAP_OLD_HIGHWAY', 32, 33),),
    cry=(('sandslash', 0.85, 0.00, 1.00, 20, 900), ('varoom', 1.15, 0.12, 0.30, 200, 1500, 0.60)),   # a squeak over a motor's idle
)
