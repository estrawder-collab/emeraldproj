"""Ashen Requiem postgame: OLD CINDERHALL, the old town under the Spire that the Renewal Plan was meant to bury.
Run from repo root. Re-runnable: everything it writes is keyed and replaced (layout drawn from scratch).

The Halcyon Spire's north edge: two trees at 14-15,0-1 come down from story 39 (HalcyonSpire_OnLoad) and the street
runs up into the old town (connection offset -1: Spire x 14-15 = old town x 15-16).
Layout LAYOUT_OLD_CINDERHALL 32x30 on General + gTileset_OldHighway (asphalt, wrecks, ash, Fallarbor houses): burnt woods
round the edge, the avenue (x 14-17) from the south edge to the memorial plaza (x 11-20, rows 8-16), two cross streets
(rows 12-14 and 21-23), six shut-up houses (the NW one is the player's family home: its sign reads the family name),
ash grass in the yards (wild POKeMON), wrecked cars, a Lantern Press medic by the entry.
  BURN: ash tint + VOLCANIC_ASH; the COVENANT keeps the fires in the old town. Pilgrims, trainers KINDLE-BEARER CASS,
    ASHMONK OREN, SCAVENGER DREG; KEEPER EMBRY at the memorial (Fire/Ghost, lv 84-86) -> Life Orb, then HEATRAN lv70
    climbs out of the burnt boiler under the plaza.
  SEAL: half-strength tint, clear sky; the LANTERN PRESS reads the 412 names aloud. Archivist, trainers NAMER TESS,
    MASON HOLT, GARDENER IVY; SURVEYOR PELL (Halcyon's Renewal office, a demolition order, lv 84-86) -> Leftovers,
    then CRESSELIA lv70 settles on the memorial.
Wild table: MAP_OLD_CINDERHALL = BURN set; after the SEAL GetCurrentMapWildMonHeaderId reads the unused MAP_ROUTE116
entry (SEAL set). Flags 0x2D9, 0x4E0-0x4E8.
"""
import json, os, random, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- flags ----------------
FLAGS = {0x2D9: ('FLAG_HIDE_CINDER_BURN', 'Old Cinderhall people only after the BURN (set/cleared on transition)'),
         0x4E0: ('FLAG_HIDE_CINDER_SEAL', 'Old Cinderhall people only after the SEAL (set/cleared on transition)'),
         0x4E1: ('FLAG_HIDE_CINDER_EMBRY', 'Keeper Embry at the memorial (BURN, until beaten)'),
         0x4E2: ('FLAG_HIDE_CINDER_PELL', 'Surveyor Pell at the memorial (SEAL, until beaten)'),
         0x4E3: ('FLAG_HIDE_CINDER_HEATRAN', 'Heatran at the memorial (BURN, after Embry, until caught)'),
         0x4E4: ('FLAG_HIDE_CINDER_CRESSELIA', 'Cresselia at the memorial (SEAL, after Pell, until caught)'),
         0x4E5: ('FLAG_ASHEN_CINDER_BOSS_BEATEN', 'beat Embry or Pell in Old Cinderhall'),
         0x4E6: ('FLAG_ASHEN_HEATRAN_CAUGHT', 'caught Heatran in Old Cinderhall'),
         0x4E7: ('FLAG_ASHEN_CRESSELIA_CAUGHT', 'caught Cresselia in Old Cinderhall'),
         0x4E8: ('FLAG_ITEM_CINDER_1', 'Old Cinderhall item 1')}
ITEM_FLAGS = ['FLAG_ITEM_CINDER_1']
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- trainers (recycled unused vanilla slots) ----------------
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
TRAINERS = [
    ('TRAINER_CINDY_2', 'TRAINER_CINDER_CASS', 'Old Cinderhall (BURN: Covenant kindle-bearer)',
     block('CASS', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Chandelure', 79, 24, 'Glowing Core Shard'), mon('Houndoom', 78, 24), mon('Skeledirge', 79, 24)])),
    ('TRAINER_DUDLEY', 'TRAINER_CINDER_OREN', 'Old Cinderhall (BURN: Covenant ash monk)',
     block('OREN', 'Black Belt', 'Black Belt', 'Male', 'Intense', [
         mon('Infernape', 79, 24, 'Glowing Rad Stim'), mon('Annihilape', 79, 24), mon('Emboar', 80, 24)])),
    ('TRAINER_KAYLEE', 'TRAINER_CINDER_DREG', 'Old Cinderhall (BURN: Halcyon scavenger)',
     block('DREG', 'Ruin Maniac', 'Ruin Maniac', 'Male', 'Hiker', [
         mon('Coalossal', 79, 24), mon('Excadrill', 79, 24, 'Glowing Rad Tonic'), mon('Magnezone', 80, 24)])),
    ('TRAINER_TERRY', 'TRAINER_CINDER_TESS', 'Old Cinderhall (SEAL: Lantern Press, reads the names)',
     block('TESS', 'Lass', 'Lass', 'Female', 'Girl', [
         mon('Gardevoir', 79, 24), mon('Florges', 79, 24, 'Leftovers'), mon('Togekiss', 80, 24)])),
    ('TRAINER_LUCAS_2', 'TRAINER_CINDER_HOLT', 'Old Cinderhall (SEAL: rebuild crew)',
     block('HOLT', 'Hiker', 'Hiker', 'Male', 'Hiker', [
         mon('Copperajah', 79, 24), mon('Garganacl', 80, 24), mon('Conkeldurr', 80, 24, 'Flame Orb')])),
    ('TRAINER_MIKE_1', 'TRAINER_CINDER_IVY', 'Old Cinderhall (SEAL: gardener)',
     block('IVY', 'Picnicker', 'Picnicker', 'Female', 'Girl', [
         mon('Meganium', 79, 24), mon('Lilligant', 79, 24), mon('Venusaur', 80, 24, 'Black Sludge')])),
    ('TRAINER_GRUNT_UNUSED', 'TRAINER_CINDER_EMBRY', 'Old Cinderhall memorial (BURN: Keeper Embry)',
     block('EMBRY', 'Channeler Frlg', 'Channeler Frlg', 'Female', 'Suspicious', [
         mon('Ceruledge', 84, 31, 'Molten Core Shard', 'Weak Armor', 'Adamant', ('Bitter Blade', 'Shadow Sneak', 'Swords Dance', 'Close Combat')),
         mon('Chandelure', 84, 31, 'Choice Specs', 'Flash Fire', 'Modest', ('Shadow Ball', 'Fire Blast', 'Energy Ball', 'Trick')),
         mon('Houndstone', 85, 31, 'Molten Rad Tonic', 'Fluffy', 'Adamant', ('Last Respects', 'Play Rough', 'Body Press', 'Roar')),
         mon('Volcarona', 85, 31, 'Heavy-Duty Boots', 'Flame Body', 'Timid', ('Quiver Dance', 'Fiery Dance', 'Bug Buzz', 'Giga Drain')),
         mon('Skeledirge', 85, 31, 'Leftovers', 'Unaware', 'Bold', ('Torch Song', 'Shadow Ball', 'Slack Off', 'Will-O-Wisp')),
         mon('Blacephalon', 86, 31, 'Molten Rad Stim', 'Beast Boost', 'Timid', ('Mind Blown', 'Shadow Ball', 'Psyshock', 'Calm Mind'))])),
    ('TRAINER_GINA_AND_MIA_2', 'TRAINER_CINDER_PELL', 'Old Cinderhall memorial (SEAL: Surveyor Pell)',
     block('PELL', 'Team Rocket Frlg', 'Scientist Frlg', 'Male', 'Rich', [
         mon('Kingambit', 84, 31, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
         mon('Corviknight', 84, 31, 'Leftovers', 'Pressure', 'Impish', ('Brave Bird', 'Body Press', 'Roost', 'Iron Defense')),
         mon('Hippowdon', 85, 31, 'Smooth Rock', 'Sand Stream', 'Impish', ('Earthquake', 'Stealth Rock', 'Slack Off', 'Whirlwind')),
         mon('Magnezone', 85, 31, 'Choice Specs', 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Body Press')),
         mon('Tinkaton', 85, 31, 'Air Balloon', 'Mold Breaker', 'Jolly', ('Gigaton Hammer', 'Play Rough', 'Stealth Rock', 'Knock Off')),
         mon('Archaludon', 86, 31, 'Assault Vest', 'Stamina', 'Modest', ('Electro Shot', 'Flash Cannon', 'Draco Meteor', 'Body Press'))])),
]
tp = rd('src/data/trainers.party')
for const, alias, where, body in TRAINERS:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])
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

# ---------------- layout ----------------
W, H = 32, 30
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
rnd = random.Random(312)
ASH, GRASS = 0x218, 0x20A
ASPH = [0x223, 0x223, 0x223, 0x230, 0x231, 0x248]
g = [[cell(ASH)] * W for _ in range(H)]
solid = [[False] * W for _ in range(H)]
def put(x, y, m, s=False):
    g[y][x] = cell(m, 1 if s else 0, 0 if s else 3); solid[y][x] = s
def woods(x0, y0, x1, y1):
    """Rows of overlapping trees, two columns per tree; burnt trees mixed in on the first row."""
    for x in range(x0, x1 + 1, 2):
        burnt = rnd.random() < 0.45
        for k, y in enumerate(range(y0, y1 + 1)):
            if k == 0: a, b = (0x238, 0x23C) if burnt else (0x206, 0x207)
            elif (k % 2 == 1): a, b = (0x239, 0x23D) if (burnt and k == 1) else (0x273, 0x274)
            else: a, b = 0x26B, 0x26C
            if y == y1 and k % 2 == 0 and k > 0: a, b = 0x273, 0x274
            put(x, y, a, True)
            if x + 1 <= x1: put(x + 1, y, b, True)
woods(0, 0, W - 1, 3)
woods(0, 4, 1, H - 1); woods(W - 2, 4, W - 1, H - 1)
woods(2, H - 2, 13, H - 1); woods(18, H - 2, W - 3, H - 1)
def asphalt(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): put(x, y, rnd.choice(ASPH))
asphalt(14, 4, 17, H - 1)                      # avenue
asphalt(2, 12, W - 3, 14)                       # first cross street
asphalt(2, 21, W - 3, 23)                       # second cross street
asphalt(11, 8, 20, 16)                          # memorial plaza
HOUSE = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
HOUSES = [(3, 5), (24, 5), (3, 16), (24, 16), (6, 24), (21, 24)]      # top-left; door = (x+1, y+3)
for hx, hy in HOUSES:
    for dy in range(4):
        for dx in range(4): put(hx + dx, hy + dy, HOUSE[dy][dx], True)
for x0, y0, x1, y1 in ((8, 5, 12, 10), (19, 5, 23, 10), (8, 16, 12, 19), (19, 16, 22, 19), (2, 24, 5, 27), (11, 25, 13, 27)):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not solid[y][x] and g[y][x] & 0x3FF == ASH: put(x, y, GRASS)
for x, y, a, b in ((5, 13, 0x24B, 0x24C), (22, 22, 0x24D, 0x24E), (27, 13, 0x24F, 0x250), (15, 19, 0x24D, 0x24E)):
    put(x, y, a, True); put(x + 1, y, b, True)
for tx, ty in ((9, 20), (25, 10)):              # lone burnt trees
    put(tx, ty, 0x238, True); put(tx + 1, ty, 0x23C, True); put(tx, ty + 1, 0x239, True); put(tx + 1, ty + 1, 0x23D, True)
MEMORIAL = (15, 8); put(*MEMORIAL, 0x003, True); put(16, 8, 0x003, True)
FAMILY_SIGN = (2, 10); put(*FAMILY_SIGN, 0x003, True)
assert not solid[11][15]
d = 'data/layouts/OldCinderhall'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
LJ = json.load(open('data/layouts/layouts.json'))
oh = next(l for l in LJ['layouts'] if l.get('id') == 'LAYOUT_OLD_HIGHWAY')
open(d + '/border.bin', 'wb').write(open(oh['border_filepath'], 'rb').read())
e = {'id': 'LAYOUT_OLD_CINDERHALL', 'name': 'OldCinderhall_Layout', 'width': W, 'height': H,
     'primary_tileset': oh['primary_tileset'], 'secondary_tileset': oh['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- map.json ----------------
def obj(lid, gfx, x, y, move, script, flag='0', rx=0, ry=0, ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': rx, 'movement_range_y': ry, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag):
    return obj(lid, 'OBJ_EVENT_GFX_ITEM_BALL', x, y, 'MOVEMENT_TYPE_LOOK_AROUND', 'Common_EventScript_FindItem', flag, 1, 1,
               sight=itm)
def T(x, y, gfx, move, alias, script, flag, sight):
    return obj('LOCALID_' + alias[8:], gfx, x, y, move, script, flag, ttype='TRAINER_TYPE_NORMAL', sight=str(sight))
def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}
B, S = 'FLAG_HIDE_CINDER_BURN', 'FLAG_HIDE_CINDER_SEAL'
BOSS, LEGEND = (15, 11), (15, 10)
objs = [
    obj('LOCALID_CINDER_MEDIC', 'OBJ_EVENT_GFX_NURSE', 13, 26, 'MOVEMENT_TYPE_FACE_RIGHT', 'OldCinderhall_EventScript_Medic'),
    item('LOCALID_CINDER_ASH_CANDY', 9, 18, 'ITEM_MOLTEN_ASH_CANDY', 'FLAG_ITEM_CINDER_1'),
    # BURN
    T(10, 13, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_CINDER_CASS', 'OldCinderhall_EventScript_Cass', B, 3),
    T(21, 22, 'OBJ_EVENT_GFX_BLACK_BELT', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_CINDER_OREN', 'OldCinderhall_EventScript_Oren', B, 3),
    T(21, 7, 'OBJ_EVENT_GFX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_CINDER_DREG', 'OldCinderhall_EventScript_Dreg', B, 4),
    obj('LOCALID_CINDER_PILGRIM', 'OBJ_EVENT_GFX_OLD_WOMAN', 13, 9, 'MOVEMENT_TYPE_FACE_UP', 'OldCinderhall_EventScript_Pilgrim', B),
    obj('LOCALID_CINDER_KINDLER', 'OBJ_EVENT_GFX_HEX_MANIAC', 19, 15, 'MOVEMENT_TYPE_WANDER_AROUND', 'OldCinderhall_EventScript_Kindler', B, 1, 1),
    obj('LOCALID_CINDER_EMBRY', 'OBJ_EVENT_GFX_HEX_MANIAC', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN', 'OldCinderhall_EventScript_Embry',
        'FLAG_HIDE_CINDER_EMBRY'),
    obj('LOCALID_CINDER_HEATRAN', 'OBJ_EVENT_GFX_SPECIES(HEATRAN)', LEGEND[0], LEGEND[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'OldCinderhall_EventScript_Heatran', 'FLAG_HIDE_CINDER_HEATRAN'),
    # SEAL
    T(10, 13, 'OBJ_EVENT_GFX_LASS', 'MOVEMENT_TYPE_FACE_RIGHT', 'TRAINER_CINDER_TESS', 'OldCinderhall_EventScript_Tess', S, 3),
    T(21, 22, 'OBJ_EVENT_GFX_HIKER', 'MOVEMENT_TYPE_FACE_LEFT', 'TRAINER_CINDER_HOLT', 'OldCinderhall_EventScript_Holt', S, 3),
    T(21, 7, 'OBJ_EVENT_GFX_PICNICKER', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_CINDER_IVY', 'OldCinderhall_EventScript_Ivy', S, 4),
    obj('LOCALID_CINDER_ARCHIVIST', 'OBJ_EVENT_GFX_WOMAN_2', 13, 9, 'MOVEMENT_TYPE_FACE_UP', 'OldCinderhall_EventScript_Archivist', S),
    obj('LOCALID_CINDER_VOLUNTEER', 'OBJ_EVENT_GFX_BOY_1', 19, 15, 'MOVEMENT_TYPE_WANDER_AROUND', 'OldCinderhall_EventScript_Volunteer', S, 1, 1),
    obj('LOCALID_CINDER_PELL', 'OBJ_EVENT_GFX_SCIENTIST_1', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN', 'OldCinderhall_EventScript_Pell',
        'FLAG_HIDE_CINDER_PELL'),
    obj('LOCALID_CINDER_CRESSELIA', 'OBJ_EVENT_GFX_SPECIES(CRESSELIA)', LEGEND[0], LEGEND[1], 'MOVEMENT_TYPE_FACE_DOWN',
        'OldCinderhall_EventScript_Cresselia', 'FLAG_HIDE_CINDER_CRESSELIA'),
]
bgs = [sign(MEMORIAL[0], MEMORIAL[1], 'OldCinderhall_EventScript_Memorial'), sign(16, 8, 'OldCinderhall_EventScript_Memorial'),
       sign(FAMILY_SIGN[0], FAMILY_SIGN[1], 'OldCinderhall_EventScript_FamilySign')]
for i, (hx, hy) in enumerate(HOUSES):
    bgs.append(sign(hx + 1, hy + 3, 'OldCinderhall_EventScript_Door%d' % i))
h = {'id': 'MAP_OLD_CINDERHALL', 'name': 'OldCinderhall', 'layout': 'LAYOUT_OLD_CINDERHALL', 'music': 'MUS_ROUTE113',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_OLD_CINDERHALL', 'requires_flash': False, 'weather': 'WEATHER_SHADE',
     'map_type': 'MAP_TYPE_ROUTE', 'allow_cycling': True, 'allow_escaping': False, 'allow_running': True, 'show_map_name': True,
     'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': [{'map': 'MAP_HALCYON_SPIRE', 'offset': 1, 'direction': 'down'}],
     'object_events': objs, 'warp_events': [], 'coord_events': [], 'bg_events': bgs}
wj('data/maps/OldCinderhall/map.json', h)

# Spire: connection up + the two trees come down from story 39
p = 'data/maps/HalcyonSpire/map.json'; dj = json.load(open(p))
dj['connections'] = [c for c in dj['connections'] if c['map'] != 'MAP_OLD_CINDERHALL'] + \
    [{'map': 'MAP_OLD_CINDERHALL', 'offset': -1, 'direction': 'up'}]
wj(p, dj)
sp = 'data/maps/HalcyonSpire/scripts.inc'; s = rd(sp)
if 'OLD CINDERHALL' not in s:
    s = s.replace("""	setmetatile 12, 32, 0x2E7, FALSE
HalcyonSpire_OnLoadEnd:""", """	setmetatile 12, 32, 0x2E7, FALSE
	@ ... and the two trees on the north edge are gone: the street runs up into OLD CINDERHALL
	setmetatile 14, 0, 0x001, FALSE
	setmetatile 15, 0, 0x001, FALSE
	setmetatile 14, 1, 0x001, FALSE
	setmetatile 15, 1, 0x001, FALSE
HalcyonSpire_OnLoadEnd:""")
    assert 'OLD CINDERHALL' in s
wr(sp, s)

# ---------------- groups, includes, sections, tint, wild header ----------------
mg = json.load(open('data/maps/map_groups.json'))
if 'OldCinderhall' not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append('OldCinderhall')
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
if 'data/maps/OldCinderhall/scripts.inc' not in es:
    edit('data/event_scripts.s', anchor, anchor + '\t.include "data/maps/OldCinderhall/scripts.inc"\n')
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_OLD_CINDERHALL' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_OLD_CINDERHALL', 'name': 'OLD CINDERHALL'})
wj('src/data/region_map/region_map_sections.json', rs)
fm = rd('src/fieldmap.c')
if 'MAP_OLD_CINDERHALL' not in fm:
    edit('src/fieldmap.c', '    case MAP_THE_CORE:\n        return AshenEndingTint(strength);',
         '    case MAP_THE_CORE:\n    case MAP_OLD_CINDERHALL:    // postgame: ash after the BURN, half after the SEAL\n        return AshenEndingTint(strength);')
wc = rd('src/wild_encounter.c')
if 'MAP_OLD_CINDERHALL' not in wc:
    edit('src/wild_encounter.c', """
    for (i = 0; ; i++)
    {
        const struct WildPokemonHeader *wildHeader = &gWildMonHeaders[i];""", """    // ... and Old Cinderhall's after the SEAL is the (unused) vanilla Route 116 entry: the old town's gardens again.
    if (mapGroup == MAP_GROUP(MAP_OLD_CINDERHALL) && mapNum == MAP_NUM(MAP_OLD_CINDERHALL) && FlagGet(FLAG_REQUIEM_SEAL))
    {
        mapGroup = MAP_GROUP(MAP_ROUTE116);
        mapNum = MAP_NUM(MAP_ROUTE116);
    }

    for (i = 0; ; i++)
    {
        const struct WildPokemonHeader *wildHeader = &gWildMonHeaders[i];""")

we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
def table(land, hidden):
    return {'land_mons': {'encounter_rate': 20, 'mons': [wm(*m) for m in land]},
            'hidden_mons': {'encounter_rate': 0, 'mons': [wm(*m) for m in hidden]}}
burn = table([(66, 68, 'HOUNDOOM'), (66, 68, 'SALANDIT'), (66, 69, 'GOLURK'), (66, 69, 'BANETTE'), (67, 69, 'MAGMORTAR'),
              (67, 69, 'DUSKNOIR'), (67, 70, 'ARCANINE'), (67, 70, 'SCOVILLAIN'), (68, 70, 'CHANDELURE'), (68, 70, 'ROTOM'),
              (70, 70, 'TORKOAL'), (70, 71, 'HOUNDSTONE')],
             [(66, 68, 'SINISTEA'), (66, 68, 'ROLYCOLY'), (66, 68, 'LITWICK')])
seal = table([(66, 68, 'FURRET'), (66, 68, 'LINOONE'), (66, 69, 'STOUTLAND'), (66, 69, 'PERSIAN'), (67, 69, 'MEOWSTIC'),
              (67, 69, 'BELLOSSOM'), (67, 70, 'MAUSHOLD'), (67, 70, 'DUDUNSPARCE'), (68, 70, 'GARDEVOIR'), (68, 70, 'MILTANK'),
              (70, 70, 'MR_MIME'), (70, 71, 'CHANSEY')],
             [(66, 68, 'PICHU'), (66, 68, 'HAPPINY'), (66, 68, 'IGGLYBUFF')])
new_b = dict({'map': 'MAP_OLD_CINDERHALL', 'base_label': 'gOldCinderhall'}, **burn)
new_s = dict({'map': 'MAP_ROUTE116', 'base_label': 'gRoute116'}, **seal)
idx = next(i for i, x in enumerate(grp['encounters']) if x.get('map') == 'MAP_ROUTE116')
grp['encounters'] = [x for x in grp['encounters'] if x.get('map') not in ('MAP_OLD_CINDERHALL', 'MAP_ROUTE116')]
grp['encounters'][idx:idx] = [new_s]
grp['encounters'].append(new_b)
wj('src/data/wild_encounters.json', we)
print('ok')
