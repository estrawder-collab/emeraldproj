"""LAMENTALON, the pallbearer crow, MOURNAVEN's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='LAMENTALON', name='Lamentalon', folder='lamentalon', what='the pallbearer crow (evolves from MOURNAVEN)',
    id=1608, dex=1061, evolves_from=('MOURNAVEN', 50),
    hp=80, attack=60, defense=72, speed=90, sp_attack=115, sp_defense=98,
    types=('GHOST', 'FLYING'), catch_rate=45, exp_yield=180, ev=(('SpAttack', 2),),
    female=50, egg_cycles=20, friendship='35', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('FLYING', 'AMORPHOUS'), abilities=('CURSED_BODY', 'INSOMNIA', 'FLAME_BODY'),
    body_color='BLACK', category='Pallbearer', height=13, weight=210,
    description=("It walks behind every funeral in the OLD",
                 "QUARTER, lantern lit, and no one has",
                 "ever asked it to. It bows to each stone",
                 "and stays until the last mourner leaves."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=256, trainer_offset=0,
    front_size=(48, 64), front_y=1,
    front_frames=((1, 32), (0, 20)),    # the lantern flares
    front_anim='ANIM_GLOW_ORANGE', elevation=0,
    back_size=(48, 64), back_y=4, back_anim='BACK_ANIM_SHRINK_GROW',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NONE', shadow=(1, 10, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it keeps a longer vigil'),
    level_up=((0, 'DARK_PULSE'), (1, 'DARK_PULSE'), (1, 'PECK'), (1, 'ASTONISH'), (1, 'LEER'), (1, 'GUST'),
              (9, 'CONFUSE_RAY'), (13, 'AIR_CUTTER'), (17, 'HEX'), (21, 'SPITE'), (25, 'WILL_O_WISP'), (29, 'ROOST'),
              (33, 'AIR_SLASH'), (37, 'OMINOUS_WIND'), (41, 'TAILWIND'), (45, 'SHADOW_BALL'), (49, 'MYSTICAL_FIRE'),
              (55, 'HURRICANE'), (60, 'PERISH_SONG'), (65, 'DESTINY_BOND'), (70, 'NASTY_PLOT')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER AIR_SLASH ASTONISH ATTRACT BRAVE_BIRD BURNING_JEALOUSY CALM_MIND CAPTIVATE CONFIDE
CONFUSE_RAY CURSE DARK_PULSE DEFOG DESTINY_BOND DOUBLE_TEAM DREAM_EATER DUAL_WINGBEAT EMBARGO ENDURE FACADE FLASH FLY
FOUL_PLAY GIGA_IMPACT GUST HAZE HEAT_WAVE HEX HURRICANE HYPER_BEAM ICY_WIND INCINERATE LASH_OUT LEER MEAN_LOOK MEMENTO
MUD_SLAP MYSTICAL_FIRE NASTY_PLOT NIGHT_SHADE OMINOUS_WIND PAIN_SPLIT PAYBACK PECK PERISH_SONG PHANTOM_FORCE PLUCK
POLTERGEIST PROTECT PSYCHIC PSYCH_UP RAIN_DANCE REST ROOST ROUND SHADOW_BALL SHADOW_CLAW SHADOW_SNEAK SKILL_SWAP
SKY_ATTACK SLEEP_TALK SNARL SNATCH SNORE SPITE STEEL_WING SUCKER_PUNCH SUNNY_DAY SWAGGER SWIFT TAILWIND TAUNT THIEF
THUNDER_WAVE TORMENT TOXIC TRICK TWISTER UPROAR U_TURN WHIRLWIND WILL_O_WISP'''.split(),
    cry=(('murkrow', 0.62, 0.00, 1.00, 20, 800), ('murkrow', 0.54, 0.62, 0.55, 20, 1800), ('duskull', 0.45, 0.20, 0.60, 1200, 3500)),   # MOURNAVEN's two caws and moan, lower and further apart
    cry_drive=1.2,
)
