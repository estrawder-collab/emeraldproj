"""SHUTTABBY, the shutter kitten, PURRVEIL's first form: its game data (read by tools/ashen/species/add_species.py).
The baby forms (Jan 2027): SHUTTABBY -> PURRVEIL (Lv 30)."""
SPECIES = dict(
    const='SHUTTABBY', name='Shuttabby', folder='shuttabby', what='the shutter kitten (evolves into PURRVEIL)',
    id=1631, dex=1076,
    hp=45, attack=52, defense=55, speed=65, sp_attack=45, sp_defense=48,   # 310
    types=('STEEL', 'NORMAL'), catch_rate=190, exp_yield=62, ev=(('Speed', 1),), item_rare='WIDE_LENS',
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'MINERAL'), abilities=('KEEN_EYE', 'FRISK', 'DOWNLOAD'),
    body_color='WHITE', category='Shutter', height=3, weight=42,
    description=("Its eyes click like camera shutters",
                 "when it stares. It naps in the sun on",
                 "SALTGATE's quay and watches every boat",
                 "that comes in, one click at a time."),
    pokemon_scale=460, pokemon_offset=18, trainer_scale=256, trainer_offset=0,
    front_size=(56, 64), front_y=2,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_JUMPS_SMALL', elevation=0,
    back_size=(56, 56), back_y=6, back_anim='BACK_ANIM_V_SHAKE',
    icon_pal=0, jump='PKMN_JUMP_TYPE_FAST', shadow=(1, 3, 'SHADOW_SIZE_S'),
    ow_shadow='SHADOW_SIZE_S', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it potters about the quay'),
    level_up=((1, 'SCRATCH'), (1, 'LEER'), (4, 'FAKE_OUT'), (7, 'METAL_CLAW'), (10, 'SWIFT'), (13, 'LOCK_ON'), (17, 'FLASH'),
              (21, 'FURY_SWIPES'), (25, 'SLASH'), (29, 'MEAN_LOOK'), (33, 'MAGNET_BOMB'), (37, 'PLAY_ROUGH')),
    teachable='''AERIAL_ACE AGILITY ASSURANCE ATTRACT BITE BODY_SLAM CHARM CONFIDE COVET CUT DAZZLING_GLEAM DETECT DIG DOUBLE_TEAM
ECHOED_VOICE ENDURE FACADE FAKE_OUT FAKE_TEARS FALSE_SWIPE FLASH FLASH_CANNON FORESIGHT FURY_SWIPES GYRO_BALL HEADBUTT
HELPING_HAND HONE_CLAWS HYPER_VOICE IRON_DEFENSE IRON_TAIL KNOCK_OFF LAST_RESORT LEER LIGHT_SCREEN LOCK_ON MAGNET_BOMB
MAGNET_RISE MEAN_LOOK METAL_CLAW METAL_SOUND MIRROR_SHOT PLAY_ROUGH PROTECT PSYCH_UP RAIN_DANCE REFLECT REST ROUND
SCRATCH SCREECH SHADOW_CLAW SHOCK_WAVE SLASH SLEEP_TALK SNORE SUBSTITUTE SUNNY_DAY SWAGGER SWIFT TAUNT TERA_BLAST THIEF
THUNDER_WAVE TOXIC UPROAR U_TURN WORK_UP'''.split(),
    home=('MAP_SALTGATE_DOCKS', 5, 6),
    cry_drive=1.5,
    cry=(('glameow', 1.20, 0.00, 1.00, 20, 600), ('klink', 1.30, 0.30, 0.45, 10, 1000, 0.20)),   # a mew, then a tiny shutter click
)
