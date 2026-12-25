"""MOURNAVEN, the mourning crow: its game data (read by tools/ashen/species/add_species.py).
The first Cinderhall species: it was added by its own script (apply_species.py), its graphics come from build_all.py
and its cry from make_cry.py (so there is no `cry` line here: make_cries.py leaves its sample alone). This file is the
same data in the form the later species use, so that add_species.py --refresh can rewrite its numbers too."""
SPECIES = dict(
    const='MOURNAVEN', name='Mournaven', folder='mournaven', what='the mourning crow',
    id=1573, dex=1026,
    hp=62, attack=48, defense=58, speed=82, sp_attack=85, sp_defense=75,
    types=('GHOST', 'FLYING'), catch_rate=90, exp_yield=82, ev=(('SpAttack', 1),), item_rare='SPELL_TAG',
    female=50, egg_cycles=20, friendship='35', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('FLYING', 'AMORPHOUS'), abilities=('CURSED_BODY', 'INSOMNIA', 'FLAME_BODY'),
    body_color='BLACK', category='Vigil', height=6, weight=34,
    description=("MOURNAVEN perch on the chalked lists of",
                 "the dead and will not leave them. The",
                 "ember at its chest dims a little each",
                 "time a name is washed away by rain."),
    pokemon_scale=512, pokemon_offset=15, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=3,
    front_frames=((1, 32), (0, 20)),                             # the ember flares
    front_anim='ANIM_GLOW_ORANGE', elevation=0,
    back_size=(48, 56), back_y=9, back_y_note='the legs stand behind the message box', back_anim='BACK_ANIM_SHRINK_GROW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(11, 7, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it keeps vigil: it watches you'),
    level_up=((1, 'PECK'), (1, 'ASTONISH'), (1, 'LEER'), (5, 'GUST'), (9, 'CONFUSE_RAY'), (13, 'AIR_CUTTER'), (17, 'HEX'),
              (21, 'SPITE'), (25, 'WILL_O_WISP'), (29, 'ROOST'), (33, 'AIR_SLASH'), (37, 'OMINOUS_WIND'), (41, 'TAILWIND'),
              (45, 'SHADOW_BALL'), (49, 'MYSTICAL_FIRE'), (53, 'HURRICANE'), (57, 'PERISH_SONG'), (61, 'DESTINY_BOND')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER AIR_SLASH ASTONISH ATTRACT BRAVE_BIRD BURNING_JEALOUSY CALM_MIND CAPTIVATE
CONFIDE CONFUSE_RAY CURSE DARK_PULSE DEFOG DESTINY_BOND DOUBLE_TEAM DREAM_EATER DUAL_WINGBEAT EMBARGO ENDURE FACADE FLASH
FLY FOUL_PLAY GIGA_IMPACT GUST HAZE HEAT_WAVE HEX HURRICANE HYPER_BEAM ICY_WIND INCINERATE LEER MEAN_LOOK MUD_SLAP
MYSTICAL_FIRE NASTY_PLOT NIGHT_SHADE OMINOUS_WIND PAIN_SPLIT PAYBACK PECK PERISH_SONG PHANTOM_FORCE PLUCK POLTERGEIST
PROTECT PSYCHIC PSYCH_UP RAIN_DANCE REST ROOST ROUND SHADOW_BALL SHADOW_CLAW SHADOW_SNEAK SKILL_SWAP SKY_ATTACK SLEEP_TALK
SNARL SNATCH SNORE SPITE STEEL_WING SUNNY_DAY SWAGGER SWIFT TAILWIND TAUNT THIEF THUNDER_WAVE TORMENT TOXIC TRICK TWISTER
UPROAR U_TURN WHIRLWIND WILL_O_WISP'''.split(),
    home=('MAP_HOLLOW_ROAD', 44, 45),
)
