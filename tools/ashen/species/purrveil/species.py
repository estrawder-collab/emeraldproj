"""PURRVEIL, the camera cat: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='PURRVEIL', name='Purrveil', folder='purrveil', what='the camera cat',
    id=1576, dex=1029, evolves_from=('SHUTTABBY', 30),
    hp=75, attack=80, defense=90, speed=90, sp_attack=75, sp_defense=80,
    types=('STEEL', 'NORMAL'), catch_rate=60, exp_yield=166, ev=(('Defense', 1), ('Speed', 1)), item_rare='ZOOM_LENS',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('KEEN_EYE', 'FRISK', 'DOWNLOAD'),
    body_color='WHITE', category='Lens', height=6, weight=95,
    description=("One eye is a HALCYON lens that never",
                 "blinks. PURRVEIL sit on the SPIRE's",
                 "ledges and watch the street. Nobody is",
                 "sure who looks at the pictures any more."),
    pokemon_scale=521, pokemon_offset=15, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=2,
    front_frames=((0, 8), (1, 30), (0, 10)),                     # the lens glints and the tail lamp comes on
    front_anim='ANIM_FLASH_YELLOW', elevation=0,
    back_size=(48, 64), back_y=4, back_anim='BACK_ANIM_SHAKE_FLASH_YELLOW',
    icon_pal=3, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(1, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'it was built to watch: it turns to follow you'),
    level_up=((1, 'FAKE_OUT'), (1, 'LEER'), (5, 'METAL_CLAW'), (9, 'SWIFT'), (13, 'LOCK_ON'), (17, 'METAL_SOUND'),
              (21, 'FLASH'), (25, 'SLASH'), (29, 'MEAN_LOOK'), (33, 'MAGNET_BOMB'), (37, 'SUCKER_PUNCH'), (41, 'TRI_ATTACK'),
              (45, 'IRON_HEAD'), (49, 'PLAY_ROUGH'), (53, 'FLASH_CANNON'), (57, 'HYPER_VOICE'), (61, 'ZAP_CANNON')),
    teachable='''AERIAL_ACE AGILITY ASSURANCE ATTRACT BITE BODY_SLAM CHARGE_BEAM CHARM CONFIDE COVET CUT DARK_PULSE
DAZZLING_GLEAM DETECT DIG DOUBLE_EDGE DOUBLE_TEAM ECHOED_VOICE EMBARGO ENDURE FACADE FAKE_OUT FAKE_TEARS FALSE_SWIPE FEINT
FLASH FLASH_CANNON FORESIGHT FOUL_PLAY FURY_SWIPES GIGA_IMPACT GYRO_BALL HEADBUTT HELPING_HAND HONE_CLAWS HYPER_BEAM
HYPER_VOICE HYPNOSIS IMPRISON IRON_DEFENSE IRON_HEAD IRON_TAIL KNOCK_OFF LAST_RESORT LEER LIGHT_SCREEN LOCK_ON MAGNET_BOMB
MAGNET_RISE MEAN_LOOK METAL_CLAW METAL_SOUND MIRROR_SHOT NIGHT_SLASH ODOR_SLEUTH PLAY_ROUGH PROTECT PSYCH_UP RAIN_DANCE
REFLECT REST RETALIATE ROAR ROUND SCRATCH SCREECH SHADOW_BALL SHADOW_CLAW SHOCK_WAVE SIGNAL_BEAM SLASH SLEEP_TALK SNARL
SNATCH SNORE SPOTLIGHT STEEL_BEAM SUBSTITUTE SUCKER_PUNCH SUNNY_DAY SWAGGER SWIFT SWITCHEROO TAUNT TERA_BLAST THIEF
THROAT_CHOP THUNDERBOLT THUNDER_WAVE TORMENT TOXIC TRI_ATTACK TRICK UPROAR U_TURN WORK_UP ZAP_CANNON'''.split(),
    home=('MAP_SPIRE_ROAD', 56, 57),
    cry=(('glameow', 0.90, 0.00, 1.00, 20, 700), ('klink', 1.10, 0.44, 0.55, 10, 1500, 0.24)),   # a meow, then the shutter
    cry_drive=2.0,       # it measured quiet beside the stock cries (make_cries.py)
)
