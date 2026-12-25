"""PHAROPOD, the light-keeper snail, BEACONCH's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='PHAROPOD', name='Pharopod', folder='pharopod', what='the light-keeper snail (evolves from BEACONCH)',
    id=1606, dex=1059, evolves_from=('BEACONCH', 46),
    hp=100, attack=55, defense=125, speed=25, sp_attack=110, sp_defense=100,
    types=('WATER', 'ELECTRIC'), catch_rate=45, exp_yield=180, ev=(('Defense', 1), ('SpAttack', 1)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('WATER_3', 'MINERAL'), abilities=('SHELL_ARMOR', 'ILLUMINATE', 'LIGHTNING_ROD'),
    body_color='RED', category='Light Keeper', height=21, weight=1480,
    description=("It has kept a light for so long that its",
                 "shell grew stairs. In fog it climbs the",
                 "BREAKWATER and turns its lamp until the",
                 "last boat is home, then sleeps for days."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=393, trainer_offset=9,
    front_size=(56, 64), front_y=0,
    front_frames=((1, 14), (0, 10), (1, 14), (0, 10)),    # the lamp sweeps its beam twice
    front_anim='ANIM_GLOW_YELLOW', elevation=0,
    back_size=(56, 64), back_y=3, back_anim='BACK_ANIM_V_STRETCH',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(3, 11, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_SLITHER',
    behaviour=('OWE_IGNORE_PLAYER', 'slower than ever, and in no hurry'),
    level_up=((0, 'FLASH_CANNON'), (1, 'FLASH_CANNON'), (1, 'WATER_GUN'), (1, 'WITHDRAW'), (1, 'THUNDER_SHOCK'),
              (1, 'FLASH'), (13, 'BUBBLE_BEAM'), (17, 'CHARGE_BEAM'), (21, 'CONFUSE_RAY'), (25, 'WATER_PULSE'),
              (29, 'DISCHARGE'), (33, 'IRON_DEFENSE'), (37, 'SIGNAL_BEAM'), (41, 'MUDDY_WATER'), (45, 'THUNDERBOLT'),
              (51, 'HYDRO_PUMP'), (56, 'PARABOLIC_CHARGE'), (61, 'THUNDER'), (66, 'TAIL_GLOW')),
    teachable='''ACID_ARMOR AMNESIA AQUA_RING ATTRACT BLIZZARD BODY_PRESS BODY_SLAM BRINE BUBBLE_BEAM CHARGE CHARGE_BEAM CHILLING_WATER
CONFIDE CONFUSE_RAY CURSE DAZZLING_GLEAM DISCHARGE DIVE DOUBLE_EDGE DOUBLE_TEAM EERIE_IMPULSE ELECTRIC_TERRAIN
ELECTROWEB ELECTRO_BALL ENDURE FACADE FLASH FLASH_CANNON GIGA_IMPACT GYRO_BALL HAIL HEAVY_SLAM HYDRO_PUMP HYPER_BEAM
ICE_BEAM ICY_WIND INFESTATION IRON_DEFENSE LIGHT_SCREEN MIST MUDDY_WATER MUD_SHOT MUD_SLAP PARABOLIC_CHARGE POWER_GEM
PROTECT RAIN_DANCE RECOVER REFLECT REST RISING_VOLTAGE ROLLOUT ROUND SAFEGUARD SCALD SHOCK_WAVE SIGNAL_BEAM SLEEP_TALK
SNORE SOAK SPARK SPOTLIGHT STEALTH_ROCK SUBSTITUTE SURF SWAGGER TAKE_DOWN TERA_BLAST THUNDER THUNDERBOLT THUNDER_SHOCK
THUNDER_WAVE TOXIC TRICK_ROOM VOLT_SWITCH WATERFALL WATER_GUN WATER_PULSE WEATHER_BALL WHIRLPOOL WILD_CHARGE WITHDRAW
YAWN ZAP_CANNON'''.split(),
    cry=(('wailord', 0.80, 0.00, 1.00, 1500, 3500, 1.10), ('gastrodon', 0.90, 0.10, 0.70, 100, 1500)),   # a longer foghorn
)
