"""RIVETPUP, the rail pup, FERROCUR's first form: its game data (read by tools/ashen/species/add_species.py).
The baby forms (Jan 2027): RIVETPUP -> FERROCUR (Lv 36)."""
SPECIES = dict(
    const='RIVETPUP', name='Rivetpup', folder='rivetpup', what='the rail pup (evolves into FERROCUR)',
    id=1630, dex=1075,
    hp=55, attack=75, defense=62, speed=68, sp_attack=32, sp_defense=48,   # 340
    types=('STEEL', 'DARK'), catch_rate=150, exp_yield=68, ev=(('Attack', 1),), item_rare='METAL_COAT',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('GUARD_DOG', 'STRONG_JAW', 'STEELY_SPIRIT'),
    body_color='GRAY', category='Yard Pup', height=5, weight=260,
    description=("It chews loose rivets off the old rail",
                 "bridge and grows a plate for each one.",
                 "It follows anyone who walks the line",
                 "at night, as if waiting for a train."),
    pokemon_scale=400, pokemon_offset=14, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=2,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(48, 56), back_y=6, back_anim='BACK_ANIM_V_SHAKE',
    icon_pal=0, jump='PKMN_JUMP_TYPE_FAST', shadow=(1, 4, 'SHADOW_SIZE_S'),
    ow_shadow='SHADOW_SIZE_S', tracks='TRACKS_FOOT',
    behaviour=('OWE_APPROACH_PLAYER_SLOW', 'it trots over, wagging'),
    level_up=((1, 'TACKLE'), (1, 'LEER'), (5, 'HOWL'), (9, 'BITE'), (13, 'METAL_CLAW'), (17, 'SCARY_FACE'), (21, 'PURSUIT'),
              (25, 'SNARL'), (29, 'METAL_SOUND'), (33, 'THUNDER_FANG'), (37, 'SUCKER_PUNCH'), (41, 'IRON_DEFENSE'), (45, 'CRUNCH')),
    teachable='''ASSURANCE ATTRACT BODY_SLAM CONFIDE CRUNCH DARK_PULSE DIG DOUBLE_TEAM ENDURE FACADE FIRE_FANG FLASH_CANNON FOUL_PLAY
FRUSTRATION HEAVY_SLAM HIDDEN_POWER HOWL ICE_FANG IRON_DEFENSE IRON_HEAD IRON_TAIL KNOCK_OFF LASH_OUT PAYBACK PROTECT
PSYCHIC_FANGS PURSUIT RAIN_DANCE REST RETALIATE RETURN ROAR ROCK_SMASH ROCK_TOMB ROUND SCARY_FACE SECRET_POWER SLEEP_TALK
SNARL SNATCH SNORE SPIKES STOMPING_TANTRUM STRENGTH SUBSTITUTE SUCKER_PUNCH SUNNY_DAY SWAGGER TAUNT TERA_BLAST THIEF
THUNDER_FANG TORMENT TOXIC WILD_CHARGE'''.split(),
    home=('MAP_OLD_RAIL_BRIDGE', 12, 13),
    cry=(('rockruff', 1.10, 0.00, 1.00, 10, 700), ('klang', 1.25, 0.18, 0.30, 100, 900, 0.40)),   # a yap with a tinny clink
)
