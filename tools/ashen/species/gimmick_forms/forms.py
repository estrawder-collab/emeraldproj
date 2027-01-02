"""The battle forms of the Cinderhall species (Dec 2026): four Mega Evolutions and four Gigantamax forms.
Read by tools/ashen/species/gimmick_forms/gen.py (art + every source edit) and by add_species.py (which keeps the base
species' form-table lines when it rewrites their data blocks). Ids are appended after WEIRGEON (1611) and never move.
Drafts: src/<base>_front.png / src/<base>_back.png (Retro Diffusion, 30 Dec 2026, approved by the owner).
A Mega form: +100 base stats, one ability, its stone (`stone` = item constant, `stone_id`, `stone_icon` = the vanilla
stone whose icon it borrows). A Gigantamax form keeps the base stats and abilities; `gmax` = its G-Max move (copied from
the vanilla G-Max move `like`, renamed), used for every move of `gmax_type`."""
FORMS = [
    dict(base='LAMENTALON', kind='mega', id=1612, folder='lamentalon/mega',
         stats=(80, 70, 82, 120, 155, 108),            # HP, Atk, Def, Speed, SpAtk, SpDef  (base 515 -> 615)
         ability='ASHFALL_VEIL', height=15, weight=250,
         stone='LAMENTALONITE', stone_name='Lamentalonite', stone_id=902, stone_icon='Gengarite',
         description=("Mega Evolution lights its lantern blue.",
                      "Its veil spreads out like a shroud, and",
                      "every mourner in the hall hears all the",
                      "bells of the OLD QUARTER toll at once.")),
    dict(base='CHARBROCK', kind='mega', id=1613, folder='charbrock/mega',
         stats=(105, 145, 140, 60, 65, 105),           # 520 -> 620
         ability='DROUGHT', height=14, weight=1500,
         stone='CHARBROCKITE', stone_name='Charbrockite', stone_id=903, stone_icon='CharizarditeX',
         description=("A bonfire of whole logs burns on its back.",
                      "The heat it gives off dries the sky over",
                      "HOLLOW WOOD, and the ash around it keeps",
                      "glowing for days after it moves on.")),
    dict(base='TREADNOUGHT', kind='mega', id=1614, folder='treadnought/mega',
         stats=(85, 135, 165, 90, 40, 90),             # 505 -> 605
         ability='FILTER', height=22, weight=4600,
         stone='TREADNOUGHTITE', stone_name='Treadnoughtite', stone_id=904, stone_icon='Steelixite',
         description=("Its armour doubles into a siege hull. It",
                      "drives its plow through the slag walls of",
                      "the OLD HIGHWAY and never slows, smoke",
                      "pouring from both of its stacks.")),
    dict(base='PHAROPOD', kind='mega', id=1615, folder='pharopod/mega',
         stats=(100, 55, 145, 35, 150, 130),           # 515 -> 615
         ability='DRIZZLE', height=24, weight=2100,
         stone='PHAROPODITE', stone_name='Pharopodite', stone_id=905, stone_icon='Ampharosite',
         description=("Its shell grows into a lighthouse tower.",
                      "The lamp at the top calls down a storm,",
                      "and its foghorn carries from SALTGATE",
                      "all the way up the FLOODGATE ROAD.")),
    dict(base='HEARTHULK', kind='gmax', id=1616, folder='hearthulk/gmax', height=300, weight=0,
         gmax='ASHFALL', gmax_name='G-Max Ashfall', gmax_type='ROCK', like='CENTIFERNO',
         gmax_desc=("G-Max Hearthulk attack.", "Traps foes in searing heat."),
         description=("Gigantamax energy turns it into a cooling",
                      "tower. The ash it pours out falls on the",
                      "whole bay, the way it fell on the night",
                      "of the ASHFALL.")),
    dict(base='KLAXOWL', kind='gmax', id=1617, folder='klaxowl/gmax', height=240, weight=0,
         gmax='SIREN', gmax_name='G-Max Siren', gmax_type='PSYCHIC', like='SMITE',
         gmax_desc=("G-Max Klaxowl attack.", "Confuses opponents."),
         description=("Its body becomes a tower of sirens. Its",
                      "wail carries over the whole of the north,",
                      "and those who hear it can no longer tell",
                      "which way to run.")),
    dict(base='OHMERON', kind='gmax', id=1618, folder='ohmeron/gmax', height=280, weight=0,
         gmax='LIVE_WIRE', gmax_name='G-Max Live Wire', gmax_type='ELECTRIC', like='VOLT_CRASH',
         gmax_desc=("G-Max Ohmeron attack.", "Paralyzes opponents."),
         description=("It stands on legs as tall as a pylon,",
                      "its wings strung with live cable. Sparks",
                      "rain down from the wires each time it",
                      "turns its head.")),
    dict(base='WEIRGEON', kind='gmax', id=1619, folder='weirgeon/gmax', height=260, weight=0,
         gmax='FLOODGATE', gmax_name='G-Max Floodgate', gmax_type='WATER', like='FOAM_BURST', shiny_keep_light=62,
         gmax_desc=("G-Max Weirgeon attack.", "Harshly lowers foes' Speed."),
         description=("Its back becomes a dam with its gates",
                      "thrown open. The flood it lets out can",
                      "wash a road away and slows anything",
                      "that tries to wade through it.")),
]


def form_const(f):
    return 'SPECIES_%s_%s' % (f['base'], 'MEGA' if f['kind'] == 'mega' else 'GMAX')


def of_base(base_const):
    """the forms of one base species (for add_species.py)"""
    return [f for f in FORMS if f['base'] == base_const]
