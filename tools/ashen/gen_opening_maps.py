"""Generate Ashen Requiem opening maps in a pokeemerald-expansion repo. Run from repo root."""
import json, os, re, struct, shutil

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(s)

def blocks(path, W, H):
    return list(struct.unpack('<%dH' % (W * H), open(path, 'rb').read()[:W * H * 2]))

def save_blocks(path, arr):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'wb').write(struct.pack('<%dH' % len(arr), *arr))

# ---------- layouts ----------
FLOOR = {0x228, 0x22a}  # deck floor metatiles; vanilla blocks most of them off
deck = blocks('data/layouts/AbandonedShip_Deck/map.bin', 23, 21)
deck = [(v & 0x3FF) | (3 << 12) if (v & 0x3FF) in FLOOR else v for v in deck]
save_blocks('data/layouts/AshenFerryDeck/map.bin', deck)
shutil.copy('data/layouts/AbandonedShip_Deck/border.bin', 'data/layouts/AshenFerryDeck/border.bin')

X0, Y0, DW, DH = 18, 31, 22, 29
slate = blocks('data/layouts/SlateportCity/map.bin', 40, 60)
docks = [slate[(Y0 + y) * 40 + X0 + x] for y in range(DH) for x in range(DW)]
save_blocks('data/layouts/SaltgateDocks/map.bin', docks)
shutil.copy('data/layouts/SlateportCity/border.bin', 'data/layouts/SaltgateDocks/border.bin')

os.makedirs('data/layouts/SaltgateDocks_PlayerFlat', exist_ok=True)
for f in ('map.bin', 'border.bin'):
    shutil.copy('data/layouts/House1/' + f, 'data/layouts/SaltgateDocks_PlayerFlat/' + f)

lj = json.load(open('data/layouts/layouts.json'))
new_layouts = [
    ('LAYOUT_ASHEN_FERRY_DECK', 'AshenFerryDeck', 23, 21, 'gTileset_General', 'gTileset_Facility'),
    ('LAYOUT_SALTGATE_DOCKS', 'SaltgateDocks', DW, DH, 'gTileset_General', 'gTileset_Slateport'),
    ('LAYOUT_SALTGATE_DOCKS_PLAYER_FLAT', 'SaltgateDocks_PlayerFlat', 10, 9, 'gTileset_Building', 'gTileset_GenericBuilding'),
]
existing = {l.get('id') for l in lj['layouts']}
for lid, name, w, h, p, s in new_layouts:
    if lid in existing:
        continue
    lj['layouts'].append({
        'id': lid, 'name': name + '_Layout', 'width': w, 'height': h,
        'primary_tileset': p, 'secondary_tileset': s,
        'border_filepath': 'data/layouts/%s/border.bin' % name,
        'blockdata_filepath': 'data/layouts/%s/map.bin' % name,
        'layout_version': 'emerald'})
wr('data/layouts/layouts.json', json.dumps(lj, indent=2, ensure_ascii=False) + '\n')

# ---------- maps ----------
def obj(lid, gfx, x, y, move, script, flag='0', rx=0, ry=0):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3,
            'movement_type': move, 'movement_range_x': rx, 'movement_range_y': ry,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
            'script': script, 'flag': flag}

def header(mid, name, layout, music, mapsec, weather, mtype, cycling, running, show_name):
    return {'id': mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
            'region_map_section': mapsec, 'requires_flash': False, 'weather': weather,
            'map_type': mtype, 'allow_cycling': cycling, 'allow_escaping': False,
            'allow_running': running, 'show_map_name': show_name,
            'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None}

ferry = header('MAP_ASHEN_FERRY_DECK', 'AshenFerryDeck', 'LAYOUT_ASHEN_FERRY_DECK', 'MUS_SAILING',
               'MAPSEC_LAST_FERRY', 'WEATHER_FOG_HORIZONTAL', 'MAP_TYPE_ROUTE', False, True, False)
ferry.update({
    'object_events': [
        obj('LOCALID_FERRY_FERRYMAN', 'OBJ_EVENT_GFX_SAILOR', 10, 10, 'MOVEMENT_TYPE_FACE_DOWN', 'AshenFerryDeck_EventScript_Ferryman'),
        obj('LOCALID_FERRY_GRUNT_1', 'OBJ_EVENT_GFX_HEX_MANIAC', 21, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0'),
        obj('LOCALID_FERRY_GRUNT_2', 'OBJ_EVENT_GFX_MANIAC', 22, 10, 'MOVEMENT_TYPE_FACE_LEFT', '0x0'),
    ],
    'warp_events': [], 'coord_events': [], 'bg_events': []})

dock = header('MAP_SALTGATE_DOCKS', 'SaltgateDocks', 'LAYOUT_SALTGATE_DOCKS', 'MUS_ABANDONED_SHIP',
              'MAPSEC_SALTGATE_DOCKS', 'WEATHER_VOLCANIC_ASH', 'MAP_TYPE_CITY', True, True, True)
dock.update({
    'object_events': [
        obj('LOCALID_DOCKS_ILSE', 'OBJ_EVENT_GFX_EXPERT_F', 11, 21, 'MOVEMENT_TYPE_FACE_LEFT', 'SaltgateDocks_EventScript_Ilse'),
        obj('LOCALID_DOCKS_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 4, 21, 'MOVEMENT_TYPE_FACE_RIGHT', '0x0', 'FLAG_HIDE_DOCKS_CORIN'),
        obj('LOCALID_DOCKS_DOCKWORKER', 'OBJ_EVENT_GFX_SAILOR', 10, 9, 'MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT', 'SaltgateDocks_EventScript_Dockworker', rx=2),
        obj('LOCALID_DOCKS_SMUGGLER', 'OBJ_EVENT_GFX_MAN_4', 12, 14, 'MOVEMENT_TYPE_FACE_LEFT', 'SaltgateDocks_EventScript_Smuggler'),
    ],
    'warp_events': [
        {'x': 3, 'y': 13, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS_PLAYER_FLAT', 'dest_warp_id': '0'},
    ],
    'coord_events': [],
    'bg_events': [
        {'type': 'sign', 'x': 8, 'y': 7, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
         'script': 'SaltgateDocks_EventScript_WarehouseDoor'},
    ]})

flat = header('MAP_SALTGATE_DOCKS_PLAYER_FLAT', 'SaltgateDocks_PlayerFlat', 'LAYOUT_SALTGATE_DOCKS_PLAYER_FLAT',
              'MUS_ABANDONED_SHIP', 'MAPSEC_SALTGATE_DOCKS', 'WEATHER_NONE', 'MAP_TYPE_INDOOR', False, True, False)
flat.update({
    'object_events': [
        obj('LOCALID_FLAT_LANDLADY', 'OBJ_EVENT_GFX_WOMAN_5', 4, 5, 'MOVEMENT_TYPE_FACE_DOWN', 'SaltgateDocks_PlayerFlat_EventScript_Landlady'),
    ],
    'warp_events': [
        {'x': 3, 'y': 8, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS', 'dest_warp_id': '0'},
        {'x': 4, 'y': 8, 'elevation': 0, 'dest_map': 'MAP_SALTGATE_DOCKS', 'dest_warp_id': '0'},
    ],
    'coord_events': [], 'bg_events': []})

for m in (ferry, dock, flat):
    wr('data/maps/%s/map.json' % m['name'], json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---------- map group ----------
mg = json.load(open('data/maps/map_groups.json'))
G = 'gMapGroup_AshenRequiem'
if G not in mg:
    mg['group_order'].append(G)
    mg[G] = ['AshenFerryDeck', 'SaltgateDocks', 'SaltgateDocks_PlayerFlat']
wr('data/maps/map_groups.json', json.dumps(mg, indent=2, ensure_ascii=False) + '\n')

# ---------- script includes ----------
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/AbandonedShip_Deck/scripts.inc"\n'
inc = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in ('AshenFerryDeck', 'SaltgateDocks', 'SaltgateDocks_PlayerFlat'))
if 'AshenFerryDeck/scripts.inc' not in es:
    assert anchor in es
    es = es.replace(anchor, anchor + inc)
wr('data/event_scripts.s', es)

# ---------- map sections ----------
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {s['id'] for s in rs['map_sections']}
for sid, nm in (('MAPSEC_SALTGATE_DOCKS', 'SALTGATE DOCKS'), ('MAPSEC_LAST_FERRY', 'LAST FERRY')):
    if sid not in ids:
        rs['map_sections'].append({'id': sid, 'name': nm})
wr('src/data/region_map/region_map_sections.json', json.dumps(rs, indent=2, ensure_ascii=False) + '\n')

# ---------- heal location ----------
hl = json.load(open('src/data/heal_locations.json'))
if not any(h['id'] == 'HEAL_LOCATION_SALTGATE_DOCKS' for h in hl['heal_locations']):
    hl['heal_locations'].append({
        'id': 'HEAL_LOCATION_SALTGATE_DOCKS', 'map': 'MAP_SALTGATE_DOCKS', 'x': 3, 'y': 14,
        'respawn_map': 'MAP_SALTGATE_DOCKS_PLAYER_FLAT', 'respawn_npc': 'LOCALID_FLAT_LANDLADY',
        'respawn_x': 4, 'respawn_y': 6})
wr('src/data/heal_locations.json', json.dumps(hl, indent=2, ensure_ascii=False) + '\n')
print('ok')
