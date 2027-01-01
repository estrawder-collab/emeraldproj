"""MAZEQUILL, the hedge-maze hog, TOPIARCHIN's evolution: its game data (read by tools/ashen/species/add_species.py)."""
SPECIES = dict(
    const='MAZEQUILL', name='Mazequill', folder='mazequill', what='the hedge-maze hog (evolves from TOPIARCHIN)',
    id=1600, dex=1053, evolves_from=('TOPIARCHIN', 28),
    hp=90, attack=92, defense=108, speed=38, sp_attack=42, sp_defense=80,   # 450 (the third-stages pass, Jan 2027)
    types=('GRASS', 'GROUND'), catch_rate=90, exp_yield=158, ev=(('Defense', 2),),
    female=50, egg_cycles=20, friendship='STANDARD_FRIENDSHIP', growth='GROWTH_MEDIUM_FAST',
    egg_groups=('FIELD', 'GRASS'), abilities=('ROUGH_SKIN', 'BRAMBLE', 'SEED_SOWER'),
    body_color='GREEN', category='Hedge Maze', height=11, weight=950,
    description=("The burnt hedge on its back grew in",
                 "again, and it clips the paths itself.",
                 "Small creatures that lose their way in",
                 "the maze are walked out, very politely."),
    pokemon_scale=350, pokemon_offset=7, trainer_scale=256, trainer_offset=0,
    front_size=(56, 56), front_y=3,
    front_frames=((0, 16), (1, 14), (0, 16)),                    # the embers left in the hedge flare, the shoots sway
    front_anim='ANIM_SHRINK_GROW_VIBRATE', elevation=0,
    back_size=(56, 56), back_y=6, back_anim='BACK_ANIM_SHRINK_GROW_VIBRATE',
    icon_pal=5, jump='PKMN_JUMP_TYPE_NORMAL', shadow=(1, 8, 'SHADOW_SIZE_L'),
    ow_shadow='SHADOW_SIZE_M', tracks='TRACKS_FOOT',
    behaviour=('OWE_WATCH_PLAYER_NORMAL', 'calm: it looks up from its clipping and goes back to it'),
    level_up=((0, 'HORN_LEECH'), (1, 'HORN_LEECH'), (1, 'TACKLE'), (1, 'DEFENSE_CURL'), (1, 'ABSORB'), (1, 'SAND_ATTACK'),
              (10, 'ROLLOUT'), (13, 'PIN_MISSILE'), (16, 'LEECH_SEED'), (19, 'BULLDOZE'), (22, 'NEEDLE_ARM'), (25, 'SPIKES'),
              (28, 'SYNTHESIS'), (31, 'SEED_BOMB'), (35, 'SPIKY_SHIELD'), (41, 'STOMPING_TANTRUM'), (46, 'CURSE'),
              (51, 'WOOD_HAMMER'), (56, 'EARTHQUAKE'), (61, 'GRASSY_TERRAIN'), (66, 'BODY_PRESS')),
    teachable='''ATTRACT BODY_PRESS BODY_SLAM BULLDOZE BULLET_SEED CONFIDE CUT DIG DOUBLE_TEAM EARTHQUAKE EARTH_POWER ENDURE
ENERGY_BALL FACADE FRUSTRATION GIGA_DRAIN GIGA_IMPACT GRASSY_GLIDE GRASSY_TERRAIN GRASS_KNOT GYRO_BALL HEAVY_SLAM
HELPING_HAND HIDDEN_POWER HIGH_HORSEPOWER HYPER_BEAM IRON_DEFENSE LEAF_STORM MAGICAL_LEAF MUD_SHOT MUD_SLAP
NATURE_POWER PIN_MISSILE POISON_JAB PROTECT REST RETURN ROCK_SLIDE ROCK_SMASH ROCK_TOMB ROLLOUT ROUND SANDSTORM
SECRET_POWER SEED_BOMB SLEEP_TALK SNORE SOLAR_BEAM SPIKES STEALTH_ROCK STOMPING_TANTRUM STONE_EDGE STRENGTH
SUBSTITUTE SUNNY_DAY SWAGGER SWORDS_DANCE SYNTHESIS TERA_BLAST TOXIC TRAILBLAZE WORRY_SEED ZEN_HEADBUTT'''.split(),
    cry=(('sandslash', 0.92, 0.00, 1.00, 20, 1000), ('whimsicott', 0.78, 0.20, 0.36, 200, 1800, 0.80)),   # a low grunt, then leaves
)
