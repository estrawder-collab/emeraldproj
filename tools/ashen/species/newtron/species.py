"""NEWTRON, the coolant newt: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='NEWTRON', name='Newtron', folder='newtron', what='the coolant newt',
    id=1585, dex=1038,
    hp=105, attack=60, defense=80, speed=60, sp_attack=100, sp_defense=100,
    types=('ICE', 'POISON'), catch_rate=45, exp_yield=175, ev=(('HP', 1), ('SpDefense', 1)), item_rare='NEVER_MELT_ICE',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('WATER_1', 'AMORPHOUS'), abilities=('LIQUID_OOZE', 'LEAD_LINED', 'REGENERATOR'),
    body_color='WHITE', category='Coolant', height=10, weight=280,
    description=("HALCYON drained the CORE's coolant into",
                 "MIREWOOD, and within a year these pale",
                 "newts were sitting in it. The water",
                 "around one never warms, even in summer."),
    pokemon_scale=284, pokemon_offset=6, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=5,
    front_frames=((0, 24), (1, 26), (0, 12)),                    # a slow blink, and a drop of coolant falls
    front_anim='ANIM_V_SQUISH_AND_BOUNCE_SLOW', elevation=0,
    back_size=(56, 56), back_y=7, back_anim='BACK_ANIM_SHRINK_GROW',
    icon_pal=0, jump='PKMN_JUMP_TYPE_SLOW', shadow=(2, 6, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it turns its head to follow you and does nothing else'),
    level_up=((1, 'POWDER_SNOW'), (1, 'POISON_STING'), (5, 'MIST'), (9, 'ACID'), (13, 'ICY_WIND'), (17, 'HAZE'), (21, 'SLUDGE'),
              (25, 'AURORA_BEAM'), (29, 'TOXIC'), (33, 'VENOSHOCK'), (37, 'ACID_ARMOR'), (41, 'FREEZE_DRY'), (45, 'SLUDGE_BOMB'),
              (49, 'RECOVER'), (53, 'ICE_BEAM'), (57, 'TOXIC_SPIKES'), (61, 'COOLANT_LEAK'), (65, 'BLIZZARD'), (69, 'SHEER_COLD')),
    teachable='''ACID_SPRAY ATTRACT AURORA_VEIL AVALANCHE BLIZZARD BODY_SLAM CHILLING_WATER CONFIDE DIVE DOUBLE_TEAM ENDURE FACADE
FROST_BREATH FRUSTRATION GIGA_IMPACT GUNK_SHOT HAIL HIDDEN_POWER HYPER_BEAM ICE_BEAM ICY_WIND MUD_SHOT POISON_JAB PROTECT
RAIN_DANCE REST RETURN ROUND SAFEGUARD SCALD SECRET_POWER SLEEP_TALK SLUDGE_BOMB SLUDGE_WAVE SNORE SNOWSCAPE SUBSTITUTE SURF
SWAGGER TERA_BLAST TOXIC TOXIC_SPIKES VENOSHOCK WATERFALL WATER_PULSE WHIRLPOOL'''.split(),
    homes=(('MAP_MIREWOOD', 67, 68), ('MAP_ROUTE119', 67, 68)),   # the Burn ending's list and the Seal ending's (the unused Route 119 entry)
    cry=(('wooper', 0.78, 0.00, 1.00, 20, 1000), ('vanillite', 0.95, 0.22, 0.35, 300, 1500)),
)
