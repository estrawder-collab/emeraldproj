#!/usr/bin/env python3
"""Ashen Requiem: leaders and bosses use the battle gimmicks (Dec 2026).

The player gets the MEGA RING + Z-POWER RING from Wren after the Rustline assessor (story 6, before Nadia's gym) and
the TERA ORB + DYNAMAX BAND after Voss (story 14, before Bram's gym). From those gyms on, each leader, Corin,
Calloway, Ilse, the Elites and Aurel use ONE gimmick a fight (story and rematch / postgame teams).

Re-runnable: each row sets one POKeMON's held item and / or adds a gimmick line (Tera Type / Dynamax Level /
Gigantamax) under its species line. RUN IT AFTER ANY TRAINER GENERATOR (they write teams back), like
gen_npc_portraits.py and gen_newcomer_teams.py. A Z-Crystal holder must know a move of the crystal's type
(checked here).

    python3 tools/ashen/gen_gimmick_teams.py [--check]
"""
import re
import sys

PARTY = 'src/data/trainers.party'

# trainer, species line start, held item (None = keep), extra lines, Z move type (checked) or None
ROWS = [
    # Nadia: badge 2 (the rings arrive just before)
    ('ANGELO', 'Klang', 'Steelium Z', [], 'Steel'),
    ('MAY_ROUTE_103_TREECKO', 'Scizor', 'Scizorite', [], None),
    # Fern: badge 3
    ('HUMBERTO', 'Lilligant-Hisui', 'Grassium Z', [], 'Grass'),
    ('MAY_ROUTE_103_TORCHIC', 'Venusaur', 'Venusaurite', [], None),
    # Bram: badge 4 (the band and the orb arrive just before)
    ('MAXIE_MT_CHIMNEY', 'Centiskorch', None, ['Gigantamax: Yes', 'Dynamax Level: 5'], None),
    ('MAY_ROUTE_110_MUDKIP', 'Coalossal', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None),
    # Corin, Lanternrow (story 16): Tera on his last POKeMON
    ('BRENDAN_ROUTE_110_MUDKIP', 'Tinkatuff', None, ['Tera Type: Fairy'], None),
    ('BRENDAN_ROUTE_110_TREECKO', 'Lampent', None, ['Tera Type: Ghost'], None),
    # Vesper: badge 5
    ('MAXIE_MAGMA_HIDEOUT', 'Medicham', 'Medichamite', [], None),
    ('MAY_ROUTE_110_TREECKO', 'Medicham', 'Medichamite', [], None),
    # Corin, Purification Tower double (story 22)
    ('BRENDAN_ROUTE_119_MUDKIP', 'Houndoom', 'Houndoominite', [], None),
    ('BRENDAN_ROUTE_119_TREECKO', 'Houndoom', 'Houndoominite', [], None),
    # The twins: badge 6 (double)
    ('MAXIE_MOSSDEEP', 'Ampharos', 'Ampharosite', [], None),
    ('MAY_ROUTE_110_TORCHIC', 'Toxtricity', None, [], None),                       # rematch: Mega PHAROPOD instead
    ('MAY_ROUTE_110_TORCHIC', 'Pharopod', 'Pharopodite', [], None),
    # Osric: badge 7
    ('ARCHIE', 'Golurk', None, ['Tera Type: Ghost'], None),
    ('MAY_ROUTE_119_MUDKIP', 'Golurk', 'Leftovers', [], None),                     # rematch: Mega LAMENTALON instead
    ('MAY_ROUTE_119_MUDKIP', 'Lamentalon', 'Lamentalonite', [], None),
    # Skye: badge 8
    ('TABITHA_MAGMA_HIDEOUT', 'Corviknight', None, ['Gigantamax: Yes', 'Dynamax Level: 8'], None),
    ('MAY_ROUTE_119_TREECKO', 'Corviknight', None, [], None),                     # rematch: G-Max OHMERON instead
    ('MAY_ROUTE_119_TREECKO', 'Ohmeron', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None),
    # Calloway, Spire 5F (story 33) and his postgame fights
    ('MATT', 'Metagross', 'Metagrossite', [], None),
    ('LENNY', 'Metagross', 'Metagrossite', [], None),
    ('JAIDEN', 'Metagross', 'Metagrossite', [], None),
    # Mara: badge 9
    ('TABITHA_MOSSDEEP', 'Tinkaton', None, ['Tera Type: Fairy'], None),
    ('MAY_ROUTE_119_TORCHIC', 'Tinkaton', None, ['Tera Type: Fairy'], None),
    # Corin, the Core rim (story 35) and postgame
    ('BRENDAN_LILYCOVE_MUDKIP', 'Tyranitar', None, ['Dynamax Level: 10'], None),
    ('BRENDAN_LILYCOVE_TREECKO', 'Tyranitar', None, ['Dynamax Level: 10'], None),
    ('BRENDAN_ROUTE_103_TREECKO', 'Tyranitar', 'Tyranitarite', [], None),
    ('BRENDAN_ROUTE_103_TORCHIC', 'Tyranitar', 'Tyranitarite', [], None),
    # Ilse: badge 10
    ('SHELLY_SEAFLOOR_CAVERN', 'Lucario', 'Lucarionite', [], None),
    ('BRENDAN_ROUTE_103_MUDKIP', 'Garchomp', 'Garchompite', [], None),
    # The Elites (League) and their Meridian floors
    ('SIDNEY', 'Absol', 'Absolite', [], None),
    ('GILBERT', 'Absol', 'Absolite', [], None),
    ('PHOEBE', 'Gengar', 'Gengarite', [], None),
    ('DANA', 'Gengar', 'Gengarite', [], None),
    ('GLACIA', 'Abomasnow', 'Abomasite', [], None),
    ('RONALD', 'Abomasnow', 'Abomasite', [], None),
    ('DRAKE', 'Salamence', 'Salamencite', [], None),
    ('KIYO', 'Salamence', 'Salamencite', [], None),
    # Aurel: the Champion and the Meridian roof
    ('WALLACE', 'Magnezone', None, ['Dynamax Level: 10'], None),
    ('PAXTON', 'Magnezone', None, ['Dynamax Level: 10'], None),
    # The Cinderhall battle forms (tools/ashen/species/gimmick_forms/): route / postgame fighters of their own kind
    ('FREDRICK', 'Charbrock', 'Charbrockite', [], None),                           # HOLM, Spire Road
    ('MAY_LILYCOVE_MUDKIP', 'Treadnought', 'Treadnoughtite', [], None),            # WREN, the Brineworks gym (postgame)
    ('NOLAND', 'Hearthulk', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None),  # CORM, the Undertow (Burn)
    ('KYRA', 'Klaxowl', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None),     # VESTA, North Reach (Burn)
    ('MARLENE', 'Klaxowl', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None),  # OKORO, North Reach (Seal)
    ('ATSUSHI', 'Weirgeon', None, ['Gigantamax: Yes', 'Dynamax Level: 10'], None), # KOTA, the Spillway (Most Wanted)
]

GIMMICK_KEYS = ('Tera Type:', 'Dynamax Level:', 'Gigantamax:')


def move_types():
    src = open('src/data/moves_info.h').read()
    out = {}
    for m in re.finditer(r'\[(MOVE_\w+)\] =\s*\{(.*?)\n    \},', src, re.S):
        name = re.search(r'\.name = COMPOUND_STRING\("([^"]*)"\)', m.group(2)) or re.search(r'\.name = MOVE_NAME\("([^"]*)"\)', m.group(2))
        typ = re.search(r'\.type = TYPE_(\w+)', m.group(2))
        if name and typ:
            out[name.group(1).lower()] = typ.group(1).capitalize()
    return out


def main():
    check = '--check' in sys.argv
    text = open(PARTY).read()
    types = move_types()
    changed = 0
    for trainer, species, item, extra, ztype in ROWS:
        hdr = '=== TRAINER_%s ===' % trainer
        start = text.find(hdr)
        if start < 0:
            sys.exit('no trainer ' + trainer)
        end = text.find('\n=== ', start + 1)
        end = len(text) if end < 0 else end
        block = text[start:end]
        lines = block.split('\n')
        idx = [i for i, l in enumerate(lines) if re.match(re.escape(species) + r'( @ | \(|$)', l)]
        if len(idx) != 1:
            sys.exit('%s: %d lines for %s' % (trainer, len(idx), species))
        i = idx[0]
        head = lines[i]
        base = head.split(' @ ')[0]
        new_head = base + (' @ ' + item if item else (' @ ' + head.split(' @ ')[1] if ' @ ' in head else ''))
        j = i + 1
        body = []
        while j < len(lines) and lines[j].strip():
            body.append(lines[j])
            j += 1
        body = [l for l in body if not l.startswith(GIMMICK_KEYS)]
        moves = [l[2:].strip().lower() for l in body if l.startswith('- ')]
        if ztype and not any(types.get(mv) == ztype for mv in moves):
            sys.exit('%s: %s has no %s move for its Z-Crystal' % (trainer, species, ztype))
        # gimmick lines go before the move list
        k = next((n for n, l in enumerate(body) if l.startswith('- ')), len(body))
        body = body[:k] + extra + body[k:]
        new = lines[:i] + [new_head] + body + lines[j:]
        nb = '\n'.join(new)
        if nb != block:
            changed += 1
            text = text[:start] + nb + text[end:]
    if check:
        print('%d of %d rows differ' % (changed, len(ROWS)))
        sys.exit(1 if changed else 0)
    open(PARTY, 'w').write(text)
    print('gimmick teams: %d of %d rows changed' % (changed, len(ROWS)))


if __name__ == '__main__':
    main()
