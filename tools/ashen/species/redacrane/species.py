"""REDACRANE, the shred crane: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='REDACRANE', name='Redacrane', folder='redacrane', what='the shred crane',
    id=1593, dex=1046,
    hp=70, attack=110, defense=65, speed=105, sp_attack=70, sp_defense=75,
    types=('DARK', 'FLYING'), catch_rate=45, exp_yield=172, ev=(('Attack', 1), ('Speed', 1)), item_rare='SHARP_BEAK',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING', 'MINERAL'), abilities=('SHARPNESS', 'UNBURDEN', 'WIND_RIDER'),
    body_color='WHITE', category='Paper Trail', height=9, weight=3,
    description=("It folds itself from files that HALCYON",
                 "put through the shredder. Unfold one and",
                 "lay its strips side by side: every word",
                 "they wanted gone is there, in order."),
    pokemon_scale=359, pokemon_offset=9, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=3,
    front_frames=((0, 8), (1, 6), (0, 6), (1, 6), (0, 10)),    # the stamp flashes twice and the loose strips lift
    front_anim='ANIM_FIGURE_8', elevation=0,
    back_size=(56, 56), back_y=8, back_anim='BACK_ANIM_CONVEX_DOUBLE_ARC',
    icon_pal=0, jump='PKMN_JUMP_TYPE_FAST', shadow=(2, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'paper in a draught: it is gone the moment you come close'),
    level_up=((1, 'PECK'), (1, 'LEER'), (5, 'FURY_CUTTER'), (9, 'GUST'), (13, 'PURSUIT'), (17, 'AIR_CUTTER'), (21, 'TORMENT'),
              (25, 'SLASH'), (29, 'AERIAL_ACE'), (33, 'TAILWIND'), (37, 'NIGHT_SLASH'), (41, 'TAUNT'), (45, 'X_SCISSOR'),
              (49, 'DEFOG'), (53, 'PSYCHO_CUT'), (57, 'SWORDS_DANCE'), (61, 'AIR_SLASH'), (65, 'BRAVE_BIRD')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER AIR_SLASH ASSURANCE ATTRACT BRAVE_BIRD CONFIDE CUT DARK_PULSE DEFOG DOUBLE_TEAM
DUAL_WINGBEAT EMBARGO ENDURE FACADE FALSE_SWIPE FLING FLY FOUL_PLAY FRUSTRATION FURY_CUTTER GIGA_IMPACT HIDDEN_POWER HYPER_BEAM
KNOCK_OFF LASH_OUT NASTY_PLOT NIGHT_SLASH PAYBACK PROTECT PSYCHO_CUT PURSUIT QUASH RAIN_DANCE REST RETURN ROOST ROUND
SECRET_POWER SLEEP_TALK SNARL SNATCH SNORE STEEL_WING SUBSTITUTE SUCKER_PUNCH SUNNY_DAY SWAGGER SWORDS_DANCE TAILWIND TAUNT
TERA_BLAST THIEF TORMENT TOXIC U_TURN X_SCISSOR'''.split(),
    homes=(('MAP_RELAY_INSIDE', 68, 69),),
    cry=(('swanna', 1.10, 0.00, 1.00, 20, 900), ('sneasel', 1.15, 0.12, 0.35, 150, 1200)),   # a honk, then paper tearing
)
