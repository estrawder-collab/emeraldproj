#!/usr/bin/env python3
"""Ashen Requiem: TOWN HALLS (round 32; re-runnable; run LAST, after every generator that places people in a town).

The towns had filled up with side-quest people standing in the street. Each town now has a gathering place behind a
door that used to be shut, and the quieter side-quest people (the Static member, the barter trader, the radio-part
holder, letter recipients, some townsfolk and quest givers) wait inside instead:
  SALTGATE      DOCKERS' HALL      door 12,19      BRINEWORKS   THE PUMP SHED (night school)   door 25,27
  OLD QUARTER   THE VIGIL HOUSE    door 23,21      GARDENSHADE  GROWERS' HALL                  door 4,17
  HALCYON SPIRE STAFF CANTEEN      door 37,23      SKYWAY       PYLON 9 LODGE (tree-house)     door 29,4
  RUSTLINE / LANTERNROW / THE KILN: their halls stand in the new outdoor districts (gen_districts.py), see DISTRICT_HALLS.
Each door was a boarded copy (gen_boards.py); the real door metatile is put back and gets a warp; the door-line sign
goes (and its entry in gen_door_lines.py DOORS). Halls are GenericBuilding rooms (gen_houses.Room) on their own
layouts. Moving a person = taking its object out of the town's map.json and adding it to the hall's (same local id,
script and graphics), so every generator that places people can be re-run first; this script then moves them again.
Quest markers (src/ashen_quest_marks.c) follow the givers that move.
"""
import json, os, re, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapedit as me

# the Room builder from gen_houses.py (that file builds its rooms when imported, so take only the class)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_houses.py')).read()
exec(_src[:_src.index('# ---------------- the Lanternrow Press')])

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'

HALLS = [
    # town map, door, door metatile, hall map name, title, style, size, furniture, sign x, sign text, people
    dict(town='SaltgateDocks', door=(12, 19), meta=0x27B, name='SaltgateDocks_Hall', title="DOCKERS' HALL", style='gb',
         size=(16, 10), plan=lambda r: (r.cabinet(0), r.drawers(2), r.window(5), r.poster(6), r.window(9), r.drawers(11),
                                       r.wallplant(14), r.wallplant(15), r.table(2, 4), r.table(9, 4), r.plant(14, 7), r.mat(7)),
         sign=6, text="SALTGATE DOCKERS' UNION, LOCAL 4. Shift board: NO SHIFTS. Under it, in chalk: we meet anyway.",
         people=['LOCALID_STATIC_SALTGATE_DOCKS', 'LOCALID_BARTER_CULL', 'LOCALID_DOCKS_BLACK_MARKET']),
    dict(town='Brineworks', door=(25, 27), meta=0x021, name='Brineworks_Hall', title='THE PUMP SHED', style='gb',
         size=(16, 10), plan=lambda r: (r.sink(1), r.fridge(4), r.drawers(5), r.poster(8), r.cabinet(11), r.wallplant(14),
                                       r.wallplant(15), r.rugset(1, 4), r.table(10, 5), r.mat(7)),
         sign=8, text='NIGHT SCHOOL. Reading Tues/Thurs. Sums Weds. Bring your own candle. Wash your hands, the water is from the tower now.',
         people=['LOCALID_STATIC_BRINEWORKS', 'LOCALID_LETTER_BRINEWORKS', 'LOCALID_BARTER_IDA', 'LOCALID_RADIO_BRUNO',
                 'LOCALID_BRINE_ORLEN']),
    dict(town='OldQuarter', door=(23, 21), meta=0x021, name='OldQuarter_Hall', title='THE VIGIL HOUSE', style='gb',
         size=(16, 10), plan=lambda r: (r.cabinet(0), r.window(3), r.window(6), r.poster(8), r.window(10), r.window(12),
                                       r.drawers(14), r.table(2, 4), r.table(10, 4), r.plant(1, 7), r.plant(14, 7), r.mat(7)),
         sign=8, text='Candles for the 412. Take one, light one. The house stays open all night.',
         people=['LOCALID_STATIC_OLD_QUARTER', 'LOCALID_LETTER_OLD_QUARTER', 'LOCALID_BARTER_VANCE', 'LOCALID_TF2_OLD_QUARTER_NOVICE',
                 'LOCALID_VIGIL_MERE', 'LOCALID_CLOCKS_IVO']),
    dict(town='Gardenshade', door=(4, 17), meta=0x22D, name='Gardenshade_Hall', title="GROWERS' HALL", style='gb',
         size=(16, 10), plan=lambda r: (r.drawers(0), r.window(3), r.wallplant(4), r.window(6), r.poster(7), r.window(9),
                                       r.wallplant(10), r.cabinet(13), r.table(2, 5), r.table(10, 5), r.plant(1, 3),
                                       r.plant(14, 3), r.mat(7)),
         sign=7, text="GARDENSHADE GROWERS. HALCYON's PROPERTY ACQUIRED notice is pinned upside down. Seed swap every Sunday.",
         people=['LOCALID_STATIC_GARDENSHADE', 'LOCALID_LETTER_GARDENSHADE', 'LOCALID_BARTER_MAREN', 'LOCALID_TOY_HARTE',
                 'LOCALID_TF2_GARDENSHADE_BEEKEEPER']),
    dict(town='HalcyonSpire', door=(37, 23), meta=0x246, name='HalcyonSpire_Hall', title='STAFF CANTEEN', style='gb',
         size=(16, 10), plan=lambda r: (r.tv(1), r.fridge(3), r.sink(4), r.poster(7), r.drawers(9), r.drawers(11), r.cabinet(13),
                                       r.wallplant(15), r.table(1, 4), r.table(6, 4), r.table(11, 4), r.mat(7)),
         sign=7, text='HALCYON STAFF CANTEEN. Today: SOUP. Notice: staff will not discuss the CORE with the public.',
         people=['LOCALID_STATIC_HALCYON_SPIRE', 'LOCALID_INQUIRY_HALCYON_SPIRE', 'LOCALID_SPIRE_CITY_WORKER']),
    dict(town='Skyway', door=(29, 4), meta=0x235, coll=0,   # tree-house doors are stepped onto
         name='Skyway_Hall', title='PYLON 9 LODGE', style='wood',
         size=(14, 8), plan=lambda r: (r.wcab(1), r.dresser(4), r.wtv(6), r.trunk(10), r.wmat(5)),
         sign=6, text="PYLON 9 LINEMEN'S LODGE. The owner left a note: GONE TO MY SISTER'S. FEED THE BIRDS. Somebody does.",
         people=['LOCALID_STATIC_SKYWAY', 'LOCALID_LETTER_SKYWAY', 'LOCALID_RADIO_TEO', 'LOCALID_SIREN_TAMSIN',
                 'LOCALID_TF2_SKYWAY_CONDUCTOR']),
]
# The halls of the three towns with no spare door are built inside their new districts by gen_districts.py, which
# imports build_hall() from here and passes its own entries.
MUSIC = {}


def snake(name): return re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper().replace('__', '_')


def map_id(name): return 'MAP_' + snake(name.replace('_', ''))  # overwritten below for names with underscores


def mid_of(name):
    # map ids follow the existing convention: Lanternrow_Tutor -> MAP_LANTERNROW_TUTOR, SaltgateDocks_Hall ->
    # MAP_SALTGATE_DOCKS_HALL
    return 'MAP_' + '_'.join(snake(p) for p in name.split('_'))


def curly(l):
    """straight double quotes -> the game's opening / closing quotes"""
    out, open_q = '', True
    for ch in l:
        if ch == '"': out += '“' if open_q else '”'; open_q = not open_q
        else: out += ch
    return out


def text_block(label, pages):
    """pages of plain text -> .string lines wrapped at 33 characters"""
    out = ['%s:' % label]
    flat = []
    for pi, page in enumerate(pages):
        lines, cur = [], ''
        for w in curly(page).split():
            if cur and len(cur) + 1 + len(w) > 33: lines.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        lines.append(cur)
        for li, l in enumerate(lines):
            last = pi == len(pages) - 1 and li == len(lines) - 1
            end = '$' if last else ('\\p' if li == len(lines) - 1 else ('\\n' if li == 0 else '\\l'))
            flat.append('\t.string "%s%s"' % (l, end))
    return '\n'.join(out + flat) + '\n'


FLOOR = {0x223, 0x224, 0x239, 0x3D9, 0x3D8, 0x3DA}   # plain floor (GenericBuilding / tree-house wood)


def floor_cells(r, plain=False):
    """walkable cells of a Room (collision bit clear), rows 2+; plain = only bare floor (no chairs or rugs)"""
    W, H = r.W, r.H
    fl = getattr(r, 'floor', FLOOR)
    return {(x, y) for y in range(2, H) for x in range(W) if not (r.g[y][x] >> 10) & 3
            and (not plain or (r.g[y][x] & 0x3FF) in fl)}


def place_people(r, n, mat, taken=()):
    free = floor_cells(r) - set(taken)
    matcells = {(mat, r.H - 1), (mat + 1, r.H - 1)}
    start = (mat, r.H - 1)

    def connected(blocked):
        seen = {start}; q = deque([start])
        while q:
            x, y = q.popleft()
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c = (x + d[0], y + d[1])
                if c in free and c not in blocked and c not in seen: seen.add(c); q.append(c)
        return seen
    chosen = []
    cands = sorted(floor_cells(r, True) - matcells - set(taken), key=lambda c: (c[1] % 3, abs(c[0] - r.W // 2) % 5, c[1], c[0]))
    for c in cands:
        if len(chosen) == n: break
        x, y = c
        if y >= r.H - 1 or (y >= r.H - 2 and abs(x - mat) < 3): continue   # keep the bottom row and the way in clear
        if any(abs(x - a) + abs(y - b) < 3 for a, b in chosen): continue
        nb = sum((x + dx, y + dy) in free for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if nb < 2: continue
        blocked = set(chosen) | {c}
        reach = connected(blocked)
        # every free cell must stay reachable, and every person must have a free neighbour you can stand on
        if (free - blocked) - reach: continue
        if any(not any((a + dx, b + dy) in reach for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) for a, b in blocked):
            continue
        chosen.append(c)
    assert len(chosen) == n, ('no room for', n, 'people', chosen)
    return chosen


def write_json(p, j): open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


def build_hall(h, town_door_meta=True):
    town, name = h['town'], h['name']
    if 'kit' in h:                     # round 33: a hall with its own look (gen_hall_styles.py)
        r = h['kit'](); W, H = r.W, r.H; mat = r.matx
    else:
        W, H = h['size']
        r = Room(W, H, h['style'])
        h['plan'](r)
        mat = next(x for x in range(W) if r.g[H - 1][x] in (cell(0x208), cell(0x3D4)))
    layout = r.save(name)
    tmap = 'data/maps/%s/map.json' % town
    T = json.load(open(tmap))
    hall_mid = mid_of(name)
    # -- the town's door: real door metatile, a warp, no door-line sign
    dx, dy = h['door']
    if town_door_meta:
        L = me.Layout(T['layout']); m, c, e = L.get(dx, dy)
        L.set(dx, dy, h['meta'], collision=h.get('coll', 1), elevation=0); L.save()
    T['bg_events'] = [b for b in T['bg_events'] if not (b['x'] == dx and b['y'] == dy)]
    T['warp_events'] = [w for w in T['warp_events'] if not (w['x'] == dx and w['y'] == dy)]
    T['warp_events'].append({'x': dx, 'y': dy, 'elevation': 0, 'dest_map': hall_mid, 'dest_warp_id': '0'})
    widx = len(T['warp_events']) - 1
    # -- people out of the town (h['src'] when the door stands in a district of that town)
    src = h.get('src', town)
    if src != town:
        write_json(tmap, T)
        sp = 'data/maps/%s/map.json' % src; S = json.load(open(sp))
    else:
        sp, S = tmap, T
    old = {o['local_id']: o for o in S['object_events'] if o.get('local_id')}
    hdir = 'data/maps/' + name; os.makedirs(hdir, exist_ok=True)
    hp = hdir + '/map.json'
    prev = json.load(open(hp)) if os.path.exists(hp) else {'object_events': []}
    prevobj = {o['local_id']: o for o in prev['object_events'] if o.get('local_id')}
    people = []
    for lid in h['people']:
        o = old.get(lid) or prevobj.get(lid)
        assert o, (town, lid)
        people.append(dict(o))
    S['object_events'] = [o for o in S['object_events'] if o.get('local_id') not in h['people']]
    write_json(sp, S)
    if src != town: write_json(tmap, T)
    # objects another generator put in this hall (THE NIGHT CREW, gen_crew.py) stay where they are
    # (a native object on a cell the plan now blocks is dropped: its generator re-places it; candles come with the plan)
    walk = floor_cells(r)
    native = [o for o in prev['object_events'] if o.get('local_id') and o['local_id'] not in h['people']
              and (o['x'], o['y']) in walk]
    extra = getattr(r, 'extra', [])
    fixed = getattr(r, 'fixed', {})
    taken = {(o['x'], o['y']) for o in native + extra} | set(fixed.values())
    # the notice: a solid wall cell with a free cell below it, nearest the plan's column (kits only; the reader's cell
    # stays free of people)
    sign = (h['sign'], 1)
    if 'kit' in h:
        solid = lambda x, y: (r.g[y][x] >> 10) & 3
        cands = [(x, y) for y in (1, 2) for x in range(W) if solid(x, y) and (x, y + 1) in walk and (x, y + 1) not in taken]
        sign = min(cands, key=lambda c: (abs(c[0] - h['sign']), c[1]))
        taken = taken | {(sign[0], sign[1] + 1)}
    loose = [o for o in people if o['local_id'] not in fixed]
    spots = dict(zip([o['local_id'] for o in loose], place_people(r, len(loose), mat, taken)))
    for lid, xy in fixed.items():
        if lid in [o['local_id'] for o in people]: spots[lid] = xy
    for o in native:
        if o['local_id'] in fixed: o['x'], o['y'] = fixed[o['local_id']]
    spots = [spots[o['local_id']] for o in people]
    for o, (x, y) in zip(people, spots):
        o['x'], o['y'], o['elevation'] = x, y, 3
        if 'WANDER' in o['movement_type'] or 'WALK' in o['movement_type']:
            o['movement_type'] = 'MOVEMENT_TYPE_LOOK_AROUND'
        o['movement_range_x'] = o['movement_range_y'] = 0
    music = h.get('music') or T['music']
    j = {'id': hall_mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
         'region_map_section': T['region_map_section'], 'requires_flash': False, 'weather': 'WEATHER_NONE',
         'map_type': 'MAP_TYPE_INDOOR', 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True,
         'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None,
         'object_events': people + native + [dict(o) for o in extra],
         'warp_events': [{'x': mat, 'y': H - 1, 'elevation': 0, 'dest_map': 'MAP_' + '_'.join(snake(p) for p in town.split('_')) if False else T['id'], 'dest_warp_id': str(widx)},
                         {'x': mat + 1, 'y': H - 1, 'elevation': 0, 'dest_map': T['id'], 'dest_warp_id': str(widx)}],
         'coord_events': [],
         'bg_events': [{'type': 'sign', 'x': sign[0], 'y': sign[1], 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_NORTH',
                        'script': '%s_EventScript_Notice' % name}]}
    write_json(hp, j)
    sc = '@ Ashen Requiem: %s, %s (tools/ashen/gen_halls.py; the people here are moved in from the street).\n\n' % (h['title'], town)
    sc += '%s_MapScripts::\n\t.byte 0\n\n' % name
    sc += '%s_EventScript_Notice::\n\tmsgbox %s_Text_Notice, MSGBOX_SIGN\n\tend\n\n' % (name, name)
    sc += text_block('%s_Text_Notice' % name, [h['title'] + '. ' + h['text']]).replace('.string "', '.string "' + BLUE, 1)
    open(hdir + '/scripts.inc', 'w').write(sc)
    # -- registration
    mg = json.load(open('data/maps/map_groups.json'))
    grp = mg['gMapGroup_AshenRequiem']
    if name not in grp: grp.append(name)
    write_json('data/maps/map_groups.json', mg)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % name
    if inc not in es:
        a = '\t.include "data/maps/AbandonedShip_Deck/scripts.inc"\n'
        assert a in es
        es = es.replace(a, a + inc, 1)
        open('data/event_scripts.s', 'w').write(es)
    # -- the door line's entry, so gen_door_lines.py doesn't look for the sign again
    p = 'tools/ashen/gen_door_lines.py'; s = open(p).read()
    s2 = re.sub(r"\n        \(%d, %d\): '[^\n]*',(?=\n)" % (dx, dy), '', s)
    if s2 != s: open(p, 'w').write(s2)
    return hall_mid, people, spots


def quest_marks(moves):
    p = 'src/ashen_quest_marks.c'; s = open(p).read()
    for lid, mid in moves.items():
        s = re.sub(r'\{MAP_[A-Z0-9_]+,(\s+)%s,' % lid, lambda m: '{%s,%s%s,' % (mid, m.group(1), lid), s)
    open(p, 'w').write(s)


def main(halls=HALLS):
    moves = {}
    for h in halls:
        mid, people, spots = build_hall(h)
        for o in people: moves[o['local_id']] = mid
        print('%-20s %-18s %s' % (h['town'], h['title'], ', '.join('%s %d,%d' % (o['local_id'].replace('LOCALID_', ''), x, y)
                                                               for o, (x, y) in zip(people, spots))))
    quest_marks(moves)


if __name__ == '__main__':
    main()
