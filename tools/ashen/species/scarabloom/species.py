"""SCARABLOOM, the dome beetle: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='SCARABLOOM', name='Scarabloom', folder='scarabloom', what='the dome beetle',
    id=1592, dex=1045, evolves_from=('JARVA', 50),
    hp=80, attack=65, defense=110, speed=45, sp_attack=95, sp_defense=90,
    types=('BUG', 'GRASS'), catch_rate=60, exp_yield=166, ev=(('Defense', 1), ('SpAttack', 1)), item_rare='BRIGHT_POWDER',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('BUG', 'GRASS'), abilities=('SHELL_ARMOR', 'LEAF_GUARD', 'SOLAR_POWER'),
    body_color='BLUE', category='Bell Jar', height=6, weight=185,
    description=("Under its glass grows a garden bed from",
                 "before the ASHFALL. It carries it into",
                 "the sun each morning and has never let",
                 "one flake of ash fall on the flowers."),
    pokemon_scale=501, pokemon_offset=16, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=5,
    front_frames=((0, 18), (1, 12), (0, 18)),    # a blink, and a glint runs over the dome
    front_anim='ANIM_SHAKE_GLOW_GREEN_SLOW', elevation=0,
    back_size=(56, 56), back_y=8, back_anim='BACK_ANIM_SHAKE_GLOW_GREEN',
    icon_pal=4, jump='PKMN_JUMP_TYPE_SLOW', shadow=(-2, 6, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_BUG',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'curious: it trundles up to see whether you are a flower'),
    level_up=((1, 'ABSORB'), (1, 'HARDEN'), (5, 'STRUGGLE_BUG'), (9, 'SWEET_SCENT'), (13, 'MEGA_DRAIN'), (17, 'GROWTH'), (21, 'BUG_BITE'),
              (25, 'LEECH_SEED'), (29, 'GIGA_DRAIN'), (33, 'SUNNY_DAY'), (37, 'BUG_BUZZ'), (41, 'SYNTHESIS'), (45, 'POLLEN_PUFF'),
              (49, 'ENERGY_BALL'), (53, 'AROMATHERAPY'), (57, 'SOLAR_BEAM'), (61, 'QUIVER_DANCE'), (65, 'LEAF_STORM')),
    teachable='''ATTRACT BUG_BITE BUG_BUZZ BULLET_SEED CONFIDE DAZZLING_GLEAM DOUBLE_TEAM ENDURE ENERGY_BALL FACADE FRUSTRATION GIGA_DRAIN
GIGA_IMPACT GRASS_KNOT GRASSY_TERRAIN HELPING_HAND HIDDEN_POWER HYPER_BEAM INFESTATION IRON_DEFENSE LEECH_LIFE LIGHT_SCREEN
MAGICAL_LEAF NATURE_POWER POLLEN_PUFF PROTECT REFLECT REST RETURN ROUND SAFEGUARD SECRET_POWER SEED_BOMB SIGNAL_BEAM
SKITTER_SMACK SLEEP_TALK SNORE SOLAR_BEAM STRUGGLE_BUG SUBSTITUTE SUNNY_DAY SWAGGER SYNTHESIS TERA_BLAST TOXIC U_TURN
WEATHER_BALL WORRY_SEED X_SCISSOR'''.split(),
    homes=(('MAP_SPIRE_ROAD', 56, 57),),
    cry=(('ledyba', 0.95, 0.00, 1.00, 20, 800), ('cherrim', 1.00, 0.18, 0.40, 200, 1500)),   # a chirr, then something like a bell under glass
)
