"""Ashen Requiem postgame: Wren runs the Brineworks gym (story 39, after the Requiem choice). Run once from repo root.

Brineworks_Gym: the twins step aside (FLAG_HIDE_BRINE_GYM_TWINS), Wren stands at the leader spot (FLAG_HIDE_BRINE_GYM_WREN);
both flags are set/cleared from VAR_ASHEN_STORY in the gym's ON_TRANSITION, so no new-game flag edits are needed.
Wren = recycled TRAINER_MAY_LILYCOVE_MUDKIP (TRAINER_WREN_1), lv 80-84 scrapheap team, Grafaiai ace; rematch any time.
Brineworks street: the twins at the Purification Tower door and Corin at the pipes (FLAG_HIDE_BRINE_POSTGAME), with
Burn / Seal lines; the street Wren goes (FLAG_HIDE_BRINE_WREN).
Scripts are hand-written in data/maps/Brineworks{,_Gym}/scripts.inc.
"""
import json, re, os

def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)
def wj(p, d): wr(p, json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def edit(p, a, b):
    s = rd(p); assert s.count(a) == 1, (p, a[:70], s.count(a)); wr(p, s.replace(a, b))
def obj(lid, gfx, x, y, move, script, flag='0'):
    return {'local_id': lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 3, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag}

FLAGS = {0x277: ('FLAG_HIDE_BRINE_GYM_TWINS', 'twins in the Brineworks gym (gone in the postgame; set on transition)'),
         0x278: ('FLAG_HIDE_BRINE_GYM_WREN', 'Wren as Brineworks gym leader (postgame only; set on transition)'),
         0x279: ('FLAG_HIDE_BRINE_POSTGAME', 'postgame twins at the Purification Tower + Corin at the pipes (set on transition)'),
         0x27A: ('FLAG_DEFEATED_WREN_GYM', 'beat Wren in the Brineworks gym once (prize given; rematches after)')}
s = rd('include/constants/flags.h')
for k, (name, why) in FLAGS.items():
    if name in s: continue
    s, n = re.subn(r'#define FLAG_UNUSED_0x%03X(\s+)0x%03X(\s*)// Unused Flag' % (k, k),
                   '#define %s 0x%03X // Ashen Requiem: %s' % (name, k, why), s)
    assert n == 1, hex(k)
wr('include/constants/flags.h', s)

# ---------------- gym ----------------
p = 'data/maps/Brineworks_Gym/map.json'; d = json.load(open(p))
for o in d['object_events']:
    if o['local_id'] in ('LOCALID_BRINE_GYM_JUNO', 'LOCALID_BRINE_GYM_TAL'): o['flag'] = 'FLAG_HIDE_BRINE_GYM_TWINS'
d['object_events'] = [o for o in d['object_events'] if o['local_id'] != 'LOCALID_BRINE_GYM_WREN'] + \
    [obj('LOCALID_BRINE_GYM_WREN', 'OBJ_EVENT_GFX_BOY_2', 5, 2, 'MOVEMENT_TYPE_FACE_DOWN', 'Brineworks_Gym_EventScript_Wren',
         'FLAG_HIDE_BRINE_GYM_WREN')]
wj(p, d)

# ---------------- street ----------------
p = 'data/maps/Brineworks/map.json'; d = json.load(open(p))
NEWS = ('LOCALID_BRINE_POST_JUNO', 'LOCALID_BRINE_POST_TAL', 'LOCALID_BRINE_POST_CORIN')
d['object_events'] = [o for o in d['object_events'] if o['local_id'] not in NEWS] + [
    obj('LOCALID_BRINE_POST_JUNO', 'OBJ_EVENT_GFX_LIZA', 10, 16, 'MOVEMENT_TYPE_FACE_DOWN', 'Brineworks_EventScript_PostTwins', 'FLAG_HIDE_BRINE_POSTGAME'),
    obj('LOCALID_BRINE_POST_TAL', 'OBJ_EVENT_GFX_TATE', 13, 16, 'MOVEMENT_TYPE_FACE_DOWN', 'Brineworks_EventScript_PostTwins', 'FLAG_HIDE_BRINE_POSTGAME'),
    obj('LOCALID_BRINE_POST_CORIN', 'OBJ_EVENT_GFX_YOUNGSTER', 9, 19, 'MOVEMENT_TYPE_FACE_UP', 'Brineworks_EventScript_PostCorin', 'FLAG_HIDE_BRINE_POSTGAME')]
wj(p, d)

# ---------------- Wren's team (recycled trainer slot) ----------------
# Wren scavenges radioactive items: Molten Core Shard, Glowing Rad Stim, and a Molten Rad Tonic on Garbodor (Poison type,
# so it gets the heal without the poisoning)
IV = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
def mon(sp, lv, item, ability, nature, moves, evs=None):
    lines = ['%s @ %s' % (sp, item), 'Level: %d' % lv, 'Ability: ' + ability, 'Nature: ' + nature, IV]
    if evs: lines.append('EVs: ' + evs)
    return '\n'.join(lines + ['- ' + m for m in moves]) + '\n'
CONST, ALIAS = 'TRAINER_MAY_LILYCOVE_MUDKIP', 'TRAINER_WREN_1'
block = '\n'.join(['=== %s ===' % CONST, 'Name: WREN', 'Class: Leader', 'Pic: School Kid M', 'Gender: Male', 'Music: Intense',
                   'Double Battle: No', 'AI: Smart Trainer', '']) + '\n' + '\n'.join([
    mon('Klefki', 80, 'Light Clay', 'Prankster', 'Bold', ('Reflect', 'Light Screen', 'Foul Play', 'Thunder Wave'), '252 HP / 252 Def / 6 SpD'),
    mon('Sableye', 80, 'Leftovers', 'Prankster', 'Careful', ('Knock Off', 'Will-O-Wisp', 'Recover', 'Foul Play'), '252 HP / 252 SpD / 6 Def'),
    mon('Garbodor', 81, 'Molten Rad Tonic', 'Aftermath', 'Adamant', ('Gunk Shot', 'Drain Punch', 'Toxic Spikes', 'Explosion'), '252 HP / 252 Atk / 6 Def'),
    mon('Rotom-Wash', 81, 'Glowing Rad Stim', 'Levitate', 'Modest', ('Hydro Pump', 'Volt Switch', 'Will-O-Wisp', 'Thunderbolt'), '252 SpA / 252 Spe / 6 HP'),
    mon('Obstagoon', 82, 'Flame Orb', 'Guts', 'Adamant', ('Facade', 'Knock Off', 'Close Combat', 'Obstruct'), '252 Atk / 252 Spe / 6 HP'),
    mon('Grafaiai', 84, 'Molten Core Shard', 'Poison Touch', 'Jolly', ('Gunk Shot', 'Knock Off', 'U-turn', 'Super Fang'), '252 Atk / 252 Spe / 6 HP'),
])
tp = rd('src/data/trainers.party')
i = tp.index('=== %s ===\n' % CONST)
j = tp.find('\n=== ', i + 1); j = len(tp) if j == -1 else j + 1
note = '/* Ashen Requiem: recycled as %s */\n' % ALIAS
tp = tp[:i] + ('' if note in tp else note) + block + '\n' + tp[j:]
wr('src/data/trainers.party', tp)
op = rd('include/constants/opponents.h')
if ALIAS not in op:
    edit('include/constants/opponents.h', '#define TRAINER_FATHER_OSRIC_1 ', '#define %-34s %s\n#define TRAINER_FATHER_OSRIC_1 ' % (ALIAS, CONST))
doc = rd('docs/ashen_requiem/trainer_slots.md')
if ALIAS not in doc: doc += '| %s | %s | Brineworks gym leader (postgame, rematchable) |\n' % (CONST, ALIAS)
wr('docs/ashen_requiem/trainer_slots.md', doc)
print('ok')
