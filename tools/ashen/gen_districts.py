#!/usr/bin/env python3
"""Ashen Requiem: OUTDOOR DISTRICTS + the last three halls (round 32; re-runnable; run after gen_halls.py, then
gen_seam_tiles / gen_border_subst / gen_edge_extend / gen_chimneys).

Three crowded towns had no shut door to turn into a hall, so:
  RUSTLINE EAST YARD (Rustline_EastYard, 30x22, Rustline's right edge at offset 0): the yard's two tracks run on through
    the old east forest (x 38-39 rows 3-16 of Rustline cleared) to buffers in a clearing. The green workshop-style car
    at 9-13,10-13 is the RAILMEN'S HALL (door 10,13); two rusted cars, debris, lamps. Rustline's kid and old woman wait
    out here.
  LANTERNROW LOWER TOWN (Lanternrow_LowerTown, 40x16, Lanternrow's bottom edge at offset 0): a road (x 22-23) through the
    south woods (one shrub taken out) down to a lane (rows 6-7); THE LAST LANTERN cafe (a copy of the tutor's house,
    door 9,5) is its hall; a crater garden, lamps. The gentleman waits out here.
  THE KILN: the bowl has no free edge, so a copy of the furnace house goes up at 9-12,3-6 (door 10,6) as THE BATHHOUSE.
The halls themselves are built by gen_halls.build_hall (people taken out of the parent town).
"""
import json, os, random, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapedit as me
import gen_halls as gh

rnd = random.Random(32)


def raw(m, c=0, e=3): return m | (c << 10) | (e << 12)


def write_layout(name, W, H, g, prim, sec, border_from):
    lid = 'LAYOUT_' + '_'.join(gh.snake(p) for p in name.split('_'))
    d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g for v in r]))
    open(d + '/border.bin', 'wb').write(open(border_from, 'rb').read())
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': prim, 'secondary_tileset': sec,
         'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin', 'layout_version': 'emerald'}
    LJ['layouts'] = [l for l in LJ['layouts'] if l.get('id') != lid] + [e]
    gh.write_json('data/layouts/layouts.json', LJ)
    return lid


def layout_of(mapname):
    j = json.load(open('data/maps/%s/map.json' % mapname))
    return j, me.Layout(j['layout']), next(l for l in me._layouts()['layouts'] if l.get('id') == j['layout'])


def connect(a, direction, b, offset=0):
    """a's `direction` edge joins b (and b's opposite edge joins a)"""
    opp = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
    for m, dr, other, off in ((a, direction, b, offset), (b, opp[direction], a, -offset)):
        p = 'data/maps/%s/map.json' % m; j = json.load(open(p))
        cs = [c for c in (j.get('connections') or []) if not (c['direction'] == dr and c['map'] == gh.mid_of(other))]
        cs.append({'map': gh.mid_of(other), 'offset': off, 'direction': dr})
        j['connections'] = cs
        gh.write_json(p, j)


def move_out(town, district, people):
    """flavour townsfolk who now stand in the district (outdoors): {local id: (x, y)}"""
    tp = 'data/maps/%s/map.json' % town; T = json.load(open(tp))
    dp = 'data/maps/%s/map.json' % district; D = json.load(open(dp))
    have = {o['local_id']: o for o in D['object_events']}
    for lid, (x, y) in people.items():
        o = next((o for o in T['object_events'] if o.get('local_id') == lid), None) or have.get(lid)
        assert o, lid
        o = dict(o); o['x'], o['y'] = x, y
        D['object_events'] = [q for q in D['object_events'] if q['local_id'] != lid] + [o]
    T['object_events'] = [o for o in T['object_events'] if o.get('local_id') not in people]
    gh.write_json(tp, T); gh.write_json(dp, D)


def new_map(name, parent, layout, extra):
    p = 'data/maps/%s/map.json' % name
    P = json.load(open('data/maps/%s/map.json' % parent))
    old = json.load(open(p)) if os.path.exists(p) else {}
    j = {'id': gh.mid_of(name), 'name': name, 'layout': layout, 'music': P['music'], 'region': 'REGION_HOENN',
         'region_map_section': P['region_map_section'], 'requires_flash': False, 'weather': P['weather'],
         'map_type': P['map_type'], 'allow_cycling': True, 'allow_escaping': False, 'allow_running': True,
         'show_map_name': False, 'battle_scene': P['battle_scene'], 'connections': old.get('connections'),
         'object_events': old.get('object_events', []), 'warp_events': old.get('warp_events', []), 'coord_events': [],
         'bg_events': extra['signs']}
    os.makedirs('data/maps/' + name, exist_ok=True)
    gh.write_json(p, j)
    sc = '@ Ashen Requiem: %s (tools/ashen/gen_districts.py).\n\n%s_MapScripts::\n\t.byte 0\n\n' % (extra['title'], name)
    for label, pages in extra['texts']:
        sc += '%s::\n\tmsgbox %s_Text, MSGBOX_SIGN\n\tend\n\n' % (label, label)
        sc += gh.text_block(label + '_Text', pages)
        sc += '\n'
    open('data/maps/%s/scripts.inc' % name, 'w').write(sc)
    mg = json.load(open('data/maps/map_groups.json'))
    if name not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(name)
    gh.write_json('data/maps/map_groups.json', mg)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % name
    if inc not in es:
        a = '\t.include "data/maps/AbandonedShip_Deck/scripts.inc"\n'
        es = es.replace(a, a + inc, 1); open('data/event_scripts.s', 'w').write(es)


def sign(x, y, script): return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': script}


# ------------------------------------------------------------------------------------------------ RUSTLINE EAST YARD
def east_yard():
    T, L, lay = layout_of('Rustline')
    GROUND, FOREST, EDGE, TRACK, TUFT = 0x001, 0x0C6, 0x016, 0x242, 0x004
    g0 = L.raw(36, 10)                                        # a plain ground cell (collision / elevation as the yard's)
    # open Rustline's east forest: rows 3-16 at x 38-39 (and x 37 rows 14-16), forest edge on row 2
    for x in (38, 39):
        L.set(x, 2, EDGE, collision=1, elevation=3)
        for y in range(3, 17):
            L.set(x, y, TRACK if y in (9, 13) else GROUND, collision=0, elevation=3)
    for y in (14, 15, 16): L.set(37, y, GROUND, collision=0, elevation=3)
    L.save()
    W, H = 30, 22
    g = [[raw(TUFT if rnd.random() < 0.05 else GROUND) for x in range(W)] for y in range(H)]
    for y in range(H):
        for x in range(W):
            if y < 2 or y > 16 or x > 26: g[y][x] = raw(FOREST, 1)
            elif y == 2: g[y][x] = raw(EDGE, 1)
    for x in range(0, 25):
        g[9][x] = raw(TRACK); g[13][x] = raw(TRACK)

    def stamp(sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w): g[dy + j][dx + i] = L.raw(sx + i, sy + j)
    stamp(30, 10, 5, 4, 9, 10)        # the RAILMEN'S HALL: the workshop car (door old 31,13 -> 10,13)
    stamp(33, 6, 4, 4, 15, 6)         # a rusted car on the upper track
    stamp(29, 5, 4, 5, 20, 5)         # a second, gutted
    stamp(31, 3, 3, 2, 3, 3)          # scrap heaps
    stamp(31, 3, 3, 2, 21, 15)
    stamp(34, 14, 1, 2, 6, 14)        # lamp posts
    stamp(34, 14, 1, 2, 17, 10)
    g[7][2] = raw(0x003, 1, 0)        # sign post
    lid = write_layout('Rustline_EastYard', W, H, g, lay['primary_tileset'], lay['secondary_tileset'], lay['border_filepath'])
    new_map('Rustline_EastYard', 'Rustline', lid, dict(
        title='RUSTLINE EAST YARD', signs=[sign(2, 7, 'Rustline_EastYard_EventScript_Sign')],
        texts=[('Rustline_EastYard_EventScript_Sign', ["EAST YARD. Through road closed. RAILMEN'S HALL in the green car: knock and come in."])]))
    connect('Rustline', 'right', 'Rustline_EastYard', 0)
    move_out('Rustline', 'Rustline_EastYard', {'LOCALID_RUSTLINE_KID': (6, 11), 'LOCALID_RUSTLINE_OLD_WOMAN': (19, 14)})


# ------------------------------------------------------------------------------------------------ LANTERNROW LOWER TOWN
ROAD = range(0x2E8, 0x2FB)


def road_piece(road, x, y, W):
    R = lambda dx, dy: (x + dx, y + dy) in road or not (0 <= x + dx < W)
    n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
    if not n: return 0x2E8 if not w else 0x2EA if not e else 0x2E9
    if not s: return 0x2F8 if not w else 0x2FA if not e else 0x2F9
    return 0x2F0 if not w else 0x2F2 if not e else 0x2F1


def lower_town():
    T, L, lay = layout_of('Lanternrow')
    W0, H0 = 40, 21
    # the road south through the woods at x 22-23 (one whole shrub, the woods repeat every 6 columns)
    road = {(x, y) for y in range(H0) for x in range(W0) if (L.get(x, y)[0] in ROAD)}
    new = {(x, y) for x in (22, 23) for y in (19, 20)}
    road |= new
    for (x, y) in road:
        if abs(x - 22.5) <= 2.5 and y >= 16:
            # the bottom edge counts as road (it carries on into the Lower Town)
            R = lambda dx, dy: (x + dx, y + dy) in road or (y + dy >= H0 and x in (22, 23)) or not (0 <= x + dx < W0)
            n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
            m = (0x2E8 if not w else 0x2EA if not e else 0x2E9) if not n else \
                (0x2F8 if not w else 0x2FA if not e else 0x2F9) if not s else (0x2F0 if not w else 0x2F2 if not e else 0x2F1)
            L.set(x, y, m, collision=0, elevation=3)
    L.save()
    W, H = 40, 16
    DIRT, TUFT = 0x279, 0x29F
    g = [[raw(TUFT if rnd.random() < 0.08 else DIRT) for x in range(W)] for y in range(H)]
    woods = [[L.raw(x, 19 + j) for x in range(W0)] for j in range(2)]
    for j in range(2):
        for x in range(W):
            g[j][x] = woods[j][x]
            g[14 + j][x] = woods[j][x - 6 if x in (22, 23) else x]     # no road through the bottom woods
    side = [[L.raw(x, 11 + j) for x in range(4)] for j in range(8)]     # Lanternrow's west woods (rows 11-18, x 0-3)
    for y in range(2, 14):
        for x in range(4):
            g[y][x] = side[(y - 2) % 2][x]; g[y][W - 4 + x] = side[(y - 2) % 2][x]
    road = {(x, y) for x in (22, 23) for y in range(0, 8)} | {(x, y) for x in range(6, 35) for y in (6, 7)}
    for (x, y) in road:
        R = lambda dx, dy: (x + dx, y + dy) in road or (y + dy < 0 and x in (22, 23))
        n, s, w, e = R(0, -1), R(0, 1), R(-1, 0), R(1, 0)
        m = (0x2E8 if not w else 0x2EA if not e else 0x2E9) if not n else \
            (0x2F8 if not w else 0x2FA if not e else 0x2F9) if not s else (0x2F0 if not w else 0x2F2 if not e else 0x2F1)
        g[y][x] = raw(m)

    def stamp(sx, sy, w, h, dx, dy):
        for j in range(h):
            for i in range(w): g[dy + j][dx + i] = L.raw(sx + i, sy + j)
    stamp(3, 4, 4, 4, 8, 2)           # THE LAST LANTERN: a copy of the tutor's house (door old 4,7 -> 9,5)
    stamp(33, 13, 3, 3, 27, 9)        # the crater garden
    g[5][13] = raw(0x003, 1, 0)       # sign post by the cafe
    lid = write_layout('Lanternrow_LowerTown', W, H, g, lay['primary_tileset'], lay['secondary_tileset'], lay['border_filepath'])
    new_map('Lanternrow_LowerTown', 'Lanternrow', lid, dict(
        title='LANTERNROW LOWER TOWN', signs=[sign(13, 5, 'Lanternrow_LowerTown_EventScript_Sign')],
        texts=[('Lanternrow_LowerTown_EventScript_Sign', ['THE LAST LANTERN. Soup, bread, and the radio on. Pay what you can.'])]))
    connect('Lanternrow', 'down', 'Lanternrow_LowerTown', 0)
    move_out('Lanternrow', 'Lanternrow_LowerTown', {'LOCALID_LANTERN_GENT': (17, 9)})


# ------------------------------------------------------------------------------------------------ THE KILN's bathhouse
def kiln_house():
    T, L, lay = layout_of('TheKiln')
    for j in range(4):
        for i in range(4):
            L.set_raw(9 + i, 3 + j, L.raw(18 + i, 16 + j))
    L.save()


HALLS = [
    dict(town='Rustline_EastYard', src='Rustline', door=(10, 13), meta=None, name='Rustline_Hall', title="RAILMEN'S HALL",
         style='gb', size=(16, 10),
         plan=lambda r: (r.cabinet(0), r.drawers(2), r.poster(5), r.window(7), r.window(10), r.drawers(12), r.wallplant(15),
                         r.table(2, 4), r.table(10, 4), r.plant(14, 7), r.mat(7)),
         sign=5, text='RUSTLINE BROTHERHOOD OF RAILMEN. Shuttle crews eat free. There are no shuttle crews.',
         people=['LOCALID_STATIC_RUSTLINE', 'LOCALID_LETTER_RUSTLINE', 'LOCALID_BARTER_NIX', 'LOCALID_RADIO_CROFT',
                 'LOCALID_RETURN_ODALYS']),
    dict(town='Lanternrow_LowerTown', src='Lanternrow', door=(9, 5), meta=None, name='Lanternrow_Hall', title='THE LAST LANTERN',
         style='gb', size=(16, 10),
         plan=lambda r: (r.tv(1), r.fridge(3), r.sink(4), r.poster(7), r.window(9), r.drawers(11), r.cabinet(13),
                         r.table(1, 4), r.table(6, 4), r.table(11, 4), r.plant(15, 7), r.mat(7)),
         sign=7, text="THE LAST LANTERN cafe. MARGO's specials on the board. The radio stays on LANTERN 88.",
         people=['LOCALID_CAFE_MARGO', 'LOCALID_BARTER_SOREL', 'LOCALID_RADIO_WYN', 'LOCALID_STAKES_RAINE',
                 'LOCALID_LETTER_LANTERNROW']),
    dict(town='TheKiln', door=(10, 6), meta=None, name='TheKiln_Hall', title='THE BATHHOUSE', style='gb', size=(16, 10),
         plan=lambda r: (r.sink(1), r.drawers(4), r.poster(7), r.drawers(9), r.cabinet(12), r.wallplant(14), r.wallplant(15),
                         r.rugset(2, 4), r.plant(12, 5), r.plant(14, 7), r.mat(7)),
         sign=7, text='THE KILN BATHHOUSE. Spring water piped from the terrace. Foundry hands first. Leave your soot at the door.',
         people=['LOCALID_STATIC_THE_KILN', 'LOCALID_LETTER_THE_KILN', 'LOCALID_BARTER_TEG', 'LOCALID_RADIO_ESME',
                 'LOCALID_TF2_THE_KILN_GLASSBLOWER']),
]


def main():
    east_yard()
    lower_town()
    kiln_house()
    moves = {}
    for h in HALLS:
        mid, people, spots = gh.build_hall(h, town_door_meta=False)
        for o in people: moves[o['local_id']] = mid
        print('%-22s %-18s %s' % (h['town'], h['title'], ', '.join(o['local_id'].replace('LOCALID_', '') for o in people)))
    gh.quest_marks(moves)


if __name__ == '__main__':
    main()
