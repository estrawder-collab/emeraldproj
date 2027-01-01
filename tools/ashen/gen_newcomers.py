#!/usr/bin/env python3
"""Ashen Requiem: HAWSER, the old mooring man of SALTGATE DOCKS, who logs the NEW creatures (re-runnable).

Since the ASHFALL (the townsfolk's word; Halcyon says the INCIDENT, the Covenant the KINDLING) kinds of POKeMON that were
in no book have been turning up in CINDERHALL: the Cinderhall originals of docs/ashen_requiem/cinderhall_species.md.
HAWSER stands on the quay by the first tall grass a new game walks past (39,44: above the bollard at 39,45, beside the
grass where BOLLERMIT lives) and talks about them:
  - the first talk: who he is and what the new ones are (VAR_ASHEN_TOGGLES bit 2 = met him, so the introduction is
    never skipped and never repeated);
  - then, and on every later talk: how many kinds you have CAUGHT, and a rumour about the first kind you have not caught
    whose home the story has opened (he describes the creature and says where; no species names, so a rename changes
    nothing here);
  - every open kind caught: "that's every one the boats have brought word of"; all of them: the last page of his book
    and, once, his thanks: the OVAL CHARM (VAR_ASHEN_TOGGLES bit 3 = given). A kind counts as caught when its first
    form OR the form it grows into is in the POKeDEX (an evolved form is not a kind of its own);
  - after the Requiem one more line for the BURN or the SEAL.
What is caught is read from the POKeDEX (getcaughtmon) and what is open from VAR_ASHEN_STORY, so nothing can get out of
step; the one saved bit is a spare bit of a var that is in every save already (no save layout change).

ADDING A SPECIES: give it a row in KINDS (story value from which its home can be reached, the rumour) and re-run; the
script refuses to run while a Cinderhall original of include/constants/species.h has no row. An EVOLVED form
(`evolves_from=` in its tools/ashen/species/<name>/species.py) needs no row: it belongs to its first form's kind.
The kinds are also written to src/data/ashen_newcomers.h for src/ashen_newcomers.c (the FIELD JOURNAL's count, the medal).
Run it after gen_saltgate.py / gen_halls.py (they rewrite SALTGATE's people); then tools/ashen/check_text.py.
The script sits between `@ >>> newcomers` / `@ <<< newcomers` in data/maps/SaltgateDocks/scripts.inc.
"""
import json, re, sys
sys.path.insert(0, 'tools/ashen')
import check_reach as cr
import gen_letters as gl

def text(label, paras):
    """gen_letters' wrapper (33 characters a line), with {STR_VAR_1} measured as the two digits it prints"""
    return gl.text(label, [q.replace('{STR_VAR_1}', '@@') for q in paras]).replace('@@', '{STR_VAR_1}')


HOME, CELL, LID, GFX = 'SaltgateDocks', (39, 44), 'LOCALID_DOCKS_HAWSER', 'OBJ_EVENT_GFX_EXPERT_M'
S, T = HOME + '_EventScript_Hawser', HOME + '_Text_Hawser'
NONE = 255

# species, VAR_ASHEN_STORY from which its home can be reached, the rumour (paragraphs; described, never named)
KINDS = [
    ('BOLLERMIT', 0, ['HAWSER: Start right here. The bollard crabs keep to that long grass by the quay.',
                      'They\'ll come at you, slow and cross. Mind the claw.']),
    ('SHUTTABBY', 0, ['HAWSER: A kitten\'s taken up with the quay as well. Its eyes click like a camera when it stares.',
                      'Grows into one of them HALCYON lens cats, I\'m told. For now it only potters about.']),
    ('VOLEMBER', 4, ['HAWSER: North of the gate, a vole black with soot nests under the OLD RAIL BRIDGE.',
                     'Keeps a coal alive on its tail. Comes right up to anything warm.']),
    ('RIVETPUP', 4, ['HAWSER: The OLD RAIL BRIDGE has a pup that chews the rivets off the rails. Scarcer than the vole.',
                     'Iron plates growing on its back. Walk the line and it trots right up to you.']),
    ('STRAWISP', 7, ['HAWSER: A WITHERED WALK farmer swore to me the last straw of his harvest got up and walked off.',
                     'A fox of chaff, tail still smouldering. It watches you from the stubble.']),
    ('TOPIARCHIN', 7, ['HAWSER: WITHERED WALK hides a scarcer one. A hedgehog under a square of burnt hedge.',
                       'Green shoots on top already. It trundles off the moment you come close.']),
    ('VITRELK', 11, ['HAWSER: The GLASSFIELDS ring in an ash storm. Stags, they say, with antlers of glass.',
                     'They bolt if you come close. Tread soft.']),
    ('SLAGAPACE', 11, ['HAWSER: The GLASSFIELDS hide a scarcer thing too. A tortoise under a crust of KILN slag.',
                       'The cracks in its shell still glow. It plods on, whoever is about. Hands off the shell.']),
    ('STOKROAK', 13, ['HAWSER: The KILN\'s furnace crews kept a toad by every hearth. Belly like a bellows.',
                      'Some still sit in the FURNACE TUNNELS, minding the fires. They won\'t even look at you.']),
    ('PAPYRE', 15, ['HAWSER: On the OLD HIGHWAY there\'s a moth with wings like newsprint and a belly that glows.',
                    'It drifts toward any light. LANTERNROW\'s night shift reads by its glow.']),
    ('TREADILLO', 15, ['HAWSER: A truck shed a tyre on the OLD HIGHWAY once. It grew ears. Scarcer than the moth.',
                       'It rolls off the moment you come near. Watch for its tail lamp.']),
    ('BEACONCH', 20, ['HAWSER: Bargemen on the FLOODGATE canal steer by a snail. Lamp in its shell, turning all night.',
                      'Look along the banks of FLOODGATE ROAD. It goes its own slow way.']),
    ('FUSELING', 20, ['HAWSER: FLOODGATE ROAD has a scarcer one. Little grey chicks in broken insulator caps.',
                      'They perch on the dead lines waiting for the power. Hop off, crackling, if you come near.']),
    ('MOURNAVEN', 23, ['HAWSER: Down HOLLOW ROAD a crow sits on the chalked lists of the dead and won\'t be moved.',
                       'An ember in its chest. It\'ll watch you the whole way past.']),
    ('EMBADGER', 23, ['HAWSER: In HOLLOW WOOD a badger wears a burnt log and waters the sprout on top every morning.',
                      'Step too near that sprout and it comes for you. Slowly, mind.']),
    ('JARVA', 23, ['HAWSER: HOLLOW WOOD\'s got a grub carrying a shard of broken jar. One seedling under the glass.',
                   'Scarcer than the badger. It only inches along the leaf litter.']),
    ('GASKEEL', 23, ['HAWSER: With a raft you\'d find an eel in the old pipes under the FLOODGATE canal.',
                     'Red gasket round its neck. Paddle past and it comes out for a look.']),
    ('NOCTALLY', 24, ['HAWSER: In the CATACOMBS under the OLD QUARTER a bat counts the dead in chalk. One stroke each.',
                      'It flits off the moment it\'s seen. Bring a light.']),
    ('NETTLEBUOY', 31, ['HAWSER: Out in HALCYON BAY a glass float slipped its net and took to swimming. Jelly now.',
                        'Crews call it luck. It only drifts. Take a raft out past the SPIRE.']),
    ('WEIRGEON', 31, ['HAWSER: East of HALCYON BAY the SPILLWAY comes down. An old fish climbs it, plated grey as roof lead.',
                      'Older than the CORE, the pilots say. It pays a raft no mind at all.']),
    ('NEWTRON', 39, ['HAWSER: Word from GARDENSHADE. Pale newts sit in the CORE\'s old coolant, out in MIREWOOD.',
                     'The water round them never warms. Sad-eyed things. They only watch.']),
    ('KLAXOWL', 39, ['HAWSER: An owl up in NORTH REACH has sirens for ears. Sounds them before trouble, never after.',
                     'It keeps you in sight the whole time. Let it. It\'s only on watch.']),
    ('HEARTHULK', 39, ['HAWSER: The CORE had wardens. Stone, a furnace ring in the chest. One walks the UNDERTOW.',
                       'Nobody relieved it, see. It\'ll march you off its post. Slowly.']),
    ('REDACRANE', 39, ['HAWSER: In the RELAY under the SPIRE, HALCYON\'s shredded files fold themselves into cranes.',
                       'Red stamp on the wing. Gone the moment they see you. Go soft.']),
    ('SONANGLER', 39, ['HAWSER: Deep under HALCYON BAY something pings. A fish in a recorder case, lamp on a stalk.',
                     'It comes for any light. You\'ll want the REBREATHER to meet it.']),
    # the BREEDERS' PRESERVE behind the WITHERED WALK farmhouse (tools/ashen/gen_preserve.py): open from the Requiem
    ('BLOSSALOPE', 39, ['HAWSER: GRANNY FAY\'s granddaughter keeps a PRESERVE behind the farmhouse now. Fee at the gate.',
                        'In its meadow a hare wears antlers in flower. Thumps once and it\'s gone. Come at it sideways.']),
    ('LOAMOLE', 39, ['HAWSER: The same meadow has a mole that tills as it digs. Sprout on its head like a flag.',
                     'Scarcer than the hare. It never looks up from the dirt.']),
    ('SAPLYNX', 39, ['HAWSER: Up in the PRESERVE\'s wildwood a lynx stands so still you\'d take it for bark.',
                     'Moss for a ruff. Move and it comes after you. Slowly, at first.']),
    ('NECTRILL', 39, ['HAWSER: Same wood, scarcer: a bird no bigger than a thumb, petals on its head.',
                      'Faster than you can follow. It flits off from anything bigger than a flower.']),
    ('BEVELDAM', 39, ['HAWSER: The PRESERVE\'s pond is held back by a dam. A beaver built it, they say, in a week.',
                      'Bark strapped round its fists like a boxer. It walks right up to see what you\'re about.']),
    ('MANAGROVE', 39, ['HAWSER: Take a raft on that pond and you\'ll meet a sea-cow with a grove on its back.',
                       'Birds nest in the branches. It drifts on, garden and all, and never minds you.']),
]

INTRO = ['Forty years I\'ve made boats fast to this bollard. Now I count them every morning.',
         'Two walked off into that grass last spring. Crabs had moved in. Rope and all.',
         'Nobody saw the like before the ASHFALL. Now there\'s a new kind for every ruin, they say.',
         'HAWSER\'s the name. The new ones go in my mooring book. Catch one and your name goes in beside it.']
ALREADY = ['HAWSER: Hold on. {STR_VAR_1} of them caught already? Then your name goes in the book today.']
NONE_CAUGHT = ['HAWSER: None of the new ones caught yet? They\'re scarce. One in a dozen, if that.']
COUNT = ['HAWSER: {STR_VAR_1} of the new kinds caught, and your name beside each in my book.']
NONE_YET = ['HAWSER: That\'s every one the boats have brought word of.',
            'Go further up the line and come back. There\'s always another.']
ALL = ['HAWSER: That\'s the lot. Every new kind in my book, and your name beside each.',
       'Forty years I logged boats. Never thought the best page would be about crabs.']
BURN = ['HAWSER: They burned the CORE and the new ones never flinched. Born out of worse, I suppose.']
SEAL = ['HAWSER: The CORE\'s sealed and folk are coming home. The new ones aren\'t leaving, mind.',
        'Good. They were here when nobody else was.']
THANKS = ['HAWSER: A full book wants paying for. Here. OLD GIDEON at the farmhouse nursery carved it the day his first egg hatched after the ASHFALL.',
          'Keep it about you and his pens fill faster. There ought to be more of the new ones, not fewer.']
MET = ('VAR_ASHEN_TOGGLES', 2)        # a spare bit of a var every save already has
PAID = ('VAR_ASHEN_TOGGLES', 3)       # the next one: his thanks for a full book has been given


def evolved():
    """{a form: the form it grows into}, read from the species' data files (a line can have three forms)"""
    import glob, importlib.util
    out = {}
    for f in sorted(glob.glob('tools/ashen/species/*/species.py')):
        spec = importlib.util.spec_from_file_location('sp', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if m.SPECIES.get('evolves_from'): out[m.SPECIES['evolves_from'][0]] = m.SPECIES['const']
    return out


def chain(sp):
    """the later forms of a kind, in order: [] for a single-stage species"""
    e, out = evolved(), []
    while sp in e: sp = e[sp]; out.append(sp)
    return out


def originals():
    """every Cinderhall KIND, in id order: the originals that are not the grown form of another one"""
    grown = set(evolved().values())
    return [o for o in re.findall(r'^\s*SPECIES_(\w+),\s*// Ashen Requiem: .*\(Cinderhall original\)', open('include/constants/species.h').read(), flags=re.M)
            if o not in grown]


def place():
    """HAWSER on his cell: it has to be plain reachable paving, clear of other events and of trainer sight, and he must
    not close anything off (every cell that could be reached before can still be reached)"""
    j = cr.map_json(HOME)
    j['object_events'] = [o for o in j['object_events'] if o.get('local_id') != LID]
    cr._maps[HOME] = j
    cr.check(HOME)
    seen, good, ents, blocked = cr.check.last
    L, beh = cr.layout(j['layout'])
    before = {(x, y) for (x, y, z) in good}
    x, y = CELL
    assert CELL in before, 'HAWSER\'s cell %s cannot be reached' % (CELL,)
    assert beh[CELL] == 'MB_NORMAL', beh[CELL]
    for e in (j.get('warp_events') or []) + (j.get('coord_events') or []) + (j.get('bg_events') or []) + j['object_events']:
        assert max(abs(e['x'] - x), abs(e['y'] - y)) > 1, ('too close to', e.get('local_id') or e.get('script') or e)
    for o in j['object_events']:
        if o.get('trainer_type', 'TRAINER_TYPE_NONE') == 'TRAINER_TYPE_NONE': continue
        n = int(o.get('trainer_sight_or_berry_tree_id') or 0) + 1
        assert not ((o['x'] == x and abs(o['y'] - y) <= n) or (o['y'] == y and abs(o['x'] - x) <= n)), ('in sight of', o.get('local_id'))
    j['object_events'].append({'local_id': LID, 'graphics_id': GFX, 'x': x, 'y': y, 'elevation': L.get(x, y)[2],
        'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': S, 'flag': '0'})
    cr._maps[HOME] = j
    cr.check(HOME)
    after = {(a, b) for (a, b, z) in cr.check.last[1]}
    assert before - after <= {CELL}, ('HAWSER closes off', sorted(before - after - {CELL})[:8])
    open('data/maps/%s/map.json' % HOME, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
    print('%s at %d,%d (%d people on the map)' % (LID, x, y, len(j['object_events'])))


def put_block(blk):
    p = 'data/maps/%s/scripts.inc' % HOME
    s = open(p).read()
    s = re.sub(r'\n*@ >>> newcomers[^\n]*\n.*?@ <<< newcomers\n', '\n', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n\n@ >>> newcomers (tools/ashen/gen_newcomers.py)\n' + blk + '@ <<< newcomers\n')


def main():
    have, want = [k[0] for k in KINDS], originals()
    assert sorted(have) == sorted(want) and len(set(have)) == len(have), \
        'KINDS needs a row for: %s; has no species for: %s' % (sorted(set(want) - set(have)), sorted(set(have) - set(want)))
    assert all(a[1] <= b[1] for a, b in zip(KINDS, KINDS[1:])), 'KINDS goes in the order the story opens the homes'
    N = len(KINDS)
    place()
    met = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBit%%s\n' % MET
    b = '''%(S)s::
	lock
	faceplayer
	setvar VAR_0x8008, 0            @ kinds caught
	setvar VAR_0x800A, %(NONE)d          @ the first kind not caught whose home the story has opened
''' % {'S': S, 'NONE': NONE}
    EVO = evolved()
    for i, (sp, story, _) in enumerate(KINDS):
        b += '\tgetcaughtmon SPECIES_%s\n' % sp
        for j, _ in enumerate(chain(sp)): b += '\tcall_if_eq VAR_RESULT, FALSE, %sGrown%d_%d      @ or a form it grows into\n' % (S, i, j)
        b += '''	call_if_eq VAR_RESULT, TRUE, %(S)sCaught
	call_if_eq VAR_RESULT, FALSE, %(S)sMiss%(i)d
''' % {'S': S, 'sp': sp, 'i': i}
    b += met % 'Test' + '''	goto_if_eq VAR_RESULT, FALSE, %(S)sIntro
	goto_if_eq VAR_0x8008, %(N)d, %(S)sAll
	goto_if_eq VAR_0x8008, 0, %(S)sNoneCaught
	buffernumberstring STR_VAR_1, VAR_0x8008
	msgbox %(T)sCount, MSGBOX_DEFAULT
	goto %(S)sRumour

%(S)sIntro::
	msgbox %(T)sIntro, MSGBOX_DEFAULT
''' % {'S': S, 'T': T, 'N': N} + met % 'Set' + '''	goto_if_eq VAR_0x8008, 0, %(S)sRumour
	buffernumberstring STR_VAR_1, VAR_0x8008
	msgbox %(T)sAlready, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8008, %(N)d, %(S)sAll
	goto %(S)sRumour

%(S)sNoneCaught::
	msgbox %(T)sNoneCaught, MSGBOX_DEFAULT
	goto %(S)sRumour

%(S)sRumour::
''' % {'S': S, 'T': T, 'N': N}
    for i in range(N): b += '\tgoto_if_eq VAR_0x800A, %d, %sRumour%d\n' % (i, S, i)
    b += '\tmsgbox %sNoneYet, MSGBOX_DEFAULT\n\tgoto %sCoda\n\n' % (T, S)
    for i in range(N): b += '%sRumour%d::\n\tmsgbox %sRumour%d, MSGBOX_DEFAULT\n\tgoto %sCoda\n\n' % (S, i, T, i, S)
    paid = '\tsetvar VAR_0x8005, %s\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBit%%s\n' % PAID
    b += '''%(S)sAll::
	msgbox %(T)sAll, MSGBOX_DEFAULT
''' % {'S': S, 'T': T} + paid % 'Test' + '''	goto_if_eq VAR_RESULT, TRUE, %(S)sCoda
	msgbox %(T)sThanks, MSGBOX_DEFAULT
	giveitem ITEM_OVAL_CHARM
	goto_if_eq VAR_RESULT, FALSE, %(S)sBagFull
''' % {'S': S, 'T': T} + paid % 'Set' + '''	goto %(S)sCoda

%(S)sBagFull::
	call Common_EventScript_ShowBagIsFull
	goto %(S)sCoda

%(S)sCoda::
	goto_if_set FLAG_REQUIEM_BURN, %(S)sBurn
	goto_if_set FLAG_REQUIEM_SEAL, %(S)sSeal
	release
	end

%(S)sBurn::
	msgbox %(T)sBurn, MSGBOX_DEFAULT
	release
	end

%(S)sSeal::
	msgbox %(T)sSeal, MSGBOX_DEFAULT
	release
	end

%(S)sCaught::
	addvar VAR_0x8008, 1
	return

''' % {'S': S, 'T': T}
    for i, (sp, story, _) in enumerate(KINDS):
        b += '%sMiss%d::\n\tgoto_if_ne VAR_0x800A, %d, %sReturn\n' % (S, i, NONE, S)
        if story: b += '\tgoto_if_lt VAR_ASHEN_STORY, %d, %sReturn\n' % (story, S)
        b += '\tsetvar VAR_0x800A, %d\n\treturn\n\n' % i
    b += '%sReturn::\n\treturn\n\n' % S
    for i, (sp, story, _) in enumerate(KINDS):
        for j, g in enumerate(chain(sp)): b += '%sGrown%d_%d::\n\tgetcaughtmon SPECIES_%s\n\treturn\n\n' % (S, i, j, g)
    b += text(T + 'Intro', INTRO) + text(T + 'Already', ALREADY) + text(T + 'NoneCaught', NONE_CAUGHT) + text(T + 'Count', COUNT)
    b += text(T + 'NoneYet', NONE_YET) + text(T + 'All', ALL) + text(T + 'Thanks', THANKS) + text(T + 'Burn', BURN) + text(T + 'Seal', SEAL)
    for i, (sp, story, paras) in enumerate(KINDS): b += text(T + 'Rumour%d' % i, paras)
    put_block(b)
    h = ('// Ashen Requiem: the Cinderhall kinds HAWSER logs (tools/ashen/gen_newcomers.py): { first form, the forms it grows into }\n'
         'static const u16 sAshenNewcomerKinds[][3] =\n{\n'
         + ''.join('    {%s},\n' % ', '.join('SPECIES_' + f for f in ([sp] + chain(sp) + ['NONE', 'NONE'])[:3]) for sp, _, _ in KINDS) + '};\n')
    open('src/data/ashen_newcomers.h', 'w').write(h)
    p = 'data/specials.inc'; t = open(p).read()
    if 'AshenNewcomersCaught' not in t:
        t = t.replace('\tdef_special AshenLedgerCount\n', '\tdef_special AshenLedgerCount\n\tdef_special AshenNewcomersCaught\n', 1)
        assert 'AshenNewcomersCaught' in t; open(p, 'w').write(t)
    print('HAWSER written: %d kinds, %d of them with a grown form' % (N, sum(1 for k in KINDS if chain(k[0]))))


if __name__ == '__main__':
    main()
