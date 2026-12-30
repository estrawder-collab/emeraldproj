#!/usr/bin/env python3
"""Ashen Requiem: trainer party pools (expansion's Trainer Party Pools, Dec 2026). Re-runnable.

A trainer whose `Party Size` is smaller than the POKeMON listed draws its party from them at random each battle
(B_POOL_SETTING_CONSISTENT_RNG is FALSE). Used where a fight is fought again and again:
  - LIORA, the ASHEN CIRCUIT's seventh bout (TRAINER_TUCKER): six of eleven; one ACE (Dragonite / Garchomp /
    Baxcalibur, tagged `Ace`, always last), the other five from the eight others. `Pool Rules: Basic`.
  - ORLEN's four DAILY BOUT teams (TRAINER_CHALLENGE_A-D = GARRET / LUIS / SPENCER / ROLAND): each keeps its size
    (3 / 4 / 3 / 4) and draws from seven. Levels are raised by the rematch code as before.
The extra POKeMON sit between `/* >>> pool */` and `/* <<< pool */` comments at the end of each team; the header
lines and `Tags: Ace` lines carry `/* pool */`. gen_postgame_circuit.py and gen_challenge.py write these teams back:
RUN THIS AFTER THEM (and before gen_npc_portraits.py, which only touches Pic lines).
    python3 tools/ashen/gen_trainer_pools.py
"""
import re

PARTY = 'src/data/trainers.party'
IV31 = 'IVs: 31 HP / 31 Atk / 31 Def / 31 SpA / 31 SpD / 31 Spe'
IV24 = 'IVs: 24 HP / 24 Atk / 24 Def / 24 SpA / 24 SpD / 24 Spe'


def full(species, item, level, ability, nature, evs, moves, ace=False):
    out = ['%s @ %s' % (species, item), 'Level: %d' % level, 'Ability: %s' % ability, 'Nature: %s' % nature, IV31,
           'EVs: %s' % evs]
    if ace: out.append('Tags: Ace')
    out += ['- %s' % m for m in moves]
    return '\n'.join(out)


def plain(species, level=40):
    return '%s\nLevel: %d\n%s' % (species, level, IV24)


POOLS = {
    'TRAINER_TUCKER': dict(size=6, rules='Basic', aces=('Dragonite', 'Garchomp'), extra=[
        full('Hydreigon', 'Choice Specs', 89, 'Levitate', 'Timid', '252 SpA / 4 SpD / 252 Spe',
             ('Draco Meteor', 'Dark Pulse', 'Flash Cannon', 'Fire Blast')),
        full('Kingambit', 'Black Glasses', 89, 'Supreme Overlord', 'Adamant', '252 HP / 252 Atk / 4 SpD',
             ('Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance')),
        full('Rotom-Wash', 'Leftovers', 89, 'Levitate', 'Bold', '252 HP / 4 SpA / 252 Def',
             ('Hydro Pump', 'Volt Switch', 'Will-O-Wisp', 'Pain Split')),
        full('Corviknight', 'Leftovers', 89, 'Mirror Armor', 'Impish', '252 HP / 4 Atk / 252 Def',
             ('Brave Bird', 'Body Press', 'Roost', 'Iron Defense')),
        full('Baxcalibur', 'Loaded Dice', 90, 'Thermal Exchange', 'Jolly', '252 Atk / 4 Def / 252 Spe',
             ('Icicle Spear', 'Glaive Rush', 'Earthquake', 'Dragon Dance'), ace=True),
    ]),
    'TRAINER_GARRET': dict(size=3, extra=[plain(s) for s in ('Lucario', 'Mienshao', 'Gyarados', 'Toxapex')]),
    'TRAINER_LUIS': dict(size=4, extra=[plain(s) for s in ('Excadrill', 'Chandelure', 'Vaporeon')]),
    'TRAINER_SPENCER': dict(size=3, extra=[plain(s) for s in ('Scizor', 'Gardevoir', 'Swampert', 'Weavile')]),
    'TRAINER_ROLAND': dict(size=4, extra=[plain(s) for s in ('Bisharp', 'Arcanine', 'Amoonguss')]),
}


def main():
    s = open(PARTY).read()
    for tr, d in POOLS.items():
        m = re.search(r'(=== %s ===\n)(.*?)(?=\n=== |\Z)' % tr, s, re.S)
        assert m, tr
        body = m.group(2)
        # clean an earlier run
        body = re.sub(r'\n*/\* >>> pool[^\n]*\*/.*?/\* <<< pool \*/\n?', '\n', body, flags=re.S)
        body = re.sub(r'[^\n]*/\* pool \*/\n', '', body)
        head, sep, mons = body.partition('\n\n')
        head += '\nParty Size: %d /* pool */' % d['size']
        if d.get('rules'): head += '\nPool Rules: %s /* pool */' % d['rules']
        for ace in d.get('aces', ()):
            mons, n = re.subn(r'(^%s @ [^\n]*\nLevel: \d+\n)' % ace, r'\1Tags: Ace /* pool */\n', mons, count=1, flags=re.M)
            assert n == 1, (tr, ace)
        # keep any trailing comment (the recycle notes) after the pool block
        tail = ''
        tm = re.search(r'\n(/\*[^\n]*\*/\n?)\s*\Z', mons)
        if tm and '>>> pool' not in tm.group(1):
            tail = tm.group(1)
            mons = mons[:tm.start()]
        mons = mons.rstrip('\n') + '\n\n/* >>> pool (tools/ashen/gen_trainer_pools.py) */\n' + '\n\n'.join(d['extra']) + '\n/* <<< pool */\n'
        if tail: mons += '\n' + tail
        body = head + sep + mons
        s = s[:m.start(2)] + body + s[m.end(2):]
        listed = len(re.findall(r'^Level: ', body, re.M))
        assert listed > d['size'], (tr, listed)
        print('%-16s pool of %d, party %d' % (tr, listed, d['size']))
    open(PARTY, 'w').write(s)


if __name__ == '__main__':
    main()
