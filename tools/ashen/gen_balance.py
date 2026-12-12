"""Balance pass (Dec 2026). Run from repo root. Re-runnable (keyed objects, `@ >>> balance` / `@ <<< balance` blocks); run it
after gen_floodgate.py / gen_halcyonspire.py, which rewrite the maps it touches.

- The fishing tables had Good/Super Rod slots everywhere but only the Old Rod (Saltgate) existed. Now an OLD ANGLER on
  Floodgate Road's pier (45,16) gives the GOOD ROD (chapter 6) and a DOCKHAND in the Spire's harbor (17,34) gives the SUPER
  ROD (chapter 9). Vanilla FLAG_RECEIVED_GOOD_ROD / FLAG_RECEIVED_SUPER_ROD.
- Even with the EXP. SHARE (on from the start, new_game.c), a team of 3-6 fell 2-9 levels under the caps from chapter 7
  on counting trainer exp only (simulated: every story trainer's mons, Gen 7 scaled exp): B_LEVEL_CAP_EXP_UP is TRUE now
  (up to double exp while a POKeMON is 4+ levels under the cap), which keeps teams at the caps through badge 9 and 1-3
  under for Ilse and the League, where wild battles make up the rest.
"""
import json, re

def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))
def block(p, body):
    s = re.sub(r'\n?@ >>> balance\n.*?@ <<< balance\n', '\n', rd(p), flags=re.S)
    wr(p, s.rstrip('\n') + '\n\n@ >>> balance\n' + body + '@ <<< balance\n')
def add_obj(p, o):
    m = json.load(open(p))
    m['object_events'] = [x for x in m['object_events'] if x.get('local_id') != o['local_id']] + [o]
    wr(p, json.dumps(m, indent=2, ensure_ascii=False) + '\n')
def obj(lid, gfx, x, y, move, script):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': '0'}
B = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'

# ---- config
c = rd('include/config/caps.h')
if '#define B_LEVEL_CAP_EXP_UP              FALSE' in c:
    edit('include/config/caps.h', '#define B_LEVEL_CAP_EXP_UP              FALSE', '#define B_LEVEL_CAP_EXP_UP              TRUE ')

# ---- Good Rod: Floodgate Road pier
add_obj('data/maps/FloodgateRoad/map.json', obj('LOCALID_FLOOD_ANGLER', 'OBJ_EVENT_GFX_FISHERMAN', 45, 16,
                                                 'MOVEMENT_TYPE_FACE_DOWN', 'FloodgateRoad_EventScript_Angler'))
block('data/maps/FloodgateRoad/scripts.inc', '''FloodgateRoad_EventScript_Angler::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, FloodgateRoad_EventScript_AnglerAfter
	msgbox FloodgateRoad_Text_AnglerGive, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_GOOD_ROD
	msgbox FloodgateRoad_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_AnglerAfter::
	msgbox FloodgateRoad_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_AnglerGive:
	.string "Forty years I've fished this canal.\\n"
	.string "HALCYON says the water's clean now.\\p"
	.string "The fish disagree. They hide deep,\\n"
	.string "where an old rod won't reach.\\p"
	.string "Here, take my GOOD ROD. Hook what\\n"
	.string "they missed.$"

FloodgateRoad_Text_AnglerAfter:
	.string "A GOOD ROD reaches the bigger ones.\\n"
	.string "Every old water hole hides a few.$"
''')

# ---- Super Rod: the Spire's harbor
add_obj('data/maps/HalcyonSpire/map.json', obj('LOCALID_SPIRE_CITY_ANGLER', 'OBJ_EVENT_GFX_FISHERMAN', 17, 34,
                                                'MOVEMENT_TYPE_FACE_RIGHT', 'HalcyonSpire_EventScript_Angler'))
block('data/maps/HalcyonSpire/scripts.inc', '''HalcyonSpire_EventScript_Angler::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_SUPER_ROD, HalcyonSpire_EventScript_AnglerAfter
	msgbox HalcyonSpire_Text_AnglerGive, MSGBOX_DEFAULT
	giveitem ITEM_SUPER_ROD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_SUPER_ROD
	msgbox HalcyonSpire_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_EventScript_AnglerAfter::
	msgbox HalcyonSpire_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

HalcyonSpire_Text_AnglerGive:
	.string "The yacht club threw this out when\\n"
	.string "they bought new ones. A SUPER ROD!\\p"
	.string "Too fancy for a dockhand. You take\\n"
	.string "it. Somebody should use it.$"

HalcyonSpire_Text_AnglerAfter:
	.string "Deep water holds the strongest\\n"
	.string "catches. Try the bay past the beach.$"
''')

print('ok')
