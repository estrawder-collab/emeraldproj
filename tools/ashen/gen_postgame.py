"""Ashen Requiem postgame waters + the Storm Lantern. Run once from repo root (after gen_league.py).

Main story: the Lantern Press editor hands over the STORM LANTERN with the manifest scene (story 17); the Catacombs
under the Old Quarter (badge 7) are now dark caves the lantern lights.

Postgame (story 39, after the Requiem choice): Ilse waits on the Halcyon Spire beach with the REBREATHER and the
GRAPPLE WINCH. Halcyon Spire's east shore joins
  HalcyonBay (Route 128 layout)  -- dive at the deep water --> HalcyonBay_Underwater (Underwater Route 128)
    -> SunkenIntake_Underwater (Underwater Seafloor Cavern) -> surface into SunkenIntake (Seafloor Cavern entrance, dark):
       the cemented Halcyon crate holding the CORE's control recorder.
  HalcyonBay's east edge -> Spillway (Ever Grande City layout): climb the falls; Suicune drinks at the spillway head.
"""
import json, re, os, copy

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

def obj(lid, gfx, x, y, move, script, flag='0', elev=3):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev,
            'movement_type': move, 'movement_range_x': 0, 'movement_range_y': 0,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag, elev=3):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': elev,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
def warp(x, y, dest, wid): return {'x': x, 'y': y, 'elevation': 0, 'dest_map': dest, 'dest_warp_id': str(wid)}
def sign(x, y, script, elev=0, facing='BG_EVENT_PLAYER_FACING_ANY'):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': elev, 'player_facing_dir': facing, 'script': script}
def conn(direction, m, offset): return {'map': m, 'offset': offset, 'direction': direction}
def header(mid, name, layout, music, mapsec, mtype, conns=None, show=True, flash=False, weather='WEATHER_NONE'):
    return {'id': mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
            'region_map_section': mapsec, 'requires_flash': flash, 'weather': weather, 'map_type': mtype,
            'allow_cycling': False, 'allow_escaping': False, 'allow_running': True, 'show_map_name': show,
            'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': conns}
def write_map(h, objs=(), warps=(), bgs=(), coords=()):
    h.update({'object_events': list(objs), 'warp_events': list(warps), 'coord_events': list(coords), 'bg_events': list(bgs)})
    wj('data/maps/%s/map.json' % h['name'], h)

def vanilla_bgs(name):
    return [b for b in json.load(open('data/maps/%s/map.json' % name))['bg_events'] if b['type'] == 'hidden_item']

# ---------------- flags ----------------
FLAGS = {0x270: ('FLAG_HIDE_SPIRE_ILSE', 'Ilse on the Halcyon Spire beach (postgame only, set/cleared on transition)'),
         0x271: ('FLAG_RECEIVED_DIVE_TOOLS', 'Rebreather + Grapple Winch from Ilse'),
         0x272: ('FLAG_ASHEN_FOUND_RECORDER', 'opened the Halcyon crate in the Sunken Intake (Core control recorder)'),
         0x273: ('FLAG_ASHEN_SUICUNE_CAUGHT', 'Suicune at the spillway head caught (hides it)'),
         0x274: ('FLAG_ITEM_HALCYON_BAY_PP_MAX', 'item ball'),
         0x275: ('FLAG_ITEM_SPILLWAY_ABILITY_PATCH', 'item ball'),
         0x276: ('FLAG_ITEM_SUNKEN_INTAKE_GOLD_BOTTLE_CAP', 'item ball')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- main story: dark Catacombs ----------------
for m in ('Catacombs_B1F', 'Catacombs_B2F'):
    p = 'data/maps/%s/map.json' % m; d = json.load(open(p)); d['requires_flash'] = True; wj(p, d)

# ---------------- Halcyon Spire: east shore joins the bay, Ilse on the beach ----------------
p = 'data/maps/HalcyonSpire/map.json'; d = json.load(open(p))
d['connections'] = [c for c in d['connections'] if c['map'] != 'MAP_HALCYON_BAY'] + [conn('right', 'MAP_HALCYON_BAY', 0)]
d['object_events'] = [o for o in d['object_events'] if o['local_id'] != 'LOCALID_SPIRE_BEACH_ILSE'] + \
    [obj('LOCALID_SPIRE_BEACH_ILSE', 'OBJ_EVENT_GFX_EXPERT_F', 62, 34, 'MOVEMENT_TYPE_FACE_RIGHT',
         'HalcyonSpire_EventScript_BeachIlse', 'FLAG_HIDE_SPIRE_ILSE')]
wj(p, d)

# ---------------- Halcyon Bay (Route 128) ----------------
write_map(header('MAP_HALCYON_BAY', 'HalcyonBay', 'LAYOUT_ROUTE128', 'MUS_ROUTE118', 'MAPSEC_HALCYON_BAY', 'MAP_TYPE_OCEAN_ROUTE',
                 [conn('left', 'MAP_HALCYON_SPIRE', 0), conn('right', 'MAP_SPILLWAY', -40), conn('dive', 'MAP_HALCYON_BAY_UNDERWATER', 0)]),
          objs=[item('LOCALID_HALCYON_BAY_PP_MAX', 25, 4, 'ITEM_PP_MAX', 'FLAG_ITEM_HALCYON_BAY_PP_MAX')],
          bgs=vanilla_bgs('Route128'))
write_map(header('MAP_HALCYON_BAY_UNDERWATER', 'HalcyonBay_Underwater', 'LAYOUT_UNDERWATER_ROUTE128', 'MUS_UNDERWATER',
                 'MAPSEC_HALCYON_BAY', 'MAP_TYPE_UNDERWATER', [conn('emerge', 'MAP_HALCYON_BAY', 0)], show=False),
          warps=[warp(38, 26, 'MAP_SUNKEN_INTAKE_UNDERWATER', 0)], bgs=vanilla_bgs('Underwater_Route128'))
write_map(header('MAP_SUNKEN_INTAKE_UNDERWATER', 'SunkenIntake_Underwater', 'LAYOUT_UNDERWATER_SEAFLOOR_CAVERN', 'MUS_UNDERWATER',
                 'MAPSEC_SUNKEN_INTAKE', 'MAP_TYPE_UNDERWATER', show=False),
          warps=[warp(6, 7, 'MAP_HALCYON_BAY_UNDERWATER', 0)])
write_map(header('MAP_SUNKEN_INTAKE', 'SunkenIntake', 'LAYOUT_SEAFLOOR_CAVERN_ENTRANCE', 'MUS_SEALED_CHAMBER', 'MAPSEC_SUNKEN_INTAKE',
                 'MAP_TYPE_UNDERGROUND', flash=True),
          objs=[obj('LOCALID_SUNKEN_INTAKE_CRATE', 'OBJ_EVENT_GFX_MOVING_BOX', 10, 2, 'MOVEMENT_TYPE_NONE', 'SunkenIntake_EventScript_Crate'),
                item('LOCALID_SUNKEN_INTAKE_BOTTLE_CAP', 4, 8, 'ITEM_GOLD_BOTTLE_CAP', 'FLAG_ITEM_SUNKEN_INTAKE_GOLD_BOTTLE_CAP')],
          warps=[warp(10, 18, 'MAP_SUNKEN_INTAKE_UNDERWATER', 0)])

# ---------------- The Spillway (Ever Grande City) ----------------
write_map(header('MAP_SPILLWAY', 'Spillway', 'LAYOUT_EVER_GRANDE_CITY', 'MUS_ROUTE120', 'MAPSEC_SPILLWAY', 'MAP_TYPE_ROUTE',
                 [conn('left', 'MAP_HALCYON_BAY', 40)]),
          objs=[obj('LOCALID_SPILLWAY_SUICUNE', 'OBJ_EVENT_GFX_SPECIES(SUICUNE)', 18, 42, 'MOVEMENT_TYPE_FACE_DOWN',
                    'Spillway_EventScript_Suicune', 'FLAG_ASHEN_SUICUNE_CAUGHT', elev=5),
                obj('LOCALID_SPILLWAY_MEDIC', 'OBJ_EVENT_GFX_NURSE', 27, 49, 'MOVEMENT_TYPE_FACE_DOWN', 'Spillway_EventScript_Medic', elev=5),
                item('LOCALID_SPILLWAY_ABILITY_PATCH', 13, 44, 'ITEM_ABILITY_PATCH', 'FLAG_ITEM_SPILLWAY_ABILITY_PATCH', elev=5)],
          bgs=[sign(19, 43, 'Spillway_EventScript_HeadSign', elev=5), sign(18, 52, 'Spillway_EventScript_OutflowSign', elev=5)])

# ---------------- groups, includes, sections ----------------
NEW = ['HalcyonBay', 'HalcyonBay_Underwater', 'SunkenIntake_Underwater', 'SunkenIntake', 'Spillway']
mg = json.load(open('data/maps/map_groups.json'))
for n in NEW:
    if n not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(n)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
add = ''.join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in NEW)
if add not in es: edit('data/event_scripts.s', anchor, anchor + add)
rs = json.load(open('src/data/region_map/region_map_sections.json'))
ids = {x['id'] for x in rs['map_sections']}
for sid, nm in (('MAPSEC_HALCYON_BAY', 'HALCYON BAY'), ('MAPSEC_SPILLWAY', 'THE SPILLWAY'), ('MAPSEC_SUNKEN_INTAKE', 'SUNKEN INTAKE')):
    if sid not in ids: rs['map_sections'].append({'id': sid, 'name': nm})
wj('src/data/region_map/region_map_sections.json', rs)

# ---------------- wild encounters (postgame levels) ----------------
we = json.load(open('src/data/wild_encounters.json')); grp = we['wild_encounter_groups'][0]
def wm(lo, hi, sp): return {'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp}
sea = [wm(62, 66, 'TENTACRUEL'), wm(62, 66, 'PELIPPER'), wm(63, 67, 'MANTINE'), wm(64, 68, 'WAILORD'), wm(66, 68, 'LAPRAS')]
seafish = [wm(55, 60, 'MAGIKARP'), wm(58, 62, 'TENTACOOL'), wm(60, 64, 'CHINCHOU'), wm(60, 64, 'SHARPEDO'), wm(60, 64, 'LUVDISC'),
           wm(62, 66, 'LANTURN'), wm(62, 66, 'SHARPEDO'), wm(63, 67, 'DHELMISE'), wm(64, 68, 'GYARADOS'), wm(64, 68, 'DRAGALGE')]
deep = [wm(60, 64, 'CLAMPERL'), wm(60, 64, 'CHINCHOU'), wm(62, 66, 'ALOMOMOLA'), wm(63, 67, 'RELICANTH'), wm(65, 68, 'HUNTAIL')]
cave = [wm(62, 63, 'GOLBAT'), wm(62, 63, 'BOLDORE'), wm(62, 64, 'QUAGSIRE'), wm(62, 64, 'SABLEYE'), wm(63, 64, 'CARBINK'),
        wm(63, 64, 'LANTURN'), wm(63, 65, 'CROBAT'), wm(63, 65, 'GIGALITH'), wm(64, 65, 'BARBARACLE'), wm(64, 65, 'CLAWITZER'),
        wm(65, 65, 'DRAPION'), wm(65, 66, 'GOLISOPOD')]
cavewater = [wm(60, 64, 'QUAGSIRE'), wm(60, 64, 'LANTURN'), wm(62, 66, 'WHISCASH'), wm(62, 66, 'SEAKING'), wm(64, 67, 'GOLDUCK')]
fall = [wm(62, 66, 'AZUMARILL'), wm(62, 66, 'GOLDUCK'), wm(63, 67, 'SWANNA'), wm(64, 68, 'POLITOED'), wm(66, 68, 'MILOTIC')]
fallfish = [wm(55, 60, 'MAGIKARP'), wm(58, 62, 'GOLDEEN'), wm(60, 64, 'POLIWHIRL'), wm(60, 64, 'SEAKING'), wm(60, 64, 'BARBOACH'),
            wm(62, 66, 'WHISCASH'), wm(62, 66, 'BASCULIN'), wm(63, 67, 'POLIWRATH'), wm(64, 68, 'GYARADOS'), wm(64, 68, 'MILOTIC')]
new = [{'map': 'MAP_HALCYON_BAY', 'base_label': 'gHalcyonBay', 'water_mons': {'encounter_rate': 4, 'mons': sea},
        'fishing_mons': {'encounter_rate': 30, 'mons': seafish}},
       {'map': 'MAP_HALCYON_BAY_UNDERWATER', 'base_label': 'gHalcyonBayUnderwater', 'water_mons': {'encounter_rate': 4, 'mons': deep}},
       {'map': 'MAP_SUNKEN_INTAKE', 'base_label': 'gSunkenIntake', 'land_mons': {'encounter_rate': 10, 'mons': cave},
        'water_mons': {'encounter_rate': 4, 'mons': cavewater}},
       {'map': 'MAP_SPILLWAY', 'base_label': 'gSpillway', 'water_mons': {'encounter_rate': 4, 'mons': fall},
        'fishing_mons': {'encounter_rate': 30, 'mons': fallfish}}]
names = {e['map'] for e in new}
grp['encounters'] = [e for e in grp['encounters'] if e.get('map') not in names] + new
wj('src/data/wild_encounters.json', we)
print('ok')
