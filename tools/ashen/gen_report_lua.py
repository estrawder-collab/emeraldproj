"""gen_report_lua.py — write tools/ashen/AshenReport.lua, the playtesters' one-button bug reporter (BizHawk, mGBA 0.10+).

Run from the repo root AFTER a build (it reads pokeemerald.map + pokeemerald.gba): the RAM addresses it needs move between
builds. One press (a keyboard key the Stream Deck sends, or L + R + SELECT held) writes a screenshot, a savestate and a
text report (map, position, story, party, battle, the last message, nearby people, raw pointers) into AshenReports/.

    python3 tools/ashen/gen_report_lua.py [BUILD_LABEL]
"""
import hashlib, json, re, struct, sys

BUILD = sys.argv[1] if len(sys.argv) > 1 else 'dev'
ROM = open('pokeemerald.gba', 'rb').read()
SHA = hashlib.sha1(ROM).hexdigest()

syms, sections = {}, {}
for line in open('pokeemerald.map'):
    m = re.match(r'\s+0x([0-9a-f]{8})\s+(\w+)\s*$', line)
    if m:
        syms[m.group(2)] = int(m.group(1), 16)
    m = re.match(r'\s*\.(bss|sbss)\s+0x([0-9a-f]{8})\s+0x[0-9a-f]+\s+src/(\w+)\.o', line)
    if m:
        sections[(m.group(3), m.group(1))] = int(m.group(2), 16)

def S(name):
    return syms[name]

def rom32(addr):
    return struct.unpack_from('<I', ROM, addr - 0x08000000)[0]

# The global script context is the second static in script.c's .bss (after the u8 status, padded to 8 bytes:
# checked against a running script, see the commit that added this tool).
SCRIPT_CTX = sections[('script', 'bss')] + 8

# Build fingerprint: 16 ROM words spread over the used part of the ROM (any rebuild that moves code changes some).
used = len(ROM.rstrip(b'\xff'))
FP = [0x08000000 + ((used // 17) * (i + 1) & ~3) for i in range(16)]
FPV = [rom32(a) for a in FP]

# Names.
def pretty(const, prefix):
    s = const[len(prefix):].replace('_', ' ').title()
    return s

charmap = {}
for line in open('charmap.txt', encoding='utf-8'):
    m = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", line)
    if m and int(m.group(2), 16) not in charmap:
        charmap[int(m.group(2), 16)] = m.group(1)
charmap[0x00] = ' '
charmap[0x39] = ' '      # the non-breaking space between a trainer's class and name (charmap.txt calls it '~')

# Species numbers, read the way the compiler reads the enum: a member with no value is the one before + 1 (the
# Cinderhall species in the custom range are written like that), and a member can be set to an earlier member.
species, spvalue, spnext = {}, {}, -1
for line in open('include/constants/species.h'):
    m = re.match(r'\s+(SPECIES_\w+)\s*(?:=\s*(\w+)\s*)?,', line)
    if not m:
        continue
    if m.group(2) is None:
        spnext += 1
    elif m.group(2).isdigit():
        spnext = int(m.group(2))
    elif m.group(2) in spvalue:
        spnext = spvalue[m.group(2)]
    else:
        continue
    spvalue[m.group(1)] = spnext
    if m.group(1) not in ('SPECIES_CUSTOM_START', 'SPECIES_CUSTOM_END'):
        species.setdefault(spnext, m.group(1))
spname = {}
import glob
for fn in glob.glob('src/data/pokemon/species_info/*.h'):
    cur = None
    for line in open(fn, encoding='utf-8'):
        m = re.match(r'\s+\[(SPECIES_\w+)\]\s*=', line)
        if m:
            cur = m.group(1)
        m = re.search(r'\.speciesName\s*=\s*_\("([^"]*)"\)', line)
        if m and cur:
            spname.setdefault(cur, m.group(1))
SPECIES = {n: spname.get(c, pretty(c, 'SPECIES_')) for n, c in species.items()}

items = {}
for line in open('include/constants/items.h'):
    m = re.match(r'\s+(ITEM_\w+)\s*=\s*(\d+),', line)
    if m:
        items.setdefault(int(m.group(2)), m.group(1))
itname, cur = {}, None
for line in open('src/data/items.h', encoding='utf-8'):
    m = re.match(r'\s+\[(ITEM_\w+)\]\s*=', line)
    if m:
        cur = m.group(1)
    m = re.search(r'\.name\s*=\s*(?:ITEM_NAME|_)\("([^"]*)"\)', line)
    if m and cur:
        itname.setdefault(cur, m.group(1))
ITEMS = {n: itname.get(c, pretty(c, 'ITEM_')) for n, c in items.items() if n}

tconst = {}
for line in open('include/constants/opponents.h'):
    m = re.match(r'#define\s+(TRAINER_\w+)\s+(\w+)', line)
    if m:
        v = m.group(2)
        tconst[m.group(1)] = int(v) if v.isdigit() else tconst.get(v)
tnames, cur = {}, None
for line in open('src/data/trainers.party', encoding='utf-8'):
    m = re.match(r'=== (TRAINER_\w+) ===', line)
    if m:
        cur = m.group(1)
    m = re.match(r'Name:\s*(.*)', line)
    if m and cur and tconst.get(cur) is not None:
        tnames[tconst[cur]] = '%s (%s)' % (m.group(1).strip(), cur)
        cur = None

groups = json.load(open('data/maps/map_groups.json'))
GROUP = groups['group_order'].index('gMapGroup_AshenRequiem')
MAPS = groups['gMapGroup_AshenRequiem']
def mpretty(n):
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', n).replace('_', ' - ')

STORY = ['ferry', 'pier', 'after Corin', 'got the POKeDEX', 'badge 1', 'met Wren in Rustline', "found the parent's ID",
         'badge 2', 'past the Rustline west checkpoint', 'Wren in Gardenshade', 'badge 3', "got Fern's soil report",
         "Bram opened Rustline's north gate", 'Kiln clinic pledge scene', "got Voss's burn manifest", 'badge 4',
         'beat Corin in Lanternrow', 'gave the manifest to the Press', 'badge 5', 'saw the Core flashback',
         "Vesper's aftermath", 'Brineworks arrival', 'beat Corin in the Purification Tower', 'badge 6',
         'Osric at the Old Quarter gate', 'Maelis showed the control log', 'badge 7', "Calloway's invitation",
         'monorail collapse', "Skye's rescue", 'badge 8', "Wren's plan at the Spire", 'lobby guard drawn off',
         'took the Renewal Plan', 'badge 9', 'beat Corin at the Core rim', "badge 10 (Ilse's confession)",
         'Champion', "Wren's epilogue", 'Requiem choice made']

def lstr(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def ltable(d):
    return '{' + ', '.join('[%d]=%s' % (k, lstr(v)) for k, v in sorted(d.items())) + '}'

A = dict(
    SB1=S('gSaveBlock1Ptr'), SB2=S('gSaveBlock2Ptr'), MAIN=S('gMain'), LOCALTIME=S('gLocalTime'),
    STRVAR4=S('gStringVar4'), BATTLESTR=S('gDisplayedStringBattle'), OBJEVENTS=S('gObjectEvents'), BATTLEMONS=S('gBattleMons'), BATTLERS=S('gBattlersCount'),
    BATTLETYPE=S('gBattleTypeFlags'), TRAINERPARAM=S('gTrainerBattleParameter'), LASTTALKED=S('gSpecialVar_LastTalked'),
    PARTYPTR=rom32(S('gPlayerPartyPtr')), PARTYCOUNTPTR=rom32(S('gPlayerPartyCountPtr')),
    # expansion 1.18 removed gEnemyParty: the first opponent's party is gParties[B_TRAINER_OPPONENT_A] (100-byte mons)
    ENEMYPTR=(rom32(S('gEnemyPartyPtr')) if 'gEnemyPartyPtr' in syms else S('gParties') + 6 * 100),
    ENEMYCOUNTPTR=(rom32(S('gEnemyPartyCountPtr')) if 'gEnemyPartyCountPtr' in syms else S('gPartiesCount') + 1),
    SCRIPTCTX=SCRIPT_CTX, CB2_OVERWORLD=S('CB2_Overworld') | 1, CB2_BATTLE=S('BattleMainCB2') | 1,
)
addr_lines = '\n'.join('A.%s = 0x%08x' % (k, v) for k, v in A.items())
CB2 = {}
for n in ['CB2_Overworld', 'BattleMainCB2', 'CB2_BagMenuRun', 'CB2_UpdatePartyMenu', 'CB2_Pokedex', 'CB2_TrainerCard',
          'CB2_Pokemon_Storage_System', 'CB2_OptionsMenu', 'CB2_BuyMenu', 'CB2_UpdateNamingScreen', 'CB2_MainMenu',
          'CB2_InitTitleScreen', 'CB2_TitleScreenRun', 'CB2_EvolutionSceneUpdate', 'CB2_HallOfFame', 'CB2_ShowCredits',
          'CB2_MoveRelearnerMain', 'CB2_ReturnToField', 'CB2_LoadMap', 'CB2_DoChangeMap', 'MainCB2', 'MainCB2_Intro',
          'CB2_FlyMap', 'CB2_RegionMap', 'CB2_DexNav', 'CB2_AshenStatEditor']:
    if n in syms:
        CB2[syms[n] | 1] = n

# Every source file's stretch of code in the ROM (start, size, name), from the linker map: a report can then name the file
# its screen's main callback lives in even when the callback itself is not in the short list above.
CODE = []
for line in open('pokeemerald.map', errors='replace'):
    m = re.match(r'^ \.text\s+0x0*(8[0-9a-f]{6})\s+0x([0-9a-f]+)\s+src/([\w/]+)\.o\s*$', line)
    if m and int(m.group(2), 16):
        CODE.append((int(m.group(1), 16), int(m.group(2), 16), m.group(3)))
CODE.sort()
assert len(CODE) > 200, len(CODE)

def ltable_hex(d):
    return '{' + ', '.join('[0x%08x]=%s' % (k, lstr(v)) for k, v in sorted(d.items())) + '}'

lua = open('tools/ashen/report_template.lua', encoding='utf-8').read()
for k, v in {
    '@@BUILD@@': BUILD, '@@SHA@@': SHA, '@@ADDRS@@': addr_lines,
    '@@FP@@': '{' + ', '.join('{0x%08x, 0x%08x}' % p for p in zip(FP, FPV)) + '}',
    '@@MAPS@@': '{' + ', '.join('[%d]=%s' % (i, lstr(mpretty(n))) for i, n in enumerate(MAPS)) + '}',
    '@@GROUP@@': str(GROUP), '@@STORY@@': '{' + ', '.join('[%d]=%s' % (i, lstr(s)) for i, s in enumerate(STORY)) + '}',
    '@@CHARS@@': ltable(charmap), '@@SPECIES@@': ltable(SPECIES), '@@ITEMS@@': ltable(ITEMS),
    '@@TRAINERS@@': ltable(tnames), '@@CB2@@': ltable_hex(CB2),
    '@@CODE@@': '{' + ', '.join('{0x%08x, %d, %s}' % (a, n, lstr(f)) for a, n, f in CODE) + '}',
}.items():
    lua = lua.replace(k, v)
assert '@@' not in lua
open('tools/ashen/AshenReport.lua', 'w', encoding='utf-8').write(lua)
print('wrote tools/ashen/AshenReport.lua for', BUILD, SHA[:8], '(%d KB)' % (len(lua) // 1024))
