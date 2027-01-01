#!/usr/bin/env python3
"""Ashen Requiem: Pokedex entries in CINDERHALL's voice for the starters and the story's signature POKeMON
(re-runnable: it replaces the first `.description = COMPOUND_STRING(...)` after each species' entry in
src/data/pokemon/species_info/*.h). Four lines each, 42 characters at most AND 224 px at most in FONT_NORMAL
(the dex page's width, the limit of the test "Species dex entries fit on Pokedex Screen": 42 wide letters don't fit).
"""
import glob, re, sys
sys.path.insert(0, 'tools/ashen')
from check_desc_width import width as px

PAGE_PX = 224

DEX = {
    'SHROODLE': ['After the ASHFALL, SHROODLE moved into the',
                 'ruins of RUSTLINE. They paint marks on',
                 'doors that still read hot on a GEIGER',
                 'COUNTER, so the lost know to keep out.'],
    'GRAFAIAI': ['The scrap gangs of the BRINEWORKS keep',
                 'GRAFAIAI as lookouts. Its paint marks the',
                 'safe ways between collapsed pipes. WREN',
                 'copied her signature from one.'],
    'LITWICK': ['LITWICK drifted to CINDERHALL after the', 'ASHFALL and never left. Mourners say each', 'flame is for someone the buses did not', 'wait for. The LANTERN PRESS reads by them.'],
    'LAMPENT': ['LAMPENT haunt the CATACOMBS under the OLD',
                'QUARTER, circling the walls of names.',
                'Pilgrims claim it burns brighter when',
                'someone reads one of the names aloud.'],
    'CHANDELURE': ['Its flames do not burn the living. Over',
                   'the CORE they burn green. The COVENANT',
                   'reads that as a sign. The coroner reads',
                   'it as contamination.'],
    'TINKATINK': ['Children in RUSTLINE trade TINKATINK as',
                  'hammer-mates. It knocks on old pipes to',
                  'find leaks. Its tapping is how the yard',
                  'knows the night shift is over.'],
    'TINKATUFF': ['TINKATUFF strip the dead cars of the CORE',
                  'SHUTTLE line for steel. Each hammer is',
                  'beaten from a different wreck. Nobody',
                  'has asked them to stop.'],
    'TINKATON': ['NADIA\'s crew swear a TINKATON once',
                 'flattened a HALCYON assessor\'s car with',
                 'one swing. His report blamed hail. No',
                 'one in RUSTLINE corrected him.'],
    'ARCANINE': ['Families in OLD CINDERHALL kept ARCANINE',
                 'as house guards. Some are said to still',
                 'sit at doors that have not opened in',
                 'eight years.'],
    'EEVEE': ['Abandoned EEVEE adapt to whatever the',
              'burn zone gives them. The SALTGATE kennel',
              'says an EEVEE that has waited long',
              'enough will choose its own family.'],
    'ROTOM': ['HALCYON NET ran on ROTOM wired into the',
              'city\'s terminals. When the RELAY went',
              'dark, they stayed in the machines. Some',
              'still answer to the old passwords.'],
    'MAGEARNA': ['A unit stamped PROPERTY OF A. THANE was',
                 'found in the RELAY vault. It holds a',
                 'recording it plays for no one. Its',
                 'heart is older than the CORE.'],
    'AEGISLASH_SHIELD': ["ILSE's AEGISLASH stood at the CORE's", 'control housing the night of the ASHFALL.', 'It raises its shield to any HALCYON coat', 'and lowers it for no one else.'],
    'MAGNEZONE': ['HALCYON fitted MAGNEZONE to its pylons',
                  'to steady the grid. Survivors say they',
                  'hummed a warning at 03:10. The tone was',
                  'logged as interference.'],
    'LARVITAR': ['LARVITAR eat the glassy sand of the',
                 'GLASSFIELDS and grow fast on it. The lab',
                 'in GARDENSHADE would like to know why,',
                 'and would rather not find out.'],
    'TYRANITAR': ['A TYRANITAR held the road at the CORE',
                  'rim while the cement trucks waited.',
                  'CORIN raised his from a LARVITAR he dug',
                  'out of the GLASSFIELDS ash.'],
    'GENESECT': ['Rebuilt in a HALCYON lab from a fossil',
                 'and a security budget. Its cannon runs',
                 'on the same coolant that was drained',
                 'into the MIREWOOD.'],
    'HO_OH': ['The COVENANT preaches that HO-OH rose',
              'from the fire of the KINDLING and will',
              'return when the city has burned clean.',
              'Some who saw it stopped arguing.'],
    'CELEBI': ['Where the soil was sealed and cleaned,',
               'the first CELEBI sightings followed. The',
               'LANTERN PRESS printed a photo: blurry,',
               'green, unmistakable.'],
    'SUICUNE': ['SUICUNE was seen on the SPILLWAY before',
                'the ASHFALL, filtering the runoff. Some',
                'think it stayed to keep the bay alive.',
                'The bay is still alive.'],
    'PECHARUNT': ['PECHARUNT surfaced in the MIREWOOD after',
                  'the coolant was dumped. Its shell glows',
                  'faintly. FERN keeps samples, and keeps',
                  'them well away from the clinic.'],
    'DARKRAI': ['Detainees at the HOLDING CAMP woke from',
                'the same dream on the fortieth night.',
                'The cantor says it was DARKRAI. The camp',
                'logs say nothing at all.'],
    'HEATRAN': ['HEATRAN nests where the old town\'s gas',
                'mains melted. The ash around OLD',
                'CINDERHALL stays warm all winter, and',
                'nothing grows in it.'],
    'LUGIA': ['Harbor crews say LUGIA circled the bay the', 'week before the ASHFALL and would not come', 'near the Spire. The harbormaster wrote it', 'down. Nobody read the log.'],
    'FLOATZEL': ["DEX HARROW's FLOATZEL hauled ferry", 'lines in SALTGATE before the docks', 'closed. It still circles the harbor at', 'dawn, checking every mooring.'],
    'KLINKLANG': ['The rail yard runs on KLINKLANG gears.', 'NADIA keeps hers greased with oil', 'drained from the dead CORE SHUTTLE', 'cars. It never misses a turn.'],
    'LILLIGANT_HISUI': ['The one flower that came back to', 'GARDENSHADE. FERN says its petals', 'fold shut when the soil reads hot,', 'so it doubles as her warning bell.'],
    'TORKOAL': ['Foundry crews in THE KILN keep TORKOAL', 'to fire the furnaces. Since the ASHFALL', 'they say its smoke has smelled', 'different. Nobody likes to say how.'],
    'HATTERENE': ["VESPER's HATTERENE reads the feelings", 'in a room. Near the CORE it goes', 'quiet and pulls its brim low, as if', 'something there is still grieving.'],
    'TOXTRICITY_AMPED': ['Brineworks street bands plug', 'TOXTRICITY into dead amplifiers.', "JUNO and TAL's pair powered half the", 'district the winter the grid failed.'],
    'GOLURK': ['Golems like GOLURK were built to guard', 'the dead. The one in the OLD QUARTER', "cathedral has stood at OSRIC's side", 'since the funerals began.'],
    'CORVIKNIGHT': ["SKYE's CORVIKNIGHT flew rescue runs", 'over the burn zone for forty days.', 'The Skyway counts the families it', 'carried out: one hundred and six.'],
    'METAGROSS': ['HALCYON security breeds METAGROSS for', 'their minds: four brains, one', "contract. CALLOWAY's never forgets", 'a face, or a debt.'],
    'CERULEDGE': ['The COVENANT says CERULEDGE wears the', 'armour of those who fell in the', 'fire. SISTER MAELIS will not say', 'whose hers belonged to.'],
    'ZOROARK': ["Police chief SABLE's ZOROARK walked the", 'cordon in a hundred faces. The night of', "the ASHFALL it wore a HALCYON guard's.", 'Nobody asked it why.'],
    'DUSKNOIR': ['Mourners say DUSKNOIR guides the', "dead. The coroner's has not left her", 'office since the night she signed', 'four hundred and twelve names.'],
    'BAXCALIBUR': ["VERA cooled the CORE's backup", "turbines with BAXCALIBUR's breath.", 'The one-key safety was her design.', 'She has not used the dragon since.'],
    'SALAMENCE': ['The air force grounded every flight', 'over CINDERHALL that night except', "one. VARRICK's SALAMENCE was the", 'escort. He will not say for whom.'],
    'PELIPPER': ['PELIPPER carried messages between', 'the camps after the phones died. Some', 'still land on old porches with', 'nothing in their bills, out of habit.'],
    'GRIMER': ['GRIMER thrive in the runoff ditches', 'below the PURIFICATION TOWER. The', 'BRINEWORKS calls them the cleanup', 'crew. The tower calls them a problem.'],
    'NOCTOWL': ['NOCTOWL nest in the burnt orchards.', 'Farmers say one hoots twice for a', 'safe night and once for a hot one,', 'and the GEIGER COUNTER agrees.'],
    'QUAGSIRE': ["QUAGSIRE wallow in the MIREWOOD's", "black pools without a care. FERN's", 'aide tests their slime: it soaks up', 'more poison than any filter.'],
    'TRUBBISH': ['Whole streets of evacuated homes left', 'their rubbish behind. TRUBBISH moved', "in. HALCYON's renewal plan lists", "them as 'pre-existing tenants'."],
    'SALANDIT': ['SALANDIT bask on the hot slag of the', 'GLASSFIELDS. Their gas makes the', 'glass hum at night. Travellers who', 'follow the sound are seldom found.'],
    'BANETTE': ['Toys left in the burnt houses of OLD', 'CINDERHALL became BANETTE. They', 'wander the streets looking for', 'children who never came back.'],
    'MURKROW': ['MURKROW steal anything that shines', 'from the wreckage. Scavengers say if', 'you lost a ring the night of the ASHFALL,', 'there is a nest that has it.'],
    'HAUNTER': ['HAUNTER drift through the CATACOMBS', 'reading the names on the walls. The', "keeper swears they've learned them", 'all, and mouth them in the dark.'],
    'LARVESTA': ['LARVESTA hatch in the ash near the', 'CORE, where nothing else can. The', 'COVENANT calls them the first sign', 'the land is ready to burn clean.'],
    'KLINK': ["Loose KLINK roll through RUSTLINE's", 'yard, looking for a machine to join.', "Wren's uncle swears one restarted", 'the workshop generator on its own.'],
    'ROLYCOLY': ['ROLYCOLY roll along the OLD HIGHWAY', 'picking up coal dust from the', 'wrecks. Stokers in THE KILN trade', 'berries for them in a cold snap.'],
    'SLUGMA': ['SLUGMA crawled out of the cooling', 'slag after the ASHFALL and never cooled', 'down. Children dare each other to', 'touch one. Nobody wins the dare.'],
    'SKARMORY': ['SKARMORY roost on the toppled pylons', 'of PYLON WALK. Their steel feathers', 'keep the scavengers honest, and the', 'copper wire where it is.'],
    'PHANTUMP': ['Where a child was lost in the fire,', 'HOLLOW WOOD grows a PHANTUMP, the', 'hermit says. There are a great many', 'of them in the hollow now.'],
    'SHIINOTIC': ['SHIINOTIC light the MIREWOOD at', 'night. The glow is pretty, and', 'drains the strength of anyone who', 'stops to admire it. Keep walking.'],
    'DRIFBLIM': ['DRIFBLIM drift over the SKYWAY', 'towers in the evening wind. Locals', 'tie messages to their strings for', "those who left and didn't return."],
}


_NAMES = None


def species_caps(w):
    """a species name written in mixed case ("Absol", "Volcarona's") is written in capitals, the way the game draws
    POKeMON names with OPTION > NAMES UPPER (and Title turns them back into "Absol"), so the width check is right"""
    global _NAMES
    if _NAMES is None:
        _NAMES = set()
        for f in glob.glob('src/data/pokemon/species_info/*.h'):
            _NAMES.update(n.lower() for n in re.findall(r'\.speciesName = _\("([A-Za-z]+)"\)', open(f).read()))
    m = re.match(r"([A-Z][a-z]+)(.*)$", w)
    if m and m.group(1).lower() in _NAMES:
        return m.group(1).upper() + m.group(2)
    return w


def wrap(words, width=42):
    """greedy lines of at most `width` characters and PAGE_PX pixels"""
    lines, cur = [], ''
    for w in map(species_caps, words.split(' ')):
        t = (cur + ' ' + w) if cur else w
        if cur and (len(t) > width or px(t) > PAGE_PX):
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def fit_page(sp, lines):
    """a hand-wrapped entry with a line wider than the page is wrapped again, from its words"""
    if all(px(l) <= PAGE_PX for l in lines):
        return lines
    again = wrap(' '.join(l for l in lines if l))
    assert len(again) <= 4, (sp, again)
    return (again + [''] * 4)[:4]


def wild_entries():
    """round 6: the rest of the wild POKeMON, from dex_wild_notes.NOTES + where wild_encounters.json puts them"""
    import json
    from dex_wild_notes import NOTES, PLACES
    w = json.load(open('src/data/wild_encounters.json'))
    ours = json.load(open('data/maps/map_groups.json'))['gMapGroup_AshenRequiem']
    name = {'MAP_' + re.sub(r'(?<!^)([A-Z])', r'_\1', o).upper(): o.split('_')[0] for o in ours}
    name.update({'MAP_ROUTE115': 'NorthReach', 'MAP_ROUTE119': 'Mirewood', 'MAP_ROUTE116': 'OldCinderhall'})
    hab = {}
    for g in w['wild_encounter_groups']:
        for e in g['encounters']:
            if e.get('map') not in name: continue
            for k, v in e.items():
                if isinstance(v, dict) and 'mons' in v:
                    for mm in v['mons']:
                        lst = hab.setdefault(mm['species'][8:], [])
                        pl = PLACES.get(name[e['map']])
                        if pl and pl not in lst: lst.append(pl)
    out = {}
    for sp, note in NOTES.items():
        if sp in DEX: continue
        note = note.replace('POKe', 'POK\u00e9')
        places = hab.get(sp, [])
        for n in (2, 1, 0):
            tail = (' Found on ' + (' and '.join(places[:n])) + '.') if n and len(places) >= n else ''
            lines = wrap(note + tail)
            if len(lines) <= 4: break
        assert len(lines) <= 4, (sp, lines)
        out[sp] = (lines + [''] * 4)[:4]
    return out


def main():
    for sp in list(DEX): DEX[sp] = fit_page(sp, DEX[sp])
    DEX['AEGISLASH_BLADE'] = DEX['AEGISLASH_SHIELD']
    for sp, lines in wild_entries().items(): DEX[sp] = lines
    from dex_more_notes import MORE     # round 7: gifts, trade evolutions, legendaries, Wonder Trade favourites
    from dex_evo_notes import EVO       # round 10: the evolved forms of the wild POKeMON
    MORE = dict(MORE, **{k: v for k, v in EVO.items() if k not in MORE})
    from dex_gen1_notes import GEN1     # round 11: Kanto species (WONDER TRADE / MON TOOLS) + the wild-family gaps
    MORE = dict(MORE, **{k: v for k, v in GEN1.items() if k not in MORE})
    from dex_gen23_notes import GEN23   # round 12: Johto + Hoenn species that still had vanilla text
    MORE = dict(MORE, **{k: v for k, v in GEN23.items() if k not in MORE})
    from dex_gen456_notes import GEN456  # round 13: Sinnoh, Unova, Kalos
    from dex_gen789_notes import GEN789  # round 13: Alola, Galar, Paldea
    MORE = dict(MORE, **{k: v for k, v in GEN456.items() if k not in MORE})
    MORE = dict(MORE, **{k: v for k, v in GEN789.items() if k not in MORE})
    for sp, note in MORE.items():
        if sp in DEX: continue
        lines = wrap(note)
        assert len(lines) <= 4, (sp, lines)
        DEX[sp] = (lines + [''] * 4)[:4]
    files = sorted(glob.glob('src/data/pokemon/species_info/*.h'))
    srcs = {f: open(f).read() for f in files if not f.endswith('shared_dex_text.h')}
    # species whose forms take their text through a macro (g##form##PokedexText): every form's shared text gets the note
    SHARED_ALL = {
        'SILVALLY': ['gSilvallyNormalPokedexText', 'gSilvallyMemoryPokedexText'],
        'MINIOR': ['gMiniorMeteorPokedexText', 'gMiniorCorePokedexText'],
        'ALCREMIE': ['gAlcremie%sPokedexText' % c for c in ('VanillaCream', 'RubyCream', 'MatchaCream', 'MintCream',
                     'LemonCream', 'SaltedCream', 'RubySwirl', 'CaramelSwirl', 'RainbowSwirl')],
        'OGERPON': ['gOgerpon%sMaskPokedexText' % c for c in ('Teal', 'Wellspring', 'Hearthflame', 'Cornerstone')],
    }
    for sp, lines in DEX.items():
        if sp in SHARED_ALL:
            body = '\n'.join('    "%s%s"' % (l.replace('"', '\\"'), '\\n' if k < 3 else '') for k, l in enumerate(lines))
            sh = 'src/data/pokemon/species_info/shared_dex_text.h'
            t = srcs.get(sh) or open(sh).read()
            for name in SHARED_ALL[sp]:
                dd = re.search(r'const u8 %s\[\] = _\(\n.*?\);' % name, t, re.S)
                assert dd, name
                t = t[:dd.start()] + 'const u8 %s[] = _(\n' % name + body + ');' + t[dd.end():]
            srcs[sh] = t
            continue
    for sp, lines in DEX.items():
        if sp in SHARED_ALL:
            continue
        assert len(lines) == 4 and all(len(l) <= 42 for l in lines), (sp, [len(l) for l in lines])
        assert all(px(l) <= PAGE_PX for l in lines), (sp, [px(l) for l in lines])
        body = '\n'.join('            "%s%s"' % (l.replace('"', '\\"'), '\\n' if k < 3 else '') for k, l in enumerate(lines))
        done = False
        exact = any(re.search(r'\[SPECIES_%s\]\s*=' % sp, s) for s in srcs.values())
        for f, s in srcs.items():
            m = re.search(r'\[SPECIES_%s\]\s*=' % sp, s) if exact else re.search(r'\[SPECIES_%s_\w+\]\s*=' % sp, s)
            if not m: continue
            nxt = re.compile(r'\[SPECIES_\w+\]\s*=').search(s, m.end())
            end = nxt.start() if nxt else len(s)
            d = re.compile(r'\.description = COMPOUND_STRING\(\n.*?\),', re.S).search(s, m.end(), end)
            if d:
                srcs[f] = s[:d.start()] + '.description = COMPOUND_STRING(\n' + body + '),' + s[d.end():]
            else:  # a shared text (e.g. Genesect's macro): edit its definition
                g = re.search(r'g\w+PokedexText', s[m.end():end]) or re.search(r'%s_SPECIES_INFO' % sp, s[m.end():end])
                name = g.group(0) if g and g.group(0).endswith('PokedexText') else 'g%sPokedexText' % sp.title().replace('_', '')
                sh = 'src/data/pokemon/species_info/shared_dex_text.h'
                t = srcs.get(sh) or open(sh).read()
                dd = re.search(r'const u8 %s\[\] = _\(\n.*?\);' % name, t, re.S)
                if not dd: print('  no shared text for', sp); break
                srcs[sh] = t[:dd.start()] + 'const u8 %s[] = _(\n' % name + body.replace('            ', '    ') + ');' + t[dd.end():]
            done = True
            break
        if not done: print('  no entry for', sp); continue
    for f, s in srcs.items(): open(f, 'w').write(s)
    print('%d dex entries written' % len(DEX))


if __name__ == '__main__':
    main()
