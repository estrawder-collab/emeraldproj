"""FERROCUR, the rail hound: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='FERROCUR', name='Ferrocur', folder='ferrocur', what='the rail hound',
    id=1589, dex=1042, evolves_from=('RIVETPUP', 36),
    hp=80, attack=115, defense=100, speed=95, sp_attack=45, sp_defense=70,
    types=('STEEL', 'DARK'), catch_rate=45, exp_yield=174, ev=(('Attack', 2),), item_rare='METAL_COAT',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('GUARD_DOG', 'STRONG_JAW', 'STEELY_SPIRIT'),
    body_color='GRAY', category='Rail Hound', height=11, weight=1400,
    description=("It was a yard dog once. Rail iron grew",
                 "over it plate by plate, and it still",
                 "walks the lines of OLD CINDERHALL each",
                 "night, waiting for the last shuttle."),
    pokemon_scale=268, pokemon_offset=1, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=2,
    front_frames=((0, 14), (1, 8), (0, 6), (1, 24), (0, 10)),    # its lens blinks once, then flares like a signal lamp
    front_anim='ANIM_BACK_AND_LUNGE', elevation=0,
    back_size=(56, 56), back_y=6, back_anim='BACK_ANIM_JOLT_RIGHT',
    icon_pal=0, jump='PKMN_JUMP_TYPE_FAST', shadow=(4, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_CHASE_PLAYER_SLOW', 'a yard dog: it sees you off its street, at a walk'),
    level_up=((1, 'TACKLE'), (1, 'LEER'), (5, 'HOWL'), (9, 'BITE'), (13, 'METAL_CLAW'), (17, 'SCARY_FACE'), (21, 'PURSUIT'),
              (25, 'SNARL'), (29, 'METAL_SOUND'), (33, 'THUNDER_FANG'), (37, 'SUCKER_PUNCH'), (41, 'IRON_DEFENSE'), (45, 'JAW_LOCK'),
              (49, 'DERAIL'), (53, 'SPIKES'), (57, 'CRUNCH'), (61, 'IRON_HEAD'), (65, 'WILD_CHARGE')),
    teachable='''ASSURANCE ATTRACT BODY_SLAM CONFIDE CRUNCH DARK_PULSE DIG DOUBLE_TEAM ENDURE FACADE FIRE_FANG FLASH_CANNON FOUL_PLAY
FRUSTRATION GIGA_IMPACT HEAVY_SLAM HIDDEN_POWER HOWL HYPER_BEAM ICE_FANG IRON_DEFENSE IRON_HEAD IRON_TAIL KNOCK_OFF LASH_OUT
PAYBACK PROTECT PSYCHIC_FANGS PURSUIT RAIN_DANCE REST RETALIATE RETURN ROAR ROCK_SMASH ROCK_TOMB ROUND SCARY_FACE
SECRET_POWER SLEEP_TALK SNARL SNATCH SNORE SPIKES STOMPING_TANTRUM STRENGTH SUBSTITUTE SUCKER_PUNCH SUNNY_DAY SWAGGER TAUNT
TERA_BLAST THIEF THUNDER_FANG TORMENT TOXIC WILD_CHARGE'''.split(),
    homes=(('MAP_OLD_CINDERHALL', 67, 68), ('MAP_ROUTE116', 67, 68)),   # the Burn ending's list and the Seal ending's (the unused Route 116 entry)
    cry=(('houndoom', 0.85, 0.00, 1.00, 20, 1000), ('klang', 0.80, 0.25, 0.40, 200, 1500, 0.60)),   # a growl with iron in it
)
