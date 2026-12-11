"""export_walk.py OUT.json — walk data for the device-side path finder (tools/ashen/walkpath.py) used by go.sh in
BizHawk playtests: per map the cells (collision, elevation, behavior class), objects and warps, keyed by map name and
by "group.num" for maps outside the Ashen group (the League)."""
import json, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr

groups = json.load(open('data/maps/map_groups.json'))
out = {}
want = [(75, m) for m in groups['gMapGroup_AshenRequiem']]
g16 = groups[groups['group_order'][16]]
want += [(16, m) for m in g16 if m.startswith('EverGrandeCity_') and ('Room' in m or 'Hall' in m or 'League' in m)]
for gi, name in want:
    j = cr.map_json(name)
    L, beh = cr.layout(j['layout'])
    rows = []
    for y in range(L.H):
        row = []
        for x in range(L.W):
            _, col, e = L.get(x, y)
            b = beh[(x, y)]
            k = '.'
            if b in cr.JUMP: k = cr.JUMP[b]               # E W N S
            elif 'WATERFALL' in b: k = 'F'
            elif any(w in b for w in cr.SURF): k = 'D' if 'DEEP' in b else '~'
            elif 'COUNTER' in b: k = 'C'
            row.append(f'{col}{e:x}{k}')
        rows.append(row)
    objs = [[o['x'], o['y'], o['graphics_id']] for o in j['object_events']]
    warps = [[w['x'], w['y']] for w in j.get('warp_events') or []]
    rec = {'W': L.W, 'H': L.H, 'cells': rows, 'objs': objs, 'warps': warps}
    out[name] = rec
    idx = (groups['gMapGroup_AshenRequiem'] if gi == 75 else g16).index(name)
    if gi != 75: out[f'{gi}.{idx}'] = rec
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
print(len(out), 'maps')
