"""THE FAMILY HOME, postgame side quest. Run from repo root. Re-runnable (keyed objects, `@ >>> family home` blocks, the
new map rewritten).

The NW house of OLD CINDERHALL is the player's family home: its door is warped shut. Your mom, a Core
engineer, kept a notebook (your dad worked night maintenance with her); four of its pages are where the story touched them (any time, but two places are postgame only):
  PAGE 1  the wrecked CORE SHUTTLE car (Rustline_RailCar 7,2): the vent valve that stuck, the ticket Halcyon sat on.
  PAGE 2  THE CORE, by the old control housing (12,5): the one-key safety THANE wanted.
  PAGE 3  the SUNKEN INTAKE, beside the recorder (6,3): the coolant dumped into the marsh at night.
  PAGE 4  the UNDERTOW berth (10,6): the Director's launch, fuelled every night; "the house door sticks, lift it as you
          push"; "look after the old dog".
The door (OldCinderhall 4,8; its sign gives the page count and a hint for the first missing page) opens with all four
(FLAG_ASHEN_HOME_OPEN: OnLoad puts the door back walkable, warp to OLD_CINDERHALL_FAMILY_HOME). Inside (own 12x8 room in
GenericBuilding house art): the kitchen table with two cups, a child's drawing, your mom's desk with the LAST LETTER
(written at 02:50 that night; a Burn or a Seal line after it), and the family's ARCANINE, grey at the muzzle, who kept the
house for eight years and joins you (lv 65).
Flags 0x881-0x887 (system range, unused in Emerald).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout
import importlib.util

def rd(p): return open(p).read()
def wj(p, d): open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:60]); open(p, 'w').write(s.replace(a, b))
BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'

def wrap(text, width=33):
    """'|' starts a new box; returns the body of a .string list."""
    out = []
    for pi, para in enumerate(text.split('|')):
        words, lines, cur = para.split(' '), [], ''
        for w in words:
            plain = re.sub(r'\{[^}]*\}', 'XXXXXXX' if w.startswith('{STR') or w.startswith('{PLAYER') else '', w)
            pc = re.sub(r'\{[^}]*\}', '', cur)
            if cur and len(pc) + 1 + len(plain) > width:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        for li, l in enumerate(lines):
            end = ('\\p' if pi < len(text.split('|')) - 1 else '$') if li == len(lines) - 1 else ('\\n' if li == 0 else '\\l')
            out.append((l, end))
    return ''.join('\t.string "%s%s"\n' % (l, e) for l, e in out)

def textblock(label, text):
    parts = text.split('"')
    text = ''.join(p + ('“' if i % 2 == 0 else '”') if i < len(parts) - 1 else p for i, p in enumerate(parts))
    return '%s:\n%s\n' % (label, wrap(text))

# ---------------- flags ----------------
FLAGS = {'FLAG_ASHEN_PAGE_1': 0x881, 'FLAG_ASHEN_PAGE_2': 0x882, 'FLAG_ASHEN_PAGE_3': 0x883, 'FLAG_ASHEN_PAGE_4': 0x884,
         'FLAG_ASHEN_HOME_OPEN': 0x885, 'FLAG_ASHEN_HOME_ARCANINE': 0x886, 'FLAG_ASHEN_HOME_LETTER': 0x887}
fh = rd('include/constants/flags.h')
for name, v in FLAGS.items():
    old = '#define FLAG_UNUSED_0x%X ' % v
    if old in fh:
        fh = re.sub(r'#define FLAG_UNUSED_0x%X\s+\(SYSTEM_FLAGS \+ 0x%X\) // Unused Flag' % (v, v - 0x860),
                    '#define %s (SYSTEM_FLAGS + 0x%X) // Ashen Requiem: the family home (gen_family_home.py)' % (name, v - 0x860), fh)
open('include/constants/flags.h', 'w').write(fh)
for name in FLAGS: assert name in rd('include/constants/flags.h'), name

# ---------------- the pages ----------------
PAGES = [
    ('Rustline_RailCar', 7, 2, 1),
    ('TheCore', 12, 5, 2),
    ('SunkenIntake', 6, 3, 3),
    ('Undertow', 10, 6, 4),
]
PAGE_TEXT = {
    1: BLUE + "A torn notebook page, folded small. Your mom's handwriting:|\"Shift log. VENT VALVE 3 sticks under 40%. Ticket filed. HALCYON says next quarter.|Kids asleep on the 6:10 shuttle again. Have to stop bringing them to work.\"",
    2: BLUE + "A notebook page, wedged under the control housing's plate. Your mom's handwriting:|\"Asked for a second key on the safeties. The DIRECTOR said one key keeps it clean.|VERA signed off. I keep a copy of every override in the recorder now. Just in case.\"",
    3: BLUE + "A notebook page in a sealed bag, taped to the recorder's crate. Your mom's handwriting:|\"They pump the coolant out at night. Into the old marsh past GARDENSHADE.|Logged it. If they ask, I saw nothing. If something happens, I saw everything.\"",
    4: BLUE + "A notebook page, pinned under the berth's fuel log. Your mom's handwriting:|\"His launch is fuelled every night now. He knows what's coming, and he means to sail.|I'm going in at three to vent it by hand.|If I'm late: the house door sticks, lift it as you push. Look after the old dog.\"",
}
for m, x, y, n in PAGES:
    p = 'data/maps/%s/map.json' % m; d = json.load(open(p))
    L = Layout(d['layout'])
    lid = 'LOCALID_%s_PARENT_PAGE' % re.sub(r'(?<!^)(?=[A-Z])', '_', m).upper().replace('__', '_')
    d['object_events'] = [o for o in d['object_events'] if o['local_id'] != lid]
    d['object_events'].append({'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y,
                               'elevation': L.get(x, y)[2], 'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND',
                               'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
                               'trainer_sight_or_berry_tree_id': '0', 'script': 'EventScript_AshenParentPage%d' % n,
                               'flag': 'FLAG_ASHEN_PAGE_%d' % n})
    wj(p, d)

# ---------------- the home ----------------
from fix_shores import git_blob, grid
H1 = grid(git_blob('data/layouts/House1/map.bin'), 10, 9)
H2 = grid(git_blob('data/layouts/House2/map.bin'), 11, 8)
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
def raw(c): return cell(c[0], c[1], c[2])
W, H = 12, 8
g = [[cell(0x223)] * W for _ in range(H)]
for x in range(W):
    g[0][x] = cell(0x205, 1, 0); g[1][x] = cell(0x20D, 1, 0); g[2][x] = cell(0x224)
for y in range(3, H): g[y][0] = cell(0x239)
def stamp(src, sx, sy, w, h, dx, dy):
    for j in range(h):
        for i in range(w): g[dy + j][dx + i] = raw(src[sy + j][sx + i])
stamp(H1, 2, 0, 2, 3, 0, 0)       # your mom's desk (drawers): the letter
stamp(H2, 2, 0, 1, 3, 3, 0)       # the old TV
stamp(H1, 6, 0, 1, 2, 5, 0)       # window
stamp(H2, 5, 0, 1, 2, 6, 0)       # the child's drawing (poster)
stamp(H2, 7, 1, 3, 2, 7, 1)       # kitchen sink
stamp(H2, 10, 0, 1, 3, 10, 0)     # fridge
stamp(H1, 8, 1, 1, 2, 11, 1)      # dead plant
stamp(H1, 1, 3, 7, 4, 1, 3)       # the kitchen table on its rug (two cups)
g[H - 1][5] = cell(0x208); g[H - 1][6] = cell(0x209)
import struct
d = 'data/layouts/OldCinderhallFamilyHome'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
open(d + '/border.bin', 'wb').write(git_blob('data/layouts/House1/border.bin'))
LJ = json.load(open('data/layouts/layouts.json'))
LID = 'LAYOUT_OLD_CINDERHALL_FAMILY_HOME'
e = {'id': LID, 'name': 'OldCinderhallFamilyHome_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_Building',
     'secondary_tileset': 'gTileset_GenericBuilding', 'border_filepath': d + '/border.bin',
     'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
for i, l in enumerate(LJ['layouts']):
    if l.get('id') == LID: LJ['layouts'][i] = e; break
else: LJ['layouts'].append(e)
wj('data/layouts/layouts.json', LJ)

# Old Cinderhall: the warp into the home. A door metatile with a warp opens whatever its collision (TryDoorWarp), so the
# layout gets a SHUT copy of the door (same art, no door behaviour, new metatile in gTileset_OldHighway) and OnLoad puts the
# real door back once the home is open. Re-run this after gen_oldhighway.py / gen_postgame_ashfall.py.
from tsedit import TilesetEditor
DOORMT = 0x2A5
OL = Layout('LAYOUT_OLD_CINDERHALL')
OL.set(4, 8, DOORMT, 1, 3); OL.save()          # free the old SHUT slot first, so a re-run reuses it
ed = TilesetEditor('gTileset_General', 'gTileset_OldHighway')
SHUT = ed.new_metatile(list(ed.meta(DOORMT)), ed.attr(DOORMT) & 0xF000)
ed.save()
OL = Layout('LAYOUT_OLD_CINDERHALL'); OL.set(4, 8, SHUT, 1, 3); OL.save()
P = 'OldCinderhall_FamilyHome'
oc = json.load(open('data/maps/OldCinderhall/map.json'))
DOOR = (4, 8)
oc['warp_events'] = [w for w in oc['warp_events'] if (w['x'], w['y']) != DOOR] + \
    [{'x': DOOR[0], 'y': DOOR[1], 'elevation': 0, 'dest_map': 'MAP_OLD_CINDERHALL_FAMILY_HOME', 'dest_warp_id': '0'}]
home_warp = len(oc['warp_events']) - 1
wj('data/maps/OldCinderhall/map.json', oc)

def obj(lid, gfx, x, y, move, script, flag='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}
home = {'id': 'MAP_OLD_CINDERHALL_FAMILY_HOME', 'name': P, 'layout': LID, 'music': 'MUS_LITTLEROOT',
        'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_OLD_CINDERHALL', 'requires_flash': False,
        'weather': 'WEATHER_NONE', 'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': False,
        'allow_running': True, 'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
        'object_events': [obj('LOCALID_HOME_ARCANINE', 'OBJ_EVENT_GFX_SPECIES(ARCANINE)', 9, 5, 'MOVEMENT_TYPE_FACE_LEFT',
                              P + '_EventScript_Arcanine', 'FLAG_ASHEN_HOME_ARCANINE')],
        'warp_events': [{'x': 5, 'y': 7, 'elevation': 0, 'dest_map': 'MAP_OLD_CINDERHALL', 'dest_warp_id': str(home_warp)},
                        {'x': 6, 'y': 7, 'elevation': 0, 'dest_map': 'MAP_OLD_CINDERHALL', 'dest_warp_id': str(home_warp)}],
        'coord_events': [],
        'bg_events': [{'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                       'script': s} for (x, y, s) in ((0, 1, P + '_EventScript_Desk'), (1, 1, P + '_EventScript_Desk'),
                                                      (6, 1, P + '_EventScript_Drawing'), (3, 1, P + '_EventScript_TV'))]}
os.makedirs('data/maps/' + P, exist_ok=True)
wj('data/maps/%s/map.json' % P, home)
mg = json.load(open('data/maps/map_groups.json'))
if P not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(P)
wj('data/maps/map_groups.json', mg)
es = rd('data/event_scripts.s')
anchor = '\t.include "data/maps/TheCore/scripts.inc"\n'
if 'data/maps/%s/scripts.inc' % P not in es:
    edit('data/event_scripts.s', anchor, anchor + '\t.include "data/maps/%s/scripts.inc"\n' % P)

# ---------------- scripts: the home (and the shared page scripts) ----------------
T = {}
T['Count'] = BLUE + "You fold the page in with the others. {STR_VAR_1} of 4 pages of your mom's notebook."
T['CountAll'] = BLUE + "You fold the page in with the others. That's all four pages of your mom's notebook.|The last one ends with the family home in OLD CINDERHALL."
T['Desk'] = BLUE + "Your mom's desk. Drawings of valves and pipe runs, a coffee ring on every one. Your dad's spare work jacket hangs on the chair.|An envelope sits on top, addressed in her hand: TO MY KID, IF I'M LATE."
T['Letter'] = BLUE + "\"02:50. I'm going in to open VENT VALVE 3 by hand. The safeties are locked to the DIRECTOR'S KEY, and he isn't answering.|Your dad's on the night crew with me. He'll tell me not to go. Then he'll come with me. He always does.|If you're reading this, we didn't get it open. Don't let anyone tell you it was an accident.|And don't let anyone burn the rest of the city to prove it either. Grief is a fire too. It doesn't get to decide for you.|Whatever you choose, choose it for the people who are still here.|The dog will need walking. We love you. Always.\"|Signed with the family name: {STR_VAR_1}."
T['LetterBurn'] = BLUE + "You think of the fire you chose at the CORE. The letter doesn't forgive you or blame you. It just asks you to look after the living.|You fold it into your bag."
T['LetterSeal'] = BLUE + "You think of the seal you chose at the CORE, and the names on the stone. The letter asks you to look after the living. You have been.|You fold it into your bag."
T['LetterAgain'] = BLUE + "Your mom's desk. The letter is in your bag now. The coffee rings are still here, and your dad's jacket."
T['Drawing'] = BLUE + "A child's crayon drawing taped to the wall: a cooling tower, a shuttle, and two stick figures holding hands.|Yours, from before."
T['TV'] = BLUE + "An old TV. The last thing on it, eight years ago, was the 03:00 news."
T['Arcanine'] = BLUE + "An old ARCANINE lies by the cold stove, grey at the muzzle. It lifts its head as you come in.|It sniffs your hand for a long time. Then its tail thumps the floor, once, twice.|It kept the house for eight years. It knows who you are."
T['ArcanineJoin'] = BLUE + "ARCANINE gets up, stiff in the legs, and walks to the door. It looks back at you.|It's ready to go."
T['GotArcanine'] = "{PLAYER} took the family's ARCANINE along!"
T['ArcanineNoRoom'] = BLUE + "ARCANINE noses at your bag of POKé BALLS, then lies back down. (Your party and boxes are full.)"
T['Home'] = BLUE + "The house is quiet. Somewhere outside, a kettle in another life is still whistling."
T['DoorHint1'] = BLUE + "Your mom kept notes on everything. If anything opens this door, it's in that notebook.|You remember the CORE SHUTTLE wreck in RUSTLINE. Your dad's ID was in there. Maybe more."
T['DoorHint2'] = BLUE + "Your mom kept notes on everything. If anything opens this door, it's in that notebook.|You think of the old control housing at THE CORE, where ILSE used to stand."
T['DoorHint3'] = BLUE + "Your mom kept notes on everything. If anything opens this door, it's in that notebook.|You think of the recorder in the SUNKEN INTAKE, under HALCYON BAY. Your mom hid things there."
T['DoorHint4'] = BLUE + "Your mom kept notes on everything. If anything opens this door, it's in that notebook.|You think of the DIRECTOR's private berth: the UNDERTOW, in the sea cliff east of the SPIRE."
T['DoorCount'] = BLUE + "You have {STR_VAR_1} of 4 pages of the notebook."
T['DoorOpen'] = BLUE + "The last page: \"the house door sticks, lift it as you push.\"|You lift the handle and put your shoulder to it. The door scrapes, sticks, and swings open."
T['DoorStands'] = BLUE + "The door of your family's home stands open."
for n, s in PAGE_TEXT.items(): T['Page%d' % n] = s

S = ['@ >>> family home (tools/ashen/gen_family_home.py)', '%s_MapScripts::' % P, '\t.byte 0', '']
for n in range(1, 5):
    S += ['EventScript_AshenParentPage%d::' % n, '\tlockall', '\tplayse SE_SELECT',
          '\tmsgbox %s_Text_Page%d, MSGBOX_DEFAULT' % (P, n), '\tsetflag FLAG_ASHEN_PAGE_%d' % n,
          '\tremoveobject VAR_LAST_TALKED', '\tgoto EventScript_AshenParentPageCount', '']
S += ['EventScript_AshenParentPageCount::', '\tcall EventScript_AshenCountPages',
      '\tgoto_if_eq VAR_0x8004, 4, EventScript_AshenParentPageAll',
      '\tbuffernumberstring STR_VAR_1, VAR_0x8004', '\tmsgbox %s_Text_Count, MSGBOX_DEFAULT' % P, '\treleaseall', '\tend', '',
      'EventScript_AshenParentPageAll::', '\tmsgbox %s_Text_CountAll, MSGBOX_DEFAULT' % P, '\treleaseall', '\tend', '',
      'EventScript_AshenCountPages::', '\tsetvar VAR_0x8004, 0']
for n in range(1, 5):
    S += ['\tgoto_if_unset FLAG_ASHEN_PAGE_%d, EventScript_AshenCountPages%d' % (n, n), '\taddvar VAR_0x8004, 1',
          'EventScript_AshenCountPages%d:' % n]
S += ['\treturn', '',
      '%s_EventScript_Desk::' % P, '\tlockall', '\tgoto_if_set FLAG_ASHEN_HOME_LETTER, %s_EventScript_DeskAgain' % P,
      '\tmsgbox %s_Text_Desk, MSGBOX_DEFAULT' % P, '\tspecial BufferPlayerSurname',
      '\tmsgbox %s_Text_Letter, MSGBOX_DEFAULT' % P, '\tsetflag FLAG_ASHEN_HOME_LETTER',
      '\tgoto_if_set FLAG_REQUIEM_SEAL, %s_EventScript_DeskSeal' % P,
      '\tmsgbox %s_Text_LetterBurn, MSGBOX_DEFAULT' % P, '\treleaseall', '\tend', '',
      '%s_EventScript_DeskSeal::' % P, '\tmsgbox %s_Text_LetterSeal, MSGBOX_DEFAULT' % P, '\treleaseall', '\tend', '',
      '%s_EventScript_DeskAgain::' % P, '\tmsgbox %s_Text_LetterAgain, MSGBOX_DEFAULT' % P, '\treleaseall', '\tend', '',
      '%s_EventScript_Drawing::' % P, '\tmsgbox %s_Text_Drawing, MSGBOX_SIGN' % P, '\tend', '',
      '%s_EventScript_TV::' % P, '\tmsgbox %s_Text_TV, MSGBOX_SIGN' % P, '\tend', '',
      '%s_EventScript_Arcanine::' % P, '\tlock', '\tfaceplayer', '\tplaymoncry SPECIES_ARCANINE, CRY_MODE_NORMAL',
      '\tmsgbox %s_Text_Arcanine, MSGBOX_DEFAULT' % P, '\twaitmoncry',
      '\tmsgbox %s_Text_ArcanineJoin, MSGBOX_DEFAULT' % P,
      '\tgivemon SPECIES_ARCANINE, 65',
      '\tgoto_if_eq VAR_RESULT, MON_CANT_GIVE, %s_EventScript_ArcanineNoRoom' % P,
      '\tsetflag FLAG_ASHEN_HOME_ARCANINE', '\tplayfanfare MUS_OBTAIN_ITEM', '\tmessage %s_Text_GotArcanine' % P,
      '\twaitmessage', '\twaitfanfare', '\tremoveobject LOCALID_HOME_ARCANINE',
      '\tmsgbox %s_Text_Home, MSGBOX_DEFAULT' % P, '\trelease', '\tend', '',
      '%s_EventScript_ArcanineNoRoom::' % P, '\tmsgbox %s_Text_ArcanineNoRoom, MSGBOX_DEFAULT' % P, '\trelease', '\tend', '']
for k, v in T.items(): S.append(textblock('%s_Text_%s' % (P, k), v))
S.append('@ <<< family home')
open('data/maps/%s/scripts.inc' % P, 'w').write('\n'.join(S) + '\n')

# ---------------- Old Cinderhall: the door ----------------
sp = 'data/maps/OldCinderhall/scripts.inc'; s = rd(sp)
s = re.sub(r'\n?@ >>> family home[^\n]*\n.*?@ <<< family home\n', '\n', s, flags=re.S)
if 'OldCinderhall_OnLoad' not in s:
    s = s.replace('OldCinderhall_MapScripts::\n', 'OldCinderhall_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, OldCinderhall_OnLoad\n', 1)
s = s.replace('OldCinderhall_EventScript_Door0::\n\tmsgbox OldCinderhall_Text_FamilyDoor, MSGBOX_SIGN\n\tend\n',
              'OldCinderhall_EventScript_Door0::\n\tgoto OldCinderhall_EventScript_FamilyDoor\n\tend\n')
block = ['@ >>> family home (tools/ashen/gen_family_home.py)',
         'OldCinderhall_OnLoad:', '\tgoto_if_unset FLAG_ASHEN_HOME_OPEN, OldCinderhall_OnLoadEnd',
         '\tsetmetatile %d, %d, 0x%X, TRUE' % (DOOR[0], DOOR[1], DOORMT), 'OldCinderhall_OnLoadEnd:', '\tend', '',
         'OldCinderhall_EventScript_FamilyDoor::', '\tlockall',
         '\tgoto_if_set FLAG_ASHEN_HOME_OPEN, OldCinderhall_EventScript_FamilyDoorStands',
         '\tcall EventScript_AshenCountPages', '\tgoto_if_eq VAR_0x8004, 4, OldCinderhall_EventScript_FamilyDoorOpen',
         '\tmsgbox OldCinderhall_Text_FamilyDoor, MSGBOX_DEFAULT']
for n in range(1, 5):
    block += ['\tgoto_if_unset FLAG_ASHEN_PAGE_%d, OldCinderhall_EventScript_FamilyDoorHint%d' % (n, n)]
block += ['\treleaseall', '\tend', '']
for n in range(1, 5):
    block += ['OldCinderhall_EventScript_FamilyDoorHint%d::' % n,
              '\tmsgbox %s_Text_DoorHint%d, MSGBOX_DEFAULT' % (P, n),
              '\tgoto_if_eq VAR_0x8004, 0, OldCinderhall_EventScript_FamilyDoorEnd',
              '\tbuffernumberstring STR_VAR_1, VAR_0x8004', '\tmsgbox %s_Text_DoorCount, MSGBOX_DEFAULT' % P,
              '\tgoto OldCinderhall_EventScript_FamilyDoorEnd', '']
block += ['OldCinderhall_EventScript_FamilyDoorEnd::', '\treleaseall', '\tend', '',
          'OldCinderhall_EventScript_FamilyDoorOpen::', '\tmsgbox %s_Text_DoorOpen, MSGBOX_DEFAULT' % P,
          '\tplayse SE_DOOR', '\tsetflag FLAG_ASHEN_HOME_OPEN',
          '\tsetmetatile %d, %d, 0x%X, TRUE' % (DOOR[0], DOOR[1], DOORMT), '\tspecial DrawWholeMapView',
          '\treleaseall', '\tend', '',
          'OldCinderhall_EventScript_FamilyDoorStands::', '\tmsgbox %s_Text_DoorStands, MSGBOX_DEFAULT' % P,
          '\treleaseall', '\tend', '@ <<< family home']
s = s.rstrip('\n') + '\n\n' + '\n'.join(block) + '\n'
open(sp, 'w').write(s)
print('ok, home warp', home_warp, 'shut door', hex(SHUT))
