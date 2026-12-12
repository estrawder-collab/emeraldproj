"""THE CORE SHUTTLE, postgame side quest + fast travel. Run from repo root (after the town generators and gen_static.py).
Re-runnable: stop signs are rewritten in place, script blocks sit between `@ >>> shuttle` / `@ <<< shuttle` markers.

The Core Shuttle ran through the towns to the Core until 03:12. From story 39 WREN's UNCLE (Rustline Workshop) wants it
back: the cars are scrap, but a handcar line works if somebody resets the junction box at every old stop. Each stop is a
sign post (General 0x003) placed by this script next to a town's main road (FLAG_ASHEN_SHUTTLE_<STOP>); Rustline's is fixed
when you take the job. At a fixed stop you can ride to any other fixed stop (dynmultipush menu, `warp` to the cell south
of that stop's sign). With every stop fixed the uncle gives a LUCKY EGG and opens the CORE LOOP: a ride past the Core
(Burn or Seal narration) that brings you back where you started.
Flags: 0x88E quest, 0x8E3 done, 0x8E5-0x8EA + 0x88F the seven stops.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout
from reach import reachable

def wrap(text, width=33):
    """'|' starts a new box; returns the body of a .string list (curly quotes for straight ones)."""
    parts = text.split('"')
    text = ''.join(p + ('“' if i % 2 == 0 else '”') if i < len(parts) - 1 else p for i, p in enumerate(parts))
    out, paras = [], text.split('|')
    for pi, para in enumerate(paras):
        lines, cur = [], ''
        for w in para.split(' '):
            plain = re.sub(r'\{[^}]*\}', 'XXXXXXX' if w.startswith('{STR') else '', w)
            if cur and len(re.sub(r'\{[^}]*\}', '', cur)) + 1 + len(plain) > width: lines.append(cur); cur = w
            else: cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        for li, l in enumerate(lines):
            end = ('\\p' if pi < len(paras) - 1 else '$') if li == len(lines) - 1 else ('\\n' if li == 0 else '\\l')
            out.append('\t.string "%s%s"\n' % (l, end))
    return ''.join(out)

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
def rd(p): return open(p).read()
def wj(p, d): open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

# name, map, preferred sign cell
STOPS = [('SALTGATE', 'SaltgateDocks', 'MAP_SALTGATE_DOCKS', (30, 12)),
         ('RUSTLINE', 'Rustline', 'MAP_RUSTLINE', (9, 16)),
         ('LANTERNROW', 'Lanternrow', 'MAP_LANTERNROW', (34, 11)),
         ('BRINEWORKS', 'Brineworks', 'MAP_BRINEWORKS', (30, 11)),
         ('OLD QUARTER', 'OldQuarter', 'MAP_OLD_QUARTER', (32, 19)),
         ('SKYWAY', 'Skyway', 'MAP_SKYWAY', (8, 12)),
         ('HALCYON SPIRE', 'HalcyonSpire', 'MAP_HALCYON_SPIRE', (45, 19))]
FLAGS = {'FLAG_ASHEN_SHUTTLE_QUEST': 0x88E, 'FLAG_ASHEN_SHUTTLE_DONE': 0x8E3,
         'FLAG_ASHEN_SHUTTLE_SALTGATE': 0x8E5, 'FLAG_ASHEN_SHUTTLE_RUSTLINE': 0x8E6, 'FLAG_ASHEN_SHUTTLE_LANTERNROW': 0x8E7,
         'FLAG_ASHEN_SHUTTLE_BRINEWORKS': 0x8E8, 'FLAG_ASHEN_SHUTTLE_OLD_QUARTER': 0x8E9, 'FLAG_ASHEN_SHUTTLE_SKYWAY': 0x8EA,
         'FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE': 0x88F}
def fl(stop): return 'FLAG_ASHEN_SHUTTLE_' + stop.replace(' ', '_')

fh = rd('include/constants/flags.h')
for name, v in FLAGS.items():
    fh = re.sub(r'#define FLAG_UNUSED_0x%X\s+\(SYSTEM_FLAGS \+ 0x%X\) // Unused Flag' % (v, v - 0x860),
                '#define %s (SYSTEM_FLAGS + 0x%X) // Ashen Requiem: the Core Shuttle (gen_shuttle.py)' % (name, v - 0x860), fh)
open('include/constants/flags.h', 'w').write(fh)
for name in FLAGS: assert name in rd('include/constants/flags.h'), name

# ---------------- place the stop signs ----------------
PLACED = {}
SAVEDP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shuttle_cells.json')
SAVED = json.load(open(SAVEDP)) if os.path.exists(SAVEDP) else {}
for stop, m, const, (px, py) in STOPS:
    p = 'data/maps/%s/map.json' % m; d = json.load(open(p))
    script = '%s_EventScript_ShuttleStop' % m
    L = Layout(d['layout'])
    for b in [b for b in d['bg_events'] if b.get('script') == script]:     # a re-run: put the old cell back first
        if m in SAVED: L.set_raw(b['x'], b['y'], SAVED[m])
    L.save(); L = Layout(d['layout'])
    d['bg_events'] = [b for b in d['bg_events'] if b.get('script') != script]
    busy = set()
    for k in ('object_events', 'warp_events', 'coord_events', 'bg_events'):
        for e in d[k]:
            for dx in range(-2, 3):
                for dy in range(-2, 3): busy.add((e['x'] + dx, e['y'] + dy))
    starts = [(w['x'], w['y'] + 1) for w in d['warp_events'] if w['y'] + 1 < L.H] + \
             [(x, y) for y in range(L.H) for x in (0, L.W - 1)] + [(x, y) for x in range(L.W) for y in (0, L.H - 1)]
    starts = [s for s in starts if L.get(*s)[1] == 0 and L.get(*s)[2] != 1]
    R = reachable(d['layout'], starts)
    def ok(x, y):
        if not (2 <= x < L.W - 2 and 2 <= y < L.H - 3) or (x, y) in busy or (x, y + 1) in busy: return False
        if (x, y) not in R or (x, y + 1) not in R: return False
        # the sign must not cut a path: every walkable neighbour of (x, y) stays connected without it
        nb = [(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, -1), (0, 1)) if (x + a, y + b) in R]
        R2 = reachable(d['layout'], [nb[0]], blocked={(x, y)}) if nb else set()
        return all(n in R2 for n in nb)
    cand = sorted(((abs(x - px) + abs(y - py), x, y) for y in range(L.H) for x in range(L.W)), key=lambda t: t[0])
    for _, x, y in cand:
        if ok(x, y): break
    else: raise SystemExit('no spot for ' + stop)
    L = Layout(d['layout']); SAVED[m] = L.raw(x, y); L.set(x, y, 0x003, 1, 3); L.save()
    d['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
                           'script': script})
    wj(p, d)
    PLACED[stop] = (m, const, x, y)
    print('%-14s %-14s sign %d,%d (asked %d,%d)' % (stop, m, x, y, px, py))

json.dump(SAVED, open(SAVEDP, 'w'), indent=1)

# ---------------- per-map wrappers ----------------
for i, (stop, m, const, _) in enumerate(STOPS):
    sp = 'data/maps/%s/scripts.inc' % m; s = rd(sp)
    s = re.sub(r'\n?@ >>> shuttle[^\n]*\n.*?@ <<< shuttle\n', '\n', s, flags=re.S)
    s = s.rstrip('\n') + '\n\n@ >>> shuttle (tools/ashen/gen_shuttle.py)\n%s_EventScript_ShuttleStop::\n\tsetvar VAR_0x8008, %d\n' \
        '\tgoto EventScript_AshenShuttleStop\n@ <<< shuttle\n' % (m, i)
    open(sp, 'w').write(s)

# ---------------- the shared scripts ----------------
T = {
 'Old': BLUE + "An old CORE SHUTTLE stop. The timetable is burnt down to its last line:|03:10 CORE LOOP.",
 'Fix': BLUE + "The junction box under the sign is dead. You reset the breakers and splice the cut cable, the way WREN's uncle showed you.|The signal lamp blinks, then holds: green.",
 'Count': BLUE + "{STR_VAR_1} of 7 stops on the line are working.",
 'All': BLUE + "That's all seven stops on the line. WREN's uncle will want to hear.",
 'Where': "SHUTTLE STOP. Where to?",
 'Ride': BLUE + "You pump the handcar out along the old line...",
 'LoopBurn': BLUE + "The CORE LOOP runs along the rim. Below, the Covenant's fires make a ring of light round the black cooling tower.|Ash comes down like snow on the rails. Somebody has hung lanterns on the old signal posts, one for every stop.|The line brings you back where you started.",
 'LoopSeal': BLUE + "The CORE LOOP runs along the rim. Below, the seal stone sits in the cement, and grass is coming up through the cracks.|A Lantern Press crew waves from the old platform. Somebody has painted the timetable back on: every stop, every hour.|The line brings you back where you started.",
 'UncleOffer': "UNCLE: You know what this yard was? The CORE SHUTTLE's depot. Every town, then the Core, every hour.|The cars are scrap. But a handcar runs on any rail, if the signals work.|Every old stop has a junction box under its sign. Reset them and I'll have the line running. I've fixed RUSTLINE's already.",
 'UncleCount': "UNCLE: {STR_VAR_1} of 7 stops working. SALTGATE, LANTERNROW, BRINEWORKS, the OLD QUARTER, the SKYWAY and the SPIRE all had one.",
 'UncleDone': "UNCLE: Seven of seven! The line's alive. Your parent built half these junction boxes, you know.|Here. A shuttle driver's lucky charm. And the CORE LOOP's open: ride it from any stop.",
 'UncleAfter': "UNCLE: Listen to that. Handcars on every line. Sounds like the old days.",
}
def textblock(label, text):
    return '%s:\n%s\n' % (label, wrap(text))
S = ['@ Ashen Requiem: THE CORE SHUTTLE (tools/ashen/gen_shuttle.py). VAR_0x8008 = the stop you are at (0-6).', '']
S += ['EventScript_AshenShuttleStop::', '\tlockall', '\tgoto_if_unset FLAG_ASHEN_SHUTTLE_QUEST, EventScript_AshenShuttleOld']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['\tgoto_if_eq VAR_0x8008, %d, EventScript_AshenShuttleAt%d' % (i, i)]
S += ['\treleaseall', '\tend', '']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['EventScript_AshenShuttleAt%d:' % i, '\tgoto_if_unset %s, EventScript_AshenShuttleFix%d' % (fl(stop), i),
          '\tgoto EventScript_AshenShuttleMenu', '',
          'EventScript_AshenShuttleFix%d:' % i, '\tmsgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT', '\tplayse SE_PC_ON',
          '\tsetflag %s' % fl(stop), '\tgoto EventScript_AshenShuttleCount', '']
S += ['EventScript_AshenShuttleCount::', '\tcall EventScript_AshenShuttleCountStops',
      '\tgoto_if_eq VAR_0x8004, 7, EventScript_AshenShuttleCountAll', '\tbuffernumberstring STR_VAR_1, VAR_0x8004',
      '\tmsgbox AshenShuttle_Text_Count, MSGBOX_DEFAULT', '\treleaseall', '\tend', '',
      'EventScript_AshenShuttleCountAll:', '\tmsgbox AshenShuttle_Text_All, MSGBOX_DEFAULT', '\treleaseall', '\tend', '',
      'EventScript_AshenShuttleCountStops::', '\tsetvar VAR_0x8004, 0']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['\tgoto_if_unset %s, EventScript_AshenShuttleCountStops%d' % (fl(stop), i), '\taddvar VAR_0x8004, 1',
          'EventScript_AshenShuttleCountStops%d:' % i]
S += ['\treturn', '',
      'EventScript_AshenShuttleOld:', '\tmsgbox AshenShuttle_Text_Old, MSGBOX_DEFAULT', '\treleaseall', '\tend', '',
      'EventScript_AshenShuttleMenu::', '\tmessage AshenShuttle_Text_Where', '\twaitmessage']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['\tcall_if_set %s, EventScript_AshenShuttlePush%d' % (fl(stop), i)]
S += ['\tcall_if_set FLAG_ASHEN_SHUTTLE_DONE, EventScript_AshenShuttlePushLoop',
      '\tdynmultipush AshenShuttle_Text_Cancel, 0x1100',
      '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE',
      '\tcall EventScript_AshenShuttleClear']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['\tgoto_if_eq VAR_RESULT, 0x%X, EventScript_AshenShuttleGo%d' % (0x1000 + i, i)]
S += ['\tgoto_if_eq VAR_RESULT, 0x1010, EventScript_AshenShuttleLoop', '\treleaseall', '\tend', '',
      'EventScript_AshenShuttleClear:', '\tclosemessage', '\treturn', '']
for i, (stop, *_r) in enumerate(STOPS):
    S += ['EventScript_AshenShuttlePush%d:' % i, '\tgoto_if_eq VAR_0x8008, %d, EventScript_AshenShuttleNoPush' % i,
          '\tdynmultipush AshenShuttle_Text_Stop%d, 0x%X' % (i, 0x1000 + i), '\treturn', '']
S += ['EventScript_AshenShuttleNoPush:', '\treturn', '',
      'EventScript_AshenShuttlePushLoop:', '\tdynmultipush AshenShuttle_Text_LoopName, 0x1010', '\treturn', '']
for i, (stop, *_r) in enumerate(STOPS):
    m, const, x, y = PLACED[stop]
    S += ['EventScript_AshenShuttleGo%d:' % i, '\tmsgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT',
          '\tplayse SE_TRUCK_MOVE', '\tdelay 30',
          '\twarp %s, %d, %d' % (const, x, y + 1), '\twaitstate', '\treleaseall', '\tend', '']
S += ['EventScript_AshenShuttleLoop:', '\tmsgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT', '\tplayse SE_TRUCK_MOVE',
      '\tfadescreen FADE_TO_BLACK', '\tgoto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenShuttleLoopSeal',
      '\tmsgbox AshenShuttle_Text_LoopBurn, MSGBOX_DEFAULT', '\tfadescreen FADE_FROM_BLACK', '\treleaseall', '\tend', '',
      'EventScript_AshenShuttleLoopSeal:', '\tmsgbox AshenShuttle_Text_LoopSeal, MSGBOX_DEFAULT',
      '\tfadescreen FADE_FROM_BLACK', '\treleaseall', '\tend', '',
      # the uncle
      'EventScript_AshenShuttleUncle::', '\tlock', '\tfaceplayer',
      '\tgoto_if_set FLAG_ASHEN_SHUTTLE_DONE, EventScript_AshenShuttleUncleAfter',
      '\tgoto_if_set FLAG_ASHEN_SHUTTLE_QUEST, EventScript_AshenShuttleUncleCount',
      '\tmsgbox AshenShuttle_Text_UncleOffer, MSGBOX_DEFAULT', '\tsetflag FLAG_ASHEN_SHUTTLE_QUEST',
      '\tsetflag FLAG_ASHEN_SHUTTLE_RUSTLINE', '\trelease', '\tend', '',
      'EventScript_AshenShuttleUncleCount:', '\tcall EventScript_AshenShuttleCountStops',
      '\tgoto_if_eq VAR_0x8004, 7, EventScript_AshenShuttleUncleDone', '\tbuffernumberstring STR_VAR_1, VAR_0x8004',
      '\tmsgbox AshenShuttle_Text_UncleCount, MSGBOX_DEFAULT', '\trelease', '\tend', '',
      'EventScript_AshenShuttleUncleDone:', '\tmsgbox AshenShuttle_Text_UncleDone, MSGBOX_DEFAULT',
      '\tgiveitem ITEM_LUCKY_EGG', '\tsetflag FLAG_ASHEN_SHUTTLE_DONE', '\trelease', '\tend', '',
      'EventScript_AshenShuttleUncleAfter:', '\tmsgbox AshenShuttle_Text_UncleAfter, MSGBOX_DEFAULT', '\trelease', '\tend', '']
for k, v in T.items(): S.append(textblock('AshenShuttle_Text_' + k, v))
for i, (stop, *_r) in enumerate(STOPS): S.append('AshenShuttle_Text_Stop%d:\n\t.string "%s$"\n' % (i, stop))
S.append('AshenShuttle_Text_LoopName:\n\t.string "CORE LOOP$"\n')
S.append('AshenShuttle_Text_Cancel:\n\t.string "CANCEL$"\n')
open('data/scripts/ashen_shuttle.inc', 'w').write('\n'.join(S) + '\n')
es = rd('data/event_scripts.s')
if 'ashen_shuttle.inc' not in es:
    es = es.replace('\t.include "data/scripts/ashen_passwords.inc"\n',
                    '\t.include "data/scripts/ashen_passwords.inc"\n\t.include "data/scripts/ashen_shuttle.inc"\n', 1)
    open('data/event_scripts.s', 'w').write(es)

# the uncle in Wren's workshop takes the job from story 39
sp = 'data/maps/Rustline_Workshop/scripts.inc'; s = rd(sp)
hook = '\tgoto_if_ge VAR_ASHEN_STORY, 39, EventScript_AshenShuttleUncle   @ shuttle\n'
if hook not in s:
    s = s.replace('Rustline_Workshop_EventScript_Uncle::\n', 'Rustline_Workshop_EventScript_Uncle::\n' + hook, 1)
    open(sp, 'w').write(s)
print('ok')
