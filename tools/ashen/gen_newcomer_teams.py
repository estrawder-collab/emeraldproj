#!/usr/bin/env python3
"""Ashen Requiem: the Cinderhall originals on trainers' teams (re-runnable).

Until Build 47 the new kinds only lived in the wild. This script gives each of them to trainers:
  - ROUTE: one ordinary trainer on (or beside) the creature's home route swaps ONE of their POKeMON for it, at the same
    level and with the same IVs line, so the fight is the size it was. The fourteen that evolve show both forms: the
    first form near its home, the grown form on a later route or on a rematch team (levels follow the evolution level:
    test/ashen_teams.c checks that nobody fields a form at a level where it does not exist).
  - POSTGAME AREAS: one ordinary trainer in each ending's cast of North Reach, Mirewood, Old Cinderhall, the Relay, the
    Undertow and the Breakwater.
  - REMATCHES: every leader's postgame rematch team, and WREN's gym team, swaps one member for the kind that belongs to
    their town (a full set: item, ability, nature, EVs, moves).
STORY FIGHTS ARE NOT TOUCHED: no leader's, rival's, Elite's or boss's story team, and no gym trainer.

It edits src/data/trainers.party in place: a swap that is already there is left alone (a full SET is rewritten when
this file's set has changed, e.g. a signature move or ability added), a team that has neither the old nor the new
POKeMON stops the script. The trainer generators (gen_badge*.py, gen_postgame_*.py, gen_league.py,
gen_bounties.py ...) write their teams back, so RUN THIS AFTER ANY OF THEM (like gen_npc_portraits.py / gen_mugshots.py).
    python3 tools/ashen/gen_newcomer_teams.py [--list]
"""
import re, sys

PARTY = 'src/data/trainers.party'
IV31 = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'

# (trainer, the POKeMON that leaves, the one that comes): species line only, level / IVs / default moves stay.
# The one that leaves may be a tuple: the trainer's own POKeMON, then what an earlier run of this script put there
# (a first form that has since got a grown form), so the script still runs on a tree that was swapped before.
ROUTE = [
    ('TRAINER_RAILBRIDGE_DALE', 'Tentacool', 'Bollermit'),            # Old Rail Bridge, the fisherman
    ('TRAINER_RAILBRIDGE_TIMMY', 'Joltik', 'Volember'),
    ('TRAINER_RAILBRIDGE_EDWARD', 'Voltorb', 'Rivetpup'),            # FERROCUR's pup, where it lives (Jan 2027)
    ('TRAINER_RAILBRIDGE_KALEB', 'Roggenrola', 'Shuttabby'),          # PURRVEIL's kitten, come up from SALTGATE
    ('TRAINER_WITHERED_BRANDI', 'Skiploom', 'Strawisp'),              # Withered Walk
    ('TRAINER_WITHERED_DEREK', 'Foongus', 'Topiarchin'),
    ('TRAINER_GLASS_CELINA', 'Nosepass', 'Vitrelk'),                  # Glassfields
    ('TRAINER_GLASS_BRYAN', 'Onix', 'Slagapace'),
    ('TRAINER_FURNACE_CREW_2', 'Slugma', 'Stokroak'),                 # Furnace Tunnels
    ('TRAINER_HIGHWAY_LUNG', 'Ninjask', 'Papyre'),                    # Old Highway
    ('TRAINER_HIGHWAY_WYATT', 'Lairon', 'Treadillo'),
    ('TRAINER_HIGHWAY_JAYLEN', 'Spinda', 'Marmolder'),                # VOLEMBER half grown (lv 22)
    ('TRAINER_HIGHWAY_SOPHIE', 'Cherrim', 'Stubblaze'),               # STRAWISP half grown (lv 26)
    ('TRAINER_FLOOD_PAT', 'Lanturn', 'Beaconch'),                     # Floodgate Road
    ('TRAINER_FLOOD_MYLES', 'Quagsire', 'Gaskeel'),
    ('TRAINER_FLOOD_MARCEL', ('Floatzel', 'Capstancer'), 'Derriclaw'),   # BOLLERMIT fully grown (lv 38, just evolved)
    ('TRAINER_FLOOD_CALE', 'Masquerain', 'Fuseling'),               # OHMERON's chick
    ('TRAINER_FLOOD_TAMMY', 'Misdreavus', 'Capstancer'),             # BOLLERMIT half grown (lv 20)
    ('TRAINER_FLOOD_VANESSA', 'Pachirisu', 'Vitriarch'),              # VITRELK grown up (lv 38)
    ('TRAINER_HOLLOW_DARIAN', 'Banette', 'Mournaven'),                # Hollow Road
    ('TRAINER_HOLLOW_BILLY', 'Ariados', 'Jarva'),                     # SCARABLOOM's grub, from HOLLOW WOOD
    ('TRAINER_HOLLOW_WOOD_SCOUT', 'Houndoom', 'Embadger'),            # Hollow Wood
    ('TRAINER_HOLLOW_WOOD_LYLE', 'Shiinotic', 'Mazequill'),           # TOPIARCHIN grown up (lv 36)
    ('TRAINER_CATACOMB_MARK', 'Dusclops', 'Noctally'),                # Catacombs
    ('TRAINER_PYLON_PHIL', 'Noctowl', 'Ohmeron'),                     # Pylon Walk
    ('TRAINER_PYLON_JENNA', ('Tropius', 'Stubblaze'), 'Wickervix'),     # STRAWISP fully grown (lv 44)
    ('TRAINER_PYLON_DORAN', 'Metang', 'Furnapace'),                   # SLAGAPACE grown up (lv 40): HALCYON's foundry stock
    ('TRAINER_PYLON_MARIS', 'Klefki', 'Morayduct'),                   # GASKEEL grown up (lv 48): HALCYON's waterworks
    ('TRAINER_SPIRE_ROAD_KIRA', 'Bronzong', 'Purrveil'),              # Spire Road: HALCYON's camera cat
    ('TRAINER_SPIRE_ROAD_HAYATE', 'Accelgor', 'Scarabloom'),
    ('TRAINER_SPIRE_ROAD_HOLM', 'Mienshao', 'Charbrock'),             # EMBADGER grown up (lv 50)
    ('TRAINER_SPIRE_ROAD_ROOK', 'Staraptor', 'Chalkula'),             # NOCTALLY grown up (lv 50)
    ('TRAINER_SPIRE_ROAD_ELISE', 'Primarina', 'Kilnchuck'),           # VOLEMBER fully grown (lv 40)
]
POSTGAME = [
    ('TRAINER_REACH_VESTA', 'Mismagius', 'Klaxowl'), ('TRAINER_REACH_OKORO', 'Florges', 'Klaxowl'),           # North Reach, Burn / Seal
    ('TRAINER_MIRE_BRACKEN', 'Skuntank', 'Newtron'), ('TRAINER_MIRE_MARSH', 'Masquerain', 'Newtron'),         # Mirewood
    ('TRAINER_CINDER_DREG', 'Excadrill', 'Ferrocur'), ('TRAINER_CINDER_HOLT', 'Copperajah', 'Ferrocur'),      # Old Cinderhall
    ('TRAINER_RELAY_CINDER', 'Houndstone', 'Redacrane'), ('TRAINER_RELAY_ONEIL', 'Klinklang', 'Redacrane'),   # the Relay
    ('TRAINER_BREAKWATER_FINCH', 'Sharpedo', 'Nettlebuoy'), ('TRAINER_BREAKWATER_NELL', 'Vaporeon', 'Nettlebuoy'),   # the Breakwater
    ('TRAINER_WANTED_KOTA', 'Kingdra', 'Weirgeon'),                   # the Spillway: its engineer (a MOST WANTED signatory, both endings)
]
# (trainer, the POKeMON that leaves, the new one's whole set): Level and IVs are taken from the one that leaves; the item
# too unless the set names one
SETS = [
    ('TRAINER_UNDERTOW_CORM', 'Hariyama', dict(species='Hearthulk', item='Molten Core Shard', ability='Lead Lined', nature='Adamant',     # the shard's +50% with none of its burn
        moves=('Close Combat', 'Scram', 'Fire Punch', 'Mach Punch'))),
    ('TRAINER_UNDERTOW_SKIFF', 'Lanturn', dict(species='Sonangler', ability='Strong Jaw', nature='Adamant',
        moves=('Liquidation', 'Iron Head', 'Psychic Fangs', 'Aqua Jet'))),
    ('TRAINER_DEX_REMATCH', ('Drednaw', 'Capstancer'), dict(species='Derriclaw', item='Assault Vest', ability='Tough Claws', nature='Adamant',
        evs='252 HP / 252 Atk / 6 SpD', moves=('Liquidation', 'Heavy Slam', 'Knock Off', 'Bullet Punch'))),
    ('TRAINER_NADIA_REMATCH', 'Kingambit', dict(species='Ferrocur', ability='Strong Jaw', nature='Jolly',
        evs='252 Atk / 252 Spe / 6 HP', moves=('Crunch', 'Iron Head', 'Thunder Fang', 'Derail'))),
    ('TRAINER_FERN_REMATCH', ('Ferrothorn', 'Mazequill'), dict(species='Labyrinthorn', ability='Bramble', nature='Impish',
        evs='252 HP / 252 Def / 6 SpD', moves=('Horn Leech', 'Earthquake', 'Leech Seed', 'Spiky Shield'))),
    ('TRAINER_BRAM_REMATCH', ('Magcargo', 'Stokroak'), dict(species='Smeltoad', ability='Flash Fire', nature='Modest',
        evs='252 HP / 252 SpA / 6 SpD', moves=('Lava Plume', 'Earth Power', 'Boomburst', 'Nasty Plot'))),
    ('TRAINER_VESPER_REMATCH', ('Xatu', 'Papyre'), dict(species='Pyrigami', ability='Tinted Lens', nature='Timid',
        evs='252 SpA / 252 Spe / 6 HP', moves=('Bug Buzz', 'Flamethrower', 'Psychic', 'Quiver Dance'))),
    ('TRAINER_JUNO_AND_TAL_REMATCH', ('Ampharos', 'Beaconch'), dict(species='Pharopod', ability='Lightning Rod', nature='Modest',
        evs='252 HP / 252 SpA / 6 SpD', moves=('Discharge', 'Muddy Water', 'Thunder Wave', 'Protect'))),
    ('TRAINER_OSRIC_REMATCH', ('Runerigus', 'Mournaven'), dict(species='Lamentalon', ability='Cursed Body', nature='Sassy',     # his team fights under Trick Room
        evs='252 HP / 252 SpD / 6 Def', moves=('Dirge', 'Hurricane', 'Will-O-Wisp', 'Roost'))),
    ('TRAINER_SKYE_REMATCH', 'Kilowattrel', dict(species='Ohmeron', ability='Volt Absorb', nature='Timid',
        evs='252 SpA / 252 Spe / 6 HP', moves=('Thunderbolt', 'Hurricane', 'Tailwind', 'Roost'))),
    ('TRAINER_MARA_REMATCH', 'Togekiss', dict(species='Scarabloom', ability='Leaf Guard', nature='Modest',
        evs='252 HP / 252 SpA / 6 SpD', moves=('Quiver Dance', 'Bug Buzz', 'Giga Drain', 'Dazzling Gleam'))),
    ('TRAINER_ILSE_REMATCH', 'Lucario', dict(species='Purrveil', ability='Download', nature='Jolly',
        evs='252 Atk / 252 Spe / 6 HP', moves=('Fake Out', 'Iron Head', 'Play Rough', 'Sucker Punch'))),
    ('TRAINER_WREN_1', ('Garbodor', 'Treadillo'), dict(species='Treadnought', ability='Speed Boost', nature='Adamant',
        evs='252 HP / 252 Atk / 6 Def', moves=('Earthquake', 'Iron Head', 'Rapid Spin', 'Stealth Rock'))),
]


STONES = ('Lamentalonite', 'Charbrockite', 'Treadnoughtite', 'Pharopodite')   # gimmick_forms/forms.py


def main():
    s = open(PARTY).read()
    opp = open('include/constants/opponents.h').read()
    alias = dict(re.findall(r'#define (TRAINER_\w+)\s+(TRAINER_\w+)\s*(?://.*)?$', opp, flags=re.M))
    names = set(re.findall(r'^\s*\[SPECIES_(\w+)\]', open('src/data/pokemon/species_info/ashen_families.h').read(), flags=re.M))
    names = {n for n in names if not n.endswith(('_MEGA', '_GMAX'))}     # battle forms (gimmick_forms/) are not kinds
    done = already = 0; listing = []

    def block_span(const):
        c = alias.get(const, const)
        m = re.search(r'^=== %s ===\n' % re.escape(c), s, flags=re.M); assert m, ('no such trainer in trainers.party', const, c)
        e = re.search(r'^=== ', s[m.end():], flags=re.M)
        return m.end(), m.end() + (e.start() if e else len(s) - m.end())

    def mons(a, b):
        """[(start, end, text)] of the POKeMON blocks of a trainer"""
        out = []
        for m in re.finditer(r'(?:(?<=\n\n)|^)((?!/\*)[A-Z][^\n]*\nLevel: \d+\n(?:[^\n]+\n)*)', s[a:b]):
            out.append((a + m.start(1), a + m.end(1), m.group(1)))
        return out

    def full_set(spec, lines):
        """the POKeMON block of a full set: Level and IVs (and the item, unless the set names one) from the block it replaces"""
        item = lines[0].split(' @ ')[1] if ' @ ' in lines[0] else None
        level = next(l for l in lines if l.startswith('Level: '))
        ivs = next((l for l in lines if l.startswith('IVs: ')), IV31)
        it = spec.get('item', item)
        if item in STONES: it = item              # gen_gimmick_teams.py gave it its Mega Stone: keep it
        out = [spec['species'] + (' @ ' + it if it else ''), level, 'Ability: ' + spec['ability'], 'Nature: ' + spec['nature'], ivs]
        if spec.get('evs'): out.append('EVs: ' + spec['evs'])
        out += [l for l in lines if l.startswith(('Tera Type:', 'Dynamax Level:', 'Gigantamax:'))]   # and its gimmick lines
        return out + ['- ' + m for m in spec['moves']]

    for const, old, new in ROUTE + POSTGAME + SETS:
        spec = new if isinstance(new, dict) else dict(species=new)
        assert spec['species'].upper() in names, ('not a Cinderhall species', spec['species'])
        a, b = block_span(const); ms = mons(a, b)
        name = re.search(r'Name: (.*)', s[a:b]).group(1)
        there = [(x, y, t) for x, y, t in ms if t.split('\n')[0].split(' @')[0].strip() == spec['species']]
        if there:
            if 'moves' in spec:                       # a full set is this file's to keep: rewrite it if it differs
                x, y, t = there[0]; lines = t.rstrip('\n').split('\n')
                new_t = '\n'.join(full_set(spec, lines)) + '\n'
                if new_t != t:
                    s = s[:x] + new_t + s[y:]
                    done += 1; listing.append((const, name, spec['species'], 'set updated')); continue
            already += 1; listing.append((const, name, spec['species'], 'already')); continue
        olds = old if isinstance(old, tuple) else (old,)
        hit = [(x, y, t) for x, y, t in ms if t.split('\n')[0].split(' @')[0].strip() in olds]
        assert len(hit) == 1, ('%s (%s) has %d of %s: re-check this row' % (const, name, len(hit), ' / '.join(olds)))
        x, y, t = hit[0]; lines = t.rstrip('\n').split('\n')
        head = lines[0]; item = head.split(' @ ')[1] if ' @ ' in head else None
        if 'moves' not in spec:                       # an ordinary trainer: the species line only
            assert not any(l.startswith('- ') for l in lines), ('%s has its own moves: give it a full set' % const)
            lines[0] = spec['species'] + (' @ ' + item if item else '')
        else:
            lines = full_set(spec, lines)
        s = s[:x] + '\n'.join(lines) + '\n' + s[y:]
        done += 1; listing.append((const, name, '%s -> %s' % (hit[0][2].split('\n')[0].split(' @')[0].strip(), spec['species']), 'swapped'))
    open(PARTY, 'w').write(s)
    if '--list' in sys.argv:
        for row in listing: print('  %-30s %-10s %-28s %s' % row)
    kinds = sorted(set(r[2].split(' -> ')[-1] for r in listing))
    missing = sorted(n.title() for n in names if n.title() not in kinds)
    print('newcomer teams: %d swapped, %d already there; %d of %d Cinderhall species are on a team%s'
          % (done, already, len(kinds), len(names), ('; none has: ' + ', '.join(missing)) if missing else ''))


if __name__ == '__main__':
    main()
