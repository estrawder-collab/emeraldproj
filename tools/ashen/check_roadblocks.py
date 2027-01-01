"""check_roadblocks.py: for every coord-trigger group on our maps, reports groups whose triggers can be walked round (the walkable cells next to the line all connect without crossing it; standing objects count as walls). Known fine: single triggers in front of doors (Kiln furnace, Core Lift), the Old Quarter east edge, the Relay door, gym switches, grotto exits."""
import json,glob,re,os,sys
sys.path.insert(0,'tools/ashen'); import reach
groups=json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
allscripts=''.join(open(f).read() for f in glob.glob('data/maps/*/scripts.inc'))
def body(label):
    m=re.search(r'^'+re.escape(label)+r'::?\s*\n(.*?)(?=^\w+::?\s*$)',allscripts,re.M|re.S)
    return m.group(1) if m else ''
for mp in groups:
    m=json.load(open(f'data/maps/{mp}/map.json'))
    lid=m['layout']
    if not lid.startswith('LAYOUT'): continue
    by={}
    for c in m.get('coord_events',[]):
        if c.get('type')!='trigger': continue
        by.setdefault(c['script'],[]).append((c['x'],c['y']))
    objs={(o['x'],o['y']) for o in m.get('object_events',[]) if 'x' in o}
    for s,cells in by.items():
        b=body(s)
        # follow one goto level
        pass
        cs=set(cells); W,H,a=reach.load(lid)
        def walk(x,y): v=a[y*W+x]; return ((v>>10)&3)==0 and (v>>12)!=1
        nb=set()
        for x,y in cells:
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                p=(x+dx,y+dy)
                if 0<=p[0]<W and 0<=p[1]<H and p not in cs and p not in objs and walk(*p): nb.add(p)
        if len(nb)<2: continue
        nb=list(nb); r=reach.reachable(lid,[nb[0]],blocked=cs|objs)
        if all(p in r for p in nb):
            print(mp,s,sorted(cells))
