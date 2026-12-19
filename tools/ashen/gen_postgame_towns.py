"""Ashen Requiem postgame: the towns answer the Requiem choice. Run from repo root; re-runnable.

* Townsfolk: one or two ordinary NPCs per burn-zone town get a BURN line and a SEAL line. Their script gains two
  goto_if_set lines (tagged '@ requiem') in front of the original msgbox; the new scripts and text live between
  '@ >>> requiem towns' and '@ <<< requiem towns' at the end of the map's scripts.inc.
* The Core: after the BURN the Halcyon cement crews are gone and a Covenant pilgrim gathers ash at the crater's edge;
  after the SEAL the Covenant zealots are gone and the seal stone stands there with all 412 names (the first two are the
  player's mom and dad: special BufferPlayerSurname). Visibility flags are set on transition.
* Weather (src/field_weather_effect.c, AshenEndingWeather) and tints (src/fieldmap.c, AshenEndingTint) change in C.
"""
import json, re, os

def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:60], s.count(a)); wr(p, s.replace(a, b))

W = 33   # characters per text line (proportional font; 33 is safe even in capitals)

def text(label, paras, blue=False):
    """paras: list of paragraphs; each becomes one or more 2-line boxes."""
    out = []
    for para in paras:
        words, lines, cur = para.split(), [], ''
        for w in words:
            if len(cur) + len(w) + (1 if cur else 0) > W:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        for i, l in enumerate(lines):
            assert len(l) <= W + 2, l
            out.append((l, i))
        out.append(None)
    out.pop()
    s = '%s:\n' % label
    pre = '{COLOR BLUE}{SHADOW LIGHT_BLUE}' if blue else ''
    rows = []
    for k, item in enumerate(out):
        if item is None: continue
        l, i = item
        nxt = out[k + 1] if k + 1 < len(out) else 'END'
        end = '$' if nxt == 'END' else ('\\p' if nxt is None else ('\\n' if i == 0 else '\\l'))
        rows.append('\t.string "%s%s%s"\n' % (pre if not rows else '', l, end))
    return s + ''.join(rows) + '\n'

# map -> [(object local_id, speaker, burn paragraphs, seal paragraphs)]
NPCS = {
 'SaltgateDocks': [
  ('LOCALID_DOCKS_DOCKWORKER', 'DOCKWORKER',
   ["Covenant folk keep coming down the line with carts of ash. They say it's for bricks.", "Strange times. The ships still run, though."],
   ["The ferry's back on the morning run. First full deck I've seen in eight years.", "Half of them are coming home."]),
  ('LOCALID_DOCKS_WATER_SELLER', 'WATER SELLER',
   ["Business is terrible. The Covenant hands out water from the new wells for free.", "...Can't say I mind, really."],
   ["The pipes from BRINEWORKS run clean now. Nobody needs my barrels.", "I'm thinking of selling flowers."])],
 'OldRailBridge': [
  ('LOCALID_RAILBRIDGE_OLD_WORKER', 'OLD WORKER',
   ["The rail crews quit when the CORE went up. Covenant folk walk the tracks now, carrying stones north."],
   ["They're relaying the line to the CORE district. A memorial train will run on the anniversary."])],
 'Rustline': [
  ('LOCALID_RUSTLINE_WORKER', 'RAIL WORKER',
   ["Scrap prices went through the roof. The Covenant buys every beam for NEW CINDERHALL."],
   ["We got a contract! Real money, from the city, to fix the depot.", "Feels strange, getting paid."]),
  ('LOCALID_RUSTLINE_OLD_WOMAN', 'OLD WOMAN',
   ["My grandson went north with the Covenant. Says they're building a city out of ash.", "He writes every week. That's something."],
   ["I went to the CORE to see the names. Took me all morning to find my husband's.", "Then I just sat with him a while."]),
  ('LOCALID_RUSTLINE_KID', 'KID',
   ["It snows grey every morning now! Mom says don't eat it."],
   ["The sky's BLUE! Did you know it was blue?"])],
 'WitheredWalk': [
  ('LOCALID_WITHERED_GARDENER', 'GARDENER',
   ["Ash is good for soil, given time. That's what I tell myself."],
   ["The GEIGER COUNTER stopped clicking in my rows last week.", "I cried a little, if I'm honest."])],
 'Gardenshade': [
  ('LOCALID_GARDENSHADE_GARDENER', 'GARDENER',
   ["FERN says the fire took the last of the poison with it. The ash on my beds is just ash now."],
   ["Seedlings from FERN's lab. Every house gets a tray. Mine came up green!"])],
 'Glassfields': [
  ('LOCALID_GLASS_TRUCKER', 'TRUCKER',
   ["Covenant convoys every day, hauling glass north for their furnaces."],
   ["Road crews are clearing the slag. By spring you'll drive this in an hour."])],
 'TheKiln': [
  ('LOCALID_KILN_OLD_MAN', 'OLD MAN',
   ["The springs run hotter since the burn. Good for the joints, bad for the nerves."],
   ["The WELLNESS OFFICE hung a sign: CLOSED FOR GOOD.", "Best news this town ever had."]),
  ('LOCALID_KILN_OFFICER', 'TECHNICIAN',
   ["HALCYON's gone. I'm still here, testing the springs. Old habits."],
   ["I test the springs for the city now, not HALCYON. Same readings. Honest report."])],
 'OldHighway': [
  ('LOCALID_HIGHWAY_DRIFTER', 'DRIFTER',
   ["Ash on the highway, ash in my boots. The Covenant calls it a blessing. They call a lot of things that."],
   ["Cars on the old highway! Real cars, with people in them!"])],
 'Lanternrow': [
  ('LOCALID_LANTERN_SELLER', 'LANTERN SELLER',
   ["Everyone wants lanterns since the burn. Lights for the dead, lights for the road north."],
   ["Four hundred and twelve lanterns. We floated them down the canal the night they poured the seal."]),
  ('LOCALID_LANTERN_PREACHER', 'PREACHER',
   ["The fire came, as we said it would. Go north, child. See what grows from it."],
   ["Sealed. Buried. Forgotten, they hope.", "...Sister MAELIS tells us to make our peace with it. I'm trying."])],
 'FloodgateRoad': [
  ('LOCALID_FLOOD_PIPEFITTER', 'PIPEFITTER',
   ["With the CORE burned out, the water tests clean for the first time. Funny, that."],
   ["Sealed CORE, clean pipes. My crew works days now, not nights."])],
 'HollowRoad': [
  ('LOCALID_HOLLOW_MOURNER', 'MOURNER',
   ["There's nothing left at the CORE to visit. So I come here instead."],
   ["I've been to the memorial. They spelled his name right.", "That matters more than you'd think."]),
  ('LOCALID_HOLLOW_GRAVEDIGGER', 'GRAVEDIGGER',
   ["No new graves this month. First time in eight years."],
   ["We're moving the unmarked ones to the CORE memorial. Gentle work."])],
 'OldQuarter': [
  ('LOCALID_OLDQ_BELLRINGER', 'BELLRINGER',
   ["We rang the bells all night when the crater burned white. Couldn't think what else to do."],
   ["Four hundred and twelve rings at noon, one for every name. My arms still ache."]),
  ('LOCALID_OLDQ_NUN', 'SISTER',
   ["The Covenant took half our flock north. I pray they find what they're looking for."],
   ["Father OSRIC reads the names at every vigil now. It takes an hour. Nobody leaves early."])],
 'PylonWalk': [
  ('LOCALID_PYLON_SCAVENGER', 'SCAVENGER',
   ["Copper's worthless now. The Covenant only wants stone. Go figure."],
   ["The city pays for salvage now. Legit work! My mom's proud."])],
 'Skyway': [
  ('LOCALID_SKYWAY_WOMAN', 'WOMAN',
   ["The monorail's dead for good. The Covenant says we'll walk north."],
   ["They're rebuilding the Skyway line. SKYE's consulting. Of course she is."]),
  ('LOCALID_SKYWAY_BOY', 'BOY',
   ["I watched the crater burn white from my window. Brightest thing I ever saw."],
   ["Mom took me to the memorial. I found grandpa's name all by myself."])],
 'SpireRoad': [
  ('LOCALID_SPIRE_ROAD_PILGRIM', 'PILGRIM',
   ["I walked south to see the CORE burn. Now I'm walking north to see what comes after."],
   ["I went to the memorial to read my daughter's name.", "Now I'm going home. I have a home again."])],
 'HalcyonSpire': [
  ('LOCALID_SPIRE_CITY_GUARD_1', 'GUARD',
   ["HALCYON's dissolved. I just stand here because nobody told me to stop."],
   ["The SPIRE is city hall now. I guard the council. Same uniform, better boss."]),
  ('LOCALID_SPIRE_CITY_RICH_BOY', 'RICH BOY',
   ["Daddy's HALCYON shares are ash. Literally. The Covenant used them to light a hearth."],
   ["Daddy's being audited. By MARA! She's terrifying."]),
  ('LOCALID_SPIRE_CITY_WORKER', 'CLERK',
   ["HALCYON's archives went to the LANTERN PRESS. Every page. Every lie, in print."],
   ["I'm on the restoration board now. We meet in the old boardroom.", "We took the DIRECTOR's portrait down first thing."])],
 'TheCore': [
  ('LOCALID_CORE_SURVIVOR', 'SURVIVOR',
   ["The fire took the CORE and the walls with it. There's nothing left to hate. That's harder."],
   ["I've read every name on the stone. Took me three days.", "I knew fifty-one of them."])],
}

# ---------------- flags ----------------
FLAGS = {0x29C: ('FLAG_HIDE_CORE_HALCYON_CREWS', 'Halcyon cement crews at the Core (gone after the BURN)'),
         0x29D: ('FLAG_HIDE_CORE_COVENANT', 'Covenant zealots at the Core (gone after the SEAL)'),
         0x29E: ('FLAG_HIDE_CORE_MEMORIAL', 'the seal stone at the Core (SEAL only)'),
         0x29F: ('FLAG_HIDE_CORE_PILGRIM', 'Covenant pilgrim gathering ash at the Core (BURN only)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

BEGIN, END = '@ >>> requiem towns\n', '@ <<< requiem towns\n'
def strip_block(s):
    i = s.find(BEGIN)
    if i == -1: return s
    j = s.index(END, i) + len(END)
    return s[:i].rstrip('\n') + '\n' + s[j:]

for m, npcs in NPCS.items():
    js = json.load(open('data/maps/%s/map.json' % m))
    p = 'data/maps/%s/scripts.inc' % m
    s = strip_block(rd(p))
    s = re.sub(r'\tgoto_if_set FLAG_REQUIEM_(BURN|SEAL), \w+  @ requiem\n', '', s)
    block = BEGIN + '@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)\n'
    for lid, who, burn, seal in npcs:
        label = next(o['script'] for o in js['object_events'] if o['local_id'] == lid)
        m2 = re.search(r'^%s::\n(\tmsgbox \w+, MSGBOX_NPC\n)' % re.escape(label), s, re.M)
        assert m2, (m, label)
        s = s[:m2.start(1)] + ('\tgoto_if_set FLAG_REQUIEM_BURN, %s_Burn  @ requiem\n'
                               '\tgoto_if_set FLAG_REQUIEM_SEAL, %s_Seal  @ requiem\n' % (label, label)) + s[m2.start(1):]
        tb = label.replace('_EventScript_', '_Text_')
        block += ('\n%s_Burn::\n\tmsgbox %sBurn, MSGBOX_NPC\n\tend\n\n%s_Seal::\n\tmsgbox %sSeal, MSGBOX_NPC\n\tend\n\n'
                  % (label, tb, label, tb))
        burn = [who + ': ' + burn[0]] + burn[1:]
        seal = [who + ': ' + seal[0]] + seal[1:]
        block += text(tb + 'Burn', burn) + text(tb + 'Seal', seal)
    if m == 'TheCore':
        block += '''
TheCore_OnTransition:
	clearflag FLAG_HIDE_CORE_HALCYON_CREWS
	clearflag FLAG_HIDE_CORE_COVENANT
	setflag FLAG_HIDE_CORE_MEMORIAL
	setflag FLAG_HIDE_CORE_PILGRIM
	goto_if_set FLAG_REQUIEM_BURN, TheCore_EventScript_TransitionBurn
	goto_if_set FLAG_REQUIEM_SEAL, TheCore_EventScript_TransitionSeal
	end

TheCore_EventScript_TransitionBurn::
	setflag FLAG_HIDE_CORE_HALCYON_CREWS
	clearflag FLAG_HIDE_CORE_PILGRIM
	end

TheCore_EventScript_TransitionSeal::
	setflag FLAG_HIDE_CORE_COVENANT
	clearflag FLAG_HIDE_CORE_MEMORIAL
	end

TheCore_EventScript_Memorial::
	lockall
	special BufferPlayerSurname
	msgbox TheCore_Text_Memorial, MSGBOX_DEFAULT
	releaseall
	end

TheCore_EventScript_Pilgrim::
	msgbox TheCore_Text_Pilgrim, MSGBOX_NPC
	end

'''
        block += text('TheCore_Text_Memorial', [
            'IN MEMORY OF THE FOUR HUNDRED AND TWELVE OF CINDERHALL.',
            'WE SEALED IT. WE DID NOT FORGET.'])
        # the surname line goes in blue after the inscription
        block = block.replace('\t.string "WE SEALED IT. WE DID NOT FORGET.$"\n',
                              '\t.string "WE SEALED IT. WE DID NOT FORGET.\\p"\n'
                              '\t.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The first two names on the stone\\n"\n'
                              '\t.string "end in {STR_VAR_1}. Your mom\'s and\\l"\n'
                              '\t.string "your dad\'s.$"\n')
        block += text('TheCore_Text_Pilgrim', [
            'COVENANT PILGRIM: Each of us carries a handful of ash north from here.',
            'One for every hearth in NEW CINDERHALL.'])
    block += END
    s = s.rstrip('\n') + '\n\n' + block
    wr(p, s)

# ---------------- The Core: map script, objects ----------------
p = 'data/maps/TheCore/scripts.inc'; s = rd(p)
if 'map_script MAP_SCRIPT_ON_TRANSITION, TheCore_OnTransition' not in s:
    s = s.replace('TheCore_MapScripts::\n\t.byte 0\n',
                  'TheCore_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, TheCore_OnTransition\n\t.byte 0\n', 1)
    wr(p, s)
p = 'data/maps/TheCore/map.json'; d = json.load(open(p))
HALCYON = {'LOCALID_CORE_DUFF', 'LOCALID_CORE_GRADY', 'LOCALID_CORE_PIA', 'LOCALID_CORE_SURVEYOR', 'LOCALID_CORE_MIXER'}
COVENANT = {'LOCALID_CORE_EMBER', 'LOCALID_CORE_SOOT', 'LOCALID_CORE_ASHE'}
for o in d['object_events']:
    if o['local_id'] in HALCYON: o['flag'] = 'FLAG_HIDE_CORE_HALCYON_CREWS'
    if o['local_id'] in COVENANT: o['flag'] = 'FLAG_HIDE_CORE_COVENANT'
def obj(lid, gfx, x, y, move, script, flag):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}
d['object_events'] = [o for o in d['object_events'] if o['local_id'] not in ('LOCALID_CORE_MEMORIAL', 'LOCALID_CORE_PILGRIM')] + [
    obj('LOCALID_CORE_MEMORIAL', 'OBJ_EVENT_GFX_TRICK_HOUSE_STATUE', 21, 17, 'MOVEMENT_TYPE_NONE', 'TheCore_EventScript_Memorial',
        'FLAG_HIDE_CORE_MEMORIAL'),
    obj('LOCALID_CORE_PILGRIM', 'OBJ_EVENT_GFX_HEX_MANIAC', 21, 17, 'MOVEMENT_TYPE_FACE_UP', 'TheCore_EventScript_Pilgrim',
        'FLAG_HIDE_CORE_PILGRIM')]
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print('ok')
