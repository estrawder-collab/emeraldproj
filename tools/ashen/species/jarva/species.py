"""JARVA, the jar grub, SCARABLOOM's first form: its game data (read by tools/ashen/species/add_species.py).
The baby forms (Jan 2027): JARVA -> SCARABLOOM (Lv 50)."""
SPECIES = dict(
    const='JARVA', name='Jarva', folder='jarva', what='the jar grub (evolves into SCARABLOOM)',
    id=1633, dex=1078,
    hp=55, attack=45, defense=75, speed=30, sp_attack=70, sp_defense=65,   # 340
    types=('BUG', 'GRASS'), catch_rate=120, exp_yield=68, ev=(('Defense', 1),), item_rare='MIRACLE_SEED',
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('BUG', 'GRASS'), abilities=('SHELL_ARMOR', 'LEAF_GUARD', 'SOLAR_POWER'),
    body_color='BLUE', category='Jar Grub', height=3, weight=60,
    description=("It carries a shard of a broken jar on",
                 "its back and keeps one seedling under",
                 "it. In HOLLOW WOOD it hides the shard",
                 "in the leaf litter to catch the sun."),
    pokemon_scale=460, pokemon_offset=18, trainer_scale=256, trainer_offset=0,
    front_size=(56, 48), front_y=8,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_H_SLIDE_SLOW', elevation=0,
    back_size=(48, 48), back_y=10, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=2, jump='PKMN_JUMP_TYPE_SLOW', shadow=(1, 3, 'SHADOW_SIZE_S'),
    ow_shadow='SHADOW_SIZE_S', tracks='TRACKS_BUG',
    behaviour=('OWE_IGNORE_PLAYER', 'it inches along the leaf litter'),
    level_up=((1, 'ABSORB'), (1, 'HARDEN'), (5, 'STRUGGLE_BUG'), (9, 'SWEET_SCENT'), (13, 'MEGA_DRAIN'), (17, 'GROWTH'),
              (21, 'BUG_BITE'), (25, 'LEECH_SEED'), (29, 'GIGA_DRAIN'), (33, 'SUNNY_DAY'), (37, 'BUG_BUZZ'), (41, 'SYNTHESIS'),
              (45, 'POLLEN_PUFF')),
    teachable='''ATTRACT BUG_BITE BUG_BUZZ BULLET_SEED CONFIDE DOUBLE_TEAM ENDURE ENERGY_BALL FACADE FRUSTRATION GIGA_DRAIN
GRASSY_TERRAIN GRASS_KNOT HELPING_HAND HIDDEN_POWER INFESTATION IRON_DEFENSE LEECH_LIFE LIGHT_SCREEN MAGICAL_LEAF NATURE_POWER
POLLEN_PUFF PROTECT REFLECT REST RETURN ROUND SAFEGUARD SECRET_POWER SEED_BOMB SIGNAL_BEAM SKITTER_SMACK SLEEP_TALK SNORE
SOLAR_BEAM STRUGGLE_BUG SUBSTITUTE SUNNY_DAY SWAGGER SYNTHESIS TERA_BLAST TOXIC WEATHER_BALL WORRY_SEED X_SCISSOR'''.split(),
    home=('MAP_HOLLOW_WOOD', 44, 45),
    cry=(('ledyba', 1.10, 0.00, 1.00, 20, 700), ('cherrim', 1.25, 0.15, 0.30, 150, 1000, 0.30)),   # a small chirr, a glassy tink
)
