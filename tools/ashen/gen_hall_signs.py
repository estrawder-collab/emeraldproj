#!/usr/bin/env python3
"""Ashen Requiem: HALL SIGNS (round 35; re-runnable; after gen_halls.py / gen_districts.py, then gen_seam_tiles,
gen_border_subst, gen_edge_extend). Playtest: the town halls were hard to tell from the boarded-up houses. Each hall
door gets a sign post (General 0x003, the same post as the shuttle stops) on the nearest free cell beside the door,
chosen so it blocks no path; reading it gives the hall's name and that it's open. Cells it replaced are kept in
tools/ashen/hall_signs.json and put back first on a re-run. Script blocks between `@ >>> hallsign` / `@ <<< hallsign`.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mapedit import Layout
from reach import reachable
import gen_halls as gh
import gen_districts as gd
import gen_letters as gl
import gen_strays as gs

gs.TAG = 'hallsign'
BLUE = gl.BLUE
SAVEDP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hall_signs.json')
WHAT = {
    'SaltgateDocks_Hall': 'Dock hands, the KENNEL KEEPER\'s friends and a black-market trader keep the stove going.',
    'Brineworks_Hall': 'Night school, the BRINEWORKS\' odd jobs and the daily bout\'s referee.',
    'OldQuarter_Hall': 'Candles for the 412, and the people who keep them lit.',
    'Gardenshade_Hall': 'Seed swaps, the toy teacher and the grove\'s growers.',
    'HalcyonSpire_Hall': 'Off-duty HALCYON staff. Mind what you say.',
    'Skyway_Hall': 'Linemen, the radio crowd and whoever climbed up for the view.',
    'Rustline_Hall': 'The RAILMEN, the radio ham and the PRESS\'s wildlife census.',
    'Lanternrow_Hall': 'MARGO\'s cafe. Hot food, the PRESS\'s regulars and LANTERN 88 on the radio.',
    'TheKiln_Hall': 'Foundry hands soaking off the shift, and anyone with soot to lose.',
}


def wj(p, d): open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')


def main():
    saved = json.load(open(SAVEDP)) if os.path.exists(SAVEDP) else {}
    blocks = {}
    for h in gh.HALLS + gd.HALLS:
        m, (dx0, dy0), name = h['town'], h['door'], h['name']
        script = '%s_EventScript_HallSign_%s' % (m, name)
        p = 'data/maps/%s/map.json' % m; d = json.load(open(p))
        L = Layout(d['layout'])
        for b in [b for b in d['bg_events'] if b.get('script') == script]:     # a re-run: the old cell back first
            if name in saved: L.set_raw(b['x'], b['y'], saved[name])
        L.save(); L = Layout(d['layout'])
        d['bg_events'] = [b for b in d['bg_events'] if b.get('script') != script]
        busy = set()
        for k in ('object_events', 'warp_events', 'coord_events', 'bg_events'):
            for e in d[k]:
                for ex in range(-1, 2):
                    for ey in range(-1, 2): busy.add((e['x'] + ex, e['y'] + ey))
        starts = [(w['x'], w['y'] + 1) for w in d['warp_events'] if w['y'] + 1 < L.H]
        starts = [s for s in starts if L.get(*s)[1] == 0]
        front = (dx0, dy0 + 1)
        people = {(o['x'], o['y']) for o in d['object_events']}          # standing people block too (check_reach)
        R = reachable(d['layout'], [front], blocked=people)

        def ok(x, y):
            if not (1 <= x < L.W - 1 and 1 <= y < L.H - 1) or (x, y) == front: return False
            if (x, y) in busy and not (abs(x - dx0) <= 1 and dy0 <= y <= dy0 + 1): return False
            if any(w['x'] == x and w['y'] == y for w in d['warp_events']): return False
            if (x, y) not in R: return False
            nb = [(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, -1), (0, 1)) if (x + a, y + b) in R]
            R2 = reachable(d['layout'], [front], blocked=people | {(x, y)})
            return front in R2 and all(n in R2 for n in nb) and len(R2) >= len(R) - 1
        # beside the door's step first, then outward; never on the step itself
        cand = sorted(((abs(x - dx0) + abs(y - (dy0 + 1)) + (0 if y == dy0 + 1 else 2), x, y)
                       for y in range(dy0, min(L.H, dy0 + 4)) for x in range(max(0, dx0 - 3), min(L.W, dx0 + 4))))
        for _, x, y in cand:
            if ok(x, y): break
        else:
            raise SystemExit('no spot for the sign of ' + name)
        L = Layout(d['layout'])
        saved[name] = L.raw(x, y)
        elev = L.get(x, y)[2]
        L.set(x, y, 0x003, 1, elev if elev not in (0, 15) else 3); L.save()
        d['bg_events'].append({'type': 'sign', 'x': x, 'y': y, 'elevation': 0,
                               'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script})
        wj(p, d)
        T = script.replace('EventScript', 'Text')
        b = '%s::\n\tmsgbox %s, MSGBOX_SIGN\n\tend\n\n' % (script, T)
        b += gl.text(T, [BLUE + '%s - DOOR OPEN.' % h['title'], BLUE + WHAT[name]])
        blocks.setdefault(m, []).append(b)
        json.dump(saved, open(SAVEDP, 'w'), indent=1)       # after every placement, so a later failure loses nothing
        print('%-22s %-16s sign %d,%d (door %d,%d)' % (m, h['title'], x, y, dx0, dy0))
    for m, bs in blocks.items():
        gs.put_block(m, ''.join(bs))
    json.dump(saved, open(SAVEDP, 'w'), indent=1)


if __name__ == '__main__':
    main()
