#!/usr/bin/env python3
"""Ashen Requiem: map sprites in the colours of their battle pictures (re-runnable; run from the repo root).

Three parts:
  1. TOWNSFOLK. The four shared NPC palettes (npc_1..4) get the same colour rule gen_trainer_pics.py gave the ordinary
     trainers' battle pictures (reds -> ember orange, yellows -> ochre, greens -> moss, blues -> slate ash, purples ->
     maroon; skin, greys, white and black kept), so a Hiker on the map wears what the Hiker wears in battle. The burn-zone
     variants npc_N_ash.pal are made again from the new colours (gen_townsfolk.py). No new palette: every ordinary person
     shares the four palettes as before.
  2. PEOPLE. Every leader, Elite and boss with a recoloured portrait (gen_npc_portraits.py) gets a map sprite of their own:
     the base sprite's frames on a palette of their own (the townsfolk palette with their clothes and hair set to the
     portrait's colours). The Covenant's ranks keep their robes (gen_covenant_robes.py).
  3. FACTIONS. HALCYON trainers on the Black Belt / Woman 5 / Scientist sheets wear Halcyon teal, and hex maniacs the
     Covenant's ash and ember, as their battle pictures do.
New graphics ids would move OBJ_EVENT_GFX_VARS (saved games keep VAR graphics by number), so each new sprite is an ALIAS
of a FireRed-only graphics id that Emerald builds never use (the FRLG Pokemon dolls), like the robes.
`--preview out.png` draws portrait / old map sprite / new map sprite without touching the repo.
"""
import colorsys, glob, io, json, re, subprocess, sys
from PIL import Image, ImageDraw

sys.path.insert(0, 'tools/ashen')
import gen_trainer_pics as tp

PAL = 'graphics/object_events/palettes/%s.pal'
REV = 'fdb68c19'      # vanilla npc palettes
TAG0 = 0x118C

# key: base gfx, base graphics-info symbol, base palette, FRLG id it borrows, colours {index: rgb}, trainer Names
def ramp(a, b, c): return [a, b, c]
PEOPLE = {
    'DEX': ('SAILOR', 'Sailor', 'npc_1', 'SPEAROW', {8: (252, 220, 72), 9: (214, 160, 36), 10: (120, 82, 20),
                                                     12: (92, 108, 160), 13: (40, 46, 84)}, ['DEX']),
    'NADIA': ('WOMAN_2', 'Woman2', 'npc_3', 'CUBONE', {8: (250, 168, 108), 9: (204, 100, 50), 10: (112, 42, 18),
                                                       5: (176, 184, 198), 7: (80, 88, 108)}, ['NADIA']),
    'FERN': ('WOMAN_3', 'Woman3', 'npc_2', 'POLIWRATH', {8: (208, 198, 140), 9: (152, 142, 88), 10: (80, 76, 42),
                                                         5: (156, 168, 96), 6: (106, 116, 58), 7: (54, 60, 28)}, ['FERN']),
    'BRAM': ('HIKER', 'Hiker', 'npc_1', 'CLEFAIRY', {5: (128, 92, 66), 6: (90, 62, 44), 7: (52, 34, 24),
                                                     8: (172, 162, 156), 9: (118, 108, 104), 10: (62, 56, 54),
                                                     12: (176, 114, 72), 13: (96, 58, 36)}, ['BRAM']),
    'VESPER': ('PHOEBE', 'Phoebe', 'npc_1', 'PIDGEOT', {8: (110, 176, 176), 9: (50, 112, 118), 10: (20, 50, 62),
                                                        5: (96, 164, 160), 6: (52, 110, 112), 7: (24, 56, 64),
                                                        11: (240, 204, 96), 12: (84, 60, 42), 13: (42, 28, 22)}, ['VESPER']),
    'MOIRA': ('PHOEBE', 'Phoebe', 'npc_1', 'JIGGLYPUFF', {8: (118, 104, 134), 9: (66, 54, 82), 10: (30, 24, 38),
                                                          5: (170, 164, 178), 6: (110, 104, 118), 7: (52, 48, 58),
                                                          11: (86, 78, 96), 12: (48, 42, 56), 13: (22, 18, 26)}, ['MOIRA']),
    'JUNO': ('LIZA', 'Liza', 'npc_1', 'PIDGEY', {8: (252, 222, 84), 9: (150, 218, 236), 10: (62, 146, 186),
                                                 5: (240, 200, 70), 6: (180, 130, 30)}, ['JUNO & TAL']),
    'TAL': ('TATE', 'Tate', 'npc_1', 'CHANSEY', {8: (252, 222, 84), 9: (150, 218, 236), 10: (62, 146, 186),
                                                 5: (240, 200, 70), 6: (180, 130, 30)}, ['JUNO & TAL']),
    'OSRIC': ('GENTLEMAN', 'Gentleman', 'npc_3', 'OMANYTE', {11: (86, 82, 98), 12: (50, 46, 58), 13: (24, 20, 30),
                                                             8: (156, 96, 206), 9: (98, 54, 142), 10: (50, 24, 80)}, ['OSRIC']),
    'SKYE': ('WINONA', 'Winona', 'npc_4', 'KANGASKHAN', {5: (196, 136, 84), 6: (138, 88, 52), 7: (52, 30, 18),
                                                         8: (240, 200, 90), 9: (188, 138, 48), 10: (98, 64, 20),
                                                         11: (128, 138, 168), 12: (84, 92, 122), 13: (42, 48, 72)}, ['SKYE']),
    'SABLE': ('SIDNEY', 'Sidney', 'npc_2', 'NIDORAN_F', {5: (96, 108, 162), 6: (62, 70, 118), 7: (32, 36, 70),
                                                         8: (98, 108, 160), 9: (60, 68, 114), 10: (28, 32, 62),
                                                         11: (240, 204, 92), 12: (60, 62, 76), 13: (26, 26, 34)}, ['SABLE']),
    'VERA': ('GLACIA', 'Glacia', 'npc_2', 'NIDORAN_M', {5: (236, 244, 252), 6: (178, 196, 226), 7: (110, 130, 172),
                                                        8: (130, 210, 246), 9: (76, 136, 200), 10: (40, 64, 116)}, ['VERA']),
    'VARRICK': ('DRAKE', 'Drake', 'npc_3', 'NIDORINO', {5: (120, 140, 180), 6: (84, 100, 140), 7: (46, 54, 90),
                                                        14: (176, 188, 214)}, ['VARRICK']),
    'CALLOWAY': ('RICH_BOY', 'RichBoy', 'npc_3', 'MEOWTH', {8: (182, 76, 86), 9: (124, 44, 54), 10: (54, 20, 28)},
                 ['CALLOWAY']),
    'HOLLIS': ('GENTLEMAN', 'Gentleman', 'npc_3', 'SEEL', {11: (116, 122, 146), 12: (78, 82, 104), 13: (40, 42, 56),
                                                           8: (96, 196, 186), 9: (44, 122, 122), 10: (20, 64, 64)}, ['HOLLIS']),
    'VALE': ('GENTLEMAN', 'Gentleman', 'npc_3', 'VOLTORB', {11: (136, 146, 136), 12: (92, 100, 92), 13: (46, 52, 46),
                                                            8: (96, 196, 186), 9: (44, 122, 122), 10: (20, 64, 64)}, ['VALE']),
    'HASK': ('SCIENTIST_1', 'Scientist1', 'npc_3', 'SLOWPOKE', {12: (84, 140, 140), 13: (40, 82, 88),
                                                                7: (60, 66, 80)}, ['HASK']),
    'PELL': ('SCIENTIST_1', 'Scientist1', 'npc_3', 'SLOWBRO', {5: (252, 160, 70), 6: (210, 104, 42), 7: (120, 56, 20),
                                                               12: (164, 154, 104), 13: (100, 92, 60)}, ['PELL']),
    'VOSS': ('SCIENTIST_1', 'Scientist1', 'npc_3', 'MACHOP', {5: (238, 246, 242), 6: (172, 198, 192), 7: (96, 124, 124),
                                                              12: (100, 128, 128), 13: (56, 74, 74)}, ['VOSS']),
    'QUENT': ('SAILOR', 'Sailor', 'npc_1', 'WIGGLYTUFF', {8: (122, 132, 172), 9: (72, 82, 122), 10: (28, 32, 58),
                                                          12: (72, 82, 122), 13: (28, 32, 58),
                                                          6: (244, 200, 80), 7: (180, 130, 40)}, ['QUENT']),
    'REIN': ('WOMAN_4', 'Woman4', 'npc_1', 'DODUO', {5: (116, 136, 196), 6: (72, 88, 144), 7: (40, 52, 100),
                                                     11: (226, 226, 232), 12: (176, 176, 188), 13: (112, 112, 126),
                                                     8: (90, 186, 180), 9: (46, 120, 118), 10: (24, 60, 60)}, ['REIN']),
    'LIORA': ('WOMAN_5', 'Woman5', 'npc_2', 'FEAROW', {11: (244, 208, 96), 12: (192, 142, 52), 13: (112, 72, 22),
                                                       8: (80, 70, 80), 9: (50, 42, 50), 10: (24, 18, 24),
                                                       5: (244, 208, 96), 6: (192, 142, 52), 7: (112, 72, 22)}, ['LIORA']),
}
# objects that belong to someone although their script names no trainer of theirs
EXTRA = {('HalcyonSpire_Circuit', 'LOCALID_CIRCUIT_HOST'): 'LIORA'}
SKIP_IDS = {'LOCALID_PUMP_FERN_AIDE'}

# faction sprites: key: base gfx, symbol, palette, FRLG id, faction, battle pictures whose trainers wear it, the
# palette indices that are the uniform (the rest, hair included, keep the townsfolk colours)
UNIFORM = set(range(5, 11))
FACTIONS = {
    'HALCYON_M': ('BLACK_BELT', 'BlackBelt', None, 'MACHOKE', 'halcyon', {'Rocket Grunt M Frlg', 'Rocket Grunt F Frlg'}, UNIFORM),
    'HALCYON_F': ('WOMAN_5', 'Woman5', 'npc_2', 'LAPRAS', 'halcyon', {'Rocket Grunt F Frlg'}, UNIFORM),
    'HALCYON_SCI': ('SCIENTIST_1', 'Scientist1', 'npc_3', 'ZAPDOS', 'halcyon', {'Scientist Frlg', 'Engineer Frlg'}, UNIFORM),
    'HALCYON_SCI2': ('SCIENTIST_2', 'Scientist2', 'npc_1', 'MOLTRES', 'halcyon', {'Scientist Frlg'}, UNIFORM),
    'COV_HEX': ('HEX_MANIAC', 'HexManiac', None, 'ARTICUNO', 'covenant', {'Hex Maniac'}, set(range(5, 14))),
}


def git_text(path, rev=REV):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, check=True, text=True).stdout


def parse_pal(text):
    l = text.replace('\r', '').split('\n')
    return [tuple(int(x) for x in l[3 + i].split()) for i in range(int(l[2]))]


def write_pal(path, cols):
    open(path, 'w', newline='\r\n').write('JASC-PAL\n0100\n%d\n' % len(cols) + ''.join('%d %d %d\n' % c for c in cols))


def vanilla(n): return parse_pal(git_text(PAL % n))


def town(cols):
    """npc palette in the townsfolk colours (index 0 = transparent, 15 = outline)."""
    return [cols[0]] + [tp.remap(c, 'town') if i < 15 else c for i, c in enumerate(cols[1:], 1)]


def faction_pal(cols, fac, idx):
    t = town(cols)
    return [tp.remap(c, fac) if i in idx else t[i] for i, c in enumerate(cols)]


def camel(k): return ''.join(w.capitalize() for w in k.split('_'))


# ---------------------------------------------------------------- graphics lookups
GI = 'src/data/object_events/object_event_graphics_info.h'
PTR = 'src/data/object_events/object_event_graphics_info_pointers.h'


def base_info(sym):
    s = open(GI).read()
    m = re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{\n(.*?)\n\};' % sym, s, re.S)
    return m.group(1)


def base_palname(sym):
    tag = re.search(r'\.paletteTag = OBJ_EVENT_PAL_TAG_(\w+),', base_info(sym)).group(1)
    return {'NPC_1': 'npc_1', 'NPC_2': 'npc_2', 'NPC_3': 'npc_3', 'NPC_4': 'npc_4'}[tag]


def sheet_png(sym):
    pt = open('src/data/object_events/object_event_pic_tables.h').read()
    gr = open('src/data/object_events/object_event_graphics.h').read()
    img = re.search(r'\.images = (\w+)', base_info(sym)).group(1)
    body = re.search(r'%s\[\] = \{(.*?)\};' % img, pt, re.S).group(1)
    g = re.search(r'(gObjectEventPic_\w+)', body).group(1)
    return re.search(r'%s\[\] = INCGFX_U32\("([^"]+)\.\w+"' % g, gr).group(1) + '.png'


# ---------------------------------------------------------------- palettes
def build_palettes():
    out = {}
    towns = {n: town(vanilla(n)) for n in ('npc_1', 'npc_2', 'npc_3', 'npc_4')}
    for k, (gfx, sym, pal, frlg, cols, names) in PEOPLE.items():
        p = list(towns[pal])
        for i, c in cols.items(): p[i] = c
        out['ashen_ow_' + k.lower()] = p
    for k, (gfx, sym, pal, frlg, fac, pics, idx) in FACTIONS.items():
        out['ashen_ow_' + k.lower()] = faction_pal(vanilla(pal or base_palname(sym)), fac, idx)
    return towns, out


def write_palettes():
    towns, pals = build_palettes()
    for n, cols in towns.items():
        write_pal(PAL % n, cols)
    subprocess.run([sys.executable, 'tools/ashen/gen_townsfolk.py'], check=True)
    for n, cols in pals.items():
        write_pal(PAL % n, cols)


# ---------------------------------------------------------------- code
def sub_once(s, a, b, path):
    assert s.count(a) == 1, (path, a[:70])
    return s.replace(a, b)


def all_keys(): return list(PEOPLE) + list(FACTIONS)


def entry(k):
    if k in PEOPLE: gfx, sym, pal, frlg = PEOPLE[k][:4]
    else: gfx, sym, pal, frlg = FACTIONS[k][:4]
    return gfx, sym, frlg


def wire_code():
    keys = all_keys()
    p = 'include/constants/event_objects.h'; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_OW_' not in s:
        a = '#define OBJ_EVENT_GFX_ASHEN_ROBE_RANK  OBJ_EVENT_GFX_RED_VS_SEEKER_BIKE\n'
        add = ('\n// Ashen Requiem: leaders, Elites, bosses and faction uniforms in their battle pictures\' colours\n'
               '// (tools/ashen/gen_ow_match.py), in more FireRed-only slots for the same reason.\n')
        add += ''.join('#define OBJ_EVENT_GFX_ASHEN_OW_%-13s OBJ_EVENT_GFX_%s\n' % (k, entry(k)[2]) for k in keys)
        s = sub_once(s, a, a + add, p)
        a = '#define OBJ_EVENT_PAL_TAG_ASHEN_ROBE     0x118B'
        line = s[s.index(a):s.index('\n', s.index(a)) + 1]
        tags = ''.join('#define OBJ_EVENT_PAL_TAG_ASHEN_OW_%-13s 0x%04X // Ashen Requiem (gen_ow_match.py)\n' % (k, TAG0 + i)
                       for i, k in enumerate(keys))
        s = sub_once(s, line, line + tags, p)
        open(p, 'w').write(s)
    p = 'src/data/object_events/object_event_graphics.h'; s = open(p).read()
    if 'gObjectEventPal_AshenOw' not in s:
        a = 'const u16 gObjectEventPal_Npc1[]'
        s = sub_once(s, a, ''.join('const u16 gObjectEventPal_AshenOw%s[] = INCGFX_U16("graphics/object_events/palettes/ashen_ow_%s.pal", ".gbapal");\n'
                                    % (camel(k), k.lower()) for k in keys) + a, p)
        open(p, 'w').write(s)
    p = 'src/event_object_movement.c'; s = open(p).read()
    if 'OBJ_EVENT_PAL_TAG_ASHEN_OW_' not in s:
        a = '    {gObjectEventPal_Npc1,                  OBJ_EVENT_PAL_TAG_NPC_1},\n'
        s = sub_once(s, a, a + ''.join('    {gObjectEventPal_AshenOw%s, OBJ_EVENT_PAL_TAG_ASHEN_OW_%s},\n' % (camel(k), k) for k in keys), p)
        open(p, 'w').write(s)
    # graphics infos: the base's frames on the new palette (re-synced from the base on every run)
    p = GI; s = open(p).read()
    for k in keys:
        gfx, sym, frlg = entry(k)
        body = re.sub(r'\.paletteTag = \w+,', '.paletteTag = OBJ_EVENT_PAL_TAG_ASHEN_OW_%s,' % k, base_info(sym))
        body = re.sub(r'\.reflectionPaletteTag = \w+,', '.reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,', body)
        name = 'gObjectEventGraphicsInfo_AshenOw%s' % camel(k)
        block = 'const struct ObjectEventGraphicsInfo %s = {\n%s\n};\n' % (name, body)
        if name in s:
            s = re.sub(r'const struct ObjectEventGraphicsInfo %s = \{\n.*?\n\};\n' % name, lambda m: block, s, count=1, flags=re.S)
        else:
            if '// Ashen Requiem: gen_ow_match.py' not in s:
                s = s.rstrip('\n') + '\n\n// Ashen Requiem: gen_ow_match.py: map sprites in their battle pictures\' colours\n'
            s = s.rstrip('\n') + '\n' + block
    open(p, 'w').write(s)
    p = PTR; s = open(p).read()
    if 'OBJ_EVENT_GFX_ASHEN_OW_' not in s:
        decl = ''.join('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_AshenOw%s;\n' % camel(k) for k in keys)
        a = 'const struct ObjectEventGraphicsInfo *const gObjectEventGraphicsInfoPointers[NUM_OBJ_EVENT_GFX] = {\n'
        s = sub_once(s, a, decl + '\n' + a, p)
        a = '    [OBJ_EVENT_GFX_ASHEN_ROBE_RANK] = &gObjectEventGraphicsInfo_AshenRobeRank,\n'
        s = sub_once(s, a, a + ''.join('    [OBJ_EVENT_GFX_ASHEN_OW_%s] = &gObjectEventGraphicsInfo_AshenOw%s,\n' % (k, camel(k)) for k in keys), p)
        open(p, 'w').write(s)


# ---------------------------------------------------------------- data
def our_maps():
    mg = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    return mg + ['EverGrandeCity_SidneysRoom', 'EverGrandeCity_PhoebesRoom', 'EverGrandeCity_GlaciasRoom',
                 'EverGrandeCity_DrakesRoom', 'EverGrandeCity_ChampionsRoom']


def trainer_tables():
    party = open('src/data/trainers.party').read()
    names, pics = {}, {}
    for t, n, pic in re.findall(r'=== (\w+) ===\nName: ([^\n]*)\nClass: [^\n]*\nPic: ([^\n]*)', party):
        names.setdefault(n.strip(), set()).add(t); pics[t] = pic.strip()
    op = open('include/constants/opponents.h').read()
    alias = {}
    for a, b in re.findall(r'#define (TRAINER_\w+)\s+(TRAINER_\w+)', op):
        alias[a] = b
    return names, pics, alias


def script_blocks(m):
    try: sc = open('data/maps/%s/scripts.inc' % m).read()
    except FileNotFoundError: return {}
    return {mm.group(1): mm.group(2) for mm in re.finditer(r'^(\w+)::?\n(.*?)(?=^\w+::?\n|\Z)', sc, re.S | re.M)}


def reach(blocks, lbl, seen=None, depth=0):
    seen = seen if seen is not None else set()
    if lbl in seen or depth > 4 or lbl not in blocks: return ''
    seen.add(lbl); b = blocks[lbl]; out = b
    for g in re.findall(r'\b(?:goto|call|goto_if_\w+|call_if_\w+)\b[^\n]*?\b(\w+_EventScript_\w+)', b):
        out += reach(blocks, g, seen, depth + 1)
    return out


def wire_data():
    names, pics, alias = trainer_tables()
    consts = {}
    for k, v in PEOPLE.items():
        ts = set()
        for n in v[5]: ts |= names.get(n, set())
        consts[k] = ts
    counts = {}
    for m in our_maps():
        f = 'data/maps/%s/map.json' % m
        try: j = json.load(open(f))
        except FileNotFoundError: continue
        blocks = script_blocks(m); ch = False
        for o in j.get('object_events', []):
            lid = str(o.get('local_id', ''))
            if lid in SKIP_IDS: continue
            txt = reach(blocks, o.get('script', ''))
            used = {alias.get(t, t) for t in re.findall(r'\bTRAINER_\w+', txt)}
            want = EXTRA.get((m, lid))
            for k, v in PEOPLE.items():
                if want == k or (used & consts[k]) or (k in lid.upper() and not want):
                    if o['graphics_id'] == 'OBJ_EVENT_GFX_' + v[0]:
                        want = k
                        break
            if want and want in PEOPLE and o['graphics_id'] == 'OBJ_EVENT_GFX_' + PEOPLE[want][0]:
                o['graphics_id'] = 'OBJ_EVENT_GFX_ASHEN_OW_' + want; ch = True; counts[want] = counts.get(want, 0) + 1
                continue
            if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE' and not used: continue
            for k, (gfx, sym, pal, frlg, fac, fpics, idx) in FACTIONS.items():
                if o['graphics_id'] == 'OBJ_EVENT_GFX_' + gfx and any(pics.get(t) in fpics for t in used):
                    o['graphics_id'] = 'OBJ_EVENT_GFX_ASHEN_OW_' + k; ch = True; counts[k] = counts.get(k, 0) + 1
                    break
        if ch:
            open(f, 'w').write(json.dumps(j, indent=2) + '\n')
    # the Circuit's foes (by the name in the comment) and the Gauntlet's bosses
    p = 'src/data/ashen_circuit.h'; s = open(p).read()
    tagname = {'DEX HARROW': 'DEX'}
    def circ(mm):
        who = tagname.get(mm.group(3).strip(), mm.group(3).strip())
        if who in PEOPLE and mm.group(1) == PEOPLE[who][0]:
            return 'OBJ_EVENT_GFX_ASHEN_OW_%s,%s// %s' % (who, mm.group(2), mm.group(3))
        return mm.group(0)
    s = re.sub(r'OBJ_EVENT_GFX_(\w+),(\s+)// ([^\n]+)', circ, s)
    open(p, 'w').write(s)
    p = 'src/ashen_gauntlet.c'; s = open(p).read()
    s = s.replace('{ OBJ_EVENT_GFX_RICH_BOY, OBJ_EVENT_GFX_ASHEN_MAELIS, OBJ_EVENT_GFX_HEX_MANIAC, OBJ_EVENT_GFX_HEX_MANIAC, OBJ_EVENT_GFX_EXPERT_M,',
                  '{ OBJ_EVENT_GFX_ASHEN_OW_CALLOWAY, OBJ_EVENT_GFX_ASHEN_MAELIS, OBJ_EVENT_GFX_ASHEN_ROBE_RANK, OBJ_EVENT_GFX_ASHEN_ROBE_RANK, OBJ_EVENT_GFX_ASHEN_ROBE_RANK,')
    s = s.replace('{ OBJ_EVENT_GFX_RICH_BOY, OBJ_EVENT_GFX_SCIENTIST_1, OBJ_EVENT_GFX_SCIENTIST_1, OBJ_EVENT_GFX_SCIENTIST_1, OBJ_EVENT_GFX_WOMAN_4,',
                  '{ OBJ_EVENT_GFX_ASHEN_OW_CALLOWAY, OBJ_EVENT_GFX_ASHEN_OW_VOSS, OBJ_EVENT_GFX_ASHEN_OW_PELL, OBJ_EVENT_GFX_ASHEN_OW_HASK, OBJ_EVENT_GFX_ASHEN_OW_REIN,')
    open(p, 'w').write(s)
    print('map objects:', ', '.join('%s %d' % kv for kv in sorted(counts.items())))


# ---------------------------------------------------------------- preview
def frame(png, cols, f=0):
    im = Image.open(png)
    fr = im.crop((f * 16, 0, f * 16 + 16, 32)) if im.width >= 48 else im.crop((0, 0, 16, 32))
    out = Image.new('RGBA', fr.size)
    for y in range(fr.height):
        for x in range(fr.width):
            i = fr.getpixel((x, y))
            if i: out.putpixel((x, y), cols[i] + (255,))
    return out


def preview(path):
    towns, pals = build_palettes()
    S = 4; cell = (64 * 2 + 16 * S * 2 + 40, 64 * 2 + 30)
    rows = []
    for k, v in PEOPLE.items():
        pic = 'graphics/trainers/front_pics/ashen_%s.png' % {'JUNO': 'twins', 'TAL': 'twins'}.get(k, k.lower())
        rows.append((k, Image.open(pic).convert('RGBA'), sheet_png(v[1]), vanilla(v[2]), pals['ashen_ow_' + k.lower()]))
    W = 4
    sheet = Image.new('RGB', (cell[0] * W, cell[1] * ((len(rows) + W - 1) // W)), (70, 66, 64))
    d = ImageDraw.Draw(sheet)
    for n, (k, pic, png, old, new) in enumerate(rows):
        x, y = (n % W) * cell[0], (n // W) * cell[1]
        pp = pic.resize((128, 128), Image.NEAREST); sheet.paste(pp, (x, y + 22), pp)
        for j, cols in enumerate((old, new)):
            fr = frame(png, cols).resize((16 * S, 32 * S), Image.NEAREST)
            sheet.paste(fr, (x + 134 + j * (16 * S + 8), y + 22 + 4), fr)
        d.text((x + 4, y + 4), '%s   before / after' % k, fill=(255, 255, 255))
    sheet.save(path)
    # townsfolk + factions: before / after
    folk = ['Hiker', 'Youngster', 'Lass', 'Picnicker', 'Camper', 'Fisherman', 'Sailor', 'Woman5', 'Man3', 'Man5', 'BlackBelt',
            'BugCatcher', 'Maniac', 'Beauty', 'Gentleman', 'Woman2', 'Woman3', 'OldWoman', 'OldMan', 'Boy1', 'Girl3', 'Man4',
            'ExpertM', 'PsychicM']
    S2 = 4
    t = Image.new('RGB', ((16 * S2 * 2 + 14) * 8, (32 * S2 + 24) * ((len(folk) + 7) // 8 + 2)), (70, 66, 64)); d = ImageDraw.Draw(t)
    for n, sym in enumerate(folk):
        try: pn = base_palname(sym); png = sheet_png(sym)
        except Exception: continue
        x, y = (n % 8) * (16 * S2 * 2 + 14), (n // 8) * (32 * S2 + 24)
        for j, cols in enumerate((vanilla(pn), towns[pn])):
            fr = frame(png, cols).resize((16 * S2, 32 * S2), Image.NEAREST); t.paste(fr, (x + j * 16 * S2, y + 16), fr)
        d.text((x + 2, y + 2), sym, fill=(255, 255, 255))
    y0 = ((len(folk) + 7) // 8) * (32 * S2 + 24)
    for n, (k, v) in enumerate(FACTIONS.items()):
        pn = v[2] or base_palname(v[1]); png = sheet_png(v[1])
        x, y = n * (16 * S2 * 2 + 14), y0
        for j, cols in enumerate((vanilla(pn), pals['ashen_ow_' + k.lower()])):
            fr = frame(png, cols).resize((16 * S2, 32 * S2), Image.NEAREST); t.paste(fr, (x + j * 16 * S2, y + 16), fr)
        d.text((x + 2, y + 2), k, fill=(255, 255, 255))
    t.save(path.replace('.png', '_folk.png'))


if __name__ == '__main__':
    if '--preview' in sys.argv:
        preview(sys.argv[sys.argv.index('--preview') + 1]); sys.exit()
    write_palettes()
    wire_code()
    wire_data()
