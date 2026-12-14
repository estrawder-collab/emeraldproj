"""Ashen Requiem postgame finale: THE MERIDIAN, Halcyon's old broadcast mast behind the Museum of Renewal. Run from repo
root. Re-runnable (rewrites the five maps, their layouts and scripts, and its own blocks elsewhere).

The mast carried the city's emergency sirens. At 03:12 they never sounded. From story 39 the Museum's "closed" upstairs
opens (HalcyonSpire_Museum OnLoad puts the stairs back; gen_boards keeps them boarded otherwise) and the curator steps
aside. Each floor holds one of the Elite Four, who each did their part in the silence, in front of the stairs up:
  1F SABLE (police chief: held the siren keys), 2F MOIRA (coroner: signed 412 "fire" certificates),
  3F VERA (designed the one-key safety), 4F VARRICK (cleared the airspace so nobody filmed the stack).
  ROOF: AUREL THANE. BURN: he fled his cell when the Core was lit and hid up his own mast; after the battle RESHIRAM
  rises out of the smoke over the Core. SEAL: MARA brought him up before the inquiry to sound the siren he never
  sounded; he sounds it, and ZEKROM answers in the storm.
Floors are NOT vanilla maps: own layouts built here from the Sky Pillar tile pieces (General + Pacifidlog) with new floor
plans (pits = chasms, boulder lines = rubble walls), ember tint after the BURN, storm tint after the SEAL (fieldmap.c).
"""
import json, re, os, struct, random

def rd(p): return open(p).read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))

# ---------------- flags ----------------
FLAGS = {0x2B4: ('FLAG_ASHEN_BEAT_MERIDIAN_SABLE', 'beat Sable on the Meridian 1F'),
         0x2B5: ('FLAG_ASHEN_BEAT_MERIDIAN_MOIRA', 'beat Moira on the Meridian 2F'),
         0x2B6: ('FLAG_ASHEN_BEAT_MERIDIAN_VERA', 'beat Vera on the Meridian 3F'),
         0x2B7: ('FLAG_ASHEN_BEAT_MERIDIAN_VARRICK', 'beat Varrick on the Meridian 4F'),
         0x2B8: ('FLAG_ASHEN_BEAT_MERIDIAN_AUREL', 'beat Aurel on the Meridian roof'),
         0x2B9: ('FLAG_HIDE_MERIDIAN_RESHIRAM', 'Reshiram on the Meridian roof (BURN, after Aurel, until caught)'),
         0x2BA: ('FLAG_HIDE_MERIDIAN_ZEKROM', 'Zekrom on the Meridian roof (SEAL, after Aurel, until caught)'),
         0x2BB: ('FLAG_ASHEN_RESHIRAM_CAUGHT', 'caught Reshiram on the Meridian'),
         0x4A9: ('FLAG_ASHEN_ZEKROM_CAUGHT', 'caught Zekrom on the Meridian'),
         0x4AA: ('FLAG_HIDE_MERIDIAN_MARA', 'Mara with her father on the Meridian roof (SEAL only)'),
         0x4AB: ('FLAG_ITEM_MERIDIAN_2F', 'Meridian 2F item ball'),
         0x4AC: ('FLAG_ITEM_MERIDIAN_3F', 'Meridian 3F item ball'),
         0x4AD: ('FLAG_ITEM_MERIDIAN_4F', 'Meridian 4F item ball'),
         0x4AE: ('FLAG_ITEM_MERIDIAN_ROOF', 'Meridian roof item ball')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- trainers: the Elite Four and Aurel, raised (recycled vanilla Route 132/133 trainers) ----------------
IV = lambda v: 'IVs: %d HP / %d Atk / %d Def / %d SpA / %d SpD / %d Spe' % ((v,) * 6)
def mon(sp, lv, itm, ability, nature, moves):
    return '%s @ %s\nLevel: %d\nAbility: %s\nNature: %s\n%s\n%s' % (sp, itm, lv, ability, nature, IV(31),
                                                                   ''.join('- %s\n' % m for m in moves))
def block(name, cls, pic, gender, music, mug, mons):
    return ('Name: %s\nClass: %s\nPic: %s\nGender: %s\nMusic: %s\nDouble Battle: No\nAI: Smart Trainer\nMugshot: %s\n\n'
            % (name, cls, pic, gender, music, mug) + '\n'.join(mons))
TRAINERS = [
    ('TRAINER_GILBERT', 'TRAINER_MERIDIAN_SABLE', 'Meridian 1F (Elite SABLE, postgame)',
     block('SABLE', 'Elite Four', 'Elite Four Sidney', 'Male', 'Elite Four', 'Purple', [
         mon('Umbreon', 86, 'Leftovers', 'Inner Focus', 'Bold', ('Foul Play', 'Wish', 'Protect', 'Toxic')),
         mon('Krookodile', 86, 'Choice Scarf', 'Moxie', 'Jolly', ('Earthquake', 'Knock Off', 'Stone Edge', 'Close Combat')),
         mon('Weavile', 86, 'Focus Sash', 'Pressure', 'Jolly', ('Knock Off', 'Ice Shard', 'Triple Axel', 'Low Kick')),
         mon('Grimmsnarl', 87, 'Light Clay', 'Prankster', 'Careful', ('Reflect', 'Light Screen', 'Spirit Break', 'Thunder Wave')),
         mon('Absol', 87, 'Dim Core Shard', 'Super Luck', 'Adamant', ('Sucker Punch', 'Knock Off', 'Swords Dance', 'Play Rough')),
         mon('Hydreigon', 88, 'Life Orb', 'Levitate', 'Timid', ('Draco Meteor', 'Dark Pulse', 'Flash Cannon', 'Fire Blast'))])),
    ('TRAINER_DANA', 'TRAINER_MERIDIAN_MOIRA', 'Meridian 2F (Elite MOIRA, postgame)',
     block('MOIRA', 'Elite Four', 'Elite Four Phoebe', 'Female', 'Elite Four', 'Green', [
         mon('Froslass', 86, 'Focus Sash', 'Cursed Body', 'Timid', ('Spikes', 'Ice Beam', 'Shadow Ball', 'Will-O-Wisp')),
         mon('Gengar', 86, 'Life Orb', 'Cursed Body', 'Timid', ('Shadow Ball', 'Sludge Wave', 'Focus Blast', 'Nasty Plot')),
         mon('Ceruledge', 86, 'Dim Rad Stim', 'Flash Fire', 'Adamant', ('Bitter Blade', 'Poltergeist', 'Close Combat', 'Swords Dance')),
         mon('Dusknoir', 87, 'Leftovers', 'Frisk', 'Impish', ('Poltergeist', 'Earthquake', 'Will-O-Wisp', 'Pain Split')),
         mon('Gholdengo', 87, 'Choice Specs', 'Good as Gold', 'Modest', ('Make It Rain', 'Shadow Ball', 'Focus Blast', 'Trick')),
         mon('Dragapult', 88, 'Choice Band', 'Clear Body', 'Jolly', ('Dragon Darts', 'Phantom Force', 'U-turn', 'Sucker Punch'))])),
    ('TRAINER_RONALD', 'TRAINER_MERIDIAN_VERA', 'Meridian 3F (Elite VERA, postgame)',
     block('VERA', 'Elite Four', 'Elite Four Glacia', 'Female', 'Elite Four', 'Blue', [
         mon('Abomasnow', 86, 'Light Clay', 'Snow Warning', 'Modest', ('Aurora Veil', 'Blizzard', 'Giga Drain', 'Earth Power')),
         mon('Cloyster', 86, 'White Herb', 'Skill Link', 'Jolly', ('Shell Smash', 'Icicle Spear', 'Rock Blast', 'Ice Shard')),
         mon('Lapras', 86, 'Leftovers', 'Water Absorb', 'Modest', ('Freeze-Dry', 'Hydro Pump', 'Thunderbolt', 'Sparkling Aria')),
         mon('Mamoswine', 87, 'Dim Core Shard', 'Thick Fat', 'Adamant', ('Icicle Crash', 'Earthquake', 'Ice Shard', 'Knock Off')),
         mon('Frosmoth', 87, 'Heavy-Duty Boots', 'Ice Scales', 'Timid', ('Quiver Dance', 'Ice Beam', 'Bug Buzz', 'Giga Drain')),
         mon('Baxcalibur', 88, 'Loaded Dice', 'Thermal Exchange', 'Jolly', ('Glaive Rush', 'Icicle Spear', 'Earthquake', 'Dragon Dance'))])),
    ('TRAINER_KIYO', 'TRAINER_MERIDIAN_VARRICK', 'Meridian 4F (Elite VARRICK, postgame)',
     block('VARRICK', 'Elite Four', 'Elite Four Drake', 'Male', 'Elite Four', 'Blue', [
         mon('Haxorus', 86, 'Lum Berry', 'Mold Breaker', 'Jolly', ('Dragon Dance', 'Outrage', 'Earthquake', 'Close Combat')),
         mon('Kommo-o', 86, 'Throat Spray', 'Bulletproof', 'Modest', ('Clangorous Soul', 'Clanging Scales', 'Aura Sphere', 'Flamethrower')),
         mon('Goodra', 86, 'Assault Vest', 'Sap Sipper', 'Modest', ('Draco Meteor', 'Fire Blast', 'Thunderbolt', 'Sludge Bomb')),
         mon('Dragonite', 87, 'Heavy-Duty Boots', 'Multiscale', 'Adamant', ('Dragon Dance', 'Extreme Speed', 'Earthquake', 'Fire Punch')),
         mon('Garchomp', 87, 'Rocky Helmet', 'Rough Skin', 'Jolly', ('Swords Dance', 'Scale Shot', 'Earthquake', 'Stone Edge')),
         mon('Salamence', 88, 'Dim Core Shard', 'Intimidate', 'Adamant', ('Dragon Dance', 'Dual Wingbeat', 'Earthquake', 'Outrage'))])),
    ('TRAINER_PAXTON', 'TRAINER_MERIDIAN_AUREL', 'Meridian roof (AUREL THANE, postgame finale)',
     block('AUREL', 'Champion', 'Steven', 'Male', 'Male', 'Yellow', [
         mon('Genesect', 88, 'Choice Scarf', 'Download', 'Naive', ('U-turn', 'Iron Head', 'Flamethrower', 'Thunderbolt')),
         mon('Kingambit', 88, 'Black Glasses', 'Supreme Overlord', 'Adamant', ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
         mon('Archaludon', 89, 'Leftovers', 'Stamina', 'Modest', ('Flash Cannon', 'Draco Meteor', 'Body Press', 'Thunderbolt')),
         mon('Porygon-Z', 89, 'Choice Specs', 'Adaptability', 'Modest', ('Tri Attack', 'Thunderbolt', 'Ice Beam', 'Shadow Ball')),
         mon('Metagross', 89, 'Dim Rad Stim', 'Clear Body', 'Jolly', ('Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch')),
         mon('Magnezone', 90, 'Molten Core Shard', 'Magnet Pull', 'Modest', ('Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Body Press'))])),
]
tp = rd('src/data/trainers.party')
for const, alias, where, body in TRAINERS:
    i = tp.index('=== %s ===\n' % const)
    j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
    tail = re.search(r'(/\* Ashen Requiem: recycled as \w+ \*/\n)+$', tp[i:j])
    if tail: j -= len(tail.group(0))
    note = '/* Ashen Requiem: recycled as %s */\n' % alias
    pre = tp[:i]
    if pre.endswith(note): pre = pre[:-len(note)]
    tp = pre + note + '=== %s ===\n' % const + body.rstrip('\n') + '\n\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
add = ''.join('#define %-34s %s\n' % (alias, const) for const, alias, _, _ in TRAINERS if alias not in op)
if add: edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', add + '#define TRAINER_FATHER_OSRIC_1 ')
doc = rd('docs/ashen_requiem/trainer_slots.md')
for const, alias, where, _ in TRAINERS:
    if alias not in doc: doc += '| %s | %s | %s |\n' % (const, alias, where)
wr('docs/ashen_requiem/trainer_slots.md', doc)

# ---------------- layouts: new floor plans from Sky Pillar pieces ----------------
WALL_TOP, WALL_FACE = 0x227, 0x22F
FLOOR, SHADE = 0x2BD, 0x2BE
DOOR_TOP, DOOR_FACE = (0x23B, 0x23C, 0x23D), (0x243, None, 0x245)
UP, DOWN = 0x244, 0x24C
ROCKS, SHADE_ROCKS = (0x20F, 0x21F), (0x207, 0x217)
EXIT = (0x222, 0x223)
W, H = 24, 20

def build(pits=(), rocks=(), doors=(), exit_x=None, seed=0):
    """pits: (x, y, w, h) chasms; rocks: (x, y); doors: (x, UP|DOWN) in the top wall. Returns a W*H list of raw blocks."""
    rnd = random.Random(seed)
    pit = [[False] * W for _ in range(H)]
    for x0, y0, w, h in pits:
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                pit[y][x] = True
    P = lambda x, y: 0 <= x < W and 0 <= y < H and pit[y][x]
    a = [0] * (W * H)
    def put(x, y, mt, col, elev): a[y * W + x] = mt | (col << 10) | (elev << 12)
    for y in range(H):
        for x in range(W):
            if y == 0: put(x, y, WALL_TOP, 1, 0)
            elif y == 1: put(x, y, WALL_FACE, 1, 0)
            elif P(x, y):
                l, r = P(x - 1, y), P(x + 1, y)
                if not P(x, y - 1): mt = 0x238 if not l else (0x23A if not r else 0x239)
                elif not P(x, y - 2): mt = 0x240 if not l else (0x242 if not r else 0x241)
                elif not P(x, y + 1): mt = 0x249 if not l else (0x24A if not r else 0x24D)
                else: mt = 0x241
                put(x, y, mt, 1, 0)
            else:
                put(x, y, SHADE if y == 2 else FLOOR, 0, 3)
    for x, y in rocks:
        assert not pit[y][x], (x, y)
        put(x, y, (SHADE_ROCKS if y == 2 else ROCKS)[rnd.randrange(2)], 1, 0)
    for x, kind in doors:
        for i in (-1, 0, 1):
            put(x + i, 0, DOOR_TOP[i + 1], 1, 0)
        put(x - 1, 1, DOOR_FACE[0], 1, 0); put(x + 1, 1, DOOR_FACE[2], 1, 0)
        put(x, 1, kind, 0, 3)
    if exit_x is not None:
        put(exit_x, H - 1, EXIT[0], 0, 3); put(exit_x + 1, H - 1, EXIT[1], 0, 3)
    return a

def hline(y, x0, x1, gaps=()): return [(x, y) for x in range(x0, x1 + 1) if x not in gaps]
def vline(x, y0, y1, gaps=()): return [(x, y) for y in range(y0, y1 + 1) if y not in gaps]

FLOORS = {
    # 1F (Sable): three chasm bands, gaps staggered; the way in is the south arrow at the bottom
    'Meridian_1F': build(
        pits=[(0, 4, 10, 3), (14, 4, 10, 3), (4, 9, 7, 3), (15, 9, 7, 3), (0, 14, 3, 3), (9, 14, 5, 3), (20, 14, 4, 3)],
        rocks=[(2, 3), (8, 3), (18, 3), (1, 8), (12, 8), (20, 8), (0, 12), (23, 12), (10, 13), (3, 17), (20, 17)],
        doors=[(20, UP)], exit_x=11, seed=1),
    # 2F (Moira): a crater ring around a sunken sanctum, opened to the south
    'Meridian_2F': build(
        pits=[(4, 4, 16, 2), (4, 6, 2, 7), (18, 6, 2, 7), (4, 13, 6, 3), (14, 13, 6, 3), (10, 9, 4, 3)],
        rocks=[(1, 3), (22, 3), (8, 7), (15, 7), (0, 15), (23, 15), (2, 17), (21, 17), (7, 11), (16, 11)],
        doors=[(3, DOWN), (20, UP)], seed=2),
    # 3F (Vera): a chasm splits the floor top to bottom; switchbacks down one side, up the other
    'Meridian_3F': build(
        pits=[(10, 2, 4, 14), (14, 5, 7, 3), (17, 10, 7, 3), (3, 5, 7, 3), (0, 10, 7, 3)],
        rocks=[(2, 3), (21, 3), (0, 8), (16, 9), (23, 14), (8, 14), (2, 18), (12, 18), (19, 18), (6, 17)],
        doors=[(20, DOWN), (3, UP)], seed=3),
    # 4F (Varrick): the antenna hall, collapsed into rubble walls
    'Meridian_4F': build(
        pits=[(14, 16, 6, 3), (2, 15, 5, 3)],
        rocks=(vline(12, 2, 15) + hline(6, 0, 11, gaps=(9, 10)) + hline(10, 0, 11, gaps=(1, 2)) + hline(13, 3, 11)
               + hline(5, 13, 23, gaps=(14, 15)) + hline(9, 13, 23, gaps=(21, 22)) + hline(13, 13, 23, gaps=(17,))
               + [(5, 3), (17, 3), (8, 18), (22, 17), (7, 8)]),
        doors=[(3, DOWN), (20, UP)], seed=4),
}

# the roof: sky to the north, the upper deck, a wall with the stairs from 4F and a ramp through it, a lower ledge
RW, RH = 24, 20
def roof():
    rnd = random.Random(5)
    a = [0] * (RW * RH)
    def put(x, y, mt, col, elev): a[y * RW + x] = mt | (col << 10) | (elev << 12)
    for y in range(RH):
        for x in range(RW):
            if y < 3: put(x, y, 0x2C1, 1, 0)
            elif y == 3: put(x, y, 0x2AD if x % 5 == 2 else 0x264, 1, 0)
            elif y <= 12 or 15 <= y <= 17: put(x, y, 0x235 if y == 15 else 0x234, 0, 3)
            elif y == 13: put(x, y, WALL_TOP, 1, 0)
            elif y == 14: put(x, y, WALL_FACE, 1, 0)
            elif y == 18: put(x, y, 0x25B, 1, 0)
            else: put(x, y, 0x2A2, 1, 0)
    # ramp through the wall at x 4-7
    for i, (t, f) in enumerate(((0x26D, 0x26A), (0x29D, 0x29D), (0x29E, 0x29E), (0x26E, 0x26B))):
        put(4 + i, 13, t, 0 if i in (1, 2) else 1, 3 if i in (1, 2) else 0)
        put(4 + i, 14, f, 0 if i in (1, 2) else 1, 3 if i in (1, 2) else 0)
    # stairs down to 4F at x 18
    for i in (-1, 0, 1): put(18 + i, 13, DOOR_TOP[i + 1], 1, 0)
    put(17, 14, 0x243, 1, 0); put(19, 14, 0x245, 1, 0); put(18, 14, DOWN, 0, 3)
    for x, y in [(1, 5), (2, 9), (22, 5), (21, 10), (8, 11), (16, 11), (0, 12), (23, 7), (11, 16), (22, 16), (1, 16)]:
        put(x, y, (0x207, 0x217)[rnd.randrange(2)] if y == 15 else ROCKS[rnd.randrange(2)], 1, 0)
    return a

LJ = json.load(open('data/layouts/layouts.json'))
border = open('data/layouts/SkyPillar_1F/border.bin', 'rb').read()
done = set()
for name, a, w, h in [(n, a, W, H) for n, a in FLOORS.items()] + [('Meridian_Roof', roof(), RW, RH)]:
    d = 'data/layouts/%s' % name
    os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(struct.pack('<%dH' % len(a), *a))
    open(d + '/border.bin', 'wb').write(border)
    lid = 'LAYOUT_' + name.upper()
    LJ['layouts'] = [l for l in LJ['layouts'] if not str(l.get('id', '')).startswith('LAYOUT_MERIDIAN_') or l.get('id') in done]
    done.add(lid)
    LJ['layouts'].append({'id': lid, 'name': name + '_Layout', 'width': w, 'height': h,
                          'primary_tileset': 'gTileset_General', 'secondary_tileset': 'gTileset_Pacifidlog',
                          'border_filepath': d + '/border.bin', 'blockdata_filepath': d + '/map.bin',
                          'layout_version': 'emerald'})
wj('data/layouts/layouts.json', LJ)

# ---------------- maps ----------------
def obj(lid, gfx, x, y, move, script, flag='0', elev=3):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': elev, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}
def item(lid, x, y, itm, flag):
    return {'local_id': lid, 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': 3,
            'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND', 'movement_range_x': 1, 'movement_range_y': 1,
            'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': itm,
            'script': 'Common_EventScript_FindItem', 'flag': flag}
def head(name, layout, mtype='MAP_TYPE_UNDERGROUND', music='MUS_VICTORY_ROAD'):
    return {'id': 'MAP_' + name.upper(), 'name': name,
            'layout': layout, 'music': music, 'region': 'REGION_HOENN', 'region_map_section': 'MAPSEC_THE_MERIDIAN',
            'requires_flash': False, 'weather': 'WEATHER_NONE', 'map_type': mtype, 'allow_cycling': False,
            'allow_escaping': mtype != 'MAP_TYPE_ROUTE', 'allow_running': True, 'show_map_name': True,
            'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': None, 'coord_events': [], 'bg_events': []}
def warp(x, y, dest, wid): return {'x': x, 'y': y, 'elevation': 0, 'dest_map': dest, 'dest_warp_id': str(wid)}

museum_warp = 2   # HalcyonSpire_Museum: 0/1 = front door, 2 = the stairs (added below)
maps = {}
h = head('Meridian_1F', 'LAYOUT_MERIDIAN_1F')
h['object_events'] = [obj('LOCALID_MERIDIAN_SABLE', 'OBJ_EVENT_GFX_SIDNEY', 20, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Meridian_1F_EventScript_Sable'),
                      obj('LOCALID_MERIDIAN_MEDIC', 'OBJ_EVENT_GFX_NURSE', 14, 18, 'MOVEMENT_TYPE_FACE_LEFT', 'Meridian_1F_EventScript_Medic')]
h['warp_events'] = [warp(11, 19, 'MAP_HALCYON_SPIRE_MUSEUM', museum_warp), warp(12, 19, 'MAP_HALCYON_SPIRE_MUSEUM', museum_warp),
                    warp(20, 1, 'MAP_MERIDIAN_2F', 0)]
maps['Meridian_1F'] = h
h = head('Meridian_2F', 'LAYOUT_MERIDIAN_2F')
h['object_events'] = [obj('LOCALID_MERIDIAN_MOIRA', 'OBJ_EVENT_GFX_PHOEBE', 20, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Meridian_2F_EventScript_Moira'),
                      item('LOCALID_MERIDIAN_ITEM_2F', 12, 7, 'ITEM_MOLTEN_ASH_CANDY', 'FLAG_ITEM_MERIDIAN_2F')]
h['warp_events'] = [warp(3, 1, 'MAP_MERIDIAN_1F', 2), warp(20, 1, 'MAP_MERIDIAN_3F', 0)]
maps['Meridian_2F'] = h
h = head('Meridian_3F', 'LAYOUT_MERIDIAN_3F')
h['object_events'] = [obj('LOCALID_MERIDIAN_VERA', 'OBJ_EVENT_GFX_GLACIA', 3, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Meridian_3F_EventScript_Vera'),
                      item('LOCALID_MERIDIAN_ITEM_3F', 11, 18, 'ITEM_ABILITY_CAPSULE', 'FLAG_ITEM_MERIDIAN_3F')]
h['warp_events'] = [warp(20, 1, 'MAP_MERIDIAN_2F', 1), warp(3, 1, 'MAP_MERIDIAN_4F', 0)]
maps['Meridian_3F'] = h
h = head('Meridian_4F', 'LAYOUT_MERIDIAN_4F')
h['object_events'] = [obj('LOCALID_MERIDIAN_VARRICK', 'OBJ_EVENT_GFX_DRAKE', 20, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Meridian_4F_EventScript_Varrick'),
                      item('LOCALID_MERIDIAN_ITEM_4F', 0, 11, 'ITEM_PP_MAX', 'FLAG_ITEM_MERIDIAN_4F')]
h['warp_events'] = [warp(3, 1, 'MAP_MERIDIAN_3F', 1), warp(20, 1, 'MAP_MERIDIAN_ROOF', 0)]
maps['Meridian_4F'] = h
h = head('Meridian_Roof', 'LAYOUT_MERIDIAN_ROOF', 'MAP_TYPE_ROUTE', 'MUS_VICTORY_ROAD')
h['object_events'] = [obj('LOCALID_MERIDIAN_AUREL', 'OBJ_EVENT_GFX_STEVEN', 12, 6, 'MOVEMENT_TYPE_FACE_DOWN', 'Meridian_Roof_EventScript_Aurel'),
                      obj('LOCALID_MERIDIAN_MARA', 'OBJ_EVENT_GFX_ANABEL', 10, 6, 'MOVEMENT_TYPE_FACE_RIGHT', 'Meridian_Roof_EventScript_Mara',
                          'FLAG_HIDE_MERIDIAN_MARA'),
                      obj('LOCALID_MERIDIAN_RESHIRAM', 'OBJ_EVENT_GFX_SPECIES(RESHIRAM)', 12, 9, 'MOVEMENT_TYPE_FACE_DOWN',
                          'Meridian_Roof_EventScript_Reshiram', 'FLAG_HIDE_MERIDIAN_RESHIRAM'),
                      obj('LOCALID_MERIDIAN_ZEKROM', 'OBJ_EVENT_GFX_SPECIES(ZEKROM)', 12, 9, 'MOVEMENT_TYPE_FACE_DOWN',
                          'Meridian_Roof_EventScript_Zekrom', 'FLAG_HIDE_MERIDIAN_ZEKROM'),
                      item('LOCALID_MERIDIAN_ITEM_ROOF', 22, 17, 'ITEM_MASTER_BALL', 'FLAG_ITEM_MERIDIAN_ROOF')]
h['warp_events'] = [warp(18, 14, 'MAP_MERIDIAN_4F', 1)]
maps['Meridian_Roof'] = h
for m, h in maps.items():
    wj('data/maps/%s/map.json' % m, h)

# museum: the stairs warp (the OnLoad script puts the stair tile back from story 39)
p = 'data/maps/HalcyonSpire_Museum/map.json'; d = json.load(open(p))
d['warp_events'] = [w for w in d['warp_events'] if w['dest_map'] != 'MAP_MERIDIAN_1F'] + [warp(16, 1, 'MAP_MERIDIAN_1F', 0)]
assert len(d['warp_events']) - 1 == museum_warp
wj(p, d)

mg = json.load(open('data/maps/map_groups.json'))
for m in maps:
    if m not in mg['gMapGroup_AshenRequiem']: mg['gMapGroup_AshenRequiem'].append(m)
wj('data/maps/map_groups.json', mg)
anchor = '\t.include "data/maps/Relay_Inside/scripts.inc"\n'
for m in maps:
    inc = '\t.include "data/maps/%s/scripts.inc"\n' % m
    if inc not in rd('data/event_scripts.s'):
        edit('data/event_scripts.s', anchor, anchor + inc)
    anchor = inc
rs = json.load(open('src/data/region_map/region_map_sections.json'))
if 'MAPSEC_THE_MERIDIAN' not in {x['id'] for x in rs['map_sections']}:
    rs['map_sections'].append({'id': 'MAPSEC_THE_MERIDIAN', 'name': 'THE MERIDIAN'})
wj('src/data/region_map/region_map_sections.json', rs)

p = 'tools/ashen/gen_boards.py'
s = rd(p)
if 'LILYCOVE_MUSEUM_1F' not in s:
    edit(p, "    warped.get('LAYOUT_LILYCOVE_CITY', set()).discard((12, 32))",
         "    warped.get('LAYOUT_LILYCOVE_CITY_LILYCOVE_MUSEUM_1F', set()).discard((16, 1))   # the Meridian stairs, opened at story 39\n"
         "    warped.get('LAYOUT_LILYCOVE_CITY', set()).discard((12, 32))")

# ---------------- scripts ----------------
TW = 33
def text(label, paras, blue=False):
    out = []
    for para in paras:
        words, lines, cur = para.split(), [], ''
        for w in words:
            if cur and len(cur) + 1 + len(w.replace('{PLAYER}', 'XXXXXXX')) > TW:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        out.append(lines)
    rows = []
    for pi, lines in enumerate(out):
        for li, l in enumerate(lines):
            last_para = pi == len(out) - 1
            if li == len(lines) - 1: end = '$' if last_para else '\\p'
            else: end = '\\n' if li == 0 else '\\l'
            pre = '{COLOR BLUE}{SHADOW LIGHT_BLUE}' if blue and pi == 0 and li == 0 else ''
            rows.append('\t.string "%s%s%s"\n' % (pre, l.replace('"', '\\"'), end))
    return '%s:\n%s\n' % (label, ''.join(rows))

ELITES = [  # map, name, localid suffix, flag, trainer, door x, step-aside direction, lines
    ('Meridian_1F', 'Sable', 'SABLE', 'FLAG_ASHEN_BEAT_MERIDIAN_SABLE', 'TRAINER_MERIDIAN_SABLE', 20, 'right', {
        'burn': ["SABLE: The city's police chief, guarding a fugitive's stairs. Funny, isn't it?",
                 "The siren keys were on my belt that night. AUREL called at 03:14 and said: hold. I held.",
                 "He's on the roof. If you want him, you go through what's left of the law."],
        'seal': ["SABLE: The inquiry wants my statement on the sirens. I'm giving it here first.",
                 "The siren keys were on my belt that night. AUREL called at 03:14 and said: hold. I held.",
                 "Show me the one who made all this happen is worth confessing to."],
        'win': "SABLE: ...Go on up. The keys are in the lock now. They should have been then.",
        'after': ["SABLE: Every night since, I hear the sirens I didn't sound. You want to go again?"]}),
    ('Meridian_2F', 'Moira', 'MOIRA', 'FLAG_ASHEN_BEAT_MERIDIAN_MOIRA', 'TRAINER_MERIDIAN_MOIRA', 20, 'right', {
        'burn': ["MOIRA: I signed four hundred and twelve certificates. Cause of death: fire.",
                 "It wasn't fire. It was the CORE, and a man who kept it running. Now the whole city is the pyre.",
                 "The dead don't care which ending you chose. Let's see if you can live with it."],
        'seal': ["MOIRA: I signed four hundred and twelve certificates. Cause of death: fire.",
                 "The inquiry is reading every one of them again, with the right word this time.",
                 "Before I go and say it out loud, let me see who I'm saying it for."],
        'win': "MOIRA: Four hundred and twelve. Say the number when you get to the top.",
        'after': ["MOIRA: I still count them, every night. Shall we count again?"]}),
    ('Meridian_3F', 'Vera', 'VERA', 'FLAG_ASHEN_BEAT_MERIDIAN_VERA', 'TRAINER_MERIDIAN_VERA', 3, 'left', {
        'burn': ["VERA: I designed the one-key safety. One key, one man. I wrote that it was a risk.",
                 "Then I built it anyway, because the contract said so. And now there's nothing left to make safe.",
                 "Cold comfort, all of it. Come and feel how cold."],
        'seal': ["VERA: I designed the one-key safety. One key, one man. I wrote that it was a risk.",
                 "The seal over the CORE has seven keys now. I insisted. Seven people have to agree to open it.",
                 "Prove to me one person can still be trusted with something."],
        'win': "VERA: ...Good. Never let anyone hold all the keys. Not even you.",
        'after': ["VERA: I check the seal's design every morning. Want me to check yours again?"]}),
    ('Meridian_4F', 'Varrick', 'VARRICK', 'FLAG_ASHEN_BEAT_MERIDIAN_VARRICK', 'TRAINER_MERIDIAN_VARRICK', 20, 'right', {
        'burn': ["VARRICK: I cleared the airspace that night. No news crews, no rescue flights. Halcyon's orders.",
                 "Nobody filmed the stack. Nobody saw it until morning. Now the smoke is all anybody sees.",
                 "Dragons are made to fly into fire. Show me you are too."],
        'seal': ["VARRICK: I cleared the airspace that night. No news crews, no rescue flights. Halcyon's orders.",
                 "The LANTERN PRESS flies its own drone over the seal now. Every day. I gave them my flight codes.",
                 "One last flight with the old crew. Ready?"],
        'win': "VARRICK: Hah! The sky's yours. The roof's above. He's waiting.",
        'after': ["VARRICK: The skies are open now. Want another run through them?"]}),
]

def elite_script(m, name, LID, flag, tr, dx, side, L):
    lab = '%s_EventScript_%s' % (m, name)
    aside_x = dx + (1 if side == 'right' else -1)
    face = 'MOVEMENT_TYPE_FACE_LEFT' if side == 'right' else 'MOVEMENT_TYPE_FACE_RIGHT'
    walk = 'walk_right' if side == 'right' else 'walk_left'
    turn = 'face_left' if side == 'right' else 'face_right'
    s = '''%(m)s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(m)s_OnTransition
	.byte 0

%(m)s_OnTransition:
	goto_if_unset %(flag)s, %(m)s_OnTransitionEnd
	setobjectxyperm LOCALID_MERIDIAN_%(LID)s, %(ax)d, 2
	setobjectmovementtype LOCALID_MERIDIAN_%(LID)s, %(face)s
%(m)s_OnTransitionEnd:
	end

%(lab)s::
	lock
	faceplayer
	goto_if_set %(flag)s, %(lab)sAgain
	goto_if_set FLAG_REQUIEM_SEAL, %(lab)sSeal
	msgbox %(m)s_Text_%(name)sBurn, MSGBOX_DEFAULT
	goto %(lab)sBattle
%(lab)sSeal:
	msgbox %(m)s_Text_%(name)sSeal, MSGBOX_DEFAULT
%(lab)sBattle:
	trainerbattle_no_intro %(tr)s, %(m)s_Text_%(name)sWin
	setflag %(flag)s
	msgbox %(m)s_Text_%(name)sWin, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_%(LID)s, %(m)s_Movement_StepAside
	waitmovement 0
	setobjectxyperm LOCALID_MERIDIAN_%(LID)s, %(ax)d, 2
	setobjectmovementtype LOCALID_MERIDIAN_%(LID)s, %(face)s
	release
	end

%(lab)sAgain:
	msgbox %(m)s_Text_%(name)sAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(lab)sNo
	cleartrainerflag %(tr)s
	trainerbattle_no_intro %(tr)s, %(m)s_Text_%(name)sWin
	msgbox %(m)s_Text_%(name)sWin, MSGBOX_DEFAULT
	release
	end

%(lab)sNo:
	release
	end

%(m)s_Movement_StepAside:
	%(walk)s
	%(turn)s
	step_end

''' % dict(m=m, name=name, LID=LID, flag=flag, tr=tr, lab=lab, ax=aside_x, face=face, walk=walk, turn=turn)
    s += text('%s_Text_%sBurn' % (m, name), L['burn'])
    s += text('%s_Text_%sSeal' % (m, name), L['seal'])
    s += text('%s_Text_%sWin' % (m, name), [L['win']])
    s += text('%s_Text_%sAgain' % (m, name), L['after'])
    return s

HDR = '@ Ashen Requiem postgame: THE MERIDIAN. Written by tools/ashen/gen_postgame_meridian.py (re-running rewrites it).\n\n'
for e in ELITES:
    s = HDR + elite_script(*e)
    if e[0] == 'Meridian_1F':
        s += '''Meridian_1F_EventScript_Medic::
	lock
	faceplayer
	msgbox Meridian_1F_Text_Medic, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox Meridian_1F_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

'''
        s += text('Meridian_1F_Text_Medic', ["LANTERN PRESS medic. We're broadcasting every confession from this mast tonight.",
                                             "Let me patch your team up before you climb."])
        s += text('Meridian_1F_Text_MedicDone', ["There. Four of them on the stairs, and HIM on the roof. Come back down any time."])
    wr('data/maps/%s/scripts.inc' % e[0], s)

roof = HDR + '''Meridian_Roof_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_Roof_OnTransition
	.byte 0

Meridian_Roof_OnTransition:
	setflag FLAG_HIDE_MERIDIAN_MARA
	setflag FLAG_HIDE_MERIDIAN_RESHIRAM
	setflag FLAG_HIDE_MERIDIAN_ZEKROM
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_SetupSeal
	setweather WEATHER_VOLCANIC_ASH
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_SetupEnd
	goto_if_set FLAG_ASHEN_RESHIRAM_CAUGHT, Meridian_Roof_EventScript_SetupEnd
	clearflag FLAG_HIDE_MERIDIAN_RESHIRAM
	end

Meridian_Roof_EventScript_SetupSeal::
	setweather WEATHER_RAIN
	clearflag FLAG_HIDE_MERIDIAN_MARA
	goto_if_unset FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_SetupEnd
	goto_if_set FLAG_ASHEN_ZEKROM_CAUGHT, Meridian_Roof_EventScript_SetupEnd
	clearflag FLAG_HIDE_MERIDIAN_ZEKROM
Meridian_Roof_EventScript_SetupEnd::
	end

Meridian_Roof_EventScript_Aurel::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_AurelAgain
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_AurelSeal
	msgbox Meridian_Roof_Text_AurelBurn, MSGBOX_DEFAULT
	goto Meridian_Roof_EventScript_AurelBattle
Meridian_Roof_EventScript_AurelSeal::
	msgbox Meridian_Roof_Text_AurelSeal, MSGBOX_DEFAULT
Meridian_Roof_EventScript_AurelBattle::
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, Meridian_Roof_Text_AurelWin
	setflag FLAG_ASHEN_BEAT_MERIDIAN_AUREL
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_EndSeal
	msgbox Meridian_Roof_Text_AurelAfterBurn, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAME_WHEEL
	delay 40
	msgbox Meridian_Roof_Text_SmokeRises, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_MERIDIAN_RESHIRAM
	addobject LOCALID_MERIDIAN_RESHIRAM
	playmoncry SPECIES_RESHIRAM, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Meridian_Roof_Text_ReshiramAppears, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_EndSeal::
	msgbox Meridian_Roof_Text_AurelAfterSeal, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MERIDIAN_AUREL, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Meridian_Roof_Text_Siren, MSGBOX_DEFAULT
	closemessage
	playse SE_THUNDER
	delay 30
	playse SE_THUNDER2
	delay 20
	clearflag FLAG_HIDE_MERIDIAN_ZEKROM
	addobject LOCALID_MERIDIAN_ZEKROM
	playmoncry SPECIES_ZEKROM, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Meridian_Roof_Text_ZekromAppears, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_AurelAgain::
	goto_if_set FLAG_REQUIEM_SEAL, Meridian_Roof_EventScript_AurelAgainSeal
	msgbox Meridian_Roof_Text_AurelAgainBurn, MSGBOX_YESNO
	goto Meridian_Roof_EventScript_AurelRematch
Meridian_Roof_EventScript_AurelAgainSeal::
	msgbox Meridian_Roof_Text_AurelAgainSeal, MSGBOX_YESNO
Meridian_Roof_EventScript_AurelRematch::
	goto_if_eq VAR_RESULT, NO, Meridian_Roof_EventScript_AurelNo
	cleartrainerflag TRAINER_MERIDIAN_AUREL
	trainerbattle_no_intro TRAINER_MERIDIAN_AUREL, Meridian_Roof_Text_AurelWin
	release
	end

Meridian_Roof_EventScript_AurelNo::
	release
	end

Meridian_Roof_EventScript_Mara::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_BEAT_MERIDIAN_AUREL, Meridian_Roof_EventScript_MaraAfter
	msgbox Meridian_Roof_Text_Mara, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_MaraAfter::
	msgbox Meridian_Roof_Text_MaraAfter, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_Reshiram::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_RESHIRAM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_RESHIRAM, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Meridian_Roof_EventScript_ReshiramCaught
	msgbox Meridian_Roof_Text_LegendStays, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_ReshiramCaught::
	setflag FLAG_ASHEN_RESHIRAM_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

Meridian_Roof_EventScript_Zekrom::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZEKROM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_ZEKROM, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Meridian_Roof_EventScript_ZekromCaught
	msgbox Meridian_Roof_Text_LegendStays, MSGBOX_DEFAULT
	release
	end

Meridian_Roof_EventScript_ZekromCaught::
	setflag FLAG_ASHEN_ZEKROM_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

'''
T = [
    text('Meridian_Roof_Text_AurelBurn', [
        "AUREL: So the ash finally climbed this high. And it brought you with it.",
        "When the COVENANT lit the CORE, my guards ran. I walked out of my cell and came here. My mast. My city.",
        "Look at it. You did that. Every light I built, you let them burn.",
        "I signed one order at 03:12. You signed one at the CORE. Let's see whose holds."]),
    text('Meridian_Roof_Text_AurelSeal', [
        "AUREL: The engineer's child. MARA said you'd come. She says a lot of things to me now.",
        "The inquiry starts at noon. Before it does, I'm going to sound the siren I didn't sound eight years ago.",
        "But I built HALCYON on one rule: nobody gets anything they haven't beaten me for.",
        "Not even forgiveness. Come on, then."]),
    text('Meridian_Roof_Text_AurelWin', ["AUREL: ...That's the second time. You'd think I'd learn."]),
    text('Meridian_Roof_Text_AurelAfterBurn', [
        "AUREL: Fine. Then watch it with me. Every street I named. Every name on the wall downstairs.",
        "...Do you smell that? That isn't the city. Something's moving in the smoke over the CORE."]),
    text('Meridian_Roof_Text_SmokeRises', ["The smoke over the CORE parts. Something white and burning rises through it and lands on the mast."], blue=True),
    text('Meridian_Roof_Text_ReshiramAppears', ["RESHIRAM, the dragon of truth, folds its wings over the ash and waits."], blue=True),
    text('Meridian_Roof_Text_AurelAfterSeal', [
        "AUREL: ...Right. No more excuses, then. It's 03:12. It's always 03:12 up here.",
        "MARA. Hand me the key."]),
    text('Meridian_Roof_Text_Siren', ["AUREL turns the old siren key. For the first time in eight years, the MERIDIAN's sirens wail over CINDERHALL.",
                                      "Thunder answers from the clouds over the seal."], blue=True),
    text('Meridian_Roof_Text_ZekromAppears', ["ZEKROM, the dragon of ideals, comes down out of the storm and stands on the mast."], blue=True),
    text('Meridian_Roof_Text_AurelAgainBurn', ["AUREL: Still here. Still a prisoner of the view. Go another round?"]),
    text('Meridian_Roof_Text_AurelAgainSeal', ["AUREL: The inquiry can wait an hour. One more battle?"]),
    text('Meridian_Roof_Text_Mara', [
        "MARA: Let him say his piece. Then you can do whatever it is you came to do.",
        "He'll testify at noon. I'm making sure he gets there."]),
    text('Meridian_Roof_Text_MaraAfter', [
        "MARA: Four hundred and twelve. He said every name on the way up. Took most of the night.",
        "Thank you, {PLAYER}. For not letting either of us look away."]),
    text('Meridian_Roof_Text_LegendStays', ["It shakes off the battle and settles on the mast again."], blue=True),
]
wr('data/maps/Meridian_Roof/scripts.inc', roof + ''.join(T))

# ---------------- wild: none (the mast is empty). Museum hooks are hand-written in HalcyonSpire_Museum/scripts.inc ----
print('ok; layouts', ', '.join(list(FLOORS) + ['Meridian_Roof']))
