#!/usr/bin/env python3
"""Ashen Requiem: CHIMNEY SMOKE (round 20; re-runnable, run after any town layout / door change).

Lived-in houses puff smoke from their roofs (AshenChimneySmokeUpdate, src/ashen_field_embers.c). A house's chimney sits on
the top row of the building straight above its door, one cell right of the door. Homes with a warp smoke from the start;
shut houses (door-line signs) light their fires as the city recovers: half from story 23 (badge 6), the rest from story 39
(the Requiem). Writes src/data/ashen_chimneys.h: {mapNum, x, y, minStory}.
"""
import json, sys
sys.path.insert(0, 'tools/ashen')
import mapedit

TOWNS = ['SaltgateDocks', 'Gardenshade', 'TheKiln', 'Lanternrow', 'Brineworks', 'OldQuarter', 'Skyway', 'HalcyonSpire']
SKIP = ('CLINIC', 'MART', 'GYM', 'TOWER', 'STATION', 'CATACOMBS', 'FURNACE', 'RELAY', 'CORE_LIFT', 'CIRCUIT', 'MUSEUM',
        'SPIRE_1F', 'RAILCAR', 'UNDERTOW', 'THANE', 'MIREWOOD')
NO = {('HalcyonSpire', 12)}   # the Relay's harbour door (x)


def spots(m):
    j = json.load(open('data/maps/%s/map.json' % m))
    L = mapedit.Layout(j['layout'])
    doors = [(w['x'], w['y'], 0) for w in j['warp_events'] if not any(k in w['dest_map'] for k in SKIP)]
    shut = [b for b in j.get('bg_events', []) if any(k in b.get('script', '') for k in ('DoorLine', 'BoardedDoor', 'LockedDoor'))]
    for i, b in enumerate(sorted(shut, key=lambda b: (b['y'], b['x']))):
        doors.append((b['x'], b['y'], 23 if i % 2 == 0 else 39))
    out, seen = [], set()
    for x, y, story in doors:
        if (m, x) in NO:
            continue
        t = y
        while t - 1 >= 0 and L.get(x, t - 1)[1] == 1:
            t -= 1
        if t == 0 or y - t < 2 or (x, t) in seen:      # runs off the map top (pylons, cliffs) or no roof
            continue
        seen.add((x, t))
        out.append((x + 1, t, story))
    return out


def main():
    rows = []
    for m in TOWNS:
        for x, y, story in spots(m):
            rows.append('    {MAP_NUM(MAP_%s), %d, %d, %d},' % (mapedit.map_const(m) if hasattr(mapedit, 'map_const') else
                        json.load(open('data/maps/%s/map.json' % m))['id'][4:], x, y, story))
    open('src/data/ashen_chimneys.h', 'w').write(
        '// Ashen Requiem: chimney smoke spots (tools/ashen/gen_chimneys.py). {mapNum, x, y, minStory}\n'
        'static const struct AshenChimney sAshenChimneys[] = {\n' + '\n'.join(rows) + '\n};\n')
    print(len(rows), 'chimneys')


if __name__ == '__main__':
    main()
