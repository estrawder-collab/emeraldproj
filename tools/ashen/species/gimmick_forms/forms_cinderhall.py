"""Ashen Requiem: the battle forms of the Cinderhall regional forms (Jan 2027): two Megas, four Gigantamax forms.
Read by gen.py with --forms=forms_cinderhall.py. Art is written by cinderhall_forms/gen_art.py (so `art_done`).
Numbers: the owner's "species data drafts 3". MELTDOWN CORE / VIGIL PYRE are not written yet: the Megas use
HEAVY METAL / FLASH FIRE for now. A Mega here is triggered by an item the form already holds in the story, not a stone:
Cinderhall Weezing by a MOLTEN CORE SHARD (as the spec says), Cinderhall Marowak by its THICK CLUB.
`base` = the regional form's constant without SPECIES_; `idtable` = the shared form-table name (the vanilla base's)."""
FORMS = [
    dict(base='WEEZING_CINDERHALL', kind='mega', id=1645, folder='weezing/cinderhall_mega', idtable='Weezing',
         gfx='weezing/cinderhall', stats=(70, 85, 150, 55, 140, 100), ability='MELTDOWN_CORE', height=24, weight=980,
         trigger='MOLTEN_CORE_SHARD', art_done=True,
         description=("Three reactor spheres fuse into a",
                      "cracked containment tower. Its core",
                      "runs so hot the ground under it melts",
                      "into glowing slag.")),
    dict(base='MAROWAK_CINDERHALL', kind='mega', id=1646, folder='marowak/cinderhall_mega', idtable='Marowak',
         gfx='marowak/cinderhall', stats=(65, 125, 135, 85, 50, 85), ability='VIGIL_PYRE', height=13, weight=460,
         trigger='THICK_CLUB', art_done=True,
         description=("Its mask splits into a horned vigil",
                      "helm, and two spirit wisps circle its",
                      "blazing club. It guides the lost",
                      "through OLD CINDERHALL at night.")),
    dict(base='TANGROWTH_CINDERHALL', kind='gmax', id=1647, folder='tangrowth/cinderhall_gmax', idtable='Tangrowth',
         gfx='tangrowth/cinderhall', height=240, weight=0, art_done=True,
         gmax='BARBWIRE', gmax_name='G-Max Barbwire', gmax_type='GRASS', like='VINE_LASH',
         gmax_desc=("G-Max Tangrowth attack.", "Lashes foes for 4 turns."),
         description=("Gigantamax energy turns it into a wall",
                      "of vines and razor wire like the old",
                      "border. Eyes glow in a bunker slit",
                      "at its heart.")),
    dict(base='PARASECT_CINDERHALL', kind='gmax', id=1648, folder='parasect/cinderhall_gmax', idtable='Parasect',
         gfx='parasect/cinderhall', height=200, weight=0, art_done=True,
         gmax='SPOREFALL', gmax_name='G-Max Sporefall', gmax_type='BUG', like='BEFUDDLE',
         gmax_desc=("G-Max Parasect attack.", "Poisons, paralyzes or sleeps."),
         description=("Its cap swells into a glowing dome",
                      "like a cathedral roof. Spores drift",
                      "off its ribs and fill MIREWOOD with",
                      "a pale blue fog.")),
    dict(base='MUK_CINDERHALL', kind='gmax', id=1649, folder='muk/cinderhall_gmax', idtable='Muk',
         gfx='muk/cinderhall', height=220, weight=0, art_done=True,
         gmax='OIL_SURGE', gmax_name='G-Max Oil Surge', gmax_type='POISON', like='MALODOR',
         gmax_desc=("G-Max Muk attack.", "Poisons opponents."),
         description=("Gigantamax energy makes it a mountain",
                      "of black oil. It has swallowed a",
                      "whole barge from the BRINEWORKS, and",
                      "copper wire sparks across its slick.")),
    dict(base='LANTURN_CINDERHALL', kind='gmax', id=1650, folder='lanturn/cinderhall_gmax', idtable='Lanturn',
         gfx='lanturn/cinderhall', height=260, weight=0, art_done=True,
         gmax='CHERENKOV', gmax_name='G-Max Cherenkov', gmax_type='DARK', like='SNOOZE',
         gmax_desc=("G-Max Lanturn attack.", "May make foes drowsy."),
         description=("A leviathan of the deep with four",
                      "floodlight lures. Its violet glow",
                      "lights the whole seabed of HALCYON",
                      "BAY, and blinds anything it meets.")),
]


def form_const(f):
    return 'SPECIES_%s_%s' % (f['base'], 'MEGA' if f['kind'] == 'mega' else 'GMAX')


def of_base(base_const):
    return [f for f in FORMS if f['base'] == base_const]
