"""NOCTALLY, the chalk bat: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='NOCTALLY', name='Noctally', folder='noctally', what='the chalk bat',
    id=1584, dex=1037,
    hp=58, attack=78, defense=58, speed=98, sp_attack=55, sp_defense=58,
    types=('GHOST', 'ROCK'), catch_rate=90, exp_yield=81, ev=(('Speed', 1),), item_rare='RARE_BONE',      # MOURNAVEN next door is Ghost / Flying
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FLYING', 'MINERAL'), abilities=('LEVITATE', 'NONE', 'INFILTRATOR'),
    body_color='BLACK', category='Tally', height=7, weight=31,
    description=("It keeps the count of the dead in chalk,",
                 "one stroke each, on the CATACOMBS' walls.",
                 "The tally under the OLD QUARTER stops at",
                 "four hundred and twelve."),
    pokemon_scale=374, pokemon_offset=13, trainer_scale=256, trainer_offset=0,
    front_size=(64, 48), front_y=8,
    front_frames=((0, 14), (1, 30), (0, 10)),                    # a fresh stroke on each wing; its eyes light up
    front_anim='ANIM_V_SLIDE_WOBBLE', elevation=6,
    back_size=(64, 48), back_y=11, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=0, jump='PKMN_JUMP_TYPE_NONE', shadow=(0, 9, 'SHADOW_SIZE_M'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_NONE',
    behaviour=('OWE_FLEE_PLAYER_NORMAL', 'it flits off down the gallery when it is seen'),
    level_up=((1, 'ASTONISH'), (1, 'SUPERSONIC'), (5, 'ROCK_THROW'), (9, 'CONFUSE_RAY'), (13, 'SHADOW_SNEAK'), (17, 'ROCK_TOMB'),
              (21, 'MEAN_LOOK'), (25, 'HEX'), (29, 'ANCIENT_POWER'), (33, 'ROCK_SLIDE'), (37, 'SHADOW_CLAW'), (41, 'CURSE'),
              (45, 'POWER_GEM'), (49, 'PHANTOM_FORCE'), (53, 'STONE_EDGE'), (57, 'DESTINY_BOND'), (61, 'HEAD_SMASH')),
    teachable='''ACROBATICS AERIAL_ACE AIR_CUTTER ANCIENT_POWER ATTRACT CALM_MIND CONFIDE CURSE DARK_PULSE DOUBLE_TEAM DREAM_EATER
ENDURE FACADE FLASH FRUSTRATION GIGA_IMPACT HEX HIDDEN_POWER HYPER_BEAM METEOR_BEAM NIGHT_SHADE OMINOUS_WIND PAIN_SPLIT
PHANTOM_FORCE POLTERGEIST POWER_GEM PROTECT PSYCH_UP REST RETURN ROCK_POLISH ROCK_SLIDE ROCK_TOMB ROUND SANDSTORM SECRET_POWER
SHADOW_BALL SHADOW_CLAW SLEEP_TALK SMACK_DOWN SNATCH SNORE SPITE STEALTH_ROCK STONE_EDGE SUBSTITUTE SWAGGER TAUNT TERA_BLAST
THIEF TORMENT TOXIC TRICK U_TURN WILL_O_WISP'''.split(),
    homes=(('MAP_CATACOMBS_B1F', 45, 46), ('MAP_CATACOMBS_B2F', 45, 46)),          # both floors
    cry=(('woobat', 1.12, 0.00, 1.00, 20, 800), ('duskull', 1.20, 0.14, 0.35, 200, 1500)),
)
