"""Ashen Requiem postgame: THE UNDERTOW, Director Thane's private berth in the sea cliff east of the Spire (the old Aqua
Hideout water door at Halcyon Spire 70,5; reached by RAFT). Run from repo root. Re-runnable: everything it writes is keyed
and replaced (the layout is drawn from scratch).

Before story 39 a HALCYON chain fence (new art in gTileset_Cave, set by OnLoad) closes the entrance hall at row 24 and a
guard stands in front of it; no medic and no wild POKeMON (GetCurrentMapWildMonHeaderId) until then. The reveal:
the berth's log shows the Director's launch was fuelled at 02:40 that night, half an hour before the override. He meant
to leave. The tide came in first and the launch never sailed.
Layout LAYOUT_UNDERTOW 30x30 on General + Cave (Seafloor Cavern art): rock walls by an autotiler whose rules come from
vanilla Seafloor Cavern rooms (rock vs cave floor, 8 neighbours + 2 above/below), the exit notch (2e5-2e7 + the 207 arrow
warp) in the south wall, a tide pool (Seafloor pool pieces) set in the north wall of the berth.
  Entrance hall (exit 14,27; medic) -> west tunnel -> west tide chamber (trainer) / east tunnel -> east chamber (trainer,
  item) -> both climb to the gallery -> the BERTH (north, x 10-19 rows 4-7): the boss at 15,5 under the pool, the
  berth log (sign) on the west wall.
  BURN: the COVENANT came to melt the Director's moorings into a relic. KINDLER HESTA, ASHMONK CORM, HIGH KINDLER VARN
    (Fire/Ground, sun) -> Choice Band; the heat wakes GROUDON (lv70) in the pool.
  SEAL: HALCYON's salvage team is here to sink the evidence. DIVER SKIFF, AUDITOR ISOLDE, COUNSEL REIN (Water/Steel,
    rain) -> Choice Specs; the sea floods back and KYOGRE (lv70) surfaces.
Trainers recycle the six unused Frontier Brain slots (the Frontier is unreachable here). Flags 0x468, 0x470, 0x472,
0x4EC-0x4EF, 0x4F9, 0x4FA, 0x4FF. Wild: cave OWEs lv 66-71 (one set for both endings).
"""
import json, os, random, re, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import git_blob, grid

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- flags ----------------
FLAGS = {0x468: ('FLAG_HIDE_UNDERTOW_BURN', 'Undertow people only after the BURN (set/cleared on transition)'),
         0x470: ('FLAG_HIDE_UNDERTOW_SEAL', 'Undertow people only after the SEAL (set/cleared on transition)'),
         0x472: ('FLAG_HIDE_UNDERTOW_VARN', 'High Kindler Varn in the berth (BURN, until beaten)'),
         0x4EC: ('FLAG_HIDE_UNDERTOW_REIN', 'Counsel Rein in the berth (SEAL, until beaten)'),
         0x4ED: ('FLAG_HIDE_UNDERTOW_GROUDON', 'Groudon by the tide pool (BURN, after Varn, until caught)'),
         0x4EE: ('FLAG_HIDE_UNDERTOW_KYOGRE', 'Kyogre by the tide pool (SEAL, after Rein, until caught)'),
         0x4EF: ('FLAG_ASHEN_UNDERTOW_BOSS_BEATEN', 'beat Varn or Rein in the Undertow'),
         0x4F9: ('FLAG_ASHEN_GROUDON_CAUGHT', 'caught Groudon in the Undertow'),
         0x4FA: ('FLAG_ASHEN_KYOGRE_CAUGHT', 'caught Kyogre in the Undertow'),
         0x4FF: ('FLAG_ITEM_UNDERTOW_1', 'Undertow item 1')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- trainers (the unused Frontier Brain slots) ----------------
IV = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
def mon(sp, lv, itm, ability, nature, moves):
    return '%s @ %s\nLevel: %d\nAbility: %s\nNature: %s\n%s\n%s' % (sp, itm, lv, ability, nature, IV,
                                                                 ''.join('- %s\n' % m for m in moves))
def block(name, cls, pic, gender, music, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\n\n' %
            (name, cls, pic, gender, music)) + '\n'.join(mons)
TRAINERS = [
    ('TRAINER_SPENSER', 'TRAINER_UNDERTOW_HESTA', 'Undertow (BURN: Covenant kindler)',
     block('HESTA', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Ceruledge', 84, 'Life Orb', 'Flash Fire', 'Adamant', ['Bitter Blade', 'Shadow Sneak', 'Poltergeist', 'Swords Dance']),
         mon('Torkoal', 84, 'Heat Rock', 'Drought', 'Modest', ['Eruption', 'Earth Power', 'Stealth Rock', 'Yawn']),
         mon('Houndoom', 85, 'Focus Sash', 'Flash Fire', 'Timid', ['Fire Blast', 'Dark Pulse', 'Sludge Bomb', 'Nasty Plot'])])),
    ('TRAINER_NOLAND', 'TRAINER_UNDERTOW_CORM', 'Undertow (BURN: Covenant ash monk)',
     block('CORM', 'Black Belt', 'Black Belt', 'Male', 'Intense', [
         mon('Infernape', 84, 'Expert Belt', 'Iron Fist', 'Jolly', ['Close Combat', 'Flare Blitz', 'Mach Punch', 'Thunder Punch']),
         mon('Hariyama', 84, 'Flame Orb', 'Guts', 'Adamant', ['Close Combat', 'Knock Off', 'Heavy Slam', 'Bullet Punch']),
         mon('Magmortar', 85, 'Choice Specs', 'Flame Body', 'Modest', ['Fire Blast', 'Thunderbolt', 'Focus Blast', 'Psychic'])])),
    ('TRAINER_BRANDON', 'TRAINER_UNDERTOW_VARN', 'Undertow berth (BURN: High Kindler Varn)',
     block('VARN', 'Kindler', 'Kindler', 'Male', 'Intense', [
         mon('Torkoal', 85, 'Heat Rock', 'Drought', 'Modest', ['Eruption', 'Earth Power', 'Solar Beam', 'Stealth Rock']),
         mon('Excadrill', 85, 'Life Orb', 'Mold Breaker', 'Jolly', ['Earthquake', 'Iron Head', 'Rock Slide', 'Swords Dance']),
         mon('Armarouge', 86, 'Choice Specs', 'Flash Fire', 'Modest', ['Armor Cannon', 'Psyshock', 'Aura Sphere', 'Energy Ball']),
         mon('Rhyperior', 86, 'Weakness Policy', 'Solid Rock', 'Adamant', ['Earthquake', 'Stone Edge', 'Megahorn', 'Fire Punch']),
         mon('Coalossal', 86, 'Leftovers', 'Flame Body', 'Bold', ['Heat Wave', 'Rock Slide', 'Will-O-Wisp', 'Rapid Spin']),
         mon('Great Tusk', 87, 'Booster Energy', 'Protosynthesis', 'Jolly', ['Headlong Rush', 'Close Combat', 'Ice Spinner', 'Rapid Spin'])])),
    ('TRAINER_LUCY', 'TRAINER_UNDERTOW_SKIFF', 'Undertow (SEAL: Halcyon salvage diver)',
     block('SKIFF', 'Swimmer F', 'Swimmer F', 'Female', 'Swimmer', [
         mon('Barraskewda', 84, 'Choice Band', 'Swift Swim', 'Adamant', ['Liquidation', 'Close Combat', 'Psychic Fangs', 'Aqua Jet']),
         mon('Pelipper', 84, 'Damp Rock', 'Drizzle', 'Bold', ['Hurricane', 'Scald', 'U-turn', 'Roost']),
         mon('Lanturn', 85, 'Leftovers', 'Volt Absorb', 'Modest', ['Thunderbolt', 'Scald', 'Ice Beam', 'Thunder Wave'])])),
    ('TRAINER_GRETA', 'TRAINER_UNDERTOW_ISOLDE', 'Undertow (SEAL: Halcyon auditor)',
     block('ISOLDE', 'Lady', 'Lady', 'Female', 'Rich', [
         mon('Klefki', 84, 'Light Clay', 'Prankster', 'Bold', ['Reflect', 'Light Screen', 'Thunder Wave', 'Play Rough']),
         mon('Bronzong', 84, 'Leftovers', 'Levitate', 'Relaxed', ['Gyro Ball', 'Earthquake', 'Trick Room', 'Stealth Rock']),
         mon('Corviknight', 85, 'Leftovers', 'Pressure', 'Impish', ['Brave Bird', 'Body Press', 'Roost', 'Bulk Up'])])),
    ('TRAINER_ANABEL', 'TRAINER_UNDERTOW_REIN', 'Undertow berth (SEAL: Counsel Rein)',
     block('REIN', 'Team Rocket Frlg', 'Expert F', 'Female', 'Rich', [
         mon('Pelipper', 85, 'Damp Rock', 'Drizzle', 'Bold', ['Hurricane', 'Scald', 'U-turn', 'Roost']),
         mon('Barraskewda', 85, 'Choice Band', 'Swift Swim', 'Adamant', ['Liquidation', 'Close Combat', 'Psychic Fangs', 'Aqua Jet']),
         mon('Ferrothorn', 86, 'Leftovers', 'Iron Barbs', 'Relaxed', ['Power Whip', 'Gyro Ball', 'Leech Seed', 'Spikes']),
         mon('Kingdra', 86, 'Choice Specs', 'Swift Swim', 'Modest', ['Hydro Pump', 'Draco Meteor', 'Ice Beam', 'Flash Cannon']),
         mon('Copperajah', 86, 'Sitrus Berry', 'Sheer Force', 'Adamant', ['Iron Head', 'Play Rough', 'Earthquake', 'Rock Slide']),
         mon('Empoleon', 87, 'Life Orb', 'Competitive', 'Modest', ['Hydro Pump', 'Flash Cannon', 'Ice Beam', 'Grass Knot'])])),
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
    if alias not in doc: doc += '| %s | %s | %s (Frontier Brain slot; Frontier unused) |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- layout ----------------
W, H = 30, 30
rnd = random.Random(2840)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
FLOOR, PEBBLE = 0x201, 0x207
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (0, -2)]
WEIGHT = [1, 3, 1, 3, 3, 1, 3, 1, 2, 1]
ROCKSET = set(range(0x2e8, 0x2fb)) | {0x2eb, 0x2ec, 0x30a, 0x30b, 0x312, 0x313}
def key(M, x, y):
    k = 0
    for i, (dx, dy) in enumerate(NB):
        xx, yy = x + dx, y + dy
        if not (0 <= xx < len(M[0]) and 0 <= yy < len(M)) or M[yy][xx]: k |= 1 << i
    return k
RULES = defaultdict(Counter)
LJ = json.load(open('data/layouts/layouts.json'))
for lid in ('LAYOUT_SEAFLOOR_CAVERN_ENTRANCE', 'LAYOUT_SEAFLOOR_CAVERN_ROOM1', 'LAYOUT_SEAFLOOR_CAVERN_ROOM2',
            'LAYOUT_SEAFLOOR_CAVERN_ROOM3', 'LAYOUT_SEAFLOOR_CAVERN_ROOM4', 'LAYOUT_SEAFLOOR_CAVERN_ROOM5',
            'LAYOUT_SEAFLOOR_CAVERN_ROOM8'):
    l = next(x for x in LJ['layouts'] if x.get('id') == lid)
    w, h = l['width'], l['height']
    V = grid(open(l['blockdata_filepath'], 'rb').read(), w, h)
    isrock = lambda c: c[1] != 0 and c[0] in ROCKSET
    plain = lambda c: isrock(c) or c[0] in (FLOOR, PEBBLE) or (c[1] != 0 and c[0] == 0x2f1)
    M = [[c[1] != 0 for c in row] for row in V]
    for y in range(h):
        for x in range(w):
            if isrock(V[y][x]) and all(plain(V[y + dy][x + dx]) for dx, dy in NB if 0 <= x + dx < w and 0 <= y + dy < h):
                RULES[key(M, x, y)][V[y][x][0]] += 1
def pick(k):
    if k in RULES: return RULES[k].most_common(1)[0][0]
    best = min(RULES, key=lambda kk: sum(WEIGHT[i] for i in range(len(NB)) if (kk ^ k) >> i & 1))
    return RULES[best].most_common(1)[0][0]

rock = [[True] * W for _ in range(H)]
def carve(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): rock[y][x] = False
carve(11, 20, 18, 27)          # entrance hall (exit 14,27)
carve(5, 22, 10, 24)           # west link
carve(4, 13, 6, 24)            # west tunnel
carve(2, 9, 9, 15)             # west tide chamber
carve(19, 22, 24, 24)          # east link
carve(23, 13, 25, 24)          # east tunnel
carve(20, 9, 27, 15)           # east tide chamber
carve(6, 6, 8, 9)              # up from the west chamber
carve(21, 6, 23, 9)            # up from the east chamber
carve(6, 6, 23, 7)             # gallery
carve(10, 4, 19, 7)            # the BERTH
out = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if rock[y][x]: out[y][x] = cell(pick(key(rock, x, y)), 1, 0)
        else: out[y][x] = cell(PEBBLE if rnd.random() < 0.05 else FLOOR) if (x, y) != (14, 27) else cell(FLOOR)
# exit notch in the south wall (vanilla Seafloor Cavern Room 5's: 2e5-2e7 over the 207 arrow warp)
for i, m in enumerate((0x2e5, 0x2e6, 0x2e7)): out[28][13 + i] = cell(m, 1, 0)
out[27][14] = cell(PEBBLE)
# the tide pool set into the berth's north wall: rim, two rows of water, the rock face below
POOL_X0, POOL_X1 = 12, 18
for x in range(POOL_X0, POOL_X1 + 1):
    L, R = x == POOL_X0, x == POOL_X1
    out[1][x] = cell(0x289 if L else 0x281 if R else 0x291, 1, 0)
    for y in (2, 3): out[y][x] = cell(0x28A if L else 0x288 if R else 0x293, 1, 0)
# other pebbles stay off warps/objects later (none sit on 207 except the exit)
for y in range(H):
    for x in range(W):
        if out[y][x] & 0x3FF == PEBBLE and (x, y) != (14, 27): out[y][x] = cell(FLOOR)
d = 'data/layouts/Undertow'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in out for v in r]))
src = next(x for x in LJ['layouts'] if x.get('id') == 'LAYOUT_SEAFLOOR_CAVERN_ROOM5')
open(d + '/border.bin', 'wb').write(open(src['border_filepath'], 'rb').read())
e = {'id': 'LAYOUT_UNDERTOW', 'name': 'Undertow_Layout', 'width': W, 'height': H,
     'primary_tileset': src['primary_tileset'], 'secondary_tileset': src['secondary_tileset'],
     'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == e['id']: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- the Halcyon chain fence (new art in gTileset_Cave, reset to its pre-fence state first) ----------------
import subprocess
subprocess.run(['git', 'checkout', '644e9b9d', '--', 'data/tilesets/secondary/cave'], check=True)
from tsedit import TilesetEditor
def fence_px(sign):
    px = [[0] * 16 for _ in range(16)]
    for y in range(3, 13):
        for x in range(16):
            if (x + y) % 4 == 0 or (x - y) % 4 == 0: px[y][x] = 3          # chain-link mesh
    for x in range(16): px[2][x] = px[13][x] = 6                          # rails
    for y in range(1, 16): px[y][0], px[y][1] = 7, 5                     # post
    px[1][0] = px[1][1] = 4
    if sign:
        for y in range(4, 11):
            for x in range(4, 13):
                px[y][x] = 14 if y in (4, 10) or x in (4, 12) else 12        # yellow plate, darker rim
        for x in (6, 7, 9, 10):
            px[6][x] = px[8][x] = 7                                         # two lines of black lettering
        px[7][6] = px[7][9] = 7
    return px
ed = TilesetEditor('gTileset_General', 'gTileset_Cave')
floor_bottom = ed.meta(FLOOR)[:4]
FENCE_MT = ed.new_metatile(floor_bottom + ed.put_layer(fence_px(False), [5, 5, 5, 5]), 1 << 12)     # COVERED
FENCE_SIGN_MT = ed.new_metatile(floor_bottom + ed.put_layer(fence_px(True), [5, 5, 5, 5]), 1 << 12)
ed.save()
FENCE_ROW = 24
FENCESET = ''.join('\tsetmetatile %d, %d, 0x%X, TRUE\n' % (x, FENCE_ROW, FENCE_SIGN_MT if x == 14 else FENCE_MT)
                   for x in range(11, 19))

# ---------------- map.json ----------------
def obj(lid, gfx, x, y, move, script, flag='0', ttype='TRAINER_TYPE_NONE', sight='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
P = 'Undertow'
BU, SE = 'FLAG_HIDE_UNDERTOW_BURN', 'FLAG_HIDE_UNDERTOW_SEAL'
BOSS, LEGEND = (15, 5), (15, 4)
objs = [
    obj('LOCALID_UNDERTOW_MEDIC', 'OBJ_EVENT_GFX_NURSE', 12, 21, 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Medic', 'FLAG_TEMP_12'),
    obj('LOCALID_UNDERTOW_GUARD', 'OBJ_EVENT_GFX_SCIENTIST_1', 12, 25, 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Guard', 'FLAG_TEMP_11'),
    obj('LOCALID_UNDERTOW_ITEM', 'OBJ_EVENT_GFX_ITEM_BALL', 27, 15, 'MOVEMENT_TYPE_LOOK_AROUND', 'Common_EventScript_FindItem',
        'FLAG_ITEM_UNDERTOW_1', sight='ITEM_PP_MAX'),
    obj('LOCALID_UNDERTOW_HESTA', 'OBJ_EVENT_GFX_HEX_MANIAC', 3, 11, 'MOVEMENT_TYPE_FACE_RIGHT', P + '_EventScript_Hesta', BU,
        'TRAINER_TYPE_NORMAL', '4'),
    obj('LOCALID_UNDERTOW_CORM', 'OBJ_EVENT_GFX_BLACK_BELT', 26, 11, 'MOVEMENT_TYPE_FACE_LEFT', P + '_EventScript_Corm', BU,
        'TRAINER_TYPE_NORMAL', '4'),
    obj('LOCALID_UNDERTOW_ACOLYTE', 'OBJ_EVENT_GFX_OLD_WOMAN', 17, 21, 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Acolyte', BU),
    obj('LOCALID_UNDERTOW_VARN', 'OBJ_EVENT_GFX_EXPERT_M', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Varn',
        'FLAG_HIDE_UNDERTOW_VARN'),
    obj('LOCALID_UNDERTOW_GROUDON', 'OBJ_EVENT_GFX_SPECIES(GROUDON)', LEGEND[0], LEGEND[1], 'MOVEMENT_TYPE_FACE_DOWN',
        P + '_EventScript_Groudon', 'FLAG_HIDE_UNDERTOW_GROUDON'),
    obj('LOCALID_UNDERTOW_SKIFF', 'OBJ_EVENT_GFX_WOMAN_3', 3, 11, 'MOVEMENT_TYPE_FACE_RIGHT', P + '_EventScript_Skiff', SE,
        'TRAINER_TYPE_NORMAL', '4'),
    obj('LOCALID_UNDERTOW_ISOLDE', 'OBJ_EVENT_GFX_BEAUTY', 26, 11, 'MOVEMENT_TYPE_FACE_LEFT', P + '_EventScript_Isolde', SE,
        'TRAINER_TYPE_NORMAL', '4'),
    obj('LOCALID_UNDERTOW_REPORTER', 'OBJ_EVENT_GFX_REPORTER_F', 17, 21, 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Reporter', SE),
    obj('LOCALID_UNDERTOW_REIN', 'OBJ_EVENT_GFX_WOMAN_4', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_DOWN', P + '_EventScript_Rein',
        'FLAG_HIDE_UNDERTOW_REIN'),
    obj('LOCALID_UNDERTOW_KYOGRE', 'OBJ_EVENT_GFX_SPECIES(KYOGRE)', LEGEND[0], LEGEND[1], 'MOVEMENT_TYPE_FACE_DOWN',
        P + '_EventScript_Kyogre', 'FLAG_HIDE_UNDERTOW_KYOGRE'),
]
spire = json.load(open('data/maps/HalcyonSpire/map.json'))
DOOR = (70, 5)
spire['warp_events'] = [w for w in spire['warp_events'] if (w['x'], w['y']) != DOOR] + \
    [{'x': DOOR[0], 'y': DOOR[1], 'elevation': 1, 'dest_map': 'MAP_THE_UNDERTOW', 'dest_warp_id': '0'}]
door_warp = len(spire['warp_events']) - 1
wj('data/maps/HalcyonSpire/map.json', spire)
h = {'id': 'MAP_THE_UNDERTOW', 'name': P, 'layout': 'LAYOUT_UNDERTOW', 'music': 'MUS_SEALED_CHAMBER',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_THE_UNDERTOW', 'requires_flash': False, 'weather': 'WEATHER_NONE',
     'map_type': 'MAP_TYPE_UNDERGROUND', 'allow_cycling': False, 'allow_escaping': True, 'allow_running': True,
     'show_map_name': True, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None, 'object_events': objs,
     'warp_events': [{'x': 14, 'y': 27, 'elevation': 3, 'dest_map': 'MAP_HALCYON_SPIRE', 'dest_warp_id': str(door_warp)}],
     'coord_events': [],
     'bg_events': [{'type': 'sign', 'x': 14, 'y': 24, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                    'script': P + '_EventScript_Fence'},
                   {'type': 'sign', 'x': 9, 'y': 5, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_WEST',
                    'script': P + '_EventScript_BerthLog'},
                   {'type': 'sign', 'x': 15, 'y': 3, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                    'script': P + '_EventScript_Pool'}]}
wj('data/maps/%s/map.json' % P, h)
mg = json.load(open('data/maps/map_groups.json'))
if P not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(P)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
if 'data/maps/%s/scripts.inc' % P not in es:
    edit('data/event_scripts.s', anchor, anchor + '\t.include "data/maps/%s/scripts.inc"\n' % P)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_THE_UNDERTOW' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_THE_UNDERTOW', 'name': 'THE UNDERTOW'})
wj('src/data/region_map/region_map_sections.json', rs)

# ---------------- wild (cave OWEs) ----------------
W_ = json.load(open('src/data/wild_encounters.json'))
grp = next(g for g in W_['wild_encounter_groups'] if any(e.get('map') == 'MAP_OLD_CINDERHALL' for e in g['encounters']))
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') != 'MAP_THE_UNDERTOW']
LAND = [(66, 68, 'CROBAT'), (66, 68, 'GOLDUCK'), (66, 69, 'BARBARACLE'), (66, 69, 'CLAWITZER'), (67, 69, 'LANTURN'),
        (67, 69, 'TOXAPEX'), (67, 70, 'DHELMISE'), (67, 70, 'GOLISOPOD'), (68, 70, 'KINGDRA'), (68, 70, 'DRAGALGE'),
        (70, 70, 'GYARADOS'), (70, 71, 'MILOTIC')]
grp['encounters'].append({'map': 'MAP_THE_UNDERTOW', 'base_label': 'gUndertow',
    'land_mons': {'encounter_rate': 10, 'mons': [{'min_level': a, 'max_level': b, 'species': 'SPECIES_' + s} for a, b, s in LAND]},
    'hidden_mons': {'encounter_rate': 0, 'mons': [{'min_level': 66, 'max_level': 68, 'species': 'SPECIES_' + s}
                                                  for s in ('WIMPOD', 'MAREANIE', 'SKRELP')]}})
wj('src/data/wild_encounters.json', W_)

# ---------------- Spire: the water door ----------------
sp = 'data/maps/HalcyonSpire/scripts.inc'; s = rd(sp)
s = re.sub(r'\n?@ >>> undertow door\n.*?@ <<< undertow door\n', '\n', s, flags=re.S)
wr(sp, s.rstrip('\n') + '\n\n@ >>> undertow door\n@ (the water door at 70,5 leads to THE UNDERTOW; a Halcyon fence inside turns you back before the Requiem)\n@ <<< undertow door\n')

# ---------------- scripts ----------------
def wrap(t, width=33):
    vis = lambda u: len(re.sub(r'\{STR_VAR_\d\}', 'XXXXXXX', re.sub(r'\{(COLOR|SHADOW)\x00?[^}]*\}', '', u)))
    words, lines, cur = t.replace('{SHADOW ', '{SHADOW\x00').split(' '), [], ''
    for w_ in words:
        if cur and vis(cur) + 1 + vis(w_) > width: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    lines = [l.replace('\x00', ' ') for l in lines]
    return ''.join(l + ('' if i == len(lines) - 1 else '\\n' if i == 0 else '\\l') for i, l in enumerate(lines))
def text(label, t):
    body = '\\p'.join(wrap(p) for p in t.split('|'))
    chunks = re.split(r'(?<=\\[nlp])', body)
    return '%s:\n%s' % (label, ''.join('\t.string "%s"\n' % c for c in chunks[:-1]) + '\t.string "%s$"\n' % chunks[-1])
BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
S = '''@ Ashen Requiem postgame: THE UNDERTOW, the Director's private berth (written by tools/ashen/gen_postgame_undertow.py).
%(P)s_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, %(P)s_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, %(P)s_OnTransition
	.byte 0

%(P)s_OnLoad:
	goto_if_ge VAR_ASHEN_STORY, 39, %(P)s_EventScript_OnLoadEnd
%(FENCESET)s%(P)s_EventScript_OnLoadEnd:
	end

%(P)s_OnTransition:
	setflag FLAG_HIDE_UNDERTOW_BURN
	setflag FLAG_HIDE_UNDERTOW_SEAL
	setflag FLAG_HIDE_UNDERTOW_VARN
	setflag FLAG_HIDE_UNDERTOW_REIN
	setflag FLAG_HIDE_UNDERTOW_GROUDON
	setflag FLAG_HIDE_UNDERTOW_KYOGRE
	goto_if_lt VAR_ASHEN_STORY, 39, %(P)s_EventScript_Fenced
	setflag FLAG_TEMP_11
	goto_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, %(P)s_EventScript_SetupSeal
	end

%(P)s_EventScript_Fenced::
	setflag FLAG_TEMP_12
	end

%(P)s_EventScript_SetupBurn::
	clearflag FLAG_HIDE_UNDERTOW_BURN
	goto_if_set FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, %(P)s_EventScript_SetupBurnAfter
	clearflag FLAG_HIDE_UNDERTOW_VARN
	end

%(P)s_EventScript_SetupBurnAfter::
	goto_if_set FLAG_ASHEN_GROUDON_CAUGHT, %(P)s_EventScript_SetupEnd
	clearflag FLAG_HIDE_UNDERTOW_GROUDON
	end

%(P)s_EventScript_SetupSeal::
	clearflag FLAG_HIDE_UNDERTOW_SEAL
	goto_if_set FLAG_ASHEN_UNDERTOW_BOSS_BEATEN, %(P)s_EventScript_SetupSealAfter
	clearflag FLAG_HIDE_UNDERTOW_REIN
	end

%(P)s_EventScript_SetupSealAfter::
	goto_if_set FLAG_ASHEN_KYOGRE_CAUGHT, %(P)s_EventScript_SetupEnd
	clearflag FLAG_HIDE_UNDERTOW_KYOGRE
%(P)s_EventScript_SetupEnd::
	end

@ ---------------- before the Requiem: Halcyon's fence ----------------
%(P)s_EventScript_Fence::
	goto_if_ge VAR_ASHEN_STORY, 39, %(P)s_EventScript_FenceGone
	msgbox %(P)s_Text_Fence, MSGBOX_SIGN
%(P)s_EventScript_FenceGone::
	end

%(P)s_EventScript_Guard::
	msgbox %(P)s_Text_Guard, MSGBOX_NPC
	end

@ ---------------- both endings ----------------
%(P)s_EventScript_Medic::
	lock
	faceplayer
	msgbox %(P)s_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox %(P)s_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_BerthLog::
	msgbox %(P)s_Text_BerthLog, MSGBOX_SIGN
	end

%(P)s_EventScript_Pool::
	goto_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_PoolBurn
	msgbox %(P)s_Text_PoolSeal, MSGBOX_SIGN
	end

%(P)s_EventScript_PoolBurn::
	msgbox %(P)s_Text_PoolBurn, MSGBOX_SIGN
	end

@ ---------------- BURN ----------------
%(P)s_EventScript_Acolyte::
	msgbox %(P)s_Text_Acolyte, MSGBOX_NPC
	end

%(P)s_EventScript_Hesta::
	trainerbattle_single TRAINER_UNDERTOW_HESTA, %(P)s_Text_HestaIntro, %(P)s_Text_HestaDefeat
	msgbox %(P)s_Text_HestaPost, MSGBOX_AUTOCLOSE
	end

%(P)s_EventScript_Corm::
	trainerbattle_single TRAINER_UNDERTOW_CORM, %(P)s_Text_CormIntro, %(P)s_Text_CormDefeat
	msgbox %(P)s_Text_CormPost, MSGBOX_AUTOCLOSE
	end

%(P)s_EventScript_Varn::
	lock
	faceplayer
	msgbox %(P)s_Text_VarnIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_UNDERTOW_VARN, %(P)s_Text_VarnDefeat
	msgbox %(P)s_Text_VarnAfter, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_BAND
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_UNDERTOW_BOSS_BEATEN
	removeobject LOCALID_UNDERTOW_VARN
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	clearflag FLAG_HIDE_UNDERTOW_GROUDON
	addobject LOCALID_UNDERTOW_GROUDON
	playmoncry SPECIES_GROUDON, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox %(P)s_Text_GroudonRises, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_Groudon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_GROUDON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_GROUDON, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(P)s_EventScript_GroudonCaught
	msgbox %(P)s_Text_GroudonStays, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_GroudonCaught::
	setflag FLAG_ASHEN_GROUDON_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- SEAL ----------------
%(P)s_EventScript_Reporter::
	msgbox %(P)s_Text_Reporter, MSGBOX_NPC
	end

%(P)s_EventScript_Skiff::
	trainerbattle_single TRAINER_UNDERTOW_SKIFF, %(P)s_Text_SkiffIntro, %(P)s_Text_SkiffDefeat
	msgbox %(P)s_Text_SkiffPost, MSGBOX_AUTOCLOSE
	end

%(P)s_EventScript_Isolde::
	trainerbattle_single TRAINER_UNDERTOW_ISOLDE, %(P)s_Text_IsoldeIntro, %(P)s_Text_IsoldeDefeat
	msgbox %(P)s_Text_IsoldePost, MSGBOX_AUTOCLOSE
	end

%(P)s_EventScript_Rein::
	lock
	faceplayer
	msgbox %(P)s_Text_ReinIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_UNDERTOW_REIN, %(P)s_Text_ReinDefeat
	msgbox %(P)s_Text_ReinAfter, MSGBOX_DEFAULT
	giveitem ITEM_CHOICE_SPECS
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_UNDERTOW_BOSS_BEATEN
	removeobject LOCALID_UNDERTOW_REIN
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_M_SURF
	delay 30
	clearflag FLAG_HIDE_UNDERTOW_KYOGRE
	addobject LOCALID_UNDERTOW_KYOGRE
	playmoncry SPECIES_KYOGRE, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox %(P)s_Text_KyogreSurfaces, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_Kyogre::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KYOGRE, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KYOGRE, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(P)s_EventScript_KyogreCaught
	msgbox %(P)s_Text_KyogreStays, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_KyogreCaught::
	setflag FLAG_ASHEN_KYOGRE_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

@ ---------------- text ----------------
''' % {'P': P, 'FENCESET': FENCESET}
TEXT = {
    'Fence': BLUE + "A HALCYON chain fence blocks the tunnel. PRIVATE BERTH. DIRECTOR'S STAFF ONLY.|Beyond it, water slaps against stone in the dark.",
    'Guard': "HALCYON SECURITY. Private property. The Director's berth is closed until further notice. Whatever that sound is, it's not your business.",
    'Medic': "MEDIC: LANTERN PRESS. Nobody was meant to find this place. Let me patch your team up first.",
    'MedicDone': "MEDIC: There. Watch your footing. The tide still comes in down here.",
    'BerthLog': BLUE + "A mooring ring, and a HALCYON logbook nailed beside it.|DIRECTOR'S LAUNCH. Fuelled 02:40. Bags aboard 02:55. Departure: ...|The last line is blank. The tide came in at 03:12, and the launch is still tied to the ring, under the water.",
    'PoolBurn': BLUE + "The tide pool steams. Something under the water is very, very hot.",
    'PoolSeal': BLUE + "The tide pool is black and still. It goes down further than the light does.",
    'Acolyte': "The HIGH KINDLER went below with the Director's chains. He says even the sea will burn for Cinderhall.",
    'HestaIntro': "The Director built a back door to the sea. We'll seal it with fire!",
    'HestaDefeat': "The flame gutters...",
    'HestaPost': "He packed his bags before the Core went. He knew. He always knew.",
    'CormIntro': "The ash monks keep vigil here now. Turn back, or be tempered!",
    'CormDefeat': "Tempered, and found wanting.",
    'CormPost': "The HIGH KINDLER waits at the berth. The water hisses where he stands.",
    'VarnIntro': "VARN: So the CHAMPION found Thane's little exit too.|Fuelled at 02:40. Half an hour before the override. He was going to sail away while we burned.|I'll melt his moorings into a relic for the Hearth. Stand aside, or burn with them!",
    'VarnDefeat': "The fire answers you, not me...",
    'VarnAfter': "VARN: Take this. A kindler's grip. I won't need it where the Covenant sends me now.",
    'GroudonRises': BLUE + "The pool boils over! A giant shape climbs out of the steam!",
    'GroudonStays': BLUE + "GROUDON settles back by the boiling pool. It isn't going anywhere.",
    'Reporter': "LANTERN PRESS. Halcyon's salvage crew got here first. They're sinking the logbooks, but we've got photos.",
    'SkiffIntro': "Salvage crew! Anything we pull out of this water belongs to HALCYON!",
    'SkiffDefeat': "Washed out...",
    'SkiffPost': "The lawyer's paying triple. Says the berth was never here.",
    'IsoldeIntro': "Audit in progress. You are not on my list, and this room does not exist.",
    'IsoldeDefeat': "That will not appear in my report.",
    'IsoldePost': "COUNSEL REIN is shredding the launch papers at the berth. Insurance, she says.",
    'ReinIntro': "REIN: The CHAMPION. Of course.|That logbook proves the Director planned to run. Our insurers would call it foreknowledge, and they would be right.|So it goes into the sea, with the launch. Nothing personal. It's just liability.",
    'ReinDefeat': "Objection... overruled.",
    'ReinAfter': "REIN: Keep the logbook. Keep these too. I'd rather testify than drown for HALCYON.",
    'KyogreSurfaces': BLUE + "The tide pool swells! The sea rushes in, and something vast surfaces!",
    'KyogreStays': BLUE + "KYOGRE sinks back into the pool, watching you.",
}
S += ''.join(text('%s_Text_%s' % (P, k), v) + '\n' for k, v in TEXT.items())
wr('data/maps/%s/scripts.inc' % P, S)
print('ok')
