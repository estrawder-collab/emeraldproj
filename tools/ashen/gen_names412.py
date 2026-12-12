"""THE 412 NAMES, postgame side quest. Run from repo root (after the map generators; re-runnable: the sign events are keyed by
script name, script blocks sit between `@ >>> names412` / `@ <<< names412` markers).

Moira counted 412 dead. Nobody wrote all the names down in one place; people scratched them where they fell or where they
lived. Twelve places in the burn zone carry a list (a bg sign on a solid bit of scenery: a wall, a wreck, a dead tree), each
of a group: the orchard families, the glassworks night shift, bus 14, ... and the Core's control room, whose last name is
your family's. Reading one copies its names (FLAG_ASHEN_NAMES_<n>); you can find them any time.
OLD CINDERHALL's memorial plaques (15-16,8) keep count from story 39 ("you've copied N of the 412 names"), hint at the first
list you haven't found, and pay out at 4 / 8 / 12 lists (Rare Candy x5, PP Max x3, Ability Patch). With all twelve, the
memorial at THE CORE (the seal stone, Seal) or the Covenant pilgrim there (Burn) reads them all back: the final scene and a
Gold Bottle Cap.
Flags 0x8EB-0x8FA.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import BLUE, rd, wj, textblock, claim_flags, replace_block
from mapedit import Layout
from reach import reachable
import check_reach as cr

# (map, feature near which the list is scratched, group, where (for the hint), the names)
LISTS = [
 ('WitheredWalk', (37, 4), 'the farmhouse wall', 'the old farmhouse on the WITHERED WALK',
  "THE ORCHARD FAMILIES", "the HOLLOWAYS, the PIKES, MARGIT and ARNE OST, the three DUNN girls, old man FERRIS"),
 ('Gardenshade', (6, 9), 'the fence of a dead flower bed', 'a dead flower bed in GARDENSHADE',
  "GARDENSHADE ALLOTMENT CLUB", "IRIS VANCE, TOM and HETTY BRAKE, SUNNY ODUYA, the LIND twins, PADRE COLE"),
 ('Glassfields', (30, 87), 'the sealed ruin', 'the sealed ruins in the GLASSFIELDS',
  "GLASSWORKS NIGHT SHIFT", "BELL, CARVER, DUARTE, ESSEX, FINCH, GALE, HALE, IBSEN, JUDD, KAPOOR"),
 ('TheKiln', (5, 19), 'a slag heap', 'the slag yard in THE KILN',
  "FOUNDRY CREW 3", "BRAM'S BROTHER ALDO, RIKA SEN, JUNO MARL, the night stoker they called OWL"),
 ('OldHighway', (50, 9), 'the bent guard rail', 'the guard rail on the OLD HIGHWAY',
  "BUS 14, CINDERHALL - KILN, 02:55", "the driver, LEON PRATT, and the passengers: two nurses, a student, a man with a cello"),
 ('Lanternrow', (34, 15), 'the crater rim', 'the crater in LANTERNROW',
  "LANTERN STREET", "the WEAVERS at no. 4, AMOS GREY, LUCIA and her baby, the lamplighter BEN TOLLY"),
 ('FloodgateRoad', (35, 6), 'the sluice house', 'the sluice house on FLOODGATE ROAD',
  "THE SLUICE KEEPERS", "HARRIET and ROSS MCCANN, who opened the gates by hand so the canal would take the heat"),
 ('Brineworks', (6, 20), 'the wall of a burnt-out tenement', 'a burnt-out tenement in the BRINEWORKS',
  "THE HARBOUR SCHOOL, CLASS 4", "MISS ADEYEMI, and her class on the overnight trip to see the Core lit up"),
 ('HollowRoad', (12, 51), 'the boarded house', 'the boarded house on HOLLOW ROAD',
  "HOLLOW ROAD CHAPEL CHOIR", "the altos, the tenors, the girl who only ever sang the last verse"),
 ('HollowWood', (20, 23), 'the dead giant', 'the dead giant tree in HOLLOW WOOD',
  "THE WOODCUTTERS' LODGE", "EZRA, KAI, the BROOK brothers, and their dog, who they carved in too"),
 ('PylonWalk', (19, 5), 'the fallen pylon', 'the fallen pylon on PYLON WALK',
  "LINE CREW 7, CINDERHALL GRID", "the seven who climbed the towers at 03:00 to cut the power by hand"),
 ('SpireRoad', (8, 88), 'the sealed tomb', 'the sealed tomb on SPIRE ROAD',
  "CORE CONTROL ROOM, NIGHT SHIFT", "the operators on the board that night. The last name was cut deepest: {STR_VAR_1}"),
]
COUNTS = [34] * 11 + [38]
assert sum(COUNTS) == 412
FLAGS = {'FLAG_ASHEN_NAMES_%d' % (i + 1): 0x8EB + i for i in range(12)}
FLAGS.update({'FLAG_ASHEN_NAMES_GIFT_1': 0x8F7, 'FLAG_ASHEN_NAMES_GIFT_2': 0x8F8, 'FLAG_ASHEN_NAMES_GIFT_3': 0x8F9,
              'FLAG_ASHEN_NAMES_DONE': 0x8FA})
claim_flags(FLAGS, 'the 412 names (gen_names412.py)')

# ---------------- place the lists ----------------
FIXED = {'Lanternrow': (34, 15)}     # the crater is walkable: its south rim cell, read from (34,16)
PLACED = []
for i, (m, (fx, fy), what, where, group, names) in enumerate(LISTS):
    p = 'data/maps/%s/map.json' % m; d = json.load(open(p))
    script = 'EventScript_AshenNames%d' % (i + 1)
    d['bg_events'] = [b for b in d['bg_events'] if b.get('script') != script]
    L = Layout(d['layout'])
    _, beh = cr.layout(cr.map_json(m)['layout'])
    busy = set()
    for k in ('object_events', 'warp_events', 'coord_events', 'bg_events'):
        for e in d[k]: busy.add((e['x'], e['y']))
    starts = [(w['x'], w['y'] + 1) for w in d['warp_events'] if w['y'] + 1 < L.H] + \
             [(x, y) for y in range(L.H) for x in (0, L.W - 1)] + [(x, y) for x in range(L.W) for y in (0, L.H - 1)]
    starts = [s for s in starts if L.get(*s)[1] == 0 and L.get(*s)[2] != 1]
    R = reachable(d['layout'], starts)
    best = None
    if m in FIXED: best = (0,) + FIXED[m]
    for y in (range(1, L.H - 1) if best is None else ()):
        for x in range(L.W):
            if (x, y) in busy or (x, y + 1) in busy or (x, y + 1) not in R: continue
            mt, col, el = L.get(x, y)
            if not col or el == 1 or 'DOOR' in beh[(x, y)] or 'WATER' in beh[(x, y)]: continue
            dist = abs(x - fx) + abs(y - fy)
            if best is None or dist < best[0]: best = (dist, x, y)
    _, x, y = best
    assert (x, y) not in busy, (m, x, y)
    d['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                           'script': script})
    wj(p, d)
    PLACED.append((m, x, y))
    print('%-14s list %2d at %d,%d (asked %d,%d)' % (m, i + 1, x, y, fx, fy))

# ---------------- scripts ----------------
P = 'AshenNames'
T = {}
for i, (m, f, what, where, group, names) in enumerate(LISTS):
    more = COUNTS[i] - names.count(',') - 1
    T['List%d' % (i + 1)] = BLUE + 'Names are scratched into %s, in a dozen different hands, under a heading: %s.|' % (what, group) + \
        '"' + names + '..."|' + BLUE + 'And more under the soot. %d names in all. You copy every one of them down.' % COUNTS[i]
    T['Again%d' % (i + 1)] = BLUE + 'The names of %s. You have them all copied down.' % group
    T['Hint%d' % (i + 1)] = BLUE + 'Somebody scratched names into %s.' % where
T['Count'] = BLUE + "You've copied {STR_VAR_1} of the 412 names, from {STR_VAR_2} of the places people wrote them."
T['Gift1'] = BLUE + "Someone has left a parcel under the plaque, labelled FOR WHOEVER BRINGS THE NAMES. Inside: candy."
T['Gift2'] = BLUE + "Another parcel under the plaque, FOR WHOEVER BRINGS THE NAMES. Inside: the good kind of medicine."
T['Gift3'] = BLUE + "A last parcel under the plaque. FOR WHOEVER BRINGS THE NAMES. THANK YOU."
T['AllCopied'] = BLUE + "Every list is copied. The names belong at the CORE, where it happened."
T['Final'] = BLUE + "You take out the lists and begin to read, one name at a time.|The bus driver. The two nurses. The man with the cello. MISS ADEYEMI and her class. The seven who climbed the towers.|The sluice keepers. The orchard families. The night stoker they called OWL. The woodcutters, and their dog.|The wind drops while you read. Nobody interrupts.|Four hundred and eleven names. Then the last one, the one cut deepest.|{STR_VAR_1}."
T['FinalSeal'] = BLUE + "When you look up, a Lantern Press crew is chiselling the names into the seal stone, one under the other. They leave room at the bottom. Just in case."
T['FinalBurn'] = BLUE + "When you look up, the pilgrim is writing each name on a strip of cloth and tying it to the rail of the rim, where the ash will carry them."
T['FinalGift'] = BLUE + "Someone presses something into your hand. Gold, worn smooth, still warm."
T['Done'] = BLUE + "Four hundred and twelve names. All of them read aloud, here, where it happened."
S = []
for i in range(12):
    n = i + 1
    S += ['EventScript_AshenNames%d::' % n, '\tlockall', '\tgoto_if_set FLAG_ASHEN_NAMES_%d, EventScript_AshenNamesAgain%d' % (n, n)]
    if n == 12: S += ['\tspecial BufferPlayerSurname']
    S += ['\tmsgbox %s_Text_List%d, MSGBOX_DEFAULT' % (P, n), '\tsetflag FLAG_ASHEN_NAMES_%d' % n, '\treleaseall', '\tend', '',
          'EventScript_AshenNamesAgain%d:' % n, '\tmsgbox %s_Text_Again%d, MSGBOX_DEFAULT' % (P, n), '\treleaseall', '\tend', '']
# counting: VAR_0x8004 = lists found, VAR_0x8005 = names copied
S += ['EventScript_AshenNamesCount::', '\tsetvar VAR_0x8004, 0', '\tsetvar VAR_0x8005, 0']
for i in range(12):
    n = i + 1
    S += ['\tgoto_if_unset FLAG_ASHEN_NAMES_%d, EventScript_AshenNamesCount%d' % (n, n), '\taddvar VAR_0x8004, 1',
          '\taddvar VAR_0x8005, %d' % COUNTS[i], 'EventScript_AshenNamesCount%d:' % n]
S += ['\treturn', '',
      # the Old Cinderhall memorial (called after its own text)
      'EventScript_AshenNamesMemorial::', '\tgoto_if_lt VAR_ASHEN_STORY, 39, EventScript_AshenNamesRet',
      '\tcall EventScript_AshenNamesCount', '\tbuffernumberstring STR_VAR_1, VAR_0x8005', '\tbuffernumberstring STR_VAR_2, VAR_0x8004',
      '\tmsgbox %s_Text_Count, MSGBOX_DEFAULT' % P,
      '\tcall_if_ge VAR_0x8004, 4, EventScript_AshenNamesGift1', '\tcall_if_ge VAR_0x8004, 8, EventScript_AshenNamesGift2',
      '\tcall_if_ge VAR_0x8004, 12, EventScript_AshenNamesGift3',
      '\tgoto_if_eq VAR_0x8004, 12, EventScript_AshenNamesAll']
for i in range(12):
    S += ['\tgoto_if_unset FLAG_ASHEN_NAMES_%d, EventScript_AshenNamesHint%d' % (i + 1, i + 1)]
S += ['EventScript_AshenNamesRet:', '\treturn', '',
      'EventScript_AshenNamesAll:', '\tgoto_if_set FLAG_ASHEN_NAMES_DONE, EventScript_AshenNamesRet',
      '\tmsgbox %s_Text_AllCopied, MSGBOX_DEFAULT' % P, '\treturn', '']
for i in range(12):
    S += ['EventScript_AshenNamesHint%d:' % (i + 1), '\tmsgbox %s_Text_Hint%d, MSGBOX_DEFAULT' % (P, i + 1), '\treturn', '']
for g, (item, qty) in enumerate((('ITEM_RARE_CANDY', 5), ('ITEM_PP_MAX', 3), ('ITEM_ABILITY_PATCH', 1)), 1):
    S += ['EventScript_AshenNamesGift%d:' % g, '\tgoto_if_set FLAG_ASHEN_NAMES_GIFT_%d, EventScript_AshenNamesRet' % g,
          '\tmsgbox %s_Text_Gift%d, MSGBOX_DEFAULT' % (P, g), '\tgiveitem %s, %d' % (item, qty),
          '\tgoto_if_eq VAR_RESULT, FALSE, EventScript_AshenNamesRet', '\tsetflag FLAG_ASHEN_NAMES_GIFT_%d' % g, '\treturn', '']
S += [# the Core (seal stone / pilgrim), called after their own text
      'EventScript_AshenNamesCore::', '\tgoto_if_set FLAG_ASHEN_NAMES_DONE, EventScript_AshenNamesCoreDone',
      '\tcall EventScript_AshenNamesCount', '\tgoto_if_ne VAR_0x8004, 12, EventScript_AshenNamesRet',
      '\tspecial BufferPlayerSurname', '\tfadescreen FADE_TO_BLACK', '\tmsgbox %s_Text_Final, MSGBOX_DEFAULT' % P,
      '\tfadescreen FADE_FROM_BLACK', '\tgoto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenNamesCoreSeal',
      '\tmsgbox %s_Text_FinalBurn, MSGBOX_DEFAULT' % P, '\tgoto EventScript_AshenNamesCoreGift', '',
      'EventScript_AshenNamesCoreSeal:', '\tmsgbox %s_Text_FinalSeal, MSGBOX_DEFAULT' % P,
      'EventScript_AshenNamesCoreGift:', '\tmsgbox %s_Text_FinalGift, MSGBOX_DEFAULT' % P, '\tgiveitem ITEM_GOLD_BOTTLE_CAP',
      '\tsetflag FLAG_ASHEN_NAMES_DONE', '\treturn', '',
      'EventScript_AshenNamesCoreDone:', '\tmsgbox %s_Text_Done, MSGBOX_DEFAULT' % P, '\treturn', '']
for k, v in T.items(): S.append(textblock('%s_Text_%s' % (P, k), v))
open('data/scripts/ashen_names412.inc', 'w').write('@ Ashen Requiem: THE 412 NAMES (tools/ashen/gen_names412.py)\n\n' + '\n'.join(S) + '\n')
es = rd('data/event_scripts.s')
if 'ashen_names412.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_passwords.inc"\n',
                    '\t.include "data/scripts/ashen_passwords.inc"\n\t.include "data/scripts/ashen_names412.inc"\n', 1)
    open('data/event_scripts.s', 'w').write(es)

# hooks: the Old Cinderhall memorial and the Core's seal stone / pilgrim
def hook(path, old, new):
    s = rd(path)
    if new not in s:
        assert s.count(old) == 1, (path, old)
        s = s.replace(old, new); open(path, 'w').write(s)
oc = 'data/maps/OldCinderhall/scripts.inc'
hook(oc, '\tmsgbox OldCinderhall_Text_MemorialSeal, MSGBOX_DEFAULT\n\treleaseall\n',
     '\tmsgbox OldCinderhall_Text_MemorialSeal, MSGBOX_DEFAULT\n\tcall EventScript_AshenNamesMemorial   @ names412\n\treleaseall\n')
hook(oc, '\tmsgbox OldCinderhall_Text_MemorialBurn, MSGBOX_DEFAULT\n\treleaseall\n',
     '\tmsgbox OldCinderhall_Text_MemorialBurn, MSGBOX_DEFAULT\n\tcall EventScript_AshenNamesMemorial   @ names412\n\treleaseall\n')
core = 'data/maps/TheCore/scripts.inc'
hook(core, '\tmsgbox TheCore_Text_Memorial, MSGBOX_DEFAULT\n\treleaseall\n',
     '\tmsgbox TheCore_Text_Memorial, MSGBOX_DEFAULT\n\tcall EventScript_AshenNamesCore   @ names412\n\treleaseall\n')
hook(core, 'TheCore_EventScript_Pilgrim::\n\tmsgbox TheCore_Text_Pilgrim, MSGBOX_NPC\n\tend\n',
     'TheCore_EventScript_Pilgrim::\n\tlock\n\tfaceplayer\n\tmsgbox TheCore_Text_Pilgrim, MSGBOX_DEFAULT\n'
     '\tcall EventScript_AshenNamesCore   @ names412\n\trelease\n\tend\n')
print('ok')
