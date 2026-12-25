"""BEACONCH, the lighthouse snail: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='BEACONCH', name='Beaconch', folder='beaconch', what='the lighthouse snail',
    id=1577, dex=1030,
    hp=75, attack=40, defense=95, speed=30, sp_attack=75, sp_defense=75,
    types=('WATER', 'ELECTRIC'), catch_rate=90, exp_yield=78, ev=(('Defense', 1),), item_rare='PEARL',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_SLOW',
    egg_groups=('WATER_3', 'MINERAL'), abilities=('SHELL_ARMOR', 'ILLUMINATE', 'LIGHTNING_ROD'),
    body_color='BLUE', category='Lighthouse', height=11, weight=620,
    description=("The lamp in its shell turns all night.",
                 "Bargemen on the FLOODGATE canal steer by",
                 "the BEACONCH on the banks, and swear the",
                 "light burns brighter before a storm."),
    pokemon_scale=306, pokemon_offset=4, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=2,
    front_frames=((1, 14), (0, 10), (1, 14), (0, 10)),           # the lamp flashes twice
    front_anim='ANIM_GLOW_YELLOW', elevation=0,
    back_size=(56, 64), back_y=4, back_anim='BACK_ANIM_V_STRETCH',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_SLITHER',
    behaviour=('OWE_IGNORE_PLAYER', 'a snail: it goes its own slow way'),
    level_up=((1, 'WATER_GUN'), (1, 'WITHDRAW'), (5, 'THUNDER_SHOCK'), (9, 'FLASH'), (13, 'BUBBLE_BEAM'), (17, 'CHARGE_BEAM'),
              (21, 'CONFUSE_RAY'), (25, 'WATER_PULSE'), (29, 'DISCHARGE'), (33, 'IRON_DEFENSE'), (37, 'SIGNAL_BEAM'),
              (41, 'MUDDY_WATER'), (45, 'THUNDERBOLT'), (49, 'HYDRO_PUMP'), (53, 'PARABOLIC_CHARGE'), (57, 'THUNDER')),
    teachable='''ACID_ARMOR AMNESIA AQUA_RING ATTRACT BLIZZARD BODY_PRESS BODY_SLAM BRINE BUBBLE_BEAM CHARGE CHARGE_BEAM
CHILLING_WATER CONFIDE CONFUSE_RAY CURSE DAZZLING_GLEAM DISCHARGE DIVE DOUBLE_EDGE DOUBLE_TEAM EERIE_IMPULSE
ELECTRIC_TERRAIN ELECTROWEB ELECTRO_BALL ENDURE FACADE FLASH FLASH_CANNON GIGA_IMPACT GYRO_BALL HAIL HEAVY_SLAM HYDRO_PUMP
HYPER_BEAM ICE_BEAM ICY_WIND INFESTATION IRON_DEFENSE LIGHT_SCREEN MIST MUDDY_WATER MUD_SHOT MUD_SLAP PARABOLIC_CHARGE
PROTECT RAIN_DANCE RECOVER REFLECT REST RISING_VOLTAGE ROLLOUT ROUND SAFEGUARD SCALD SHOCK_WAVE SIGNAL_BEAM SLEEP_TALK
SNORE SOAK SPARK SPOTLIGHT STEALTH_ROCK SUBSTITUTE SURF SWAGGER TAKE_DOWN TERA_BLAST THUNDER THUNDERBOLT THUNDER_SHOCK
THUNDER_WAVE TOXIC VOLT_SWITCH WATERFALL WATER_GUN WATER_PULSE WHIRLPOOL WILD_CHARGE WITHDRAW YAWN ZAP_CANNON'''.split(),
    home=('MAP_FLOODGATE_ROAD', 38, 39),
    cry=(('wailmer', 0.62, 0.00, 1.00, 1500, 3000, 0.80), ('shellos', 0.80, 0.08, 0.45, 100, 1200)),   # a foghorn
)
