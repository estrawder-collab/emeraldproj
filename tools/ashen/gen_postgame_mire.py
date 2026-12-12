"""Ashen Requiem postgame: MIREWOOD, the swamp behind Gardenshade where eight years of the Core's coolant runoff drained.
Run from repo root. Re-runnable: everything it writes is keyed and replaced (the layout is rebuilt from vanilla Route 119).

Gardenshade's tunnel (8,1) was concreted over by Halcyon. From story 39 Fern's crew has broken it open (Gardenshade OnLoad
puts the cave mouth back): it warps to the bottom of MIREWOOD = the lower part of Route 119 (rows 86-139) as its own
layout, LAYOUT_MIREWOOD. The bottom of the sand path (17-19, 53) is a south arrow warp back to the tunnel.

  BURN ending: the Covenant fire went down into the peat and is still burning under the swamp. Grey ash tint, falling ash.
    Covenant burners set the reeds alight to "finish the cleansing"; Halcyon's last waste crew drums the sludge to sell.
    SISTER MAELIS stands on the black pool's beach looking at what her fire did. Beat her -> ENTEI runs out of the smoke.
  SEAL ending: the runoff stopped when the Core was sealed. A murky green tint that is clearing, rain. Fern's students and
    Lantern Press volunteers pull the sludge out and plant reed beds. VOSS (Halcyon's decon scientist) has been tipping
    drums of old coolant back into the pool at night so the cleanup fails. Beat him -> the last of the black water drains
    and PECHARUNT climbs out of it.
  Wild table: MAP_MIREWOOD holds the BURN set; after the SEAL GetCurrentMapWildMonHeaderId (wild_encounter.c) reads the
  unused vanilla MAP_ROUTE119 entry, which this script fills with the clearing-swamp set.
  The PUMP HOUSE (the Route 119 house, LAYOUT_HOUSE1) is Fern's field station in both endings: a medic heals you.
"""
import json, re, os, struct, subprocess

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- the layout: Route 119 rows 86-139 ----------------
Y0, W = 86, 40
H = 140 - Y0
src = subprocess.run(['git', 'show', '9c2c090d:data/layouts/Route119/map.bin'], capture_output=True, check=True).stdout
a = list(struct.unpack('<%dH' % (W * 140), src))[Y0 * W:]
def put(x, y, mt, col=None, elev=None):
    v = a[y * W + x]
    col = (v >> 10) & 3 if col is None else col
    elev = v >> 12 if elev is None else elev
    a[y * W + x] = mt | (col << 10) | (elev << 12)
def get(x, y): v = a[y * W + x]; return v & 0x3FF, (v >> 10) & 3, v >> 12

# the crop's top row is open in four places (the rest of Route 119 went on above): close it with trees and rock
for x in (13, 26, 27):
    put(x, 0, 580, 1)
put(26, 1, 199, 1); put(27, 1, 199, 1); put(13, 1, 199, 1)
for x in (34, 35, 36):
    put(x, 0, 124, 1)
# the way out: the bottom of the sand path is a south arrow warp (Fortree 782/783, pale trodden ground)
for x, mt in ((17, 782), (18, 783), (19, 783)):
    put(x, H - 1, mt, 0, 3)

os.makedirs('data/layouts/Mirewood', exist_ok=True)
open('data/layouts/Mirewood/map.bin', 'wb').write(struct.pack('<%dH' % len(a), *a))
open('data/layouts/Mirewood/border.bin', 'wb').write(
    subprocess.run(['git', 'show', '9c2c090d:data/layouts/Route119/border.bin'], capture_output=True, check=True).stdout)
LJ = json.load(open('data/layouts/layouts.json'))
LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != 'LAYOUT_MIREWOOD']
i = next(i for i, l in enumerate(LJ['layouts']) if l.get('id') == 'LAYOUT_NORTH_REACH' or l.get('id') == 'LAYOUT_BRINEWORKS')
LJ['layouts'].insert(i + 1, {'id': 'LAYOUT_MIREWOOD', 'name': 'Mirewood_Layout', 'width': W, 'height': H,
                             'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Fortree',
                             'border_filepath': 'data/layouts/Mirewood/border.bin',
                             'blockdata_filepath': 'data/layouts/Mirewood/map.bin', 'layout_version': 'emerald'})
wj('data/layouts/layouts.json', LJ)
if os.environ.get('MIRE_LAYOUT_ONLY'):
    raise SystemExit('layout only')

# ---------------- flags ----------------
FLAGS = {0x2A0: ('FLAG_HIDE_MIRE_BURN', 'Mirewood people only after the BURN (set/cleared on transition)'),
         0x2A1: ('FLAG_HIDE_MIRE_SEAL', 'Mirewood people only after the SEAL (set/cleared on transition)'),
         0x2A2: ('FLAG_HIDE_MIRE_MAELIS', 'Maelis on the black pool beach (BURN, until beaten)'),
         0x2A3: ('FLAG_HIDE_MIRE_VOSS', 'Voss on the black pool beach (SEAL, until beaten)'),
         0x2A4: ('FLAG_HIDE_MIRE_ENTEI', 'Entei on the black pool beach (BURN, after Maelis, until caught)'),
         0x2A5: ('FLAG_HIDE_MIRE_PECHARUNT', 'Pecharunt on the drained beach (SEAL, after Voss, until caught)'),
         0x2A6: ('FLAG_ASHEN_MIRE_BOSS_BEATEN', 'beat Maelis (BURN) or Voss (SEAL) in Mirewood'),
         0x2A7: ('FLAG_ASHEN_ENTEI_CAUGHT', 'caught Entei in Mirewood'),
         0x2A8: ('FLAG_ASHEN_PECHARUNT_CAUGHT', 'caught Pecharunt in Mirewood')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- trainers (recycled vanilla Route 119 trainers, none in gRematchTable) ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    out += IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
    return out
def block(name, cls, pic, gender, music, mons, ai='Smart Trainer'):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: %s\n\n' % (name, cls, pic, gender, music, ai)
            + '\n'.join(mons))

TRAINERS = [  # (vanilla slot, alias, where, party block)
    ('TRAINER_BRENT', 'TRAINER_MIRE_TALLOW', 'Mirewood (BURN: Covenant burner)',
     block('TALLOW', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Salazzle', 79, 24, None, 'Corrosion'), mon('Houndoom', 79, 24), mon('Centiskorch', 80, 24, 'Glowing Rad Stim')])),
    ('TRAINER_DONALD', 'TRAINER_MIRE_CASK', 'Mirewood (BURN: Halcyon sludge hauler)',
     block('CASK', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', 'Male', 'Suspicious', [
         mon('Weezing-Galar', 79, 24), mon('Revavroom', 79, 24), mon('Garbodor', 80, 24, 'Black Sludge')])),
    ('TRAINER_TAYLOR', 'TRAINER_MIRE_BRACKEN', 'Mirewood (BURN: bog scavenger)',
     block('BRACKEN', 'Ruin Maniac', 'Ruin Maniac', 'Male', 'Hiker', [
         mon('Toxicroak', 79, 24), mon('Skuntank', 79, 24), mon('Clodsire', 80, 24, 'Glowing Core Shard')])),
    ('TRAINER_GREG', 'TRAINER_MIRE_SEDGE', 'Mirewood (SEAL: Lantern Press reed planter)',
     block('SEDGE', 'Picnicker', 'Picnicker', 'Female', 'Girl', [
         mon('Lurantis', 79, 24), mon('Ludicolo', 79, 24), mon('Shiinotic', 80, 24, 'Leftovers')])),
    ('TRAINER_DOUG', 'TRAINER_MIRE_TOLLAN', 'Mirewood (SEAL: drainage crew)',
     block('TOLLAN', 'Hiker', 'Hiker', 'Male', 'Hiker', [
         mon('Quagsire', 79, 24, None, 'Unaware'), mon('Gastrodon', 79, 24), mon('Barbaracle', 80, 24, 'Sitrus Berry')])),
    ('TRAINER_KENT', 'TRAINER_MIRE_MARSH', 'Mirewood (SEAL: Fern\'s student)',
     block('MARSH', 'Pkmn Ranger', 'Pokemon Ranger M', 'Male', 'Cool', [
         mon('Masquerain', 79, 24), mon('Vileplume', 79, 24), mon('Araquanid', 80, 24, 'Leftovers')])),
    ('TRAINER_HUGH', 'TRAINER_MIRE_MAELIS', 'Mirewood beach (BURN: Sister Maelis)',
     block('MAELIS', 'Channeler Frlg', 'Channeler Frlg', 'Female', 'Suspicious', [
         mon('Spiritomb', 83, 31, 'Leftovers', 'Infiltrator', 'Careful', ('Foul Play', 'Will-O-Wisp', 'Pain Split', 'Shadow Sneak')),
         mon('Houndstone', 84, 31, 'Glowing Rad Stim', 'Fluffy', 'Adamant', ('Last Respects', 'Body Press', 'Play Rough', 'Shadow Sneak')),
         mon('Skeledirge', 84, 31, 'Heavy-Duty Boots', 'Unaware', 'Bold', ('Torch Song', 'Shadow Ball', 'Slack Off', 'Earth Power')),
         mon('Houndoom', 84, 31, 'Focus Sash', 'Flash Fire', 'Timid', ('Nasty Plot', 'Dark Pulse', 'Fire Blast', 'Sludge Bomb')),
         mon('Typhlosion-Hisui', 85, 31, 'Choice Scarf', 'Frisk', 'Modest', ('Eruption', 'Shadow Ball', 'Focus Blast', 'Flamethrower')),
         mon('Ceruledge', 86, 31, 'Molten Core Shard', 'Flash Fire', 'Adamant', ('Bitter Blade', 'Poltergeist', 'Swords Dance', 'Shadow Sneak'))])),
    ('TRAINER_FABIAN', 'TRAINER_MIRE_VOSS', 'Mirewood beach (SEAL: Voss, Halcyon decon)',
     block('VOSS', 'Scientist Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Glimmora', 83, 31, 'Focus Sash', 'Toxic Debris', 'Timid', ('Mortal Spin', 'Power Gem', 'Sludge Wave', 'Earth Power')),
         mon('Toxapex', 84, 31, 'Black Sludge', 'Regenerator', 'Bold', ('Toxic', 'Recover', 'Baneful Bunker', 'Knock Off')),
         mon('Bronzong', 84, 31, 'Leftovers', 'Levitate', 'Relaxed', ('Gyro Ball', 'Body Press', 'Trick Room', 'Stealth Rock')),
         mon('Revavroom', 85, 31, 'Life Orb', 'Filter', 'Jolly', ('Shift Gear', 'Gunk Shot', 'Iron Head', 'High Horsepower')),
         mon('Magnezone', 85, 31, 'Choice Specs', 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Tri Attack')),
         mon('Metagross', 86, 31, 'Glowing Core Shard', 'Clear Body', 'Adamant', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'))])),
]
tp = rd('src/data/trainers.party')
for const, alias, where, body in TRAINERS:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])   # the next block's note: keep it
    if tail: j -= len(tail.group(0))
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    pre = tp[:i]
    if pre.endswith(note): pre = pre[:-len(note)]
    tp = pre + note + '=== %s ===\n' % const + body.rstrip('\n') + '\n\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in TRAINERS if alias not in op)
if add: edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in TRAINERS:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)
# CHANNELER (FRLG only, unused in Emerald) is Maelis' class: "SISTER MAELIS"
bm = rd('src/battle_main.c')
if '_("SISTER")' not in bm:
    edit('src/battle_main.c', '[TRAINER_CLASS_CHANNELER_FRLG] =       { _("CHANNELER"), 8 },',
         '[TRAINER_CLASS_CHANNELER_FRLG] =       { _("SISTER"), 8 }, /* Ashen Requiem: unused in Emerald, Sister Maelis */')

# ---------------- Mirewood ----------------
def obj(lid, gfx, x, y, move, script, flag='0', elev=3, rx=0, ry=0, ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev,
            'movement_type': move, 'movement_range_x': rx, 'movement_range_y': ry,
            'trainer_type': ttype, 'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag, elev=3):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': elev,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
def sign(x, y, script, elev=0):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': elev, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}
T = lambda x, y, gfx, move, alias, script, flag, sight: obj(
    'LOCALID_' + alias[8:], gfx, x, y, move, script, flag, ttype='TRAINER_TYPE_NORMAL', sight=str(sight))
B, S = 'FLAG_HIDE_MIRE_BURN', 'FLAG_HIDE_MIRE_SEAL'
objs = [
    obj('LOCALID_MIRE_STUDENT', 'OBJ_EVENT_GFX_PICNICKER', 16, 51, 'MOVEMENT_TYPE_FACE_RIGHT', 'Mirewood_EventScript_Student'),
    item('LOCALID_MIRE_BLACK_SLUDGE', 8, 3, 'ITEM_BLACK_SLUDGE', 'FLAG_ITEM_ROUTE_119_SUPER_REPEL'),
    item('LOCALID_MIRE_TOXIC_ORB', 36, 4, 'ITEM_TOXIC_ORB', 'FLAG_ITEM_ROUTE_119_ZINC', elev=4),
    item('LOCALID_MIRE_FOCUS_SASH', 28, 6, 'ITEM_FOCUS_SASH', 'FLAG_ITEM_ROUTE_119_ELIXIR_1'),
    item('LOCALID_MIRE_PP_MAX', 6, 44, 'ITEM_PP_MAX', 'FLAG_ITEM_ROUTE_119_LEAF_STONE'),
    item('LOCALID_MIRE_ASH_CANDY', 4, 10, 'ITEM_MOLTEN_ASH_CANDY', 'FLAG_ITEM_ROUTE_119_RARE_CANDY'),
    item('LOCALID_MIRE_ASSAULT_VEST', 37, 30, 'ITEM_ASSAULT_VEST', 'FLAG_ITEM_ROUTE_119_HYPER_POTION_1'),
    # BURN
    T(19, 27, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_MIRE_TALLOW', 'Mirewood_EventScript_Tallow', B, 3),
    T(30, 14, 'OBJ_EVENT_GFX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_MIRE_CASK', 'Mirewood_EventScript_Cask', B, 4),
    T(10, 38, 'OBJ_EVENT_GFX_HIKER', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_MIRE_BRACKEN', 'Mirewood_EventScript_Bracken', B, 5),
    obj('LOCALID_MIRE_BURNER', 'OBJ_EVENT_GFX_HEX_MANIAC', 23, 24, 'MOVEMENT_TYPE_FACE_UP', 'Mirewood_EventScript_Burner', B),
    obj('LOCALID_MIRE_LOOKOUT', 'OBJ_EVENT_GFX_MAN_4', 35, 6, 'MOVEMENT_TYPE_FACE_LEFT', 'Mirewood_EventScript_Lookout', B, elev=4),
    obj('LOCALID_MIRE_MAELIS', 'OBJ_EVENT_GFX_HEX_MANIAC', 12, 18, 'MOVEMENT_TYPE_FACE_RIGHT', 'Mirewood_EventScript_Maelis',
        'FLAG_HIDE_MIRE_MAELIS'),
    obj('LOCALID_MIRE_ENTEI', 'OBJ_EVENT_GFX_SPECIES(ENTEI)', 12, 18, 'MOVEMENT_TYPE_FACE_DOWN', 'Mirewood_EventScript_Entei',
        'FLAG_HIDE_MIRE_ENTEI'),
    # SEAL
    T(10, 38, 'OBJ_EVENT_GFX_PICNICKER', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_MIRE_SEDGE', 'Mirewood_EventScript_Sedge', S, 5),
    T(30, 14, 'OBJ_EVENT_GFX_HIKER', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_MIRE_TOLLAN', 'Mirewood_EventScript_Tollan', S, 4),
    T(19, 27, 'OBJ_EVENT_GFX_CAMPER', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_MIRE_MARSH', 'Mirewood_EventScript_Marsh', S, 3),
    obj('LOCALID_MIRE_VOLUNTEER', 'OBJ_EVENT_GFX_WOMAN_2', 23, 24, 'MOVEMENT_TYPE_FACE_UP', 'Mirewood_EventScript_Volunteer', S),
    obj('LOCALID_MIRE_SAMPLER', 'OBJ_EVENT_GFX_SCIENTIST_1', 35, 6, 'MOVEMENT_TYPE_FACE_LEFT', 'Mirewood_EventScript_Sampler', S, elev=4),
    obj('LOCALID_MIRE_VOSS', 'OBJ_EVENT_GFX_SCIENTIST_1', 12, 18, 'MOVEMENT_TYPE_FACE_RIGHT', 'Mirewood_EventScript_Voss',
        'FLAG_HIDE_MIRE_VOSS'),
    obj('LOCALID_MIRE_PECHARUNT', 'OBJ_EVENT_GFX_SPECIES(PECHARUNT)', 12, 18, 'MOVEMENT_TYPE_FACE_DOWN', 'Mirewood_EventScript_Pecharunt',
        'FLAG_HIDE_MIRE_PECHARUNT'),
]
bgs = [{'type': 'hidden_item', 'x': 26, 'y': 34, 'elevation': 3, 'item': 'ITEM_BIG_NUGGET',
        'flag': 'FLAG_HIDDEN_ITEM_ROUTE_119_FULL_HEAL'}]
warps = [{'x': x, 'y': H - 1, 'elevation': 0, 'dest_map': 'MAP_GARDENSHADE', 'dest_warp_id': '4'} for x in (18, 17, 19)] + \
        [{'x': 33, 'y': 23, 'elevation': 0, 'dest_map': 'MAP_MIREWOOD_PUMP_HOUSE', 'dest_warp_id': '0'}]
h = {'id': 'MAP_MIREWOOD', 'name': 'Mirewood', 'layout': 'LAYOUT_MIREWOOD', 'music': 'MUS_ROUTE119',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_MIREWOOD', 'requires_flash': False, 'weather': 'WEATHER_NONE',
     'map_type': 'MAP_TYPE_ROUTE', 'allow_cycling': True, 'allow_escaping': False, 'allow_running': True, 'show_map_name': True,
     'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
     'object_events': objs, 'warp_events': warps, 'coord_events': [], 'bg_events': bgs}
wj('data/maps/Mirewood/map.json', h)

# Mirewood gets its own copy of the VANILLA Fortree tileset: gen_ruins/gen_scars reused Fortree metatiles that only Route 119
# drew (its river and cliff pieces) for scar art, so the crop needs the originals back.
import sys; sys.path.insert(0, 'tools/ashen')
from own_tileset import ensure_own_tileset
ensure_own_tileset('Mirewood')
for f in ['tiles.png', 'metatiles.bin', 'metatile_attributes.bin'] + ['palettes/%02d.pal' % i for i in range(16)]:
    open('data/tilesets/secondary/mirewood/' + f, 'wb').write(subprocess.run(
        ['git', 'show', '9c2c090d:data/tilesets/secondary/fortree/' + f], capture_output=True, check=True).stdout)
from PIL import Image   # pad to 512 tiles (own_tileset registers it with -num_tiles 512)
im = Image.open('data/tilesets/secondary/mirewood/tiles.png')
if im.size != (128, 256):
    big = Image.new('P', (128, 256), 0); big.putpalette(im.getpalette()); big.paste(im, (0, 0))
    big.save('data/tilesets/secondary/mirewood/tiles.png')

# ---------------- the pump house (Route 119 house layout): Fern's field station ----------------
h = {'id': 'MAP_MIREWOOD_PUMP_HOUSE', 'name': 'Mirewood_PumpHouse', 'layout': 'LAYOUT_HOUSE1', 'music': 'MUS_ROUTE119',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_MIREWOOD', 'requires_flash': False, 'weather': 'WEATHER_NONE',
     'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True, 'show_map_name': False,
     'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
     'object_events': [
         obj('LOCALID_PUMP_MEDIC', 'OBJ_EVENT_GFX_NURSE', 7, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Mirewood_PumpHouse_EventScript_Medic'),
         obj('LOCALID_PUMP_FERN_AIDE', 'OBJ_EVENT_GFX_SCIENTIST_1', 1, 4, 'MOVEMENT_TYPE_FACE_RIGHT', 'Mirewood_PumpHouse_EventScript_Aide')],
     'warp_events': [{'x': 3, 'y': 8, 'elevation': 0, 'dest_map': 'MAP_MIREWOOD', 'dest_warp_id': '3'},
                     {'x': 4, 'y': 8, 'elevation': 0, 'dest_map': 'MAP_MIREWOOD', 'dest_warp_id': '3'}],
     'coord_events': [], 'bg_events': [sign(2, 1, 'Mirewood_PumpHouse_EventScript_Log')]}
wj('data/maps/Mirewood_PumpHouse/map.json', h)

# ---------------- Gardenshade: the tunnel (8,1) warps here once it is dug out (OnLoad puts the cave mouth back) ----------------
p = 'data/maps/Gardenshade/map.json'; d = json.load(open(p))
d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_MIREWOOD'] + \
    [{'x': 8, 'y': 1, 'elevation': 0, 'dest_map': 'MAP_MIREWOOD', 'dest_warp_id': '0'}]
assert len(d['warp_events']) == 5
wj(p, d)

# ---------------- groups, includes, sections ----------------
mg = json.load(open('data/maps/map_groups.json'))
for m in ('Mirewood', 'Mirewood_PumpHouse'):
    if m not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(m)
wj('data/maps/map_groups.json', mg)
anchor = '\t.include "data/maps/NorthReach/scripts.inc"\n'
for m in ('Mirewood', 'Mirewood_PumpHouse'):
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % m
    if inc not in rd('data/event_scripts.s'):
        edit('data/event_scripts.s', anchor, anchor + inc); anchor = inc
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_MIREWOOD' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_MIREWOOD', 'name': 'MIREWOOD'})
wj('src/data/region_map/region_map_sections.json', rs)

# ---------------- wild encounters: BURN on MAP_MIREWOOD, SEAL on MAP_ROUTE119 ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
def table(land, water, fish, hidden):
    return {'land_mons': {'encounter_rate': 20, 'mons': [wm(*m) for m in land]},
            'water_mons': {'encounter_rate': 4, 'mons': [wm(*m) for m in water]},
            'fishing_mons': {'encounter_rate': 30, 'mons': [wm(*m) for m in fish]},
            'hidden_mons': {'encounter_rate': 0, 'mons': [wm(*m) for m in hidden]}}
burn = table(   # the peat fire: poison that burns
    [(66, 68, 'SALANDIT'), (66, 68, 'SKUNTANK'), (66, 69, 'TOXICROAK'), (66, 69, 'WEEZING_GALAR'), (67, 69, 'HAUNTER'), (67, 69, 'MAGCARGO'),
     (67, 70, 'SCOLIPEDE'), (67, 70, 'CENTISKORCH'), (68, 70, 'SALAZZLE'), (68, 70, 'GARBODOR'), (70, 70, 'GENGAR'), (70, 71, 'MUK_ALOLA')],
    [(64, 66, 'GRIMER'), (64, 66, 'QUAGSIRE'), (65, 67, 'MUK'), (66, 68, 'CLODSIRE'), (67, 69, 'DRAGALGE')],
    [(58, 62, 'MAGIKARP'), (60, 63, 'BARBOACH'), (62, 65, 'WHISCASH'), (62, 65, 'GRIMER'), (62, 65, 'SKRELP'),
     (64, 67, 'MUK'), (64, 67, 'DRAGALGE'), (65, 68, 'WHISCASH'), (66, 69, 'GYARADOS'), (66, 69, 'OVERQWIL')],
    [(66, 68, 'TOEDSCOOL'), (66, 68, 'VAROOM'), (66, 68, 'SIZZLIPEDE')])
seal = table(   # the swamp clearing: water, reeds and bugs coming back
    [(66, 68, 'LOMBRE'), (66, 68, 'VENOMOTH'), (66, 69, 'BRELOOM'), (66, 69, 'TOXICROAK'), (67, 69, 'MASQUERAIN'), (67, 69, 'YANMEGA'),
     (67, 70, 'VILEPLUME'), (67, 70, 'LURANTIS'), (68, 70, 'SHIINOTIC'), (68, 70, 'TANGROWTH'), (70, 70, 'GOODRA'), (70, 71, 'DHELMISE')],
    [(64, 66, 'QUAGSIRE'), (64, 66, 'LUDICOLO'), (65, 67, 'ARAQUANID'), (66, 68, 'POLITOED'), (67, 69, 'SWAMPERT')],
    [(58, 62, 'MAGIKARP'), (60, 63, 'BARBOACH'), (62, 65, 'LOTAD'), (62, 65, 'WHISCASH'), (62, 65, 'POLIWHIRL'),
     (64, 67, 'LUDICOLO'), (64, 67, 'ARAQUANID'), (65, 68, 'WHISCASH'), (66, 69, 'GYARADOS'), (66, 69, 'POLITOED')],
    [(66, 68, 'SLIGGOO'), (66, 68, 'DEWPIDER'), (66, 68, 'MORELULL')])
new = [dict({'map': 'MAP_MIREWOOD', 'base_label': 'gMirewood'}, **burn),
       dict({'map': 'MAP_ROUTE119', 'base_label': 'gRoute119'}, **seal)]
names = {e['map'] for e in new}
idx = next(i for i, e in enumerate(grp['encounters']) if e.get('map') == 'MAP_ROUTE119')
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names]
grp['encounters'][idx:idx] = [new[1]]
grp['encounters'].append(new[0])
wj('src/data/wild_encounters.json', we)
print('ok')
