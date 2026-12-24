#!/usr/bin/env python3
"""Ashen Requiem postgame: THE HOLDING CAMP on the NORTH STRAND, north of Halcyon Spire (re-runnable, run from the repo root).

The Spire's last free top edge joins a new map, HalcyonNorthStrand (44x40, General + Lilycove like the Spire,
MAPSEC_HALCYON_BAY), over Spire x 31-74 (connection offset 31). The Spire's tree line carries on into the strand's
forest (x 0-30), the sea channel between the city and the Undertow headland (Spire x 62-65 = x 31-34) runs north into a
sheltered bay, and the headland's rock carries on up the east side as a ridge (x 35-43). On the bay's west shore: the
camp where HALCYON held CINDERHALL's survivors for forty days after the ASHFALL ("for decontamination") and had each of them
sign before letting them go. Reached by RAFT: land at the camp's pier (tip 22,14).
  The camp: PROCESSING (Spire house, chained), DORMITORY B (boarded), the INFIRMARY (boarded), the intake board
  ("INTAKE 917 / RELEASED 905 / TRANSFERRED 12"), the landing notice.
  Before the Requiem: empty. BURN: falling ash; Covenant PYRE / HUSH, then CANTOR SELWYN (detainee 214, means to burn
    the camp) -> Rocky Helmet; DARKRAI drifts out of the dormitory's shadow.
  SEAL: rain; Halcyon clerks DUNMORE / PRUE, then REGISTRAR VALE (destroying the intake files under the settlement)
    -> Heavy-Duty Boots; JIRACHI settles over the wall of scratched wishes.
Flags: hide flags are FLAG_TEMP_11-16 (set on every transition), 0x918 boss beaten, 0x919/0x91A caught, 0x91B item ball.
Trainers recycle CEDRIC, IRENE (Burn crew), HUEY, EDMOND (Seal crew), LEONARD (Selwyn), ATHENA (Vale).
Run gen_npc_portraits.py after it (the bosses' pictures), then gen_seam_tiles / gen_border_subst / gen_edge_extend.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, claim_flags
from autotile import Autotiler, vanilla_cells

FL = {'FLAG_ASHEN_CAMP_BOSS_BEATEN': 0x918, 'FLAG_ASHEN_DARKRAI_CAUGHT': 0x919, 'FLAG_ASHEN_JIRACHI_CAUGHT': 0x91A,
      'FLAG_ITEM_NORTH_STRAND_1': 0x91B}
claim_flags(FL, 'the Holding Camp (gen_postgame_camp.py)')
HIDE = {'BURN': 'FLAG_TEMP_11', 'SEAL': 'FLAG_TEMP_12', 'SELWYN': 'FLAG_TEMP_13', 'VALE': 'FLAG_TEMP_14',
        'DARKRAI': 'FLAG_TEMP_15', 'JIRACHI': 'FLAG_TEMP_16'}

# ---------------- trainers ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, iv, itm=None, ability=None, nature=None, moves=()):
    out = '%s%s\nLevel: %d\n' % (sp, ' @ ' + itm if itm else '', lv)
    if ability: out += 'Ability: %s\n' % ability
    if nature: out += 'Nature: %s\n' % nature
    return out + IV(iv) + '\n' + ''.join('- %s\n' % m for m in moves)
def block(name, cls, pic, gender, music, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\n\n'
            % (name, cls, pic, gender, music)) + '\n'.join(mons)
TRAINERS = [
    ('TRAINER_CEDRIC', 'TRAINER_CAMP_PYRE', 'Holding Camp (BURN: Covenant torchbearer)',
     block('PYRE', 'Kindler', 'Kindler', 'Male', 'Intense', [
         mon('Houndoom', 82, 24, 'Glowing Core Shard'), mon('Rapidash', 82, 24), mon('Typhlosion', 83, 24)])),
    ('TRAINER_IRENE', 'TRAINER_CAMP_HUSH', 'Holding Camp (BURN: Covenant mourner)',
     block('HUSH', 'Hex Maniac', 'Hex Maniac', 'Female', 'Suspicious', [
         mon('Banette', 82, 24), mon('Hypno', 82, 24, 'Glowing Rad Stim'), mon('Mismagius', 83, 24)])),
    ('TRAINER_HUEY', 'TRAINER_CAMP_DUNMORE', 'Holding Camp (SEAL: Halcyon records clerk)',
     block('DUNMORE', 'Team Rocket Frlg', 'Scientist Frlg', 'Male', 'Suspicious', [
         mon('Porygon2', 82, 24, 'Eviolite'), mon('Klinklang', 82, 24), mon('Magnezone', 83, 24)])),
    ('TRAINER_EDMOND', 'TRAINER_CAMP_PRUE', 'Holding Camp (SEAL: Halcyon orderly)',
     block('PRUE', 'Team Rocket Frlg', 'Beauty Frlg', 'Female', 'Suspicious', [
         mon('Blissey', 82, 24), mon('Gallade', 82, 24, 'Leftovers'), mon('Alakazam', 83, 24)])),
    ('TRAINER_LEONARD', 'TRAINER_CAMP_SELWYN', 'Holding Camp (BURN: Cantor Selwyn)',
     block('SELWYN', 'Psychic', 'Psychic M', 'Male', 'Intense', [
         mon('Bronzong', 84, 31, 'Leftovers', 'Levitate', 'Relaxed', ('Gyro Ball', 'Earthquake', 'Stealth Rock', 'Hypnosis')),
         mon('Malamar', 84, 31, 'Sitrus Berry', 'Contrary', 'Adamant', ('Superpower', 'Knock Off', 'Psycho Cut', 'Rest')),
         mon('Mismagius', 85, 31, 'Life Orb', 'Levitate', 'Timid', ('Shadow Ball', 'Dazzling Gleam', 'Nasty Plot', 'Mystical Fire')),
         mon('Hydreigon', 85, 31, 'Choice Specs', 'Levitate', 'Modest', ('Draco Meteor', 'Dark Pulse', 'Flamethrower', 'Earth Power')),
         mon('Slowking', 85, 31, 'Colbur Berry', 'Regenerator', 'Calm', ('Psychic', 'Scald', 'Fire Blast', 'Slack Off')),
         mon('Houndoom', 86, 31, 'Molten Core Shard', 'Flash Fire', 'Timid', ('Fire Blast', 'Dark Pulse', 'Sludge Bomb', 'Nasty Plot'))])),
    ('TRAINER_ATHENA', 'TRAINER_CAMP_VALE', 'Holding Camp (SEAL: Registrar Vale)',
     block('VALE', 'Team Rocket Frlg', 'Gentleman', 'Male', 'Suspicious', [
         mon('Porygon-Z', 84, 31, 'Choice Scarf', 'Adaptability', 'Timid', ('Tri Attack', 'Shadow Ball', 'Thunderbolt', 'Ice Beam')),
         mon('Corviknight', 84, 31, 'Leftovers', 'Pressure', 'Impish', ('Brave Bird', 'Body Press', 'Roost', 'Bulk Up')),
         mon('Kingambit', 85, 31, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
         mon('Alakazam', 85, 31, 'Focus Sash', 'Magic Guard', 'Timid', ('Psychic', 'Focus Blast', 'Shadow Ball', 'Energy Ball')),
         mon('Blissey', 85, 31, 'Sitrus Berry', 'Natural Cure', 'Bold', ('Seismic Toss', 'Soft-Boiled', 'Toxic', 'Thunder Wave')),
         mon('Metagross', 86, 31, 'Life Orb', 'Clear Body', 'Jolly', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch'))])),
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
open('src/data/trainers.party', 'w').write(tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % (a, c) for c, a, _, _ in TRAINERS if '#define %s ' % a not in op)
if add:
    op = op.replace('#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ', 1)
    open('include/constants/opponents.h', 'w').write(op)
doc = rd('docs/ashen_requiem/trainer_slots.md')
for c, a, where, _ in TRAINERS:
    if a not in doc: doc += '| %s | %s | %s |\n' % (c, a, where)
open('docs/ashen_requiem/trainer_slots.md', 'w').write(doc)

# ---------------- the layout ----------------
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
W, H = 44, 40
OFFSET = 31                       # Spire x = this map's x + 31
GRASS, WATER = cell(0x001), cell(0x170, 0, 1)
SP_W = 80
spb = struct.unpack('<%dH' % (80 * 40), open('data/layouts/HalcyonSpire/map.bin', 'rb').read())
def spc(x, y): return spb[y * SP_W + x]

land = [[False] * W for _ in range(H)]
def setland(x0, y0, x1, y1, v=True):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): land[y][x] = v
setland(0, 0, 34, 4)              # the north shore under the tree line
setland(0, 0, 17, 39)             # the camp ground (west)
setland(0, 22, 30, 39)            # the forest block that carries the Spire's tree line on
RIDGE = (35, 43)                  # the headland's rock, all the way up the east side

at = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
V, VW, VH = vanilla_cells('data/layouts/Route110/map.bin', 40, 100)
at.learn(V, VW, VH, only=lambda x, y: all(
    (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))
mask = [['L' if land[y][x] and not (RIDGE[0] <= x <= RIDGE[1]) else 'W' for x in range(W)] for y in range(H)]
g = [[WATER] * W for _ in range(H)]
kind = {}
def put(x, y, v, k): g[y][x] = v; kind[(x, y)] = k
for y in range(H):
    for x in range(W):
        p = at.pick(mask, x, y)
        if mask[y][x] == 'L': put(x, y, p if p is not None else GRASS, 'shore' if p is not None else 'ground')
        else: put(x, y, p if p is not None and (p >> 12) == 1 else WATER, 'water')

# trees: two-wide, left halves on ODD x here (= even Spire x, like the Spire's own tree line)
def forest(x0, y0, x1, y1, bottom_continues=False):
    for y in range(y0, y1 + 1):
        top = (y1 - y) % 2 == 1 if bottom_continues else (y - y0) % 2 == 0
        for x in range(x0, x1 + 1):
            h = (x + 1) % 2
            if top: m = (0x1D6, 0x1D7) if y == y0 else (0x1D4, 0x1D5)
            elif y == y1 and not bottom_continues: m = (0x1E6, 0x1E7)
            else: m = (0x1DC, 0x1DD)
            put(x, y, cell(m[h], 1), 'tree')
forest(0, 24, 30, 39, bottom_continues=True)     # meets the Spire's row 0 (tree tops) under row 39
forest(0, 0, 34, 1)                               # the north tree line
forest(0, 2, 2, 21)                               # the west belt (x 0 = the right half of a tree past the edge)
# the ridge: the Undertow headland's columns (Spire x 66-74, rows 0-2) repeated north
for y in range(H):
    r = (y - 40) % 3          # row 39 -> Spire row 2, 38 -> 1, 37 -> 0 ... so row 0 of the Spire follows on
    for x in range(RIDGE[0], RIDGE[1] + 1):
        put(x, y, spc(x + OFFSET, r), 'ridge')

# the camp
PAVE = set()
for y in (14, 15):
    for x in range(4, 18): PAVE.add((x, y))
for (x, y) in PAVE:
    if kind[(x, y)] in ('ground', 'shore'): put(x, y, cell(0x22B if (x * 7 + y) % 5 else 0x233), 'pave')
def stamp(src, ox, oy, w, h, nx, ny):
    for j in range(h):
        for i in range(w):
            v = src(ox + i, oy + j)
            if (v >> 10) & 3 == 0: v = (v & 0x0FFF) | (3 << 12)
            put(nx + i, ny + j, v, 'bldg')
stamp(spc, 40, 9, 4, 4, 4, 9)          # PROCESSING (door 5,12, chained)
stamp(spc, 54, 12, 4, 4, 11, 9)        # DORMITORY B (the Spire's boarded house; door 12,12)
stamp(spc, 40, 9, 4, 4, 11, 17)        # the INFIRMARY (door 12,20, boarded)
DOORS = {'Processing': (5, 12), 'Dormitory': (12, 12), 'Infirmary': (12, 20)}
for (x, y) in DOORS.values(): g[y][x] |= 1 << 10
NOTICE, BOARD, WISHES = (17, 13), (9, 13), (14, 19)
for (x, y) in (NOTICE, BOARD): put(x, y, cell(0x003, 1), 'sign')
for (x0, y0, x1, y1) in ((4, 17, 8, 18), (5, 20, 8, 21), (14, 4, 16, 5)):   # what grew back between the huts
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if kind[(x, y)] == 'ground': put(x, y, cell(0x004), 'flower')
# the pier east into the bay; its tip is open so the raft can land there
for x in range(18, 23):
    tip = x == 22
    for y in (13, 14, 15):
        e = (y - 13)
        m = (0x057, 0x05F, 0x067)[e] if tip else (0x056, 0x05E, 0x066)[e]
        solid = not (e == 1)
        put(x, y, cell(m if not (tip and e == 1) else 0x05E, 1 if solid else 0, 3), 'pier')

LID = 'LAYOUT_HALCYON_NORTH_STRAND'
d = 'data/layouts/HalcyonNorthStrand'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
# border: more forest (left halves on odd x, like the map)
open(d + '/border.bin', 'wb').write(struct.pack('<4H', cell(0x1D5, 1), cell(0x1D4, 1), cell(0x1DD, 1), cell(0x1DC, 1)))
LJ = json.load(open('data/layouts/layouts.json'))
e = {'id': LID, 'name': 'HalcyonNorthStrand_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
     'secondary_tileset': 'gTileset_Lilycove', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# ---------------- the map ----------------
def obj(lid, gfx, x, y, move, script, flag='0', ttype='TRAINER_TYPE_NONE', sight='0', elev=3):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': ttype,
            'trainer_sight_or_berry_tree_id': sight, 'script': script, 'flag': flag}
BOSS = (9, 18)
def T(x, y, gfx, move, alias, flag, sight):
    name = alias[len('TRAINER_CAMP_'):].title()
    return obj('LOCALID_CAMP_' + name.upper(), gfx, x, y, move, 'HalcyonNorthStrand_EventScript_%s' % name, flag,
               'TRAINER_TYPE_NORMAL', str(sight))
objs = [
    T(15, 16, 'OBJ_EVENT_GFX_MAN_4', 'MOVEMENT_TYPE_FACE_UP', 'TRAINER_CAMP_PYRE', HIDE['BURN'], 2),
    T(7, 13, 'OBJ_EVENT_GFX_HEX_MANIAC', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_CAMP_HUSH', HIDE['BURN'], 2),
    T(15, 16, 'OBJ_EVENT_GFX_SCIENTIST_1', 'MOVEMENT_TYPE_FACE_UP', 'TRAINER_CAMP_DUNMORE', HIDE['SEAL'], 2),
    T(7, 13, 'OBJ_EVENT_GFX_WOMAN_2', 'MOVEMENT_TYPE_FACE_DOWN', 'TRAINER_CAMP_PRUE', HIDE['SEAL'], 2),
    obj('LOCALID_CAMP_SELWYN', 'OBJ_EVENT_GFX_PSYCHIC_M', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_RIGHT',
        'HalcyonNorthStrand_EventScript_Selwyn', HIDE['SELWYN']),
    obj('LOCALID_CAMP_VALE', 'OBJ_EVENT_GFX_GENTLEMAN', BOSS[0], BOSS[1], 'MOVEMENT_TYPE_FACE_RIGHT',
        'HalcyonNorthStrand_EventScript_Vale', HIDE['VALE']),
    obj('LOCALID_CAMP_DARKRAI', 'OBJ_EVENT_GFX_SPECIES(DARKRAI)', BOSS[0], BOSS[1] + 2, 'MOVEMENT_TYPE_FACE_RIGHT',
        'HalcyonNorthStrand_EventScript_Darkrai', HIDE['DARKRAI']),
    obj('LOCALID_CAMP_JIRACHI', 'OBJ_EVENT_GFX_SPECIES(JIRACHI)', BOSS[0], BOSS[1] + 2, 'MOVEMENT_TYPE_FACE_RIGHT',
        'HalcyonNorthStrand_EventScript_Jirachi', HIDE['JIRACHI']),
    obj('LOCALID_CAMP_ITEM', 'OBJ_EVENT_GFX_ITEM_BALL', 31, 3, 'MOVEMENT_TYPE_LOOK_AROUND', 'Common_EventScript_FindItem',
        'FLAG_ITEM_NORTH_STRAND_1', sight='ITEM_PP_MAX'),
]
def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}
bgs = [sign(NOTICE[0], NOTICE[1], 'HalcyonNorthStrand_EventScript_Notice'),
       sign(BOARD[0], BOARD[1], 'HalcyonNorthStrand_EventScript_Board'),
       sign(WISHES[0], WISHES[1], 'HalcyonNorthStrand_EventScript_Wishes')] + \
      [sign(x, y, 'HalcyonNorthStrand_EventScript_%sDoor' % k) for k, (x, y) in DOORS.items()]
m = {'id': 'MAP_HALCYON_NORTH_STRAND', 'name': 'HalcyonNorthStrand', 'layout': LID, 'music': 'MUS_ASHEN_MEMORIAL',
     'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_HALCYON_BAY', 'requires_flash': False,
     'weather': 'WEATHER_NONE', 'map_type': 'MAP_TYPE_ROUTE', 'allow_cycling': False, 'allow_escaping': False,
     'allow_running': True, 'show_map_name': True, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL',
     'connections': [{'map': 'MAP_HALCYON_SPIRE', 'offset': -OFFSET, 'direction': 'down'}],
     'object_events': objs, 'warp_events': [], 'coord_events': [], 'bg_events': bgs}
os.makedirs('data/maps/HalcyonNorthStrand', exist_ok=True)
wj('data/maps/HalcyonNorthStrand/map.json', m)
SP = 'data/maps/HalcyonSpire/map.json'
sj = json.load(open(SP))
sj['connections'] = [c for c in sj['connections'] if c['map'] != 'MAP_HALCYON_NORTH_STRAND'] + \
    [{'map': 'MAP_HALCYON_NORTH_STRAND', 'offset': OFFSET, 'direction': 'up'}]
wj(SP, sj)

# ---------------- scripts ----------------
P = 'HalcyonNorthStrand_'
def trainer(name, intro, defeat, after):
    alias = 'TRAINER_CAMP_' + name.upper()
    s = '%sEventScript_%s::\n' % (P, name)
    s += '\ttrainerbattle_single %s, %sText_%sIntro, %sText_%sDefeat\n' % (alias, P, name, P, name)
    s += '\tmsgbox %sText_%sAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % (P, name)
    return s + textblock(P + 'Text_%sIntro' % name, intro) + textblock(P + 'Text_%sDefeat' % name, defeat) + \
        textblock(P + 'Text_%sAfter' % name, after)

def boss(name, legend, item, intro, defeat, after, rises):
    return '''%(P)sEventScript_%(n)s::
	lock
	faceplayer
	msgbox %(P)sText_%(n)sIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CAMP_%(N)s, %(P)sText_%(n)sDefeat
	msgbox %(P)sText_%(n)sAfter, MSGBOX_DEFAULT
	giveitem %(i)s
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_ASHEN_CAMP_BOSS_BEATEN
	removeobject LOCALID_CAMP_%(N)s
	call %(P)sEventScript_SetLegends
	addobject LOCALID_CAMP_%(L)s
	fadescreen FADE_FROM_BLACK
	delay 30
	playmoncry SPECIES_%(L)s, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox %(P)sText_%(n)sRises, MSGBOX_DEFAULT
	release
	end

''' % {'P': P, 'n': name, 'N': name.upper(), 'i': item, 'L': legend} + \
        textblock(P + 'Text_%sIntro' % name, intro) + textblock(P + 'Text_%sDefeat' % name, defeat) + \
        textblock(P + 'Text_%sAfter' % name, after) + textblock(P + 'Text_%sRises' % name, BLUE + rises)

def legend(mon_, sp):
    return '''%(P)sEventScript_%(m)s::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_%(S)s, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_%(S)s, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, %(P)sEventScript_%(m)sCaught
	msgbox %(P)sText_%(m)sStays, MSGBOX_DEFAULT
	release
	end

%(P)sEventScript_%(m)sCaught::
	setflag FLAG_ASHEN_%(S)s_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

''' % {'P': P, 'm': mon_, 'S': sp}

head = '''@ Ashen Requiem postgame: THE HOLDING CAMP on the north strand, north of Halcyon Spire.
@ Generated by tools/ashen/gen_postgame_camp.py (re-run it rather than editing by hand).

%(P)sMapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(P)sOnTransition
	.byte 0

%(P)sOnTransition:
	setflag %(B)s
	setflag %(S)s
	setflag %(SW)s
	setflag %(V)s
	call %(P)sEventScript_SetLegends
	goto_if_set FLAG_REQUIEM_BURN, %(P)sEventScript_SetupBurn
	goto_if_set FLAG_REQUIEM_SEAL, %(P)sEventScript_SetupSeal
	end

%(P)sEventScript_SetupBurn::
	setweather WEATHER_VOLCANIC_ASH
	clearflag %(B)s
	goto_if_set FLAG_ASHEN_CAMP_BOSS_BEATEN, %(P)sEventScript_SetupEnd
	clearflag %(SW)s
	end

%(P)sEventScript_SetupSeal::
	setweather WEATHER_RAIN
	clearflag %(S)s
	goto_if_set FLAG_ASHEN_CAMP_BOSS_BEATEN, %(P)sEventScript_SetupEnd
	clearflag %(V)s
%(P)sEventScript_SetupEnd::
	end

%(P)sEventScript_SetLegends::
	setflag %(D)s
	setflag %(J)s
	goto_if_unset FLAG_ASHEN_CAMP_BOSS_BEATEN, Common_EventScript_NopReturn
	call_if_set FLAG_REQUIEM_BURN, %(P)sEventScript_ShowDarkrai
	call_if_set FLAG_REQUIEM_SEAL, %(P)sEventScript_ShowJirachi
	return

%(P)sEventScript_ShowDarkrai::
	goto_if_set FLAG_ASHEN_DARKRAI_CAUGHT, Common_EventScript_NopReturn
	clearflag %(D)s
	return

%(P)sEventScript_ShowJirachi::
	goto_if_set FLAG_ASHEN_JIRACHI_CAUGHT, Common_EventScript_NopReturn
	clearflag %(J)s
	return

%(P)sEventScript_ProcessingDoor::
	msgbox %(P)sText_ProcessingDoor, MSGBOX_SIGN
	end

%(P)sEventScript_DormitoryDoor::
	msgbox %(P)sText_DormitoryDoor, MSGBOX_SIGN
	end

%(P)sEventScript_InfirmaryDoor::
	msgbox %(P)sText_InfirmaryDoor, MSGBOX_SIGN
	end

%(P)sEventScript_Notice::
	msgbox %(P)sText_Notice, MSGBOX_SIGN
	end

%(P)sEventScript_Wishes::
	lockall
	msgbox %(P)sText_Wishes, MSGBOX_DEFAULT
	releaseall
	end

%(P)sEventScript_Board::
	lockall
	msgbox %(P)sText_Board, MSGBOX_DEFAULT
	call_if_set FLAG_REQUIEM_BURN, %(P)sEventScript_BoardBurn
	call_if_set FLAG_REQUIEM_SEAL, %(P)sEventScript_BoardSeal
	releaseall
	end

%(P)sEventScript_BoardBurn::
	msgbox %(P)sText_BoardBurn, MSGBOX_DEFAULT
	return

%(P)sEventScript_BoardSeal::
	msgbox %(P)sText_BoardSeal, MSGBOX_DEFAULT
	return

''' % {'P': P, 'B': HIDE['BURN'], 'S': HIDE['SEAL'], 'SW': HIDE['SELWYN'], 'V': HIDE['VALE'], 'D': HIDE['DARKRAI'],
       'J': HIDE['JIRACHI']}
out = [head]
out.append(textblock(P + 'Text_ProcessingDoor', BLUE + '"PROCESSING." The door is chained. Someone has scratched under the sign: "sign here, forget there".'))
out.append(textblock(P + 'Text_DormitoryDoor', BLUE + '"DORMITORY B. 300 COTS." The windows are boarded from the outside.'))
out.append(textblock(P + 'Text_InfirmaryDoor', BLUE + '"INFIRMARY." Boarded shut. The paint on the door has blistered in the salt air.'))
out.append(textblock(P + 'Text_Notice', BLUE + '"HALCYON DECONTAMINATION CENTRE, NORTH STRAND. Residents of CINDERHALL: remain inside the fence. Your cooperation keeps you safe."'))
out.append(textblock(P + 'Text_Wishes', BLUE + 'The wall of the infirmary is covered in scratched words. "LET ME GO HOME." "TELL MY SISTER I\'M ALIVE." "NEXT YEAR, SOMEWHERE ELSE."|Hundreds of them, as high as a hand could reach.'))
out.append(textblock(P + 'Text_Board', BLUE + 'The intake board. "INTAKE: 917. RELEASED: 905. TRANSFERRED: 12."|Below it, in pencil: "Released means you signed. Transferred means nobody saw you again."'))
out.append(textblock(P + 'Text_BoardBurn', BLUE + 'Twelve Covenant candles stand in a row under the board, burned down to stubs.'))
out.append(textblock(P + 'Text_BoardSeal', BLUE + 'A Lantern Press note is pinned over the numbers: "We found the twelve. Hospital wards, OLD QUARTER. Their families have been told."'))
# BURN
out.append(trainer('Pyre', 'Forty days they kept people here behind a fence. Tonight the fence burns, and the huts with it.', 'My torch... went out.', 'The CANTOR was a prisoner here. Number 214. He gets the first light.'))
out.append(trainer('Hush', 'Quiet. We\'re reading the names before the fire. Don\'t make me stop you.', 'The names can wait...', 'Every wall in that dormitory has someone\'s days scratched on it. Forty lines each.'))
out.append(boss('Selwyn', 'DARKRAI', 'ITEM_ROCKY_HELMET',
                'I was number 214. Forty days behind this fence, signing whatever they put in front of me.|The Covenant says fire cleans. I say fire REMEMBERS. Tonight this camp burns, and every dream I had in here goes with it.|Stop me, if you think the fence should keep standing.',
                '...So the nightmares stay. Fine.',
                'Take the helmet. They made us wear them on the boats, so we couldn\'t see where they were taking us.|Burn it or don\'t. I\'m done counting days.',
                'As the last candle gutters, a shadow peels away from the dormitory wall and drifts across the yard, as if the camp\'s bad dreams had found a shape.'))
# SEAL
out.append(trainer('Dunmore', 'HALCYON RECORDS. This site is closed while files are processed. Leave the strand.', 'Filed under: lost.', 'REGISTRAR VALE has the intake ledgers. They\'re to be shredded by tonight.'))
out.append(trainer('Prue', 'I was an orderly here. Eight years ago. I\'m only here to carry boxes this time, I swear.', 'Fine... fine.', 'Nobody asked us anything either. We just handed out the forms.'))
out.append(boss('Vale', 'JIRACHI', 'ITEM_HEAVY_DUTY_BOOTS',
                'Registrar VALE, HALCYON RECORDS. Under the Renewal settlement, these intake files are to be destroyed.|Nine hundred signatures. Forty days. Twelve transfers. On paper, none of it happened.|You\'ll have to battle me for them. I don\'t lose arguments about paperwork.',
                '...Then the files are yours. And the PRESS\'s, I suppose.',
                'The boots came from the supply hut. They had the detainees walk the strand barefoot for a month.|Take the files to WREN. Somebody should read all nine hundred names.',
                'Something small and bright drifts down out of the rain and settles in the yard, over the wall of scratched wishes.'))
out.append(legend('Darkrai', 'DARKRAI'))
out.append(legend('Jirachi', 'JIRACHI'))
out.append(textblock(P + 'Text_DarkraiStays', BLUE + 'DARKRAI sinks back into the dormitory\'s shadow, waiting.'))
out.append(textblock(P + 'Text_JirachiStays', BLUE + 'JIRACHI floats over the wishes, reading them one by one.'))
open('data/maps/HalcyonNorthStrand/scripts.inc', 'w').write(''.join(out))

mg = json.load(open('data/maps/map_groups.json'))
if 'HalcyonNorthStrand' not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append('HalcyonNorthStrand')
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/HalcyonBreakwater/scripts.inc"\n'
if 'data/maps/HalcyonNorthStrand/scripts.inc' not in es:
    assert es.count(anchor) == 1
    es = es.replace(anchor, anchor + '\t.include "data/maps/HalcyonNorthStrand/scripts.inc"\n')
    open('data/event_scripts.s', 'w').write(es)
print('ok')
