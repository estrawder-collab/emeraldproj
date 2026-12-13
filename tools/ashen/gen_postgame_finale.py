"""Ashen Requiem postgame finale: THE LAST EDITION. Run from repo root. Re-runnable (keyed objects, `@ >>> finale` block,
the map-script table and the editor's hook are replaced in place).

Once all six postgame bosses are beaten (Calloway in North Reach, Mirewood, Old Cinderhall, the Relay, Aurel on the
Meridian, the Undertow), the next visit to the LANTERN PRESS (Lanternrow) plays the finale: WREN, ILSE, CORIN and MARA
are waiting, the evidence from every area goes into one story, the editor stops the press, the front page clears the
player's family name, Wren hands over a SHINY CHARM (a Gold Bottle Cap if you already own one) and an ending card closes
it. Burn and Seal get their own lines and headline. Before that, the editor counts the stories you've brought in and
hints where the missing ones are. Flag 0x479 FLAG_ASHEN_FINALE_DONE; the cast's visibility is FLAG_TEMP_11 (set on
transition unless the finale is due or done), the scene runs from VAR_TEMP_1 = 1 (ON_FRAME).
"""
import json, re

def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)

s = rd('include/constants/flags.h')
if 'FLAG_ASHEN_FINALE_DONE' not in s:
    s, n = re.subn(r'#define FLAG_UNUSED_0x479(\s+)0x479(\s*)// Unused Flag',
                   '#define FLAG_ASHEN_FINALE_DONE 0x479 // Ashen Requiem: the Lantern Press finale (all six postgame bosses)', s)
    assert n == 1
    wr('include/constants/flags.h', s)

P = 'Lanternrow_Press'
BOSSES = [('FLAG_ASHEN_REACH_CALLOWAY_BEATEN', "CALLOWAY was seen running north of the BRINEWORKS."),
          ('FLAG_ASHEN_MIRE_BOSS_BEATEN', "Something's wrong with the swamp behind GARDENSHADE's old tunnel."),
          ('FLAG_ASHEN_CINDER_BOSS_BEATEN', "The old town above the SPIRE has visitors again."),
          ('FLAG_ASHEN_RELAY_BOSS_BEATEN', "The STATIC says HALCYON NET is still running under the SPIRE's harbor."),
          ('FLAG_ASHEN_BEAT_MERIDIAN_AUREL', "AUREL was taken up the old siren mast behind the MUSEUM."),
          ('FLAG_ASHEN_UNDERTOW_BOSS_BEATEN', "A cave in the sea cliff east of the SPIRE. HALCYON fenced it off.")]

# ---------------- the cast ----------------
m = json.load(open('data/maps/%s/map.json' % P))
CAST = [('LOCALID_PRESS_WREN', 'OBJ_EVENT_GFX_BOY_2', 6, 4, 'MOVEMENT_TYPE_FACE_DOWN', 'Wren'),
        ('LOCALID_PRESS_ILSE', 'OBJ_EVENT_GFX_EXPERT_F', 5, 6, 'MOVEMENT_TYPE_FACE_RIGHT', 'Ilse'),
        ('LOCALID_PRESS_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 9, 7, 'MOVEMENT_TYPE_FACE_LEFT', 'Corin'),
        ('LOCALID_PRESS_MARA', 'OBJ_EVENT_GFX_ANABEL', 11, 5, 'MOVEMENT_TYPE_FACE_LEFT', 'Mara')]
ids = {c[0] for c in CAST}
m['object_events'] = [o for o in m['object_events'] if o.get('local_id') not in ids] + [
    {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': mv, 'movement_range_x': 0,
     'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
     'script': '%s_EventScript_Finale%s' % (P, nm), 'flag': 'FLAG_TEMP_11'} for lid, gfx, x, y, mv, nm in CAST]
wr('data/maps/%s/map.json' % P, json.dumps(m, indent=2, ensure_ascii=False) + '\n')

# ---------------- scripts ----------------
sp = 'data/maps/%s/scripts.inc' % P
s = rd(sp)
HEAD = '''%s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, %s_OnFrame
	.byte 0
''' % (P, P, P)
s = re.sub(r'%s_MapScripts::\n(\tmap_script[^\n]*\n)*\t\.byte 0\n' % P, HEAD, s, count=1)
hook = '\tgoto_if_ge VAR_ASHEN_STORY, 39, %s_EventScript_EditorPostgame  @ finale\n' % P
if hook not in s:
    a = '%s_EventScript_EditorPrinting::\n\tcall %s_EventScript_GiveLanternIfMissing\n' % (P, P)
    assert a in s
    s = s.replace(a, a + hook, 1)
s = re.sub(r'\n?@ >>> finale[^\n]*\n.*?@ <<< finale\n', '\n', s, flags=re.S)

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
def wrap(t, width=33):
    vis = lambda u: len(re.sub(r'\{STR_VAR_\d\}', 'XXXXXXXXXX', re.sub(r'\{(COLOR|SHADOW)\x00?[^}]*\}', '', u)))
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

B = []
A = B.append
A('@ >>> finale (tools/ashen/gen_postgame_finale.py)\n')
A('%s_OnTransition:\n\tsetflag FLAG_TEMP_11\n\tsetvar VAR_TEMP_1, 0\n\tgoto_if_lt VAR_ASHEN_STORY, 39, %s_EventScript_FinaleNo\n'
  '\tgoto_if_set FLAG_ASHEN_FINALE_DONE, %s_EventScript_FinaleShowCast\n' % (P, P, P))
for f, _ in BOSSES: A('\tgoto_if_unset %s, %s_EventScript_FinaleNo\n' % (f, P))
A('\tsetvar VAR_TEMP_1, 1\n%s_EventScript_FinaleShowCast::\n\tclearflag FLAG_TEMP_11\n%s_EventScript_FinaleNo::\n\tend\n\n' % (P, P))
A('%s_OnFrame:\n\tmap_script_2 VAR_TEMP_1, 1, %s_EventScript_Finale\n\t.2byte 0\n\n' % (P, P))
A('''%(P)s_EventScript_Finale::
	lockall
	setvar VAR_TEMP_1, 0
	applymovement LOCALID_PLAYER, %(P)s_Movement_WalkIn
	waitmovement 0
	msgbox %(P)s_Text_FinaleWren1, MSGBOX_DEFAULT
	msgbox %(P)s_Text_FinaleEvidence, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_ILSE, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox %(P)s_Text_FinaleIlse, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_CORIN, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	call_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_FinaleBurn1
	call_if_set FLAG_REQUIEM_SEAL, %(P)s_EventScript_FinaleSeal1
	applymovement LOCALID_PRESS_EDITOR, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox %(P)s_Text_FinaleEditor, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_OBTAIN_TMHM
	waitfanfare
	playbgm MUS_ASHEN_REQUIEM, FALSE
	call_if_set FLAG_REQUIEM_BURN, %(P)s_EventScript_FinaleBurnHeadline
	call_if_set FLAG_REQUIEM_SEAL, %(P)s_EventScript_FinaleSealHeadline
	special BufferPlayerSurname
	msgbox %(P)s_Text_FinaleName, MSGBOX_DEFAULT
	checkitem ITEM_SHINY_CHARM
	goto_if_eq VAR_RESULT, TRUE, %(P)s_EventScript_FinaleCap
	msgbox %(P)s_Text_FinaleGift, MSGBOX_DEFAULT
	giveitem ITEM_SHINY_CHARM
	goto %(P)s_EventScript_FinaleCard
	end

%(P)s_EventScript_FinaleCap::
	msgbox %(P)s_Text_FinaleGift, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
%(P)s_EventScript_FinaleCard::
	setflag FLAG_ASHEN_FINALE_DONE
	closemessage
	fadescreen FADE_TO_BLACK
	msgbox %(P)s_Text_FinaleCard, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	fadedefaultbgm
	releaseall
	end

%(P)s_EventScript_FinaleBurn1::
	msgbox %(P)s_Text_FinaleCorinBurn, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_MARA, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox %(P)s_Text_FinaleMaraBurn, MSGBOX_DEFAULT
	return

%(P)s_EventScript_FinaleSeal1::
	msgbox %(P)s_Text_FinaleCorinSeal, MSGBOX_DEFAULT
	applymovement LOCALID_PRESS_MARA, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox %(P)s_Text_FinaleMaraSeal, MSGBOX_DEFAULT
	return

%(P)s_EventScript_FinaleBurnHeadline::
	msgbox %(P)s_Text_FinaleHeadlineBurn, MSGBOX_DEFAULT
	return

%(P)s_EventScript_FinaleSealHeadline::
	msgbox %(P)s_Text_FinaleHeadlineSeal, MSGBOX_DEFAULT
	return

%(P)s_Movement_WalkIn:
	walk_up
	walk_up
	walk_in_place_faster_up
	step_end

%(P)s_EventScript_FinaleWren::
	msgbox %(P)s_Text_AfterWren, MSGBOX_NPC
	end

%(P)s_EventScript_FinaleIlse::
	msgbox %(P)s_Text_AfterIlse, MSGBOX_NPC
	end

%(P)s_EventScript_FinaleCorin::
	msgbox %(P)s_Text_AfterCorin, MSGBOX_NPC
	end

%(P)s_EventScript_FinaleMara::
	msgbox %(P)s_Text_AfterMara, MSGBOX_NPC
	end

@ the editor after the Requiem: counts the stories you've brought in and hints at the rest
%(P)s_EventScript_EditorPostgame::
	goto_if_set FLAG_ASHEN_FINALE_DONE, %(P)s_EventScript_EditorSoldOut
	setvar VAR_0x8004, 0
''' % {'P': P})
for f, _ in BOSSES: A('\tcall_if_set %s, %s_EventScript_EditorCount\n' % (f, P))
A('\tbuffernumberstring STR_VAR_1, VAR_0x8004\n\tmsgbox %s_Text_EditorCount, MSGBOX_DEFAULT\n' % P)
for i, (f, _) in enumerate(BOSSES):
    A('\tgoto_if_unset %s, %s_EventScript_EditorHint%d\n' % (f, P, i))
A('\trelease\n\tend\n\n')
for i, (f, _) in enumerate(BOSSES):
    A('%s_EventScript_EditorHint%d::\n\tmsgbox %s_Text_EditorHint%d, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (P, i, P, i))
A('''%(P)s_EventScript_EditorCount::
	addvar VAR_0x8004, 1
	return

%(P)s_EventScript_EditorSoldOut::
	msgbox %(P)s_Text_EditorSoldOut, MSGBOX_DEFAULT
	release
	end

''' % {'P': P})
TEXT = {
    'FinaleWren1': "WREN: There you are! Sit down, CHAMPION. Everybody's here, and the press is warm.",
    'FinaleEvidence': "WREN: Look at it all. CALLOWAY's confession. HALCYON's outfall log from the swamp. The demolition order for "
                      "OLD CINDERHALL.|HALCYON NET's drives. The siren on the MERIDIAN that never sounded. And THANE's launch, "
                      "fuelled at 02:40.",
    'FinaleIlse': "ILSE: Every piece says the same thing. He knew. He planned it, and he planned to leave before it went.",
    'FinaleCorinBurn': "CORIN: The COVENANT will say the fire was right. Maybe it was. But now everybody knows why it had to burn.",
    'FinaleMaraBurn': "MARA: My father's name goes on the memorial stone, under the 412. So nobody forgets who put them there.",
    'FinaleCorinSeal': "CORIN: The CORE's sealed, and now the truth's out too. Feels like I can finally breathe.",
    'FinaleMaraSeal': "MARA: My father will answer for every line of it. In court, in daylight. I'll be there.",
    'FinaleEditor': "EDITOR: Stop the press! Pull the front page. Here's tomorrow's!",
    'FinaleHeadlineBurn': BLUE + "THE LANTERN PRESS: CINDERHALL REMEMBERS. THE DIRECTOR KNEW.",
    'FinaleHeadlineSeal': BLUE + "THE LANTERN PRESS: THE WHOLE TRUTH. HALCYON PLANNED IT, AND PLANNED TO RUN.",
    'FinaleName': "WREN: Read the first line. Engineer {STR_VAR_1}. Cleared. Tried to vent the CORE, locked out by the "
                  "DIRECTOR'S KEY.|In print, where everybody can read it. Eight years late, but it's there.",
    'FinaleGift': "WREN: The LANTERN PRESS wants you to have this. You found every story. You might as well find the rare "
                  "ones too.",
    'FinaleCard': BLUE + "The last edition went out at dawn. By noon, every town from SALTGATE to the SPIRE had read it.|"
                  "ASHEN REQUIEM. Thank you for playing.",
    'AfterWren': "WREN: First print run sold out by lunch. Second one too. The BRINEWORKS kids are selling them door to door.",
    'AfterIlse': "ILSE: I signed my name to a lie once. This time it's under the truth. That helps more than I thought.",
    'AfterCorin': "CORIN: Hey, battle me again sometime? Just for fun. That's allowed now, right?",
    'AfterMara': "MARA: I keep a copy on the roof garden. It's the only thing my father ever built that I'm proud of.",
    'EditorCount': "EDITOR: After the REQUIEM, one story's not enough. We have {STR_VAR_1} of the six we need for the last edition.",
    'EditorSoldOut': "EDITOR: The last edition sold out twice. We're printing a third. Thank you, CHAMPION.",
}
for i, (f, hint) in enumerate(BOSSES): TEXT['EditorHint%d' % i] = 'EDITOR: ' + hint
A(''.join(text('%s_Text_%s' % (P, k), v) + '\n' for k, v in TEXT.items()))
A('@ <<< finale\n')
wr(sp, s.rstrip('\n') + '\n\n' + ''.join(B))
print('ok')
