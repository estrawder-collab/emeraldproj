"""Ashen Requiem: THE STATIC, the LANTERN PRESS's hacker half, who leak HALCYON's network back doors as passwords.
Run from repo root. Re-runnable: objects are keyed LOCALID_STATIC_<MAP>, scripts/text sit between
`@ >>> static` / `@ <<< static` at the end of each map's scripts.inc.

Every PC in Cinderhall runs on HALCYON NET (the PC's PASSWORDS menu says so); Halcyon's engineers left maintenance codes in
it. One ordinary-looking person per district hints a password or two that fits the place. The Lantern Press office has the
operator who explains the group; the Spire district member reveals the founder's handle (DEMON, the man in the player's
flat) once Halcyon has fallen (story 37).

Placement is automatic: a reachable cell (check_reach rules) whose 8 neighbours are reachable too (so nobody blocks a
path), at least 2 tiles from warps, signs, triggers and other people, outside every trainer's sight, plain floor, nearest
to a target point. check_reach is re-run afterwards.
"""
import json, os, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr

W = 33

def text(label, paras):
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
    rows = []
    for k, item in enumerate(out):
        if item is None: continue
        l, i = item
        nxt = out[k + 1] if k + 1 < len(out) else 'END'
        end = '$' if nxt == 'END' else ('\\p' if nxt is None else ('\\n' if i == 0 else '\\l'))
        rows.append('\t.string "%s%s"\n' % (l, end))
    return '%s:\n' % label + ''.join(rows) + '\n'

# map -> (graphics, target x,y or None = centre, paragraphs, paragraphs after story 37 or None)
NPCS = {
 'SaltgateDocks': ('OBJ_EVENT_GFX_MAN_3', (22, 40), [
    "Psst. You're new here. Then you haven't heard of the STATIC.",
    "Every PC in CINDERHALL runs on HALCYON's network. Their engineers left back doors in it. Maintenance codes.",
    "We collect them. People call them passwords. Pick PASSWORDS on any PC and type one in.",
    "Here's an easy one: MONEYBAGS. HALCYON's payroll test. Trainers pay you double.",
    "Or NOPENNY, if you like being broke. Pass it on."], None),
 'Rustline': ('OBJ_EVENT_GFX_WOMAN_3', None, [
    "HALCYON bred perfect POKéMON for its security teams. The lab code was FULLIVS.",
    "Type it at a PC and every POKéMON you catch or get comes out flawless. 31 in every stat.",
    "EMPTYIVS does the opposite, for people who like it hard.",
    "Don't say you heard it from the STATIC."], None),
 'WitheredWalk': ('OBJ_EVENT_GFX_HIKER', None, [
    "HALCYON's fitness program sent EV gear to every office in the city. The code still works: POWERPACK.",
    "Type it at a PC and the MACHO BRACE and all six POWER items are yours.",
    "Compliments of the STATIC."], None),
 'Gardenshade': ('OBJ_EVENT_GFX_POKEFAN_F', None, [
    "FERN says plants know when the soil's poisoned. HALCYON's pharmacy knew too.",
    "Their stock codes still open the crates. MINTYFRESH gets you a box of Nature MINTS.",
    "SHINYCHARM gets you the charm they kept for the executives.",
    "The STATIC lifted both. Use them before HALCYON notices."], None),
 'Glassfields': ('OBJ_EVENT_GFX_CAMPER', None, [
    "HALCYON tested its battle sims out here, where nobody would watch.",
    "One setting took the luck out of every hit. NODAMAGEROLL. Every attack does the same damage, every time.",
    "The STATIC likes things predictable."], None),
 'TheKiln': ('OBJ_EVENT_GFX_MAN_5', None, [
    "The foundry sims kept the sun up forever. Weather from an Ability never wore off.",
    "HALCYON's code for it is GEN5WEATHER. Don't ask me what the 5 means. Ask the STATIC."], None),
 'OldHighway': ('OBJ_EVENT_GFX_BOY_2', None, [
    "HALCYON security trained new hires against LITEMODE: trainers with no IVs and no EVs at all.",
    "The veterans got FULLEVS. Every stat maxed.",
    "The STATIC leaked both. Pick your poison at any PC."], None),
 'Lanternrow_Press': ('OBJ_EVENT_GFX_SCIENTIST_1', None, [
    "STATIC OPERATOR: So you found us. The STATIC is the LANTERN PRESS's quiet half.",
    "The editors print what HALCYON did. We take what HALCYON built and hand it back to the city.",
    "Every password is one of their back doors, left open. Some come in packs: EASYMODE, HARDMODE, QOL, CASSPACK.",
    "WONDER TRADE runs on their network too. Type MONO and a type, like MONOFIRE, and it only sends you that type.",
    "Our founder signed every leak with one name. When HALCYON falls, ask the STATIC in the SPIRE district."], None),
 'FloodgateRoad': ('OBJ_EVENT_GFX_LASS', None, [
    "HALCYON ran tournaments for its sponsors. House rules: no items. Not even a POTION.",
    "NOITEMS shuts the BAG for both sides in trainer battles. STOPITEMS only stops your opponent.",
    "The STATIC thinks that's fairer."], None),
 'Brineworks': ('OBJ_EVENT_GFX_YOUNGSTER', None, [
    "The gang kids down here have one rule. One catch per district, and if it faints, it's gone.",
    "HALCYON's engineers played it after hours. The STATIC found their code: NUZLOCKE.",
    "Dupes and shinies don't count. Respect."], None),
 'HollowRoad': ('OBJ_EVENT_GFX_GENTLEMAN', None, [
    "HALCYON gave its executives an EXP. SHARE they could switch off and on.",
    "The code is FREEEXPALL. One of the few nice things they ever made. The STATIC set it free."], None),
 'OldQuarter': ('OBJ_EVENT_GFX_EXPERT_M', None, [
    "HALCYON's security AI could read a trainer's whole team before the first POKéMON came out.",
    "The test code is OMNISCIENCE. Turn it on and every trainer knows your moves.",
    "The STATIC doesn't recommend it. The monks would, probably."], None),
 'PylonWalk': ('OBJ_EVENT_GFX_GIRL_3', None, [
    "Fine tuning, from the STATIC. NOEXP stops your POKéMON gaining Exp. STOPGAINS stops their EVs.",
    "OPP0IV and OPP0EV weaken trainers. HIGHSTANDARD gives them 31 IVs. FLATEVS gives them 85 EVs.",
    "Type any of them again to turn it off."], None),
 'Skyway': ('OBJ_EVENT_GFX_MANIAC', None, [
    "The monorail ran combat sims for the guards on the ride in. You could dial the opposition up or down.",
    "LEVELOFFSET shifts every trainer's levels by a set amount. PERCENTLEVEL shifts them by a percentage.",
    "The STATIC rode that train for a month to get those."], None),
 'SpireRoad': ('OBJ_EVENT_GFX_PICNICKER', None, [
    "There's a code the STATIC still can't explain. The network answers to the city's own name.",
    "Type CINDERHALL at a PC. See what HALCYON wrote about us."], None),
 'HalcyonSpire': ('OBJ_EVENT_GFX_BEAUTY', (25, 22), [
    "This is HALCYON's own district. Even here, the STATIC has ears.",
    "Their archive is locked behind the time every clock in the city stopped. Four digits. You know them.",
    "Type them at a PC sometime."], [
    "HALCYON's finished. The STATIC can finally say it.",
    "Our founder signed every leak with one name: DEMON. Type it at a PC exactly like that, with a capital D.",
    "It's everything we ever took from them, in one word.",
    "Funny thing. I hear DEMON lives in SALTGATE DOCKS. Right next door to you."]),
}

# map -> paragraphs once the Requiem choice is made (story 39); these members point at the postgame HALCYON RELAY.
# the STATIC OPERATOR also 'loses' a marked HALCYON file (data/scripts/ashen_suspicion.inc)
HOOK = {'Lanternrow_Press': 'EventScript_AshenStaticHooks'}  # scrub + keycard (ashen_terminals.inc)

POST = {
 'HalcyonSpire': [
    "The STATIC is making its last move. HALCYON NET's relay sits under the old harbor door, down by the water.",
    "Every record they kept is on those drives. WIRE's waiting there. Bring your best team.",
    "Oh, and DEMON lives next door to you in SALTGATE DOCKS. Type his name at a PC sometime."],
}

def esc(s):
    return s.replace('"', '\\"')

total = 0
for m, (gfx, target, paras, late) in NPCS.items():
    j = cr.map_json(m)
    lid = 'LOCALID_STATIC_' + re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper().replace('__', '_')
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != lid]
    cr._maps[m] = j
    trap, unreached, pockets = cr.check(m)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    goodxy = {(x, y): z for (x, y, z) in good}
    busy = set()
    for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) + (j.get('bg_events') or []) + j['object_events']:
        busy.add((e['x'], e['y']))
    sight = set()
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE':
            continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, n + 1):
                sight.add((o['x'] + dx * k, o['y'] + dy * k))
    tx, ty = target if target else (L.W // 2, L.H // 2)
    indoor = 'MAP_TYPE_INDOOR' == j.get('map_type')
    best = None
    for strict in (True, False):
        for (x, y), z in goodxy.items():
            if not (2 <= x < L.W - 2 and 2 <= y < L.H - 2) or (x, y) in sight:
                continue
            if beh[(x, y)] != 'MB_NORMAL' or L.get(x, y)[2] in (0, 15):
                continue
            if any(abs(x - bx) <= 2 and abs(y - by) <= 2 for (bx, by) in busy):
                continue
            nb = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
            if strict and not all(p in goodxy for p in nb):
                continue
            if not strict and sum((x + dx, y + dy) in goodxy for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 3:
                continue
            d = (x - tx) ** 2 + (y - ty) ** 2
            if best is None or d < best[0]:
                best = (d, x, y, L.get(x, y)[2])
        if best:
            break
    assert best, m
    _, x, y, z = best
    script = '%s_EventScript_Static' % m
    j['object_events'].append({'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': z,
        'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': '0'})
    open('data/maps/%s/map.json' % m, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')

    p = 'data/maps/%s/scripts.inc' % m
    s = open(p).read()
    s = re.sub(r'\n*@ >>> static[^\n]*\n.*?@ <<< static\n', '\n', s, flags=re.S)
    blk = '@ >>> static (tools/ashen/gen_static.py)\n%s::\n' % script
    if late:
        blk += '\tlock\n\tfaceplayer\n'
        if m in POST:
            blk += '\tgoto_if_ge VAR_ASHEN_STORY, 39, %s_Post\n' % script
        blk += '\tgoto_if_ge VAR_ASHEN_STORY, 37, %s_Late\n' % script
        blk += '\tmsgbox %s_Text_Static, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % m
        blk += '%s_Late::\n\tmsgbox %s_Text_StaticLate, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (script, m)
        if m in POST:
            blk += '%s_Post::\n\tmsgbox %s_Text_StaticPost, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (script, m)
    elif m in HOOK:
        blk += '\tlock\n\tfaceplayer\n\tcall %s\n\tmsgbox %s_Text_Static, MSGBOX_DEFAULT\n\trelease\n\tend\n\n' % (HOOK[m], m)
    else:
        blk += '\tmsgbox %s_Text_Static, MSGBOX_NPC\n\tend\n\n' % m
    blk += text('%s_Text_Static' % m, [esc(q) for q in paras])
    if late:
        blk += text('%s_Text_StaticLate' % m, [esc(q) for q in late])
    if m in POST:
        blk += text('%s_Text_StaticPost' % m, [esc(q) for q in POST[m]])
    blk += '@ <<< static\n'
    s = s.rstrip('\n') + '\n\n' + blk
    open(p, 'w').write(s)
    print('%-18s %-28s at %d,%d (elev %d)' % (m, lid, x, y, z))
    total += 1

# the PC menu speaks HALCYON NET
p = 'data/scripts/ashen_passwords.inc'
s = open(p).read()
s = s.replace('AshenPW_Text_Menu:\n\t.string "PASSWORDS$"', 'AshenPW_Text_Menu:\n\t.string "HALCYON NET: MAINTENANCE ACCESS$"')
s = s.replace('\t.string "You can also enter them later at\\n"\n\t.string "any PC.$"',
              '\t.string "You can also enter them later at\\n"\n\t.string "any PC. People in CINDERHALL\\l"\n\t.string "know a few.$"')
open(p, 'w').write(s)
p = 'src/ashen_passwords.c'
s = open(p).read()
s = s.replace('StringCopy(gStringVar4, COMPOUND_STRING("That password isn\'t recognized."));',
              'StringCopy(gStringVar4, COMPOUND_STRING("ACCESS DENIED.\\nThat password isn\'t recognized."));')
open(p, 'w').write(s)
print(total, 'people')
