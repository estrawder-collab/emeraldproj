#!/usr/bin/env python3
"""Ashen Requiem: the FIELD JOURNAL (key item 894, re-runnable; data/scripts/ashen_journal.inc).

Using it opens a chapter menu (LETTERS / WITNESSES / THE NIGHT SHIFT / HALCYON PAPERS / THE NAMES); each chapter lists only
the entries you have found, and picking one shows a short note of what it said. The landlady gives it with the
Pokedex (story 2 -> 3), and saves past that get it on their next talk with her. Conditions read the quests' own state:
VAR_ASHEN_LETTERS bits (AshenLetterTest), VAR_ASHEN_INQUIRY bits (AshenInquiryTest), flags and VAR_ASHEN_STORY.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_newcomers
import gen_wynne_notes
NEW_KINDS = len(gen_newcomers.KINDS)      # HAWSER's list: the ledger's THE NEW KINDS line names the same number

text, BLUE = gl.text, gl.BLUE
P = 'AshenJournal'


def letter(i): return ('setvar VAR_0x8004, %d\n\tspecial AshenLetterTest\n\tgoto_if_eq VAR_RESULT, FALSE' % i)
def witness(i): return ('setvar VAR_0x8004, %d\n\tspecial AshenInquiryTest\n\tgoto_if_eq VAR_RESULT, FALSE' % i)
def flag(f): return 'goto_if_unset %s,' % f
def story(n): return 'goto_if_lt VAR_ASHEN_STORY, %d,' % n


# chapter -> [(menu label, condition (script line ending in a jump to the skip label), note paragraphs)]
CHAPTERS = [
    ('LETTERS', [
        ('To MRS. ODELL', letter(0), ['From TOMAS, CORE maintenance: home Thursday, doubles until the vents are fixed.', 'He never came home.']),
        ('To MAE', letter(1), ['From JORAN, welding crew: the alarm panel was "down for maintenance" that week.']),
        ('To BROTHER AMMON', letter(2), ['From a HALCYON clerk, "E.": they shredded the inspection reports the day before the ASHFALL.']),
        ('To SIGNALMAN PIKE', letter(3), ['A rail rota: a double shift on the express line, 03:00 to 07:00. It never reached him.']),
        ('To SMITH TOVE', letter(4), ['An apprentice\'s bellows design. "Can we build it Monday, boss?"']),
        ('To OLD ROWAN', letter(5), ['Blue tomato seeds from his sister\'s allotment. Still sealed.']),
        ('To CONDUCTOR AMSEL', letter(6), ['CORE SHUTTLE operations: service suspended after the 02:30 run. They knew at half past two.']),
        ('The last letter', flag('FLAG_ASHEN_LETTERS_DONE'), ['To your family, posted the evening before: the vents acting up, nobody listening. Pancakes on Sunday.']),
    ]),
    ('WITNESSES', [
        ('DORA, signals', witness(0), ['The shuttle board read ALL CLEAR all night. The last trip left at 02:30. No stop order came.']),
        ('HUGH, engineer', witness(1), ['Coolant pressure fell off a cliff at 02:51. HALCYON took the logbook next morning.']),
        ('NELL, farmer', witness(2), ['No sirens, before or after. A bang at 03:12 and a white sky.']),
        ('ABEL, sexton', witness(3), ['412 death certificates, signed in one night. Every one says "fire."']),
        ('RHYS, stoker', witness(4), ['Three days after, the furnace crews burned boxes of CORE maintenance records. One page survived: FAILED.']),
        ('OONA, keyclerk', witness(5), ['The DIRECTOR\'S KEY went out at 02:58 and came back at 03:20.']),
        ('SOLANGE\'s file', 'setvar VAR_0x8004, 14\n\tspecial AshenInquiryTest\n\tgoto_if_eq VAR_RESULT, FALSE',
         ['He knew. He went down there, came back eight minutes after, and nobody stopped him. Filed with the PRESS.']),
    ]),
    ('THE NIGHT SHIFT', [
        ('Dad\'s ID', story(6), ['Found in the wrecked CORE SHUTTLE car in RUSTLINE: your dad\'s night-shift maintenance ID. "THEY KNEW" scratched on the back.']),
        ('The vision', story(19), ['VESPER\'s reading: your mom at the console, trying to vent the CORE, and your dad following her down into the pit. The safeties locked under "the DIRECTOR\'S KEY."']),
        ('Notebook page 1', flag('FLAG_ASHEN_PAGE_1'), ['A page from your mom\'s notebook, found in the shuttle wreck.']),
        ('Notebook page 2', flag('(FLAG_ASHEN_PAGE_1+1)'), ['A page from your mom\'s notebook, found at the CORE\'s control housing.']),
        ('Notebook page 3', flag('(FLAG_ASHEN_PAGE_1+2)'), ['A page from your mom\'s notebook, found in the SUNKEN INTAKE.']),
        ('Notebook page 4', flag('(FLAG_ASHEN_PAGE_1+3)'), ['A page from your mom\'s notebook, found at the UNDERTOW berth.']),
        ('The recorder', flag('FLAG_ASHEN_FOUND_RECORDER'), ['The CORE\'s control recorder, cemented into a HALCYON crate: your mom\'s last words, and the order that overrode them.']),
        ('The desk letter', flag('FLAG_ASHEN_HOME_LETTER'), ['On the desk at home, 02:50 that night. The last thing your mom wrote.']),
    ]),
    ('HALCYON PAPERS', [
        ('Soil report', story(11), ['OKONKWO\'s lab in GARDENSHADE: the soil isn\'t burnt. It\'s irradiated.']),
        ('Burn manifest', story(14), ['VOSS\'s manifest from the FURNACE TUNNELS: what HALCYON burned, and when.']),
        ('Control log', story(25), ['Shown by SISTER MAELIS in the CATACOMBS: a manual override at 03:12, keyed by DIRECTOR\'S KEY: A. THANE.']),
        ('Renewal Plan', story(33), ['From the Director\'s desk: the CINDERHALL RENEWAL PLAN, dated six months before the ASHFALL.']),
        ('Shuttle log', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 0\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['Nobody schedules maintenance for half past two in the morning. They cleared the line first.']),
        ('Raw soil data', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 1\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['The KILN\'s WELLNESS OFFICE saw this reading. They signed something else.']),
        ('Airspace order', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 2\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['That\'s an hour before 03:12. Someone cleared the sky before there was a fire to fly over.']),
        ('Siren grid', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 3\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['The sirens didn\'t fail. They were switched off, an hour early, from this floor.']),
        ('Spire feed', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 4\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['The CORE never went dark. It\'s still feeding the SPIRE. And something down there is still being kept in.']),
        ('Deep outfall', 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, 5\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,', ['HALCYON drained the swamp to keep whatever sleeps in the CORE asleep.']),
        ('Thane\'s letter', flag('FLAG_ASHEN_RESIDENCE_LETTER'), ['Unsent, in the THANE RESIDENCE. Addressed to MARA.']),
    ]),
    ('UNREDACTED LOG', [   # the sanitized POKeDEX (gen_wynne_notes.py): an entry comes back with its ARCHIVE partition
    ] + [(fam, 'setvar VAR_0x8005, VAR_ASHEN_ARCHIVE\n\tsetvar VAR_0x8004, %d\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE,' % clue,
          ['POK\u00e9DEX entry restored from the %s. HALCYON had it as: "%s"' % (gen_wynne_notes.CLUE_FILE[clue].lower(), reg.split(': ', 1)[1])])
         for clue, fam, reg in sorted(gen_wynne_notes.RESTORED)]),
    ('THE NAMES', [
        ('Chalk lists', 'special AshenJournalNamesCount\n\tgoto_if_eq VAR_RESULT, 0,',
         ['Lists of the dead chalked on walls across the burn zone. You have copied {STR_VAR_1} of the twelve.']),
    ]),
    ('LEDGER', [     # round 8: every side quest's progress (AshenLedgerCount, src/ashen_letters.c)
        ('THE LAST POST', flag('FLAG_ASHEN_LETTERS_STARTED'), ['{STR_VAR_1} of GALE\'s 7 letters delivered.'], 'setvar VAR_0x8004, 0\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE STRAYS', 'setvar VAR_0x8004, 15\n\tspecial AshenStrayTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of BRIGID\'s 6 strays tagged and sent home.'], 'setvar VAR_0x8004, 1\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE INQUIRY', witness(15), ['{STR_VAR_1} of SOLANGE\'s 6 witness statements taken.'], 'setvar VAR_0x8004, 2\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('BEFORE', 'goto_if_eq VAR_ASHEN_PHOTOS, 0,', ['{STR_VAR_1} of INES\'s 6 prints recovered.'], 'setvar VAR_0x8004, 3\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE RETURN', 'setvar VAR_0x8004, 15\n\tspecial AshenReturnTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of ODALYS\'s 6 returning kinds caught.'], 'setvar VAR_0x8004, 4\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE 412 NAMES', 'special AshenJournalNamesCount\n\tgoto_if_eq VAR_RESULT, 0,', ['{STR_VAR_1} of the 12 chalk lists copied.'], 'setvar VAR_0x8004, 5\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('BOUNTIES', story(17), ['{STR_VAR_1} of the 7 HALCYON bounties paid out at the PRESS.'], 'setvar VAR_0x8004, 6\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE FAMILY HOME', story(39), ['{STR_VAR_1} of your mom\'s 4 notebook pages found.'], 'setvar VAR_0x8004, 7\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE CORE SHUTTLE', flag('FLAG_ASHEN_SHUTTLE_QUEST'), ['{STR_VAR_1} of the 7 shuttle stops repaired.'], 'setvar VAR_0x8004, 8\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('ASHEN CIRCUIT', story(39), ['Best winning streak in the ring: {STR_VAR_1}.'], 'setvar VAR_0x8004, 9\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE PIRATE SET', 'setvar VAR_0x8004, 6\n\tspecial AshenReturnTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of CROFT\'s 5 radio parts found.'], 'setvar VAR_0x8004, 10\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE TOY BOX', 'goto_if_eq VAR_ASHEN_TOYS, 0,', ['{STR_VAR_1} of TEACHER HARTE\'s 6 dolls found.'], 'setvar VAR_0x8004, 11\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE SURVEY STAKES', 'special AshenStakeGet\n\tgoto_if_eq VAR_RESULT, 0,', ['{STR_VAR_1} of RAINE\'s 6 survey stakes copied.'], 'setvar VAR_0x8004, 13\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('GREEN AGAIN', 'special AshenGreenState\n\tgoto_if_eq VAR_RESULT, 0,', ['{STR_VAR_1} of ALBA\'s 6 places green again.'], 'setvar VAR_0x8004, 14\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE VIGIL', 'setvar VAR_0x8004, 15\n\tspecial AshenVigilTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of MERE\'s 6 vigil candles lit.'], 'setvar VAR_0x8004, 15\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE SIRENS', 'setvar VAR_0x8004, 15\n\tspecial AshenSirenTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of TAMSIN\'s 6 sirens spliced back in.'], 'setvar VAR_0x8004, 16\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('HIDDEN GROTTOS', 'special AshenGrottoFound\n\tgoto_if_eq VAR_RESULT, 0,', ['{STR_VAR_1} of 9 hidden grottos found.'], 'setvar VAR_0x8004, 17\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE ROSE WINDOW', 'goto_if_eq VAR_ASHEN_GLASS, 0,', ['{STR_VAR_1} of ODILE\'s 6 window panels found.'], 'setvar VAR_0x8004, 18\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE WEIGH-IN', 'goto_if_eq VAR_ASHEN_FISH, 0,', ['Your heaviest winner on BRISBY\'s scale: {STR_VAR_3}.'], 'special AshenFishRecord'),
        ('THE GAUNTLET', 'goto_if_eq VAR_ASHEN_GAUNTLET, 0,', ['Most bosses beaten in one GAUNTLET: {STR_VAR_1} of 6.'], 'special AshenGauntletBest\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE LOST EXHIBITS', 'goto_if_eq VAR_ASHEN_EXHIBITS, 0,', ['{STR_VAR_1} of TOMAS\'s 6 exhibits found.'], 'setvar VAR_0x8004, 19\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE DAILY BOUT', 'goto_if_eq VAR_ASHEN_CHALLENGE_WINS, 0,', ['ORLEN\'s daily bouts won: {STR_VAR_1}.'], 'buffernumberstring STR_VAR_1, VAR_ASHEN_CHALLENGE_WINS'),
        ('THE BRASS BAND', 'setvar VAR_0x8004, 15\n\tspecial AshenBandTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of PIM\'s 6 players signed up.'], 'setvar VAR_0x8004, 20\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE FOSSIL BENCH', 'goto_if_eq VAR_ASHEN_FOSSILS, 0,', ['{STR_VAR_1} of 11 kinds of fossil revived by NAOMI.'], 'setvar VAR_0x8004, 21\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE STOPPED CLOCKS', 'goto_if_eq VAR_ASHEN_CLOCKS, 0,', ['{STR_VAR_1} of IVO\'s 6 town clocks going again.'], 'setvar VAR_0x8004, 22\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('MOST WANTED', 'goto_if_eq VAR_ASHEN_WANTED, 0,', ['{STR_VAR_1} of the 7 signatories paid out.'], 'setvar VAR_0x8004, 23\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE CORE TITAN', 'goto_if_eq VAR_ASHEN_RAID_WINS, 0,', ['Titans brought down at THE CORE: {STR_VAR_1}.'], 'buffernumberstring STR_VAR_1, VAR_ASHEN_RAID_WINS'),
        ('THE COLOR WALL', 'goto_if_eq VAR_ASHEN_MURAL, 0,', ['{STR_VAR_1} of LUCE\'s 6 colors painted.'], 'setvar VAR_0x8004, 28\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE WEATHER LOG', 'goto_if_eq VAR_ASHEN_WEATHER, 0,', ['{STR_VAR_1} of AUDRA\'s 6 weather cards read.'], 'setvar VAR_0x8004, 27\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE LOST RECIPES', 'goto_if_eq VAR_ASHEN_RECIPES, 0,', ['{STR_VAR_1} of MARGO\'s 6 recipe cards found.'], 'setvar VAR_0x8004, 26\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE NIGHT SCHOOL', 'goto_if_eq VAR_ASHEN_SCHOOL, 0,', ['{STR_VAR_1} of ADAEZE\'s 6 lessons passed.'], 'setvar VAR_0x8004, 25\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE NIGHT CREW', 'goto_if_eq VAR_ASHEN_CREW, 0,', ['{STR_VAR_1} of the night crew\'s 6 signatures on BECK\'s roster.'], 'setvar VAR_0x8004, 24\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE LONG TRADE', 'goto_if_eq VAR_ASHEN_BARTER, 0,', ['{STR_VAR_1} of the 7 trades made.'], 'setvar VAR_0x8004, 12\n\tspecial AshenLedgerCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE ARCHIVE', 'goto_if_eq VAR_ASHEN_ARCHIVE, 0,', ['{STR_VAR_1} of 6 HALCYON partitions decrypted.'], 'special AshenArchiveClues\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('RUSTBREAKERS', 'goto_if_eq VAR_ASHEN_FACTIONS, 0,', ['{STR_VAR_1} of 3 RUSTBREAKER camps found, {STR_VAR_2} reported to HALCYON.'], 'special AshenFactionsBuffer'),
        ('THE CHOIR', story(23), ['{STR_VAR_1} of 3 terminals saved from the MYCELIAL CHOIR. {STR_VAR_2}'], 'special AshenChoirBuffer'),
        ('HALCYON FILE', story(4), ['What HALCYON NET has on you: {STR_VAR_3}. Digging and distilling leave marks; quiet days fade them.'], 'special AshenSuspicionBuffer'),
        ('WYNNE\'S NOTES', 'special AshenWynneNotesReadable\n\tgoto_if_eq VAR_RESULT, 0,', ['{STR_VAR_1} of WYNNE\'s %d field notes readable in your POK\u00e9DEX. SELECT on an entry.' % len(gen_wynne_notes.NOTES)], 'special AshenWynneNotesReadable\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
        ('THE NEW KINDS', 'setvar VAR_0x8005, VAR_ASHEN_TOGGLES\n\tsetvar VAR_0x8004, 2\n\tspecial AshenBitTest\n\tgoto_if_eq VAR_RESULT, FALSE', ['{STR_VAR_1} of the %d new kinds caught for HAWSER\'s mooring book.' % NEW_KINDS], 'special AshenNewcomersCaught\n\tbuffernumberstring STR_VAR_1, VAR_RESULT'),
    ]),
]


LEDGER_C = '''
// ---------------------------------------------------------------------------------------------------------------------
// Ashen Requiem: the FIELD JOURNAL's LEDGER (tools/ashen/gen_journal.py). VAR_0x8004 = quest -> VAR_RESULT = progress.
void AshenReturnCaught(void);
u32 AshenGrottoFoundMask(void);

static u32 AshenLedgerBits(u32 v, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += (v >> i) & 1;
    return c;
}

static u32 AshenLedgerFlags(u32 first, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += FlagGet(first + i) ? 1 : 0;
    return c;
}

void AshenLedgerCount(void)
{
    u32 r = 0;
    switch (gSpecialVar_0x8004)
    {
    case 0: r = AshenLedgerBits(VarGet(VAR_ASHEN_LETTERS), 7); break;
    case 1: r = AshenLedgerBits(VarGet(VAR_ASHEN_STRAYS), 6); break;
    case 2: r = AshenLedgerBits(VarGet(VAR_ASHEN_INQUIRY), 6); break;
    case 3: r = AshenLedgerBits(VarGet(VAR_ASHEN_PHOTOS), 6); break;
    case 4: AshenReturnCaught(); r = gSpecialVar_Result; break;
    case 5: r = AshenLedgerFlags(FLAG_ASHEN_NAMES_1, 12); break;
    case 6: r = AshenLedgerFlags(FLAG_ASHEN_BOUNTY_1, 7); break;
    case 7: r = AshenLedgerFlags(FLAG_ASHEN_PAGE_1, 4); break;
    case 8: r = AshenLedgerFlags(FLAG_ASHEN_SHUTTLE_SALTGATE, 6) + (FlagGet(FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE) ? 1 : 0); break;
    case 9: r = VarGet(VAR_CIRCUIT_BEST); break;
    case 10: r = AshenLedgerBits(VarGet(VAR_ASHEN_RETURN) >> 7, 5); break;
    case 11: r = AshenLedgerBits(VarGet(VAR_ASHEN_TOYS), 6); break;
    case 12: r = VarGet(VAR_ASHEN_BARTER); break;
    case 13: { u32 st = (VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF; r = st == 0 ? 0 : (st > 7 ? 6 : st - 1); break; }
    case 14: r = AshenLedgerBits(VarGet(VAR_ASHEN_LETTERS) >> 8, 6); break;
    case 15: r = AshenLedgerBits(VarGet(VAR_ASHEN_VIGIL), 6); break;
    case 16: r = AshenLedgerBits(VarGet(VAR_ASHEN_SIRENS), 6); break;
    case 17: r = AshenLedgerBits(AshenGrottoFoundMask(), 9); break;
    case 18: r = AshenLedgerBits(VarGet(VAR_ASHEN_GLASS), 6); break;
    case 19: r = AshenLedgerBits(VarGet(VAR_ASHEN_EXHIBITS), 6); break;
    case 20: r = AshenLedgerBits(VarGet(VAR_ASHEN_BAND), 6); break;
    case 21: r = AshenLedgerBits(VarGet(VAR_ASHEN_FOSSILS), 11); break;
    case 22: r = AshenLedgerBits(VarGet(VAR_ASHEN_CLOCKS), 6); break;
    case 23: r = AshenLedgerBits(VarGet(VAR_ASHEN_WANTED), 7); break;
    case 24: r = AshenLedgerBits(VarGet(VAR_ASHEN_CREW), 6); break;
    case 25: r = AshenLedgerBits(VarGet(VAR_ASHEN_SCHOOL), 6); break;
    case 26: r = AshenLedgerBits(VarGet(VAR_ASHEN_RECIPES) >> 8, 6); break;
    case 27: r = AshenLedgerBits(VarGet(VAR_ASHEN_WEATHER), 6); break;
    case 28: r = AshenLedgerBits(VarGet(VAR_ASHEN_MURAL), 6); break;
    }
    gSpecialVar_Result = r;
}
'''


def ledger_plumbing():
    p = 'src/ashen_letters.c'; t = open(p).read()
    t = re.sub(r'\n// -+\n// Ashen Requiem: the FIELD JOURNAL\'s LEDGER .*?(?=\n// -+\n// Ashen Requiem: |\Z)', '', t, flags=re.S)
    open(p, 'w').write(t.rstrip('\n') + '\n' + LEDGER_C)
    p = 'data/specials.inc'; t = open(p).read()
    if 'AshenLedgerCount' not in t:
        t = t.replace('\tdef_special AshenReturnNextReward\n', '\tdef_special AshenReturnNextReward\n\tdef_special AshenLedgerCount\n', 1)
        assert 'AshenLedgerCount' in t
        open(p, 'w').write(t)


def main():
    ledger_plumbing()
    s = '@ Ashen Requiem: the FIELD JOURNAL (tools/ashen/gen_journal.py).\nEventScript_AshenJournal::\n\tlockall\n'
    s += '%s_Chapters::\n' % P
    s += '\tmessage %s_Text_Open\n\twaitmessage\n' % P
    for k, (name, entries) in enumerate(CHAPTERS):
        s += '\tdynmultipush %s_Text_Ch%d, %d\n' % (P, k, k)
    s += '\tdynmultipush %s_Text_ChMedals, %d\n' % (P, len(CHAPTERS))
    s += '\tdynmultipush %s_Text_Close, 99\n' % P
    s += '\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n'
    for k in range(len(CHAPTERS)):
        s += '\tgoto_if_eq VAR_RESULT, %d, %s_Ch%d\n' % (k, P, k)
    s += '\tgoto_if_eq VAR_RESULT, %d, %s_Medals\n' % (len(CHAPTERS), P)
    s += '\tcloseMessage\n\treleaseall\n\tend\n\n'.replace('closeMessage', 'closemessage')
    body = ''
    for k, (name, entries) in enumerate(CHAPTERS):
        s += '%s_Ch%d::\n\tsetvar VAR_0x8009, 0\n' % (P, k)
        for e, (label, cond, note, *_p) in enumerate(entries):
            skip = '%s_Ch%dSkip%d' % (P, k, e)
            s += '\t%s %s\n' % (cond, skip)
            s += '\tdynmultipush %s_Text_Ch%dE%d, %d\n\taddvar VAR_0x8009, 1\n%s:\n' % (P, k, e, e, skip)
        s += '\tgoto_if_eq VAR_0x8009, 0, %s_Empty\n' % P
        s += '\tmessage %s_Text_Ch%d\n\twaitmessage\n' % (P, k)
        s += '\tdynmultipush %s_Text_Back, 99\n\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n' % P
        for e in range(len(entries)):
            s += '\tgoto_if_eq VAR_RESULT, %d, %s_Ch%dRead%d\n' % (e, P, k, e)
        s += '\tgoto %s_Chapters\n\n' % P
        for e, (label, cond, note, *prep) in enumerate(entries):
            s += '%s_Ch%dRead%d::\n' % (P, k, e)
            if prep:
                s += '\t%s\n' % prep[0]
            elif '{STR_VAR_1}' in note[0]:
                s += '\tspecial AshenJournalNamesCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT\n'
            s += '\tmsgbox %s_Text_Ch%dN%d, MSGBOX_DEFAULT\n\tgoto %s_Ch%d\n\n' % (P, k, e, P, k)
            body += '%s_Text_Ch%dE%d:\n\t.string "%s$"\n\n' % (P, k, e, label)
            body += text('%s_Text_Ch%dN%d' % (P, k, e), note)
        body += '%s_Text_Ch%d:\n\t.string "%s$"\n\n' % (P, k, name)
    s += '%s_Empty::\n\tmsgbox %s_Text_Empty, MSGBOX_DEFAULT\n\tgoto %s_Chapters\n\n' % (P, P, P)
    # MEDALS (tools/ashen/gen_medals.py): every medal listed, locked ones as ??? with a hint
    import gen_medals
    M = gen_medals.MEDALS
    s += '%s_Medals::\n\tspecial AshenMedalCount\n\tbuffernumberstring STR_VAR_1, VAR_RESULT\n' % P
    s += '\tmessage %s_Text_MedalsOpen\n\twaitmessage\n' % P
    for i in range(len(M)):
        s += '\tsetvar VAR_0x8004, %d\n\tspecial AshenMedalTest\n\tgoto_if_eq VAR_RESULT, FALSE, %s_MedalLock%d\n' % (i, P, i)
        s += '\tdynmultipush %s_Text_Medal%d, %d\n\tgoto %s_MedalNext%d\n' % (P, i, i, P, i)
        s += '%s_MedalLock%d:\n\tdynmultipush %s_Text_MedalLocked, %d\n%s_MedalNext%d:\n' % (P, i, P, 100 + i, P, i)
    s += '\tdynmultipush %s_Text_Back, 99\n\tdynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE\n' % P
    for i in range(len(M)):
        s += '\tgoto_if_eq VAR_RESULT, %d, %s_MedalRead%d\n\tgoto_if_eq VAR_RESULT, %d, %s_MedalHint%d\n' % (i, P, i, 100 + i, P, i)
    s += '\tgoto %s_Chapters\n\n' % P
    for i, (name, hint, _c) in enumerate(M):
        s += '%s_MedalRead%d::\n\tmsgbox %s_Text_MedalN%d, MSGBOX_DEFAULT\n\tgoto %s_Medals\n' % (P, i, P, i, P)
        s += '%s_MedalHint%d::\n\tmsgbox %s_Text_MedalH%d, MSGBOX_DEFAULT\n\tgoto %s_Medals\n\n' % (P, i, P, i, P)
        body += '%s_Text_Medal%d:\n\t.string "%s$"\n\n' % (P, i, name)
        body += text('%s_Text_MedalN%d' % (P, i), ['%s. %s Earned.' % (name, hint)])
        body += text('%s_Text_MedalH%d' % (P, i), ['Not yet earned. %s' % hint])
    body += '%s_Text_MedalLocked:\n\t.string "??? (locked)$"\n\n%s_Text_ChMedals:\n\t.string "MEDALS$"\n\n' % (P, P)
    body += text('%s_Text_MedalsOpen' % P, ['MEDALS: {STR_VAR_1} of %d earned.' % len(M)])
    s += body
    s += '%s_Text_Close:\n\t.string "CLOSE$"\n\n%s_Text_Back:\n\t.string "BACK$"\n\n' % (P, P)
    s += text('%s_Text_Open' % P, ['The FIELD JOURNAL. Which chapter?'])
    s += text('%s_Text_Empty' % P, ['Nothing written in this chapter yet.'])
    open('data/scripts/ashen_journal.inc', 'w').write(s)
    es = open('data/event_scripts.s').read()
    inc = '\t.include "data/scripts/ashen_journal.inc"\n'
    if inc not in es:
        a = '\t.include "data/scripts/ashen_letters.inc"\n'
        es = es.replace(a, a + inc); open('data/event_scripts.s', 'w').write(es)
    # the landlady hands it over
    p = 'data/maps/SaltgateDocks_PlayerFlat/scripts.inc'
    t = open(p).read()
    if 'ITEM_FIELD_JOURNAL' not in t:
        t = t.replace('\tmsgbox SaltgateDocks_PlayerFlat_Text_TownMap, MSGBOX_DEFAULT\n\tgiveitem ITEM_TOWN_MAP\n',
                      '\tmsgbox SaltgateDocks_PlayerFlat_Text_TownMap, MSGBOX_DEFAULT\n\tgiveitem ITEM_TOWN_MAP\n'
                      '\tmsgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT\n\tgiveitem ITEM_FIELD_JOURNAL\n', 1)
        t = t.replace('\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateTownMap\n',
                      '\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateTownMap\n'
                      '\tcheckitem ITEM_FIELD_JOURNAL\n\tgoto_if_eq VAR_RESULT, FALSE, SaltgateDocks_PlayerFlat_EventScript_LateJournal\n', 1)
        t = t.replace('SaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::',
                      'SaltgateDocks_PlayerFlat_EventScript_LateJournal::\n\tmsgbox SaltgateDocks_PlayerFlat_Text_Journal, MSGBOX_DEFAULT\n'
                      '\tgiveitem ITEM_FIELD_JOURNAL\n\trelease\n\tend\n\nSaltgateDocks_PlayerFlat_EventScript_LandladyNoMon::', 1)
        t = t.rstrip('\n') + '\n\n' + text('SaltgateDocks_PlayerFlat_Text_Journal',
            ['And this notebook. My late husband kept one for the PRESS. Write down what you find out there.',
             'Somebody should.'])
        assert t.count('ITEM_FIELD_JOURNAL') == 3
        open(p, 'w').write(t)
    print('field journal written')


if __name__ == '__main__':
    main()
