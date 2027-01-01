"""MARMOLDER, the stoker marmot, VOLEMBER's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='MARMOLDER', name='Marmolder', folder='marmolder', what='the stoker marmot (evolves from VOLEMBER)',
    id=1598, dex=1051, evolves_from=('VOLEMBER', 22),
    hp=85, attack=88, defense=70, speed=92, sp_attack=55, sp_defense=60,   # 450 (the third-stages pass, Jan 2027)
    types=('FIRE', 'NORMAL'), catch_rate=90, exp_yield=158, ev=(('Speed', 2),),
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('WHITE_SMOKE', 'FLAME_BODY', 'GUTS'),
    body_color='BROWN', category='Stoker', height=10, weight=380,
    description=("It banks a coal in its tail the way the",
                 "rail stokers banked a firebox, and the",
                 "coal has not gone out since the ASHFALL.",
                 "It folds its arms at anyone it doubts."),
    pokemon_scale=380, pokemon_offset=9, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=1,
    front_frames=((1, 20), (0, 10), (1, 14), (0, 10)),           # the coal's flame licks up twice
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(56, 64), back_y=4, back_anim='BACK_ANIM_V_SHAKE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(-3, 10, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it stands its ground, arms folded, and looks you over'),
    level_up=((0, 'FIRE_PUNCH'), (1, 'FIRE_PUNCH'), (1, 'TACKLE'), (1, 'TAIL_WHIP'), (1, 'EMBER'), (1, 'QUICK_ATTACK'),
              (10, 'SMOKESCREEN'), (13, 'BITE'), (16, 'FLAME_WHEEL'), (20, 'SUPER_FANG'), (24, 'FIRE_FANG'), (30, 'HEADBUTT'),
              (35, 'WILL_O_WISP'), (40, 'BULK_UP'), (45, 'HYPER_FANG'), (50, 'FLAMETHROWER'), (55, 'BODY_SLAM'),
              (60, 'FLARE_BLITZ'), (65, 'LAST_RESORT')),
    teachable='''ATTRACT BODY_SLAM BRICK_BREAK BULK_UP BURNING_JEALOUSY CHARM CONFIDE COVET CRUNCH DIG DOUBLE_EDGE DOUBLE_TEAM
EARTHQUAKE EMBER ENDURE FACADE FIRE_BLAST FIRE_FANG FIRE_PUNCH FIRE_SPIN FLAMETHROWER FLAME_CHARGE FLAME_WHEEL
FLARE_BLITZ GIGA_IMPACT HEADBUTT HEAT_WAVE HELPING_HAND HYPER_BEAM HYPER_FANG INCINERATE IRON_TAIL LAST_RESORT
OVERHEAT PLAY_ROUGH PROTECT QUICK_ATTACK REST ROCK_SLIDE ROCK_SMASH ROUND SLEEP_TALK SNORE STRENGTH SUBSTITUTE
SUNNY_DAY SUPER_FANG SWAGGER SWIFT TAKE_DOWN TERA_BLAST THIEF THUNDER_PUNCH TOXIC UPROAR U_TURN WILD_CHARGE
WILL_O_WISP WORK_UP ZEN_HEADBUTT'''.split(),
    cry=(('raticate', 0.95, 0.00, 1.00, 10, 800), ('quilava', 0.95, 0.16, 0.42, 150, 1200, 0.70)),   # a gruff bark over a rush of fire
)
