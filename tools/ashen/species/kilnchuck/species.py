"""KILNCHUCK, the kiln groundhog, MARMOLDER's evolution: its game data (read by tools/ashen/species/add_species.py).
The third stages (Jan 2027): VOLEMBER -> MARMOLDER (Lv 22) -> KILNCHUCK (Lv 40)."""
SPECIES = dict(
    const='KILNCHUCK', name='Kilnchuck', folder='kilnchuck', what='the kiln groundhog (evolves from MARMOLDER)',
    id=1627, dex=1072, evolves_from=('MARMOLDER', 40),
    hp=110, attack=118, defense=85, speed=105, sp_attack=55, sp_defense=62,   # 535
    types=('FIRE', 'NORMAL'), catch_rate=45, exp_yield=241, ev=(('HP', 1), ('Attack', 2)),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('WHITE_SMOKE', 'FLAME_BODY', 'GUTS'),
    body_color='BROWN', category='Brick Kiln', height=15, weight=1650,
    description=("The kiln on its back never goes out.",
                 "Families in THE KILN bake their bread",
                 "in it, and it sleeps by the ovens all",
                 "winter as the town's warmest stove."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=2,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(56, 64), back_y=7, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(2, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'it lumbers after you, puffing smoke'),
    level_up=((0, 'FIRE_LASH'), (1, 'FIRE_LASH'), (1, 'FIRE_PUNCH'), (1, 'TACKLE'), (1, 'TAIL_WHIP'), (1, 'EMBER'), (1, 'QUICK_ATTACK'),
              (10, 'SMOKESCREEN'), (13, 'BITE'), (16, 'FLAME_WHEEL'), (20, 'SUPER_FANG'), (24, 'FIRE_FANG'), (30, 'HEADBUTT'),
              (35, 'WILL_O_WISP'), (42, 'BULK_UP'), (47, 'HYPER_FANG'), (52, 'FLAMETHROWER'), (57, 'BODY_SLAM'), (62, 'FLARE_BLITZ'),
              (67, 'LAST_RESORT')),
    teachable='''ATTRACT BODY_SLAM BRICK_BREAK BULK_UP BURNING_JEALOUSY CHARM CONFIDE COVET CRUNCH DIG DOUBLE_EDGE DOUBLE_TEAM
EARTHQUAKE EMBER ENDURE FACADE FIRE_BLAST FIRE_FANG FIRE_PUNCH FIRE_SPIN FLAMETHROWER FLAME_CHARGE FLAME_WHEEL FLARE_BLITZ
GIGA_IMPACT HEADBUTT HEAT_CRASH HEAT_WAVE HELPING_HAND HYPER_BEAM HYPER_FANG INCINERATE IRON_TAIL LAST_RESORT OVERHEAT
PLAY_ROUGH PROTECT QUICK_ATTACK REST ROCK_SLIDE ROCK_SMASH ROUND SLEEP_TALK SNORE STRENGTH SUBSTITUTE SUNNY_DAY
SUPER_FANG SWAGGER SWIFT TAKE_DOWN TERA_BLAST THIEF THUNDER_PUNCH TOXIC UPROAR U_TURN WILD_CHARGE WILL_O_WISP WORK_UP
ZEN_HEADBUTT'''.split(),
    cry=(('ursaring', 0.90, 0.00, 1.00, 10, 1200), ('torkoal', 0.85, 0.20, 0.45, 200, 1600, 0.70)),   # a deep grunt over a roar of fire
)
