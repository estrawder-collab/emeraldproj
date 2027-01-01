"""STUBBLAZE, the stubble-fire fox, STRAWISP's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='STUBBLAZE', name='Stubblaze', folder='stubblaze', what='the stubble-fire fox (evolves from STRAWISP)',
    id=1599, dex=1052, evolves_from=('STRAWISP', 26),
    hp=65, attack=55, defense=58, speed=102, sp_attack=105, sp_defense=65,   # 450 (the third-stages pass, Jan 2027)
    types=('GRASS', 'FIRE'), catch_rate=90, exp_yield=158, ev=(('SpAttack', 2),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('CHLOROPHYLL', 'FLASH_FIRE', 'MAGICIAN'),
    body_color='YELLOW', category='Stubble Fire', height=13, weight=210,
    description=("Farmers once burned the stubble after",
                 "harvest. Nobody does now, so at dusk it",
                 "walks the dead fields itself, and the",
                 "fire follows its tail and never spreads."),
    pokemon_scale=270, pokemon_offset=2, trainer_scale=256, trainer_offset=0,
    front_size=(48, 64), front_y=1,
    front_frames=((1, 24), (0, 10), (1, 14), (0, 10)),           # the torch and the ruff's embers flare twice
    front_anim='ANIM_H_JUMPS', elevation=0,
    back_size=(48, 64), back_y=3, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_FAST', shadow=(2, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it watches you across the field and does not come closer'),
    level_up=((0, 'MYSTICAL_FIRE'), (1, 'MYSTICAL_FIRE'), (1, 'EMBER'), (1, 'TAIL_WHIP'), (1, 'ABSORB'), (1, 'QUICK_ATTACK'),
              (13, 'INCINERATE'), (17, 'MEGA_DRAIN'), (21, 'WILL_O_WISP'), (25, 'STUBBLE_BURN'), (29, 'LEECH_SEED'),
              (33, 'GIGA_DRAIN'), (39, 'NASTY_PLOT'), (44, 'FLAMETHROWER'), (49, 'ENERGY_BALL'), (54, 'SUNNY_DAY'),
              (59, 'BURN_UP'), (64, 'SOLAR_BEAM'), (69, 'LEAF_STORM')),
    teachable='''AGILITY ATTRACT BABY_DOLL_EYES BATON_PASS BULLET_SEED BURNING_JEALOUSY CALM_MIND CHARM CONFIDE COVET DARK_PULSE DIG
DOUBLE_TEAM EMBER ENCORE ENDURE ENERGY_BALL FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_CHARGE FOUL_PLAY
GIGA_DRAIN GIGA_IMPACT GRASSY_GLIDE GRASSY_TERRAIN GRASS_KNOT HEAT_WAVE HEX HYPER_BEAM HYPNOSIS INCINERATE LEAF_STORM
LEECH_SEED MAGICAL_LEAF MYSTICAL_FIRE NASTY_PLOT OVERHEAT PROTECT QUICK_ATTACK REST ROUND SAFEGUARD SEED_BOMB
SHADOW_BALL SLEEP_TALK SNORE SOLAR_BEAM SUBSTITUTE SUNNY_DAY SWAGGER SWIFT SYNTHESIS TAIL_SLAP TAKE_DOWN TERA_BLAST
TOXIC TRAILBLAZE U_TURN WEATHER_BALL WILL_O_WISP WORRY_SEED'''.split(),
    cry=(('thievul', 0.98, 0.00, 1.00, 20, 1100), ('whimsicott', 0.80, 0.20, 0.32, 300, 1800, 0.70)),   # a longer yip, dry straw under it
)
