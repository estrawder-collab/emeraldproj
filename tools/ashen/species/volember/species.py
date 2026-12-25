"""VOLEMBER, the soot vole: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='VOLEMBER', name='Volember', folder='volember', what='the soot vole',
    id=1581, dex=1034,
    hp=55, attack=62, defense=45, speed=80, sp_attack=45, sp_defense=48,
    types=('FIRE', 'NORMAL'), catch_rate=190, exp_yield=67, ev=(('Speed', 1),), item_rare='CHARCOAL',
    female=50, egg_cycles=15, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD',), abilities=('PICKUP', 'FLAME_BODY', 'CHEEK_POUCH'),
    body_color='BROWN', category='Soot', height=4, weight=60,
    description=("It nests under the sleepers of the OLD",
                 "RAIL BRIDGE and keeps one coal alive on",
                 "its tail. The signalmen used to let a",
                 "VOLEMBER sleep by the stove in winter."),
    pokemon_scale=793, pokemon_offset=20, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=1,
    front_frames=((1, 20), (0, 8), (1, 12), (0, 10)),            # the flame on its tail flares twice
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(56, 56), back_y=4, back_anim='BACK_ANIM_V_SHAKE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_FAST', shadow=(-4, 10, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'it is drawn to anything warm: it comes up to you'),
    level_up=((1, 'TACKLE'), (1, 'TAIL_WHIP'), (4, 'EMBER'), (7, 'QUICK_ATTACK'), (10, 'SMOKESCREEN'), (13, 'BITE'),
              (16, 'FLAME_WHEEL'), (20, 'SUPER_FANG'), (24, 'FIRE_FANG'), (28, 'HEADBUTT'), (32, 'WILL_O_WISP'),
              (36, 'FLAME_BURST'), (40, 'HYPER_FANG'), (44, 'FLAMETHROWER'), (48, 'LAST_RESORT'), (52, 'FLARE_BLITZ')),
    teachable='''ATTRACT BODY_SLAM BURNING_JEALOUSY CHARM CONFIDE COVET CRUNCH DIG DOUBLE_EDGE DOUBLE_TEAM EMBER ENDURE FACADE
FIRE_BLAST FIRE_FANG FIRE_SPIN FLAMETHROWER FLAME_CHARGE FLAME_WHEEL FLARE_BLITZ HEADBUTT HEAT_WAVE HELPING_HAND HYPER_FANG
INCINERATE IRON_TAIL LAST_RESORT OVERHEAT PLAY_ROUGH PROTECT QUICK_ATTACK REST ROUND SLEEP_TALK SNORE SUBSTITUTE SUNNY_DAY
SUPER_FANG SWAGGER SWIFT TAKE_DOWN TERA_BLAST THIEF TOXIC U_TURN UPROAR WILD_CHARGE WILL_O_WISP WORK_UP ZEN_HEADBUTT'''.split(),
    home=('MAP_OLD_RAIL_BRIDGE', 12, 13),
    cry=(('rattata', 1.18, 0.00, 1.00, 10, 600), ('cyndaquil', 1.25, 0.14, 0.40, 150, 900)),
)
