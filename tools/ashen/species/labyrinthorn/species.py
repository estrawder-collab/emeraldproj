"""LABYRINTHORN, the hedge-maze boar, MAZEQUILL's evolution: its game data (read by tools/ashen/species/add_species.py).
The third stages (Jan 2027): TOPIARCHIN -> MAZEQUILL (Lv 28) -> LABYRINTHORN (Lv 46)."""
SPECIES = dict(
    const='LABYRINTHORN', name='Labyrinthorn', folder='labyrinthorn', what='the hedge-maze boar (evolves from MAZEQUILL)',
    id=1629, dex=1074, evolves_from=('MAZEQUILL', 46),
    hp=115, attack=112, defense=140, speed=40, sp_attack=48, sp_defense=80,   # 535
    types=('GRASS', 'GROUND'), catch_rate=45, exp_yield=241, ev=(('Defense', 3),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('ROUGH_SKIN', 'BRAMBLE', 'SEED_SOWER'),
    body_color='GREEN', category='Labyrinth', height=19, weight=2900,
    description=("The hedges on its back have grown into",
                 "a maze. Small POKeMON shelter in its",
                 "paths, and it will not lie down until",
                 "the last of them has found its way out."),
    pokemon_scale=256, pokemon_offset=0, trainer_scale=256, trainer_offset=0,
    front_size=(64, 64), front_y=2,
    front_frames=((0, 18), (1, 10), (0, 10), (1, 10), (0, 12)),
    front_anim='ANIM_V_SHAKE_LOW_TWICE', elevation=0,
    back_size=(64, 64), back_y=5, back_anim='BACK_ANIM_V_SHAKE_LOW',
    icon_pal=1, jump='PKMN_JUMP_TYPE_NONE', shadow=(2, 9, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_IGNORE_PLAYER', 'it grazes along the hedgerows and pays you no mind'),
    level_up=((0, 'SPIKY_SHIELD'), (1, 'SPIKY_SHIELD'), (1, 'HORN_LEECH'), (1, 'TACKLE'), (1, 'DEFENSE_CURL'), (1, 'ABSORB'), (1, 'SAND_ATTACK'),
              (10, 'ROLLOUT'), (13, 'PIN_MISSILE'), (16, 'LEECH_SEED'), (19, 'BULLDOZE'), (22, 'NEEDLE_ARM'), (25, 'SPIKES'),
              (28, 'SYNTHESIS'), (31, 'SEED_BOMB'), (36, 'STOMPING_TANTRUM'), (43, 'CURSE'), (48, 'WOOD_HAMMER'), (53, 'HEADLONG_RUSH'),
              (58, 'EARTHQUAKE'), (63, 'GRASSY_TERRAIN'), (68, 'BODY_PRESS')),
    teachable='''ATTRACT BODY_PRESS BODY_SLAM BULLDOZE BULLET_SEED CONFIDE CUT DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER ENDURE
ENERGY_BALL FACADE FRUSTRATION GIGA_DRAIN GIGA_IMPACT GRASSY_GLIDE GRASSY_TERRAIN GRASS_KNOT GYRO_BALL HEAVY_SLAM
HELPING_HAND HIDDEN_POWER HIGH_HORSEPOWER HYPER_BEAM IRON_DEFENSE IRON_HEAD LEAF_STORM MAGICAL_LEAF MUD_SHOT MUD_SLAP
NATURE_POWER PIN_MISSILE POISON_JAB PROTECT REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT ROUND SANDSTORM
SECRET_POWER SEED_BOMB SLEEP_TALK SNORE SOLAR_BEAM SPIKES STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE STRENGTH SUBSTITUTE
SUNNY_DAY SWAGGER SWORDS_DANCE SYNTHESIS TERA_BLAST TOXIC TRAILBLAZE WORRY_SEED ZEN_HEADBUTT'''.split(),
    cry_drive=1.4,
    cry=(('sandslash', 0.78, 0.00, 1.00, 20, 1400), ('chesnaught', 0.80, 0.18, 0.40, 200, 1800, 0.80)),   # a deep grunt, then branches creaking
)
