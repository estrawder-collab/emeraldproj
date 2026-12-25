"""HEARTHULK, the Core warden: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='HEARTHULK', name='Hearthulk', folder='hearthulk', what='the Core warden',
    id=1590, dex=1043,
    hp=100, attack=120, defense=115, speed=45, sp_attack=55, sp_defense=80,
    types=('ROCK', 'FIGHTING'), catch_rate=45, exp_yield=178, ev=(('Attack', 1), ('Defense', 1)), item_rare='HARD_STONE',
    female=50, egg_cycles=25, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('HUMAN_LIKE', 'MINERAL'), abilities=('IRON_FIST', 'STURDY', 'THERMAL_EXCHANGE'),
    body_color='GRAY', category='Core Warden', height=19, weight=3200,
    description=("It stood guard on the CORE's furnace ring",
                 "the night of the ASHFALL. Nobody came to",
                 "relieve it. It carries the ring's last",
                 "heat in its chest and still keeps watch."),
    pokemon_scale=256, pokemon_offset=2, trainer_scale=407, trainer_offset=10,
    front_size=(64, 56), front_y=4,
    front_frames=((0, 10), (1, 40), (0, 10)),    # the furnace in its chest flares, slowly, and dies back
    front_anim='ANIM_V_SHAKE_LOW_TWICE_SLOW', elevation=0,
    back_size=(64, 64), back_y=5, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 7, 'SHADOW_SIZE_XL_BATTLE_ONLY'),
    ow_shadow='SHADOW_SIZE_L', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'a warden: it walks you off its post'),
    level_up=((1, 'TACKLE'), (1, 'HARDEN'), (5, 'ROCK_THROW'), (9, 'ARM_THRUST'), (13, 'WIDE_GUARD'), (17, 'ROCK_TOMB'), (21, 'MACH_PUNCH'),
              (25, 'BULK_UP'), (29, 'FIRE_PUNCH'), (33, 'ROCK_SLIDE'), (37, 'IRON_DEFENSE'), (41, 'BODY_PRESS'), (45, 'HAMMER_ARM'),
              (49, 'STEALTH_ROCK'), (53, 'HEAT_CRASH'), (57, 'STONE_EDGE'), (61, 'CLOSE_COMBAT'), (65, 'EARTHQUAKE'), (72, 'HEAD_SMASH')),
    teachable='''ATTRACT BODY_PRESS BODY_SLAM BRICK_BREAK BULK_UP BULLDOZE CONFIDE DIG DOUBLE_TEAM DRAIN_PUNCH EARTHQUAKE ENDURE FACADE
FIRE_PUNCH FLAME_CHARGE FLING FOCUS_BLAST FOCUS_PUNCH FRUSTRATION GIGA_IMPACT HEAT_CRASH HEAVY_SLAM HELPING_HAND HIDDEN_POWER
HIGH_HORSEPOWER HYPER_BEAM ICE_PUNCH IRON_DEFENSE IRON_HEAD LOW_KICK LOW_SWEEP MEGA_PUNCH OVERHEAT POWER_UP_PUNCH PROTECT REST
RETURN REVENGE ROCK_BLAST ROCK_POLISH ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROUND SANDSTORM SECRET_POWER SLEEP_TALK SMACK_DOWN SNORE
STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE SUNNY_DAY SUPERPOWER SWAGGER TAUNT TERA_BLAST THUNDER_PUNCH TOXIC
WILL_O_WISP'''.split(),
    homes=(('MAP_THE_UNDERTOW', 68, 69),),
    cry=(('golurk', 0.80, 0.00, 1.00, 20, 1200), ('torkoal', 0.75, 0.30, 0.45, 300, 2000)),   # a groan of stone over a furnace's breath
)
