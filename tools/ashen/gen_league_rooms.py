"""The League rooms on their own floor plans (League redesign). Run from repo root. Re-runnable (reads the vanilla
Ever Grande layouts, which it never writes).

ELITE ROOMS: LAYOUT_ASHEN_ELITE_SABLE/MOIRA/VERA/VARRICK, 17x20 each, one plan drawn in Sidney's metatiles and
translated to each Elite's own family (cell-by-cell match against the vanilla rooms): the spotlit wall with the exit
door at x 7-9 (opening 8,1-2), the arena at x 6-10 rows 4-9 (Elite on 8,5), tall capsules against both walls (rows
4-9) and a second pair standing in the room (rows 10-15), the floor edge, the lower wall and the entry (doors 7-9,
18-19; warp 8,19). The shared scripts in data/scripts/elite_four.inc are rewritten for these coordinates (walk in =
6 steps up, as before).
HALLS: LAYOUT_ASHEN_LEAGUE_HALL 15x14 (halls 1-3 and 5) and _HALL_LONG 15x24 (hall 4): the stairs climb on the west
side (x 1-5) to a landing, then the way runs east to the door at 11,2 (warp 1); the stair foot (2-4, last row) is
warps 0/2/3.
"""
import json, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_shores import grid

def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
LJ = json.load(open('data/layouts/layouts.json'))
LID = {l['id']: l for l in LJ['layouts'] if 'id' in l}
def vload(lid):
    l = LID[lid]; return grid(open(l['blockdata_filepath'], 'rb').read(), l['width'], l['height']), l

# ---------------- Elite rooms
VS, _ = vload('LAYOUT_EVER_GRANDE_CITY_SIDNEYS_ROOM')
W, H = 17, 20
T = [[None] * W for _ in range(H)]            # Sidney metatile ids
DOOR = (7, 9); CX = 8
for x in range(W):
    if DOOR[0] <= x <= DOOR[1]:
        T[0][x], T[1][x], T[2][x] = 0x208, 0x201 + x - DOOR[0], 0x209 + x - DOOR[0]
    else:
        alt = (x % 2 == 0) if x < DOOR[0] else ((x - DOOR[1] - 1) % 2 == 1)
        T[0][x], T[1][x], T[2][x] = (0x20F, 0x205, 0x20D) if alt else (0x207, 0x204, 0x20C)
    T[3][x] = 0x228 if DOOR[0] <= x <= DOOR[1] else 0x212
for y in range(4, 16):
    for x in range(W): T[y][x] = 0x22C
for y in range(6):                               # arena (vanilla x 4-8, rows 4-9)
    for x in range(5): T[4 + y][6 + x] = VS[4 + y][4 + x][0]
def capsule(x0, side):                           # side 0 = vanilla left pair (x 0-1), 1 = right pair (x 11-12)
    def put(y0):
        for y in range(6):
            for k in range(2): T[y0 + y][x0 + k] = VS[4 + y][(0 if side == 0 else 11) + k][0]
    return put
capsule(0, 0)(4); capsule(15, 1)(4); capsule(3, 0)(10); capsule(12, 1)(10)
for x in range(W): T[16][x] = 0x211
T[16][0] = 0x239
ENT = (7, 9)
for x in range(W):
    if ENT[0] - 1 <= x <= ENT[1] + 1: T[17][x] = 0x208
    else:
        alt = (x % 2 == 0) if x < ENT[0] else ((x - ENT[1] - 2) % 2 == 0)
        T[17][x] = 0x207 if alt else 0x20F
    if ENT[0] <= x <= ENT[1]: T[18][x], T[19][x] = 0x22C, 0x234
    elif x == ENT[0] - 1: T[18][x], T[19][x] = 0x2E5, 0x2E6
    elif x == ENT[1] + 1: T[18][x], T[19][x] = 0x2D7, 0x2DF
    else:
        alt = (x % 2 == 0) if x < ENT[0] else ((x - ENT[1] - 2) % 2 == 0)
        T[18][x], T[19][x] = (0x2D5, 0x348) if alt else (0x2D6, 0x349)
ROOMS = [('SIDNEYS_ROOM', 'SABLE', 'EverGrandeCity_SidneysRoom'), ('PHOEBES_ROOM', 'MOIRA', 'EverGrandeCity_PhoebesRoom'),
         ('GLACIAS_ROOM', 'VERA', 'EverGrandeCity_GlaciasRoom'), ('DRAKES_ROOM', 'VARRICK', 'EverGrandeCity_DrakesRoom')]
def save(lid, name, d, rows, w, h, like):
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (w * h), *[v for r in rows for v in r]))
    open(d + '/border.bin', 'wb').write(open(LID[like]['border_filepath'], 'rb').read())
    e = {'id': lid, 'name': name, 'width': w, 'height': h, 'primary_tileset': LID[like]['primary_tileset'],
         'secondary_tileset': LID[like]['secondary_tileset'], 'border_filepath': d + '/border.bin',
         'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
for vname, who, mapname in ROOMS:
    VR, _ = vload('LAYOUT_EVER_GRANDE_CITY_' + vname)
    tr, attr = {}, {}
    for y in range(14):
        for x in range(13):
            tr.setdefault(VS[y][x][0], VR[y][x][0]); attr.setdefault(VR[y][x][0], VR[y][x][1:])
    for m in range(0x200, 0x360): attr.setdefault(m, None)
    rows = []
    for y in range(H):
        r = []
        for x in range(W):
            m = tr.get(T[y][x], T[y][x])
            a = attr.get(m)
            if a is None:                       # pieces only Sidney's room has (shared ones): Sidney's attributes
                a = next((VS[yy][xx][1:] for yy in range(14) for xx in range(13) if VS[yy][xx][0] == T[y][x]), (1, 0))
            r.append(cell(m, a[0], a[1]))
        rows.append(r)
    lid = 'LAYOUT_ASHEN_ELITE_' + who
    save(lid, 'AshenElite%s_Layout' % who.title(), 'data/layouts/AshenElite%s' % who.title(), rows, W, H,
         'LAYOUT_EVER_GRANDE_CITY_' + vname)
    p = 'data/maps/%s/map.json' % mapname; m = json.load(open(p)); m['layout'] = lid
    m['object_events'][0]['x'], m['object_events'][0]['y'] = CX, 5
    m['warp_events'][0]['x'], m['warp_events'][0]['y'] = CX, H - 1         # entrance (from the hall below)
    m['warp_events'][1]['x'], m['warp_events'][1]['y'] = CX, 2             # exit door
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# shared scripts
sp = 'data/scripts/elite_four.inc'; s = open(sp).read()
spots = ''.join('\tsetmetatile %d, 2, METATILE_EliteFour_%sSpotlightOff, TRUE\n' % (x, 'Right' if T[2][x] == 0x20D else 'Left')
                for x in range(W) if T[2][x] in (0x20C, 0x20D))
door = '\tsetmetatile %d, 1, METATILE_EliteFour_OpenDoor_Frame, FALSE\n\tsetmetatile %d, 2, METATILE_EliteFour_OpenDoor_Opening, FALSE\n' % (CX, CX)
close = ''.join('\tsetmetatile %d, %d, METATILE_EliteFour_EntryDoor_Closed%s, TRUE\n' % (x, y, 'Top' if y == H - 2 else 'Bottom')
                for y in (H - 2, H - 1) for x in range(ENT[0], ENT[1] + 1))
def body(label, parts):
    global s
    s = re.sub(r'(%s::\n(?:\t(?:applymovement|waitmovement|playse)[^\n]*\n)*)(?:\tsetmetatile[^\n]*\n)+' % label,
               lambda mo: mo.group(1) + ''.join(parts), s, count=1)
body('PokemonLeague_EliteFour_SetAdvanceToNextRoomMetatiles', [door, spots])
body('PokemonLeague_EliteFour_EventScript_WalkInCloseDoor', [close])
body('PokemonLeague_EliteFour_EventScript_ResetAdvanceToNextRoom', [door, close, spots])
body('PokemonLeague_EliteFour_EventScript_CloseDoor', [close])
if not s.startswith('@ Ashen'):
    s = '@ Ashen Requiem: coordinates for the Elite rooms\' own floor plan (tools/ashen/gen_league_rooms.py).\n' + s
open(sp, 'w').write(s)

# ---------------- halls
def hall(h):
    HW = 15; g = [[cell(0x2E7, 1, 0)] * HW for _ in range(h)]
    for x in range(HW): g[0][x] = cell(0x208, 1, 0)
    for x in range(HW):
        if 10 <= x <= 12:
            g[1][x] = cell((0x201, 0x344, 0x203)[x - 10], 1, 0); g[2][x] = cell((0x209, 0x345, 0x20B)[x - 10], 1 if x != 11 else 0, 0)
        else:
            g[1][x] = cell(0x2D5 if x % 2 == 0 else 0x2D6, 1, 0)
            g[2][x] = cell(0x20C if x % 2 == 0 else 0x20D, 1, 0)
        g[3][x] = cell(0x2D1); g[4][x] = cell(0x2D0)
        g[5][x] = cell(0x2DC, 1, 0); g[6][x] = cell(0x2E4, 1, 0)
    for x, m in zip(range(1, 6), (0x2D8, 0x2D9, 0x2DA, 0x2DA, 0x2DB)):
        g[5][x] = cell(m, 1 if m in (0x2D8, 0x2DB) else 0)
    for y in range(6, h):
        for x, m in zip(range(1, 6), (0x2E0, 0x2E1, 0x2E2, 0x2E2, 0x2E3)):
            g[y][x] = cell(m, 1 if m in (0x2E0, 0x2E3) else 0)
    for y in range(8, h - 1, 3):                  # lamps in the dark beside the stairs
        for x in (8, 12): g[y][x] = cell(0x34A, 0, 0) if False else cell(0x34A, 1, 0)
    return g
for lid, name, h, like in (('LAYOUT_ASHEN_LEAGUE_HALL', 'AshenLeagueHall_Layout', 14, 'LAYOUT_EVER_GRANDE_CITY_SHORT_HALL'),
                           ('LAYOUT_ASHEN_LEAGUE_HALL_LONG', 'AshenLeagueHallLong_Layout', 24, 'LAYOUT_EVER_GRANDE_CITY_HALL4')):
    save(lid, name, 'data/layouts/' + name.replace('_Layout', ''), hall(h), 15, h, like)
for n, lid, h in (('Hall1', 'LAYOUT_ASHEN_LEAGUE_HALL', 14), ('Hall2', 'LAYOUT_ASHEN_LEAGUE_HALL', 14),
                  ('Hall3', 'LAYOUT_ASHEN_LEAGUE_HALL', 14), ('Hall5', 'LAYOUT_ASHEN_LEAGUE_HALL', 14),
                  ('Hall4', 'LAYOUT_ASHEN_LEAGUE_HALL_LONG', 24)):
    p = 'data/maps/EverGrandeCity_%s/map.json' % n; m = json.load(open(p)); m['layout'] = lid
    pos = [(3, h - 1), (11, 2), (2, h - 1), (4, h - 1)]
    for w, (x, y) in zip(m['warp_events'], pos): w['x'], w['y'] = x, y
    open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
print('ok')

# ---------------- lobby (LAYOUT_ASHEN_LEAGUE_LOBBY 23x14, PokemonCenter art)
# The nurse's counter keeps its vanilla cells (x 0-6, rows 0-4: heal animation + respawn 3,4); the shop counter moves
# next to it (x 7-12), the League gate to the east (x 14-19, door 16-17,1); no escalator, no floor emblem; a lounge
# of tables, stools and plants; door mat 11-12,13.
VL, _ = vload('LAYOUT_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F')
LW, LH = 23, 14
lob = [[cell(0x240)] * LW for _ in range(LH)]
R = lambda c: cell(c[0], c[1], c[2])
for y in range(5):
    for x in range(7): lob[y][x] = R(VL[y][x])
    for x in range(5): lob[y][7 + x] = R(VL[y][13 + x])       # the shop counter (vanilla x 13-17)
for y in range(3):
    for x in range(6): lob[y][14 + x] = R(VL[y][7 + x])
for y in range(3, 5):
    for x in range(14, 20): lob[y][x] = cell(0x240)
for x in range(20, LW):
    lob[0][x], lob[1][x], lob[2][x] = R(VL[0][15]), R(VL[1][15]), R(VL[2][12])
lob[0][LW - 1], lob[1][LW - 1], lob[2][LW - 1] = R(VL[0][18]), R(VL[1][18]), R(VL[2][18])
lob[0][12], lob[1][12], lob[2][12] = R(VL[0][15]), R(VL[1][15]), R(VL[2][12])
lob[3][12], lob[4][12] = cell(0x240), cell(0x240)
lob[0][13], lob[1][13], lob[2][13] = R(VL[0][15]), R(VL[1][15]), R(VL[2][12])
for y in range(5, LH - 1):
    lob[y][0] = R(VL[5][0]); lob[y][LW - 1] = R(VL[5][18])
lob[LH - 1] = [cell(0x240)] * LW
lob[LH - 1][0], lob[LH - 1][LW - 1] = R(VL[11][0]), R(VL[11][18])
lob[LH - 1][11], lob[LH - 1][12] = R(VL[11][9]), R(VL[11][10])
def table(x, y):                                          # 2x2 table (vanilla 3-4,10-11) with stools
    lob[y][x], lob[y][x + 1], lob[y + 1][x], lob[y + 1][x + 1] = R(VL[10][3]), R(VL[10][4]), R(VL[11][3]), R(VL[11][4])
    lob[y][x - 1] = R(VL[9][3]); lob[y + 1][x + 2] = R(VL[10][5])
for x, y in ((3, 8), (8, 10), (18, 7)): table(x, y)
for x, y in ((1, 11), (2, 11), (21, 11), (21, 5)):        # plants
    lob[y][x] = R(VL[10][1])
for x in range(1, 7): lob[5][x] = R(VL[4][1]) if x < 6 else cell(0x240)
save('LAYOUT_ASHEN_LEAGUE_LOBBY', 'AshenLeagueLobby_Layout', 'data/layouts/AshenLeagueLobby', lob, LW, LH,
     'LAYOUT_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F')
p = 'data/maps/EverGrandeCity_PokemonLeague_1F/map.json'; m = json.load(open(p)); m['layout'] = 'LAYOUT_ASHEN_LEAGUE_LOBBY'
GATE = 16
for o in m['object_events']:
    if o.get('local_id') == 'LOCALID_LEAGUE_GUARD_1': o['x'], o['y'] = GATE - 1, 2
    elif o.get('local_id') == 'LOCALID_LEAGUE_GUARD_2': o['x'], o['y'] = GATE + 2, 2
    elif o['graphics_id'] == 'OBJ_EVENT_GFX_MART_EMPLOYEE': o['x'], o['y'] = 10, 2
for w, (x, y) in zip(m['warp_events'], ((11, LH - 1), (12, LH - 1), (GATE, 1), (GATE + 1, 1))): w['x'], w['y'] = x, y
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
sp = 'data/maps/EverGrandeCity_PokemonLeague_1F/scripts.inc'; s = open(sp).read()
s = re.sub(r'setobjectxyperm LOCALID_LEAGUE_GUARD_1, \d+, \d+', 'setobjectxyperm LOCALID_LEAGUE_GUARD_1, %d, 2' % GATE, s)
s = re.sub(r'setobjectxyperm LOCALID_LEAGUE_GUARD_2, \d+, \d+', 'setobjectxyperm LOCALID_LEAGUE_GUARD_2, %d, 2' % (GATE + 1), s)
s = re.sub(r'call_if_ge VAR_TEMP_0, \d+, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromRight',
           'call_if_ge VAR_TEMP_0, %d, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromRight' % (GATE + 2), s)
s = re.sub(r'call_if_le VAR_TEMP_0, \d+, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromLeft',
           'call_if_le VAR_TEMP_0, %d, EverGrandeCity_PokemonLeague_1F_EventScript_PlayerMoveToFrontFromLeft' % (GATE - 1), s)
open(sp, 'w').write(s)

# ---------------- Champion's hall: the octagon widened (LAYOUT_ASHEN_CHAMPION 19x13): three columns added on each
# side of the walk (vanilla columns 4 and 8 repeated), so the walk keeps its shape; everything moves 3 east.
VC, _ = vload('LAYOUT_EVER_GRANDE_CITY_CHAMPIONS_ROOM')
cols = [0, 1, 2, 3, 4, 4, 4, 4, 5, 6, 7, 8, 8, 8, 8, 9, 10, 11, 12]
champ = [[R(VC[y][c]) for c in cols] for y in range(13)]
save('LAYOUT_ASHEN_CHAMPION', 'AshenChampion_Layout', 'data/layouts/AshenChampion', champ, 19, 13,
     'LAYOUT_EVER_GRANDE_CITY_CHAMPIONS_ROOM')
DX = 3
p = 'data/maps/EverGrandeCity_ChampionsRoom/map.json'; m = json.load(open(p)); m['layout'] = 'LAYOUT_ASHEN_CHAMPION'
for o in m['object_events']: o['x'] = 6 + DX
for w in m['warp_events']: w['x'] = 6 + DX
open(p, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
sp = 'data/maps/EverGrandeCity_ChampionsRoom/scripts.inc'; s = open(sp).read()
s = re.sub(r'setmetatile \d+, 1, METATILE_EliteFour_OpenDoorChampion_Frame', 'setmetatile %d, 1, METATILE_EliteFour_OpenDoorChampion_Frame' % (6 + DX), s)
s = re.sub(r'setmetatile \d+, 2, METATILE_EliteFour_OpenDoorChampion_Opening', 'setmetatile %d, 2, METATILE_EliteFour_OpenDoorChampion_Opening' % (6 + DX), s)
open(sp, 'w').write(s)
open('data/layouts/layouts.json', 'w').write(json.dumps(LJ, indent=2, ensure_ascii=False) + '\n')
print('lobby + champion ok')
