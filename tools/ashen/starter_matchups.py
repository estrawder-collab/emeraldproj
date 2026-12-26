#!/usr/bin/env python3
"""Ashen Requiem: how each starter line matches up against every leader, Elite and the Champion (types only).

For each story fight it takes the starter's form at that fight's level cap (following its level evolutions) and the
attacking types it has LEARNED BY LEVEL-UP by then, and counts, over the leader's POKeMON:
  hits hard   the starter has a move that is super effective, or a 2x-or-better hit after STAB (x1.5)
  weak to     the leader's POKeMON has a type the starter is weak to
It knows nothing of stats, abilities, TMs or the rest of your team: it is a quick way to see whether one starter has
a much harder road than the others (docs/ashen_requiem/starters.md has the numbers of the last pass).

  python3 tools/ashen/starter_matchups.py            (from the repo root)
"""
import glob, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STARTERS = ['LITWICK', 'TINKATINK', 'SHROODLE']
LEADERS = ['DEX', 'NADIA', 'FERN', 'BRAM', 'VESPER', 'JUNO & TAL', 'OSRIC', 'SKYE', 'MARA', 'ILSE',
           'SABLE', 'MOIRA', 'VERA', 'VARRICK', 'AUREL']
CAPS = [14, 20, 26, 32, 38, 44, 50, 56, 62, 68, 75, 75, 75, 75, 75]
# species whose types come from a macro in species_info (the parser below can't follow those)
TYPE_FIX = dict(MAGNEMITE=('ELECTRIC', 'STEEL'), MAGNETON=('ELECTRIC', 'STEEL'), MAGNEZONE=('ELECTRIC', 'STEEL'),
                TOXTRICITY=('ELECTRIC', 'POISON'), TOGETIC=('FAIRY', 'FLYING'), TOGEKISS=('FAIRY', 'FLYING'),
                CLEFAIRY=('FAIRY',), CLEFABLE=('FAIRY',), AEGISLASH=('STEEL', 'GHOST'), GENESECT=('BUG', 'STEEL'))

SE = {
    'NORMAL': dict(ROCK=.5, STEEL=.5, GHOST=0),
    'FIGHTING': dict(NORMAL=2, ROCK=2, STEEL=2, ICE=2, DARK=2, FLYING=.5, POISON=.5, BUG=.5, PSYCHIC=.5, FAIRY=.5, GHOST=0),
    'FLYING': dict(FIGHTING=2, BUG=2, GRASS=2, ROCK=.5, STEEL=.5, ELECTRIC=.5),
    'POISON': dict(GRASS=2, FAIRY=2, POISON=.5, GROUND=.5, ROCK=.5, GHOST=.5, STEEL=0),
    'GROUND': dict(POISON=2, ROCK=2, STEEL=2, FIRE=2, ELECTRIC=2, BUG=.5, GRASS=.5, FLYING=0),
    'ROCK': dict(FLYING=2, BUG=2, FIRE=2, ICE=2, FIGHTING=.5, GROUND=.5, STEEL=.5),
    'BUG': dict(GRASS=2, PSYCHIC=2, DARK=2, FIGHTING=.5, FLYING=.5, POISON=.5, GHOST=.5, STEEL=.5, FIRE=.5, FAIRY=.5),
    'GHOST': dict(GHOST=2, PSYCHIC=2, DARK=.5, NORMAL=0),
    'STEEL': dict(ROCK=2, ICE=2, FAIRY=2, STEEL=.5, FIRE=.5, WATER=.5, ELECTRIC=.5),
    'FIRE': dict(BUG=2, STEEL=2, GRASS=2, ICE=2, ROCK=.5, FIRE=.5, WATER=.5, DRAGON=.5),
    'WATER': dict(GROUND=2, ROCK=2, FIRE=2, WATER=.5, GRASS=.5, DRAGON=.5),
    'GRASS': dict(GROUND=2, ROCK=2, WATER=2, FLYING=.5, POISON=.5, BUG=.5, STEEL=.5, FIRE=.5, GRASS=.5, DRAGON=.5),
    'ELECTRIC': dict(FLYING=2, WATER=2, GRASS=.5, ELECTRIC=.5, DRAGON=.5, GROUND=0),
    'PSYCHIC': dict(FIGHTING=2, POISON=2, STEEL=.5, PSYCHIC=.5, DARK=0),
    'ICE': dict(FLYING=2, GROUND=2, GRASS=2, DRAGON=2, STEEL=.5, FIRE=.5, WATER=.5, ICE=.5),
    'DRAGON': dict(DRAGON=2, STEEL=.5, FAIRY=0),
    'DARK': dict(GHOST=2, PSYCHIC=2, FIGHTING=.5, DARK=.5, FAIRY=.5),
    'FAIRY': dict(FIGHTING=2, DRAGON=2, DARK=2, POISON=.5, STEEL=.5, FIRE=.5),
}


def eff(attack, types):
    m = 1.0
    for d in set(types):
        m *= SE[attack].get(d, 1)
    return m


def read(path):
    return open(os.path.join(REPO, path), encoding='utf-8').read()


def species_data():
    """species -> (types, level evolutions [(level, target)])"""
    out = {}
    for f in sorted(glob.glob(os.path.join(REPO, 'src/data/pokemon/species_info/*.h'))):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n    \},', s, flags=re.S):
            body = m.group(2)
            t = re.search(r'\.types = MON_TYPES\(TYPE_(\w+)(?:, TYPE_(\w+))?\)', body)
            evo = re.findall(r'\{EVO_LEVEL, (\d+), SPECIES_(\w+)\}', body)
            out[m.group(1)] = (tuple(x for x in t.groups() if x) if t else None, [(int(l), sp) for l, sp in evo])
    for k, v in TYPE_FIX.items():
        out[k] = (v, out.get(k, (None, []))[1])
    return out


def move_data():
    """move -> (type, power)"""
    out = {}
    s = read('src/data/moves_info.h')
    for m in re.finditer(r'\[MOVE_(\w+)\]\s*=\s*\{(.*?)\n    \},', s, flags=re.S):
        # a value that depends on the generation setting reads "SETTING >= GEN_n ? new : old": take the new one
        p = re.search(r'\.power = ([^\n]+?),\n', m.group(2))
        t = re.search(r'\.type = ([^\n]+?),\n', m.group(2))
        if not t:
            continue
        ty = re.search(r'TYPE_(\w+)', t.group(1).split('?')[-1] if '?' in t.group(1) else t.group(1))
        power = 0
        if p:
            n = re.search(r'\d+', p.group(1).split('?', 1)[1] if '?' in p.group(1) else p.group(1))
            power = int(n.group(0)) if n else 0
        if ty:
            out[m.group(1)] = (ty.group(1), power)
    return out


def learnset(species):
    s = read('src/data/pokemon/level_up_learnsets/gen_9.h')
    name = ''.join(w.capitalize() for w in species.split('_'))
    m = re.search(r's%sLevelUpLearnset\[\] = \{(.*?)\};' % name, s, flags=re.S)
    return [(int(l), mv) for l, mv in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+), MOVE_(\w+)\)', m.group(1))]


def leader_teams():
    """trainer name -> its first (story) team as a list of species constants"""
    parts = re.split(r'^=== (\w+) ===\s*$', read('src/data/trainers.party'), flags=re.M)
    teams = {}
    for i in range(1, len(parts), 2):
        body = parts[i + 1]
        nm = re.search(r'^Name: (.*)$', body, flags=re.M)
        mons = []; cur = None
        for line in body.split('\n'):
            line = line.rstrip()
            if not line:
                cur = None
                continue
            if re.match(r'^(\w[\w ]*):', line) and not line.startswith('Level:') or line.lstrip().startswith(('/*', '*', '-')):
                continue
            if cur is None:
                head = line.split(' @')[0].strip()
                head = re.sub(r'\s*\((M|F)\)$', '', head)
                nick = re.match(r'.+ \((.+)\)$', head)
                cur = dict(sp=re.sub(r'[^A-Z0-9]+', '_', (nick.group(1) if nick else head).upper()).strip('_'), lv=0)
                mons.append(cur)
            elif line.startswith('Level:'):
                cur['lv'] = int(line.split(':')[1])
        if nm and mons:
            teams.setdefault(nm.group(1).upper(), []).append((max(m['lv'] for m in mons), i, [m['sp'] for m in mons]))
    return {k: sorted(v)[0][2] for k, v in teams.items()}


def main():
    sp = species_data(); mv = move_data(); teams = leader_teams()

    def form_at(starter, level):
        cur = starter
        while True:
            nxt = [t for l, t in sp[cur][1] if l <= level]
            if not nxt:
                return cur
            cur = nxt[0]

    def kit(starter, level):
        form = form_at(starter, level)
        chain = [starter]
        while chain[-1] != form:
            chain.append([t for l, t in sp[chain[-1]][1] if l <= level][0])
        attacks = set()
        for member in chain:          # what the line learned on the way up
            for l, m in learnset(member):
                if l <= level and mv.get(m, (None, 0))[1] > 0:
                    attacks.add(mv[m][0])
        return form, sp[form][0], sorted(attacks)

    head = '%-11s %-4s' % ('', 'cap') + ''.join(' | %-36s' % (s + ' line') for s in STARTERS)
    print(head)
    total = {s: [0, 0, 0] for s in STARTERS}
    for name, cap in zip(LEADERS, CAPS):
        row = '%-11s %-4d' % (name, cap)
        for s in STARTERS:
            form, own, attacks = kit(s, cap)
            hit = weak = 0
            for foe in teams[name]:
                ft = sp.get(foe, (None,))[0]
                if not ft:
                    sys.exit('no types for %s: add it to TYPE_FIX' % foe)
                best = max(eff(a, ft) * (1.5 if a in own else 1) for a in attacks)
                hit += best >= 2
                weak += max(eff(a, own) for a in ft) >= 2
            n = len(teams[name])
            total[s][0] += hit; total[s][1] += weak; total[s][2] += n
            row += ' | %-36s' % ('%-10s hits %d/%d hard, weak to %d' % (form.capitalize(), hit, n, weak))
        print(row)
    print()
    for s in STARTERS:
        print('%-10s line: hits %d of %d hard, weak to %d' % (s, total[s][0], total[s][2], total[s][1]))


if __name__ == '__main__':
    main()
