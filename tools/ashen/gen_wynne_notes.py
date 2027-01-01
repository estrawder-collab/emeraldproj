#!/usr/bin/env python3
"""Ashen Requiem: WYNNE'S NOTES and the sanitized POKeDEX (Jan 2027, the wasteland update's system 6).

The POKeDEX is HALCYON-issued. On a caught Cinderhall POKeMON's INFO page, SELECT swaps the official entry for the
handwritten field notes of NATURALIST WYNNE (SaltgateDocks_Hall, the FIELD SKETCHES). One note per family: every form
of the family (the species folders' evolves_from chains) shares it.

Six families are EVIDENCE: until the matching ARCHIVE partition is read (VAR_ASHEN_ARCHIVE bit = clue), the official
entry is a HALCYON REGISTRY cover story and her note is a torn-out page. Reading the partition restores both; the
FIELD JOURNAL's UNREDACTED LOG lists what came back (gen_journal.py reads RESTORED from here).

Writes src/data/ashen_wynne_notes.h (read by src/ashen_wynne_notes.c). Re-runnable. Lines are wrapped like the dex
entries (gen_dex_entries.wrap: 42 characters and 224 px, four lines at most).
"""
import os, re, sys
sys.path.insert(0, 'tools/ashen')
from gen_dex_entries import wrap

NONE = 0xFF

# family (first form's const) -> (clue or NONE, WYNNE's note, HALCYON REGISTRY cover story or None)
NOTES = {
    'BOLLERMIT': (NONE, "Sketched six on the quay. Their shells carry rust from HALCYON's old barrier posts. "
                  "They all left the harbour the week of the ASHFALL. They knew first.", None),
    'SHUTTABBY': (NONE, "Its eyes keep what they see. One clicked at me and later played back a HALCYON launch "
                  "running without lights the night of the ASHFALL. Nobody logged that boat.", None),
    'VOLEMBER': (NONE, "The coal on its tail is not coal. My GEIGER COUNTER ticks over every nest under the "
                 "bridge. They lick the dust the trains carried out of the burn zone.", None),
    'RIVETPUP': (0, "They chew rivets off one siding only: the CORE SHUTTLE's. The last train sat there all "
                 "night. It was stopped at 02:30, before anything had gone wrong.",
                 "HALCYON REGISTRY: rail scavenger, harmless. Feeds on scrap left when the line closed for "
                 "routine upgrades. No link to the INCIDENT."),
    'STRAWISP': (1, "Its chaff reads forty-one times the safe caesium level, the same as OKONKWO's soil. That "
                 "was no brush fire on WITHERED WALK. The harvest burned from the ground up.",
                 "HALCYON REGISTRY: straw spirit. Its smoulder dates from a BRUSH FIRE on WITHERED WALK. Soil "
                 "tests normal. The fields may be replanted."),
    'TOPIARCHIN': (NONE, "GARDENSHADE's groundskeeper clipped that hedge. His shears were in the ash by the "
                   "lab. It still trims in the pattern he taught it. I counted the cuts.", None),
    'VITRELK': (NONE, "Sand only turns to glass at a heat no grass fire reaches. Their antlers set in one night. "
                "Whatever lit the GLASSFIELDS, it was not the fire HALCYON described.", None),
    'SLAGAPACE': (NONE, "Its crust is not KILN slag: the furnaces were cold that week. It is fused CORE "
                  "casing. Its plates read on my counter like a hotspot.", None),
    'STOKROAK': (NONE, "The furnace crews say the toads stopped breathing on the fires at 03:00 and hid, twelve "
                 "minutes early. They went deeper into the tunnels than any crew ever did.", None),
    'PAPYRE': (NONE, "Its wings really are newsprint. I matched one to the PRESS edition HALCYON pulped. Hold a "
               "wing to a lamp and the headline is still there.", None),
    'TREADILLO': (NONE, "The tyre it grew in came off an evacuation bus that never left the OLD HIGHWAY. Its "
                  "tail lamp blinks three short, three long, three short. Always.", None),
    'BEACONCH': (NONE, "The shell lamp flares before storms and before the CORE vents. It flared an hour early "
                 "on the night of the ASHFALL. The bargemen saw. Nobody asked them.", None),
    'FUSELING': (NONE, "The caps are HALCYON grid insulators from the night the lines over FLOODGATE ROAD went "
                 "dead. They wait for a current that was switched off on purpose.", None),
    'MOURNAVEN': (2, "The crows came down at 02:10, every flock on HOLLOW ROAD at once, when the SKYWAY "
                  "beacons went dark. The sky was closed before the fire, not after it.",
                  "HALCYON REGISTRY: carrion crow, drawn to memorial sites. Flocks were grounded by smoke after "
                  "the INCIDENT. A nuisance. Do not feed."),
    'EMBADGER': (NONE, "The sprout it waters is an oak from before the ASHFALL, and the log is the same tree. "
                 "It is growing the wood back, one morning at a time.", None),
    'JARVA': (NONE, "The shards are sample jars from OKONKWO's lab, labelled in her hand. HALCYON emptied the "
              "lab. The grubs kept the jars. One still holds her soil.", None),
    'GASKEEL': (NONE, "The pipes it plugs carried the CORE's coolant into the canal. It sits in the worst of it. "
                "The ones I caught were sick, and stubborn.", None),
    'NOCTALLY': (NONE, "The tally stops at 412, like the coroner's. Beside it is a fainter row of twelve. The "
                 "camp board said TRANSFERRED 12. I think this is where they went.", None),
    'NETTLEBUOY': (NONE, "The floats came off HALCYON's survey nets in the bay. The nets measured what leaked "
                   "from the intake. After the first week nobody hauled them in.", None),
    'WEIRGEON': (NONE, "It climbs to the sealed tunnel every year. I think it remembers a river before the "
                 "SPILLWAY, and waits for the water HALCYON dammed to run again.", None),
    'NEWTRON': (5, "They sit in the coolant to keep something under MIREWOOD cold. The pump log says it "
                "plainly: keep it asleep. The newts are doing HALCYON's job for it.",
                "HALCYON REGISTRY: cold newt, native to MIREWOOD's marsh. Water there meets every standard. "
                "Report any sighting near the PUMP HOUSE."),
    'KLAXOWL': (3, "Every owl in the north sounded at 03:05. The city sirens never did: someone shut them off "
                "from the SPIRE at 02:05. The owls were the only alarm anyone got.",
                "HALCYON REGISTRY: horned owl. Its call mimics civil sirens. Tales of it calling the night of "
                "the INCIDENT are unreliable. Do not repeat them."),
    'HEARTHULK': (4, "Its chest ring still draws heat, and draws it toward the SPIRE. It guards a feed line, "
                  "not a furnace. The CORE never went out. Someone is still using it.",
                  "HALCYON REGISTRY: stone warden, a relic of the old CORE plant. The CORE is fully shut "
                  "down. Specimens are inert and no danger to anyone."),
    'REDACRANE': (NONE, "I unfolded one on the DOCKERS' table. The strips read: SHUTTLE SUSPENDED. SIRENS "
                  "INHIBITED. KEY: A.T. I folded it back. It looked relieved.", None),
    'SONANGLER': (NONE, "Its case is a HALCYON black box. It plays a voice counting down from ten, then a door "
                  "shutting. I haven't played it to anyone. I don't know whose voice.", None),
    'BLOSSALOPE': (NONE, "The first three hid in a cold frame GRANNY FAY built from window glass, and the glass "
                   "kept the ash off. The burn zone can be lived in, with care.", None),
    'LOAMOLE': (NONE, "Where a LOAMOLE tunnels, my counter drops. It buries the hot soil deep and turns the "
                "clean soil up. HALCYON's decon crews could learn from it.", None),
    'SAPLYNX': (NONE, "Its stripes match the WILDWOOD's oaks ring for ring. Count them along its back: the last "
                "narrow band is the year of the ASHFALL.", None),
    'NECTRILL': (NONE, "They left the burn zone the week before the ASHFALL and came back the first spring. The "
                 "small POKeMON were warned somehow. We were told nothing.", None),
    'BEVELDAM': (NONE, "Its dam holds back the clean water the PRESERVE pumps up from under the farmhouse. When "
                 "a storm knocks it down, the BEVELDAM rebuild it by nightfall.", None),
    'MANAGROVE': (NONE, "The grove on its back grew from seeds the ash never reached. It carries the last clean "
                  "soil in CINDERHALL round the pond, like a garden on loan.", None),
}

TORN = ("The pages here are torn out. A HALCYON stamp on the stub: WITHDRAWN. An ARCHIVE file might say what "
        "was on them.")
CLUE_FILE = ['Shuttle log', 'Raw soil data', 'Airspace order', 'Siren grid', 'Spire feed', 'Deep outfall']


def families():
    """first form -> [every form], from the species folders' evolves_from"""
    parent = {}
    for d in sorted(os.listdir('tools/ashen/species')):
        p = os.path.join('tools/ashen/species', d, 'species.py')
        if not os.path.exists(p):
            continue
        t = open(p).read()
        c = re.search(r"const='([A-Z_]+)'", t).group(1)
        m = re.search(r"evolves_from=\('([A-Z_]+)'", t)
        parent[c] = m.group(1) if m else None
    def root(c):
        while parent.get(c):
            c = parent[c]
        return c
    fam = {}
    for c in parent:
        fam.setdefault(root(c), []).append(c)
    return fam


def cstr(text):
    lines = wrap(text.replace('POKeMON', 'POK\u00e9MON'))
    assert len(lines) <= 4, (text, lines)
    return 'COMPOUND_STRING(' + ' '.join('"%s%s"' % (l.replace('"', '\\"'), '\\n' if i < len(lines) - 1 else '')
                                          for i, l in enumerate(lines)) + ')'


# the journal's UNREDACTED LOG (gen_journal.py): (clue, family, journal line)
RESTORED = [(clue, fam, reg) for fam, (clue, _n, reg) in NOTES.items() if clue != NONE]


def main():
    fam = families()
    missing = [f for f in fam if f not in NOTES]
    assert not missing, 'families without a note: %s' % missing
    rows = []
    for k, (first, (clue, note, reg)) in enumerate(NOTES.items()):
        assert first in fam, first
        for sp in fam[first]:
            rows.append('    { SPECIES_%s, %d, %d, %s, %s },' % (sp, k, clue if clue != NONE else 0xFF, cstr(note),
                                                             cstr(reg) if reg else 'NULL'))
    out = ['// Ashen Requiem: WYNNE\'S NOTES (written by tools/ashen/gen_wynne_notes.py; do not edit by hand).',
           '// species, family, ARCHIVE clue bit (0xFF = none), her note, the HALCYON REGISTRY cover story shown until the clue',
           'static const u8 sAshenWynneTorn[] = _(%s);' % cstr(TORN)[len('COMPOUND_STRING('):-1],
           'static const struct AshenWynneNote sAshenWynneNotes[] =', '{'] + rows + ['};',
           '#define ASHEN_WYNNE_FAMILIES %d' % len(NOTES), '']
    open('src/data/ashen_wynne_notes.h', 'w').write('\n'.join(out))
    print('%d families, %d species, %d evidence entries' % (len(NOTES), len(rows), len(RESTORED)))


if __name__ == '__main__':
    main()
