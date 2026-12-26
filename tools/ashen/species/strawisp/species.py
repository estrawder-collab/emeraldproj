"""STRAWISP, the chaff fox: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='STRAWISP', name='Strawisp', folder='strawisp', what='the chaff fox',
    id=1578, dex=1031,
    hp=48, attack=45, defense=42, speed=84, sp_attack=78, sp_defense=58,
    types=('GRASS', 'FIRE'), catch_rate=120, exp_yield=71, ev=(('Speed', 1),), item_rare='MIRACLE_SEED',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('CHLOROPHYLL', 'FLASH_FIRE', 'MAGICIAN'),
    body_color='YELLOW', category='Chaff', height=6, weight=42,
    description=("Farmers on WITHERED WALK swear nobody",
                 "tied it: the last straw of the harvest",
                 "got up and walked off. Its tail has",
                 "smouldered ever since the ASHFALL."),
    pokemon_scale=529, pokemon_offset=15, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=3,
    front_frames=((1, 24), (0, 10), (1, 14), (0, 10)),           # the tail's embers flare twice
    front_anim='ANIM_H_JUMPS', elevation=0,
    back_size=(56, 64), back_y=4, back_anim='BACK_ANIM_H_SLIDE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_FAST', shadow=(1, 8, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'a fox: it keeps an eye on you from the stubble'),
    level_up=((1, 'EMBER'), (1, 'TAIL_WHIP'), (5, 'ABSORB'), (9, 'QUICK_ATTACK'), (13, 'INCINERATE'), (17, 'MEGA_DRAIN'),
              (21, 'WILL_O_WISP'), (25, 'STUBBLE_BURN'), (29, 'LEECH_SEED'), (33, 'GIGA_DRAIN'), (37, 'NASTY_PLOT'),
              (41, 'FLAMETHROWER'), (45, 'ENERGY_BALL'), (49, 'SUNNY_DAY'), (53, 'BURN_UP'), (57, 'SOLAR_BEAM')),
    teachable='''AGILITY ATTRACT BABY_DOLL_EYES BATON_PASS BULLET_SEED BURNING_JEALOUSY CHARM CONFIDE COVET DIG DOUBLE_TEAM
EMBER ENCORE ENDURE ENERGY_BALL FACADE FIRE_BLAST FIRE_SPIN FLAMETHROWER FLAME_CHARGE FOUL_PLAY GIGA_DRAIN GRASS_KNOT
GRASSY_GLIDE GRASSY_TERRAIN HEAT_WAVE HEX HYPER_BEAM HYPNOSIS INCINERATE LEAF_STORM LEECH_SEED MAGICAL_LEAF MYSTICAL_FIRE
NASTY_PLOT OVERHEAT PROTECT QUICK_ATTACK REST ROUND SAFEGUARD SEED_BOMB SLEEP_TALK SNORE SOLAR_BEAM SUBSTITUTE SUNNY_DAY
SWAGGER SWIFT SYNTHESIS TAIL_SLAP TAKE_DOWN TERA_BLAST TOXIC TRAILBLAZE U_TURN WEATHER_BALL WILL_O_WISP WORRY_SEED'''.split(),
    home=('MAP_WITHERED_WALK', 20, 21),
    cry=(('nickit', 1.08, 0.00, 1.00, 20, 900), ('cottonee', 0.85, 0.18, 0.35, 300, 1500)),
)
