#!/usr/bin/env python3
"""Ashen Requiem: THE BREEDERS' PRESERVE, a postgame Safari Zone (expansion 1.18's reworked safaris). Re-runnable.

From story 39 the boarded farmhouse door on Withered Walk (38,5) is a door again (Withered Walk OnLoad), into
WitheredWalk_Preserve: WARDEN MAGGIE, Granny Fay's granddaughter, runs the gate. The fee (2000) buys 30 SAFARI BALLS and
600 steps (SAFARI_EVENT_ASHEN in src/data/safaris.h: FRLG actions = BAIT / ROCK, catch x1.5, no escape tools, a
whiteout lands you back at the gate). Three fenced grounds behind the farm, General pieces only (gTileset_Fortree as the
secondary), untinted: the burn zone stops at the gate.
  SAFARI_PRESERVE_MEADOW (40x30): the way in (you arrive at 19,25; KEEPER ABE at 20,26 lets you out early); tall-grass
     fields either side of a trodden path, flower beds. Up = the Wildwood, right = the Lakeside.
  SAFARI_PRESERVE_WILDWOOD (40x30): clearings carved in an old wood, grass in the clearings, a flower glade.
  SAFARI_PRESERVE_LAKESIDE (40x30): a lake (RAFT; water POKeMON, all three rods), grass round it.
Wild tables (classic places only; the Cinderhall species' places are appended by tools/ashen/species/add_species.py):
  exclusive species found nowhere else in Cinderhall: the 27 starters, the pseudo-legends' first stages, regional forms,
  babies. Levels 52-60.
Run after it: check_maps.py, check_reach.py SafariPreserve_Meadow ..., check_text.py, make check TESTS="Ashen wild"."""
import json, os, random, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from autotile import Autotiler, vanilla_cells
from gen_halls import Room, text_block   # (gen_houses builds its rooms when imported)

BLUE = '{COLOR BLUE}{SHADOW LIGHT_BLUE}'
W, H = 40, 30
def cell(m, col=0, elev=3): return m | (col << 10) | (elev << 12)
GRASS, TALL, FLOWER, WATER = cell(0x001), cell(0x00D), cell(0x004), cell(0x170, 0, 1)
SIGNPOST = cell(0x003, 1)


def wj(p, j): open(p, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')


# ------------------------------------------------------------------------------------------------ the shore autotiler
SHORE = Autotiler(lambda v: 'W' if v >> 12 == 1 else 'L')
for _name, _w, _h in (('Route102', 50, 20),):
    _V, _VW, _VH = vanilla_cells('data/layouts/%s/map.bin' % _name, _w, _h)
    SHORE.learn(_V, _VW, _VH, only=lambda x, y, V=_V, VW=_VW, VH=_VH: all(
        (V[y + dy][x + dx] & 0x3FF) < 0x200 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < VW and 0 <= y + dy < VH))


class Ground:
    """one 40x30 safari ground: forest everywhere but what is carved; trees as 2x2 blocks on an even grid"""
    def __init__(self, seed):
        self.rnd = random.Random(seed)
        self.land = [[True] * W for _ in range(H)]
        self.open = [[False] * W for _ in range(H)]
        self.road, self.tall, self.flowers = set(), set(), set()
        self.out, self.kind = None, {}

    def water(self, x0, y0, x1, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.land[y][x] = False

    def isle(self, x0, y0, x1, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.land[y][x] = True

    def carve(self, x0, y0, x1, y1):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)): self.open[y][x] = True

    def R(self, x0, y0, x1, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.road.add((x, y))

    def grass(self, x0, y0, x1, y1, p=0.9):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if self.rnd.random() < p: self.tall.add((x, y))

    def bloom(self, x0, y0, x1, y1, p=0.5):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if self.rnd.random() < p: self.flowers.add((x, y))

    def build(self, gaps):
        """gaps = edge cells (x, y) that stay open (the ways to the next ground)"""
        out = [[GRASS if self.land[y][x] else WATER for x in range(W)] for y in range(H)]
        kind = {}
        mask = [['L' if self.land[y][x] else 'W' for x in range(W)] for y in range(H)]
        for y in range(H):
            for x in range(W):
                v = SHORE.pick(mask, x, y)
                if v is not None: out[y][x] = v; kind[(x, y)] = 'shore'
                elif not self.land[y][x]: kind[(x, y)] = 'water'
        tree = set()
        for by in range(0, H, 2):
            for bx in range(0, W, 2):
                cells = [(bx + dx, by + dy) for dy in (0, 1) for dx in (0, 1)]
                edge = bx in (0, W - 2) or by in (0, H - 2)
                closed = all(self.land[y][x] and not self.open[y][x] and (x, y) not in kind for x, y in cells)
                if (closed or edge) and not any(c in gaps for c in cells):
                    tree |= set(cells)
        for (x, y) in tree:
            kind.pop((x, y), None)
            T = lambda dx, dy: (x + dx, y + dy) in tree or not (0 <= x + dx < W and 0 <= y + dy < H)
            if y % 2 == 0: m = (0x1D4, 0x1D5) if T(0, -1) else (0x1D6, 0x1D7)
            else: m = (0x1DC, 0x1DD) if T(0, 1) else (0x1E6, 0x1E7)
            out[y][x] = cell(m[x % 2], 1); kind[(x, y)] = 'wood'
        for (x, y) in self.road:
            if kind.get((x, y)) not in (None, 'grass'): continue
            Rr = lambda dx, dy: (x + dx, y + dy) in self.road or not (0 <= y + dy < H and 0 <= x + dx < W)
            n, s, w, e = Rr(0, -1), Rr(0, 1), Rr(-1, 0), Rr(1, 0)
            row = (0x118, 0x119, 0x11A) if not n else (0x128, 0x129, 0x12A) if not s else (0x120, 0x121, 0x122)
            out[y][x] = cell(row[0] if not w else row[2] if not e else row[1]); kind[(x, y)] = 'road'
        for (x, y) in self.tall:
            if (x, y) not in kind and self.land[y][x]: out[y][x] = TALL; kind[(x, y)] = 'tall'
        for (x, y) in self.flowers:
            if (x, y) not in kind and self.land[y][x]: out[y][x] = FLOWER; kind[(x, y)] = 'flower'
        for y in range(H):
            for x in range(W):
                kind.setdefault((x, y), 'grass')
        self.out, self.kind = out, kind
        return self

    def put(self, x, y, v, k):
        self.out[y][x] = v; self.kind[(x, y)] = k


def meadow():
    g = Ground(4101)
    g.carve(2, 2, 37, 27)
    g.R(19, 0, 20, 26)            # north to the Wildwood
    g.R(21, 13, 39, 14)           # east to the Lakeside
    g.grass(4, 4, 16, 11); g.grass(24, 3, 35, 10); g.grass(4, 16, 15, 24); g.grass(25, 17, 35, 24, 0.85)
    g.bloom(9, 13, 15, 14, 0.7); g.bloom(23, 20, 26, 24, 0.5); g.bloom(14, 25, 17, 26, 0.8); g.bloom(22, 25, 25, 26, 0.8)
    g.build({(x, y) for x in (18, 19, 20, 21) for y in (0, 1)} | {(x, y) for x in (38, 39) for y in range(12, 16)})
    g.put(17, 26, SIGNPOST, 'sign')
    return g


def wildwood():
    g = Ground(4102)
    g.carve(4, 4, 15, 12); g.carve(24, 4, 35, 11); g.carve(6, 16, 16, 25); g.carve(24, 15, 34, 25)
    g.carve(16, 6, 24, 9); g.carve(16, 18, 24, 21)      # the ways between the clearings
    g.carve(18, 9, 21, 29)
    g.R(19, 7, 20, 29)
    g.R(8, 7, 18, 8); g.R(21, 7, 31, 8); g.R(10, 19, 18, 20); g.R(21, 19, 29, 20)
    g.grass(4, 4, 15, 6); g.grass(4, 9, 15, 12); g.grass(24, 4, 35, 6); g.grass(24, 9, 35, 11)
    g.grass(6, 21, 16, 25); g.grass(24, 21, 34, 25); g.grass(6, 16, 9, 18, 0.8)
    g.bloom(26, 15, 34, 18, 0.75)                        # the flower glade
    g.build({(x, y) for x in (18, 19, 20, 21) for y in (28, 29)})
    g.put(21, 26, SIGNPOST, 'sign')
    return g


def lakeside():
    g = Ground(4103)
    g.carve(2, 2, 37, 27)
    g.water(12, 6, 29, 22); g.water(10, 9, 31, 19); g.water(14, 4, 22, 5); g.water(30, 11, 33, 16)
    g.isle(12, 6, 13, 7); g.isle(28, 21, 29, 22); g.isle(12, 21, 14, 22)
    g.R(0, 13, 7, 14)
    g.grass(3, 3, 9, 26, 0.6); g.grass(32, 3, 36, 26, 0.7); g.grass(10, 24, 31, 26, 0.7); g.grass(12, 3, 30, 4, 0.7)
    g.build({(x, y) for x in (0, 1) for y in range(12, 16)})
    g.put(8, 12, SIGNPOST, 'sign')
    return g


def save_layout(name, g):
    lid = 'LAYOUT_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper().replace('__', '_')
    d = 'data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % (W * H), *[v for r in g.out for v in r]))
    tree = [cell(m, 1) for m in (0x1D4, 0x1D5, 0x1DC, 0x1DD)]
    open(d + '/border.bin', 'wb').write(struct.pack('<4H', *tree))
    LJ = json.load(open('data/layouts/layouts.json'))
    e = {'id': lid, 'name': name + '_Layout', 'width': W, 'height': H, 'primary_tileset': 'gTileset_General',
         'secondary_tileset': 'gTileset_Fortree', 'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
         'layout_version': 'emerald'}
    for i, l in enumerate(LJ['layouts']):
        if l.get('id') == lid: LJ['layouts'][i] = e; break
    else: LJ['layouts'].append(e)
    wj('data/layouts/layouts.json', LJ)
    return lid


def obj(lid, gfx, x, y, script, mt='MOVEMENT_TYPE_LOOK_AROUND', flag='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': mt,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}


def sign(x, y, script):
    return {'type': 'sign', 'x': x, 'y': y, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
            'script': script}


def mapjson(name, layout, objs, bgs, conns, map_type='MAP_TYPE_ROUTE', warps=(), music='MUS_ASHEN_FOREST_ROAD',
            weather='WEATHER_SUNNY'):
    mid = 'MAP_' + re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper().replace('__', '_')
    os.makedirs('data/maps/' + name, exist_ok=True)
    wj('data/maps/%s/map.json' % name, {
        'id': mid, 'name': name, 'layout': layout, 'music': music, 'region': 'REGION_HOENN',
        'region_map_section': 'MAPSEC_WITHERED_WALK', 'requires_flash': False, 'weather': weather,
        'map_type': map_type, 'allow_cycling': False, 'allow_escaping': False, 'allow_running': True,
        'show_map_name': False, 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': conns or None,
        'object_events': objs, 'warp_events': list(warps), 'coord_events': [], 'bg_events': bgs})
    return mid


def T(label, paras):
    # BLUE has a space in it: wrap with a stand-in so the word wrap can't split it
    return text_block(label, [p.replace(BLUE, '\x01') for p in paras]).replace('\x01', BLUE)


# ------------------------------------------------------------------------------------------------ the grounds' scripts
GROUND_TEXT = {
    'SafariPreserve_Meadow': (
        "BREEDERS' PRESERVE: THE MEADOW. Up: THE WILDWOOD. Right: THE LAKESIDE. Fences mended by GIDEON, mind them.",
        ("The ash never came over the hill behind the farm. GRANNY FAY kept the old breeding stock alive back here, "
         "all eight years.", "Now the grounds are open, and the POKeMON nobody has seen in CINDERHALL since are "
         "coming back.")),
    'SafariPreserve_Wildwood': (
        "BREEDERS' PRESERVE: THE WILDWOOD. Old wood, never cut. Quiet steps catch more.",
        ("Shh. There's something with leaves for ears that hunts in here. Stripes like bark.",
         "If you stand still long enough, the little humming ones come to the flowers in the glade.")),
    'SafariPreserve_Lakeside': (
        "BREEDERS' PRESERVE: THE LAKESIDE. The water's clean. GIDEON tested it twice.",
        ("I've fished this lake since I was a boy. Before the ASHFALL you couldn't hear yourself think for the frogs.",
         "There's a big gentle one grazing out by the island. Grows its own garden on its back.")),
}


def ground_scripts(name, has_keeper):
    sign_t, talk = GROUND_TEXT[name]
    s = '@ Ashen Requiem: %s (tools/ashen/gen_preserve.py; re-run it rather than editing).\n' % name
    s += '%s_MapScripts::\n\t.byte 0\n\n' % name
    s += '%s_EventScript_Sign::\n\tmsgbox %s_Text_Sign, MSGBOX_SIGN\n\tend\n\n' % (name, name)
    s += '%s_EventScript_Hand::\n\tmsgbox %s_Text_Hand, MSGBOX_NPC\n\tend\n\n' % (name, name)
    if has_keeper:
        s += '''%(n)s_EventScript_Keeper::
	lock
	faceplayer
	msgbox %(n)s_Text_KeeperAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, %(n)s_EventScript_KeeperLeave
	msgbox %(n)s_Text_KeeperStay, MSGBOX_DEFAULT
	release
	end

%(n)s_EventScript_KeeperLeave::
	msgbox %(n)s_Text_KeeperBye, MSGBOX_DEFAULT
	closemessage
	safari_exit
	waitstate
	end

''' % {'n': name}
        s += T('%s_Text_KeeperAsk' % name, ["I'm ABE, I mind the gate. Your time isn't up yet. Leave the preserve now?"])
        s += T('%s_Text_KeeperStay' % name, ["Take your time. Toss BAIT and they settle; toss a ROCK and they freeze, "
                                             "but they'll bolt sooner."])
        s += T('%s_Text_KeeperBye' % name, ["Mind the step on the way out."])
    s += T('%s_Text_Sign' % name, [BLUE + sign_t])
    s += T('%s_Text_Hand' % name, list(talk))
    open('data/maps/%s/scripts.inc' % name, 'w').write(s)


# ------------------------------------------------------------------------------------------------ the gate room
def gate_room():
    r = Room(12, 8, 'gb')
    r.drawers(0); r.window(2); r.cabinet(3); r.poster(5); r.window(7); r.drawers(8); r.wallplant(10); r.wallplant(11)
    r.plant(0, 5); r.plant(11, 5)
    r.mat(5)
    return r.save('WitheredWalk_Preserve')


GATE = 'WitheredWalk_Preserve'
GATE_SCRIPT = r'''@ Ashen Requiem: THE BREEDERS' PRESERVE gate, in the Withered Walk farmhouse (tools/ashen/gen_preserve.py).
WitheredWalk_Preserve_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, WitheredWalk_Preserve_OnFrame
	.byte 0

WitheredWalk_Preserve_OnFrame:
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_STEPS, WitheredWalk_Preserve_EventScript_TimeUp
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_BALLS, WitheredWalk_Preserve_EventScript_OutOfBalls
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_BALLS_MID_BATTLE, WitheredWalk_Preserve_EventScript_OutOfBalls
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_RETIRING, WitheredWalk_Preserve_EventScript_Back
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_WHITEOUT, WitheredWalk_Preserve_EventScript_Fainted
	.2byte 0

WitheredWalk_Preserve_EventScript_TimeUp::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_TimeUp, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_OutOfBalls::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_OutOfBalls, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Back::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_Back, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Fainted::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	special HealPlayerParty
	msgbox WitheredWalk_Preserve_Text_Fainted, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Warden::
	lock
	faceplayer
	showmoneybox 0, 0
	msgbox WitheredWalk_Preserve_Text_WardenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_Preserve_EventScript_WardenNo
	getpartysize
	goto_if_ne VAR_RESULT, PARTY_SIZE, WitheredWalk_Preserve_EventScript_WardenRoom
	specialvar VAR_RESULT, ScriptCheckFreePokemonStorageSpace
	goto_if_eq VAR_RESULT, 1, WitheredWalk_Preserve_EventScript_WardenRoom
	msgbox WitheredWalk_Preserve_Text_WardenFull, MSGBOX_DEFAULT
	goto WitheredWalk_Preserve_EventScript_WardenEnd

WitheredWalk_Preserve_EventScript_WardenRoom::
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_Preserve_EventScript_WardenPoor
	playse SE_SHOP
	removemoney 2000
	updatemoneybox
	msgbox WitheredWalk_Preserve_Text_WardenBalls, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message WitheredWalk_Preserve_Text_GotBalls
	waitfanfare
	msgbox WitheredWalk_Preserve_Text_WardenGo, MSGBOX_DEFAULT
	closemessage
	hidemoneybox
	safari_enter SAFARI_EVENT_ASHEN
	warp MAP_SAFARI_PRESERVE_MEADOW, 19, 25
	waitstate
	end

WitheredWalk_Preserve_EventScript_WardenPoor::
	msgbox WitheredWalk_Preserve_Text_WardenPoor, MSGBOX_DEFAULT
	goto WitheredWalk_Preserve_EventScript_WardenEnd

WitheredWalk_Preserve_EventScript_WardenNo::
	msgbox WitheredWalk_Preserve_Text_WardenNo, MSGBOX_DEFAULT
WitheredWalk_Preserve_EventScript_WardenEnd::
	closemessage
	hidemoneybox
	release
	end

WitheredWalk_Preserve_EventScript_Notice::
	msgbox WitheredWalk_Preserve_Text_Notice, MSGBOX_SIGN
	end

WitheredWalk_Preserve_EventScript_Fay::
	msgbox WitheredWalk_Preserve_Text_Fay, MSGBOX_NPC
	end

'''


def gate_texts():
    s = T('WitheredWalk_Preserve_Text_WardenAsk', [
        "I'm MAGGIE. GRANNY FAY's my nan. While the town burned, she kept the old stock alive in the back fields.",
        "Now we're letting them breed out wild again, and a few new ones turned up on their own.",
        "Two thousand gets you thirty SAFARI BALLS and six hundred steps in the preserve. Your own POKeMON stay with "
        "me. Going in?"])
    s += T('WitheredWalk_Preserve_Text_WardenBalls', ["Thank you. Here, your SAFARI BALLS."])
    s += T('WitheredWalk_Preserve_Text_GotBalls', ['{PLAYER} received 30 SAFARI BALLS!'])
    s += T('WitheredWalk_Preserve_Text_WardenGo', [
        "BAIT calms them, a ROCK startles them still but they run sooner. ABE's at the gate inside if you want out "
        "early. Off you go."])
    s += T('WitheredWalk_Preserve_Text_WardenFull', ["Your party and your boxes are full. Make room first, or what "
                                                     "you catch has nowhere to go."])
    s += T('WitheredWalk_Preserve_Text_WardenPoor', ["That's two thousand, love. Come back when you have it."])
    s += T('WitheredWalk_Preserve_Text_WardenNo', ["They'll be there. That's the point of them."])
    s += T('WitheredWalk_Preserve_Text_TimeUp', ["That's your six hundred steps. Did the grounds treat you well?"])
    s += T('WitheredWalk_Preserve_Text_OutOfBalls', ["All your SAFARI BALLS gone? Then that's the day. Come again."])
    s += T('WitheredWalk_Preserve_Text_Back', ["Back early? ABE said you'd had enough. Come again."])
    s += T('WitheredWalk_Preserve_Text_Fainted', ["Oh, you poor thing. Sit down, I've seen to your POKeMON."])
    s += T('WitheredWalk_Preserve_Text_Notice', [BLUE + "THE BREEDERS' PRESERVE. Fee 2000: 30 SAFARI BALLS, 600 steps. "
                                                 "No escape ropes, no flares. Mind the fences."])
    s += T('WitheredWalk_Preserve_Text_Fay', [
        "Eight years I kept them back there. Fed them out of my own pantry when the shops shut.",
        "Every one that walks out of that hill wild again, that's a little bit of CINDERHALL coming home."])
    return s


# ------------------------------------------------------------------------------------------------ Withered Walk's door
WW_BLOCK_START, WW_BLOCK_END = '@ >>> preserve (tools/ashen/gen_preserve.py)', '@ <<< preserve'


def withered_walk(door_meta):
    p = 'data/maps/WitheredWalk/map.json'; m = json.load(open(p))
    m['warp_events'] = [w for w in m['warp_events'] if not (w['x'] == 38 and w['y'] == 5)]
    m['warp_events'].append({'x': 38, 'y': 5, 'elevation': 0, 'dest_map': 'MAP_WITHERED_WALK_PRESERVE', 'dest_warp_id': '0'})
    widx = len(m['warp_events']) - 1
    wj(p, m)
    p = 'data/maps/WitheredWalk/scripts.inc'; s = open(p).read()
    s = re.sub(r'\n?' + re.escape(WW_BLOCK_START) + r'.*?' + re.escape(WW_BLOCK_END) + r'\n', '\n', s, flags=re.S)
    if 'MAP_SCRIPT_ON_LOAD, WitheredWalk_OnLoad' not in s:
        s = s.replace('WitheredWalk_MapScripts::\n', 'WitheredWalk_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, WitheredWalk_OnLoad\n', 1)
    # the door's own sign: a line about the preserve from story 39
    s = s.replace('WitheredWalk_EventScript_DayCareDoor::\n\tmsgbox WitheredWalk_Text_DayCareDoor, MSGBOX_SIGN\n',
                  'WitheredWalk_EventScript_DayCareDoor::\n\tgoto_if_ge VAR_ASHEN_STORY, 39, WitheredWalk_EventScript_PreserveDoor  @ preserve\n'
                  '\tmsgbox WitheredWalk_Text_DayCareDoor, MSGBOX_SIGN\n')
    blk = '''%s
WitheredWalk_OnLoad:
	goto_if_lt VAR_ASHEN_STORY, 39, WitheredWalk_OnLoadEnd
	setmetatile 38, 5, 0x%03X, TRUE
WitheredWalk_OnLoadEnd:
	end

WitheredWalk_EventScript_PreserveDoor::
	msgbox WitheredWalk_Text_PreserveDoor, MSGBOX_SIGN
	end

''' % (WW_BLOCK_START, door_meta)
    blk += T('WitheredWalk_Text_PreserveDoor', [BLUE + "The boards are off the farmhouse door. A new sign: THE BREEDERS' "
                                                "PRESERVE. ASK FOR MAGGIE."])
    blk += WW_BLOCK_END + '\n'
    s = s.rstrip('\n') + '\n\n' + blk
    open(p, 'w').write(s)
    return widx


def door_metatile():
    """a copy of the boarded door (0x21c) without the boards, MB_ANIMATED_DOOR (no animation: none is drawn for it)"""
    from tsedit import TilesetEditor
    ed = TilesetEditor('gTileset_General', 'gTileset_WitheredWalk')
    e = ed.meta(0x21C)
    entries = list(e[:4]) + [0, 0, 0, 0]
    attr = (ed.attr(0x21C) & 0xF000) | 0x69
    for i, (m, a) in enumerate(zip(ed.smeta, ed.sattr)):      # already made by an earlier run
        if list(m) == entries and a == attr: return 512 + i
    mid = ed.new_metatile(entries, attr)
    ed.save()
    return mid


def register(names):
    mg = json.load(open('data/maps/map_groups.json'))
    grp = mg['gMapGroup_AshenRequiem']
    for n in names:
        if n not in grp: grp.append(n)
    wj('data/maps/map_groups.json', mg)
    es = open('data/event_scripts.s').read()
    a = '\t.include "data/maps/AbandonedShip_Deck/scripts.inc"\n'
    for n in names:
        inc = '\t.include "data/maps/%s/scripts.inc"\n' % n
        if inc not in es: es = es.replace(a, a + inc, 1)
    open('data/event_scripts.s', 'w').write(es)


# ------------------------------------------------------------------------------------------------ wild tables
def mons(rows):
    return [{'min_level': lo, 'max_level': hi, 'species': 'SPECIES_' + sp} for sp, lo, hi in rows]

WILD = {
    'MAP_SAFARI_PRESERVE_MEADOW': {
        'land_mons': (20, [('PONYTA_GALAR', 52, 55), ('BULBASAUR', 52, 55), ('CHIKORITA', 52, 55), ('SNIVY', 52, 55),
                           ('TREECKO', 52, 55), ('MEOWTH_GALAR', 52, 55), ('CLEFFA', 53, 56), ('SMOOCHUM', 53, 56),
                           ('RIOLU', 54, 57), ('MUNCHLAX', 54, 57), ('BAGON', 56, 59), ('DRATINI', 56, 59)]),
        'hidden_mons': (0, [('MIME_JR', 54, 57), ('DIGLETT_ALOLA', 54, 57), ('EEVEE', 54, 57)]),
    },
    'MAP_SAFARI_PRESERVE_WILDWOOD': {
        'land_mons': (20, [('ZIGZAGOON_GALAR', 52, 55), ('CHARMANDER', 52, 55), ('CYNDAQUIL', 52, 55), ('TORCHIC', 52, 55),
                           ('CHIMCHAR', 52, 55), ('TEPIG', 52, 55), ('FENNEKIN', 53, 56), ('SNEASEL_HISUI', 53, 56),
                           ('LITTEN', 54, 57), ('SCORBUNNY', 54, 57), ('DEINO', 56, 59), ('JANGMO_O', 56, 59)]),
        'hidden_mons': (0, [('DARUMAKA_GALAR', 54, 57), ('GROWLITHE_HISUI', 54, 57), ('ZORUA_HISUI', 54, 57)]),
    },
    'MAP_SAFARI_PRESERVE_LAKESIDE': {
        'land_mons': (20, [('SANDSHREW_ALOLA', 52, 55), ('TURTWIG', 52, 55), ('CHESPIN', 52, 55), ('ROWLET', 52, 55),
                           ('GROOKEY', 52, 55), ('SPRIGATITO', 52, 55), ('FUECOCO', 53, 56), ('VULPIX_ALOLA', 53, 56),
                           ('BONSLY', 54, 57), ('TYROGUE', 54, 57), ('BELDUM', 56, 59), ('FRIGIBAX', 56, 59)]),
        'water_mons': (4, [('TOTODILE', 52, 55), ('MUDKIP', 52, 55), ('PIPLUP', 53, 56), ('OSHAWOTT', 54, 57),
                           ('QUAXLY', 56, 59)]),
        'fishing_mons': (30, [('QWILFISH_HISUI', 50, 53), ('CORSOLA_GALAR', 50, 53), ('SOBBLE', 52, 55), ('FROAKIE', 52, 55),
                              ('STUNFISK_GALAR', 52, 55), ('SQUIRTLE', 54, 57), ('SLOWPOKE_GALAR', 54, 57),
                              ('MANTYKE', 55, 58), ('POPPLIO', 56, 59), ('AZURILL', 56, 59)]),
        'hidden_mons': (0, [('GRIMER_ALOLA', 54, 57), ('GEODUDE_ALOLA', 54, 57), ('VOLTORB_HISUI', 54, 57)]),
    },
}


def wild():
    p = 'src/data/wild_encounters.json'; w = json.load(open(p))
    enc = w['wild_encounter_groups'][0]['encounters']
    for mid, tabs in WILD.items():
        label = 'g' + ''.join(p.capitalize() for p in mid[4:].split('_'))
        old = next((e for e in enc if e.get('map') == mid), None)
        e = {'map': mid, 'base_label': label}
        for k, (rate, rows) in tabs.items():
            new = mons(rows)
            if old and k in old:       # keep Cinderhall places add_species.py appended after the classic ones
                new += old[k]['mons'][len(rows):]
            e[k] = {'encounter_rate': rate, 'mons': new}
        if old: enc[enc.index(old)] = e
        else: enc.append(e)
    wj(p, w)


# ------------------------------------------------------------------------------------------------ the safari's data
def safari_data():
    p = 'include/constants/safaris.h'; s = open(p).read()
    if 'SAFARI_EVENT_ASHEN' not in s:
        s = s.replace('    SAFARI_EVENT_KANTO,\n', "    SAFARI_EVENT_KANTO,\n    SAFARI_EVENT_ASHEN, // Ashen Requiem: the BREEDERS' PRESERVE (gen_preserve.py)\n")
        open(p, 'w').write(s)
    p = 'src/data/safaris.h'; s = open(p).read()
    s = re.sub(r'\n    // >>> ashen preserve.*?// <<< ashen preserve\n', '\n', s, flags=re.S)
    blk = '''    // >>> ashen preserve (tools/ashen/gen_preserve.py)
    [SAFARI_EVENT_ASHEN] = {
        .actions = SAFARI_ACTIONS_FRLG,
        .startingBalls = 30,
        .startingSteps = 600,
        .catchMultiplier = 150,
        .noEscape = TRUE,
        .exitWarpOnWhiteout = TRUE,
        .exitWarp = {
            .mapGroup = MAP_GROUP(MAP_WITHERED_WALK_PRESERVE),
            .mapNum = MAP_NUM(MAP_WITHERED_WALK_PRESERVE),
            .warpId = 0
        }
    },
    // <<< ashen preserve
'''
    i = s.rindex('};')
    s = s[:i] + blk + s[i:]
    open(p, 'w').write(s)


def main():
    door = door_metatile()
    widx = withered_walk(door)
    gl = gate_room()
    mapjson(GATE, gl, [obj('LOCALID_PRESERVE_WARDEN', 'OBJ_EVENT_GFX_WOMAN_2', 6, 3,
                           'WitheredWalk_Preserve_EventScript_Warden', 'MOVEMENT_TYPE_FACE_DOWN'),
                       obj('LOCALID_PRESERVE_FAY_VISIT', 'OBJ_EVENT_GFX_OLD_WOMAN', 2, 4,
                           'WitheredWalk_Preserve_EventScript_Fay', 'MOVEMENT_TYPE_FACE_RIGHT')],
            [sign(5, 1, 'WitheredWalk_Preserve_EventScript_Notice')], None, map_type='MAP_TYPE_INDOOR',
            warps=[{'x': 5, 'y': 7, 'elevation': 0, 'dest_map': 'MAP_WITHERED_WALK', 'dest_warp_id': str(widx)},
                   {'x': 6, 'y': 7, 'elevation': 0, 'dest_map': 'MAP_WITHERED_WALK', 'dest_warp_id': str(widx)}],
            music='MUS_ASHEN_BURNT_TOWN', weather='WEATHER_NONE')
    open('data/maps/%s/scripts.inc' % GATE, 'w').write(GATE_SCRIPT + gate_texts())
    g = meadow()
    mapjson('SafariPreserve_Meadow', save_layout('SafariPreserve_Meadow', g),
            [obj('LOCALID_PRESERVE_KEEPER', 'OBJ_EVENT_GFX_MAN_4', 20, 26, 'SafariPreserve_Meadow_EventScript_Keeper',
                 'MOVEMENT_TYPE_FACE_UP'),
             obj('LOCALID_PRESERVE_HAND_MEADOW', 'OBJ_EVENT_GFX_PICNICKER', 23, 15,
                 'SafariPreserve_Meadow_EventScript_Hand', 'MOVEMENT_TYPE_FACE_LEFT')],
            [sign(17, 26, 'SafariPreserve_Meadow_EventScript_Sign')],
            [{'map': 'MAP_SAFARI_PRESERVE_WILDWOOD', 'offset': 0, 'direction': 'up'},
             {'map': 'MAP_SAFARI_PRESERVE_LAKESIDE', 'offset': 0, 'direction': 'right'}])
    ground_scripts('SafariPreserve_Meadow', True)
    g = wildwood()
    mapjson('SafariPreserve_Wildwood', save_layout('SafariPreserve_Wildwood', g),
            [obj('LOCALID_PRESERVE_HAND_WOOD', 'OBJ_EVENT_GFX_BUG_CATCHER', 23, 21,
                 'SafariPreserve_Wildwood_EventScript_Hand', 'MOVEMENT_TYPE_FACE_LEFT')],
            [sign(21, 26, 'SafariPreserve_Wildwood_EventScript_Sign')],
            [{'map': 'MAP_SAFARI_PRESERVE_MEADOW', 'offset': 0, 'direction': 'down'}])
    ground_scripts('SafariPreserve_Wildwood', False)
    g = lakeside()
    mapjson('SafariPreserve_Lakeside', save_layout('SafariPreserve_Lakeside', g),
            [obj('LOCALID_PRESERVE_HAND_LAKE', 'OBJ_EVENT_GFX_FISHERMAN', 8, 16,
                 'SafariPreserve_Lakeside_EventScript_Hand', 'MOVEMENT_TYPE_FACE_RIGHT')],
            [sign(8, 12, 'SafariPreserve_Lakeside_EventScript_Sign')],
            [{'map': 'MAP_SAFARI_PRESERVE_MEADOW', 'offset': 0, 'direction': 'left'}])
    ground_scripts('SafariPreserve_Lakeside', False)
    register([GATE, 'SafariPreserve_Meadow', 'SafariPreserve_Wildwood', 'SafariPreserve_Lakeside'])
    wild()
    safari_data()
    print('door metatile 0x%03X, Withered Walk warp %d' % (door, widx))


if __name__ == '__main__':
    main()
