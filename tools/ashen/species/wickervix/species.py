"""WICKERVIX, the harvest-fire fox, STUBBLAZE's evolution: its game data (read by tools/ashen/species/add_species.py).
The third stages (Jan 2027): STRAWISP -> STUBBLAZE (Lv 26) -> WICKERVIX (Lv 44)."""
SPECIES = dict(
    const='WICKERVIX', name='Wickervix', folder='wickervix', what='the harvest-fire fox (evolves from STUBBLAZE)',
    id=1628, dex=1073, evolves_from=('STUBBLAZE', 44),
    hp=78, attack=60, defense=72, speed=118, sp_attack=130, sp_defense=77,   # 535
    types=('GRASS', 'FIRE'), catch_rate=45, exp_yield=241, ev=(('SpAttack', 3),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('CHLOROPHYLL', 'FLASH_FIRE', 'MAGICIAN'),
    body_color='YELLOW', category='Harvest Fire', height=14, weight=380,
    description=("Its body is woven like a harvest doll,",
                 "and its three tails burn without ever",
                 "burning down. Farmers on the WITHERED",
                 "WALK say a field it runs through grows."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=1,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_H_JUMPS', elevation=0,
    back_size=(48, 64), back_y=5, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=1, jump='PKMN_JUMP_TYPE_FAST', shadow=(2, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'it darts away through the stubble'),
    level_up=((0, 'FIERY_DANCE'), (1, 'FIERY_DANCE'), (1, 'MYSTICAL_FIRE'), (1, 'EMBER'), (1, 'TAIL_WHIP'), (1, 'ABSORB'), (1, 'QUICK_ATTACK'),
              (13, 'INCINERATE'), (17, 'MEGA_DRAIN'), (21, 'WILL_O_WISP'), (25, 'STUBBLE_BURN'), (29, 'LEECH_SEED'), (33, 'GIGA_DRAIN'),
              (39, 'NASTY_PLOT'), (46, 'FLAMETHROWER'), (51, 'ENERGY_BALL'), (56, 'SUNNY_DAY'), (61, 'BURN_UP'), (66, 'SOLAR_BEAM'),
              (71, 'LEAF_STORM')),
    teachable='''AGILITY ATTRACT BABY_DOLL_EYES BATON_PASS BULLET_SEED BURNING_JEALOUSY CALM_MIND CHARM CONFIDE COVET DARK_PULSE DIG
DOUBLE_TEAM EMBER ENCORE ENDURE ENERGY_BALL FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_CHARGE FOUL_PLAY GIGA_DRAIN
GIGA_IMPACT GRASSY_GLIDE GRASSY_TERRAIN GRASS_KNOT HEAT_WAVE HEX HYPER_BEAM HYPNOSIS INCINERATE LEAF_STORM LEECH_SEED
MAGICAL_LEAF MYSTICAL_FIRE NASTY_PLOT OVERHEAT PROTECT QUICK_ATTACK REST ROUND SAFEGUARD SEED_BOMB SHADOW_BALL
SLEEP_TALK SNORE SOLAR_BEAM SUBSTITUTE SUNNY_DAY SWAGGER SWIFT SYNTHESIS TAIL_SLAP TAKE_DOWN TERA_BLAST TOXIC
TRAILBLAZE U_TURN WEATHER_BALL WILL_O_WISP WORRY_SEED'''.split(),
    cry=(('ninetales', 0.92, 0.00, 1.00, 20, 1400), ('whimsicott', 0.78, 0.22, 0.32, 300, 2000, 0.70)),   # a long call, dry straw rustling under it
)
