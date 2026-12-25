#!/usr/bin/env python3
"""Ashen Requiem: MEDALS (Reborn style), the FIELD JOURNAL's seventh chapter (re-runnable; run gen_journal.py after it).

Every medal is worked out from state the game already keeps (story, badges, POKeDEX counts, side-quest vars, flags,
money, play time), so nothing new is saved and old saves earn what they've already done. The journal lists all of them:
earned ones by name, locked ones as "??? (locked)" with a hint. Writes src/ashen_medals.c (AshenMedalTest: VAR_0x8004 =
medal -> VAR_RESULT; AshenMedalCount: VAR_RESULT = medals earned) and the specials.
"""
import re

# (name, how to earn it, C condition)
MEDALS = [
    ('FIRST PARTNER', 'Choose a POKéMON on the pier.', 'VarGet(VAR_ASHEN_STORY) >= 2'),
    ('TIDE TURNED', 'Win your first badge.', 'FlagGet(FLAG_BADGE01_GET)'),
    ('HALFWAY ROUND', 'Hold five badges.', 'FlagGet(FLAG_BADGE05_GET)'),
    ('ASH BADGE', 'Hold all ten badges.', 'FlagGet(FLAG_BADGE10_GET)'),
    ('CHAMPION', 'Win at the LEAGUE.', 'VarGet(VAR_ASHEN_STORY) >= 37'),
    ('REQUIEM', 'Make the choice at the CORE.', 'VarGet(VAR_ASHEN_STORY) >= 39'),
    ('LAST EDITION', 'See the PRESS print its last edition.', 'FlagGet(FLAG_ASHEN_FINALE_DONE)'),
    ('FIELD NOTES', 'Catch 50 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 50'),
    ('CENSUS TAKER', 'Catch 150 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 150'),
    ('WIDE EYES', 'See 300 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_SEEN) >= 300'),
    ('LETTER CARRIER', 'Deliver every letter in HAL\'s satchel.', 'FlagGet(FLAG_ASHEN_LETTERS_DONE)'),
    ('KENNEL HAND', 'Bring all of BRIGID\'s strays home.', '(VarGet(VAR_ASHEN_STRAYS) >> 14) & 1'),
    ('WITNESS', 'Close SOLANGE\'s inquiry.', '(VarGet(VAR_ASHEN_INQUIRY) >> 14) & 1'),
    ('BEFORE', 'Find all of INES\'s prints.', '(VarGet(VAR_ASHEN_PHOTOS) >> 14) & 1'),
    ('THE RETURN', 'Catch every kind on ODALYS\'s census.', '(VarGet(VAR_ASHEN_RETURN) >> 14) & 1'),
    ('TOY BOX', 'Find all of TEACHER HARTE\'s dolls.', '(VarGet(VAR_ASHEN_TOYS) >> 14) & 1'),
    ('LONG TRADER', 'Finish the trade that starts with CULL.', 'VarGet(VAR_ASHEN_BARTER) >= 7'),
    ('ON AIR', 'Help CROFT build a radio.', '(VarGet(VAR_ASHEN_RETURN) >> 12) & 1'),
    ('BOUNTY HUNTER', 'Collect every HALCYON bounty.', 'FlagGet(FLAG_ASHEN_BOUNTY_ALL)'),
    ('KEEPER OF NAMES', 'Copy all twelve chalk lists.', 'AshenMedalFlags(FLAG_ASHEN_NAMES_1, 12) == 12'),
    ('HOMECOMING', 'Read the letter on the desk at home.', 'FlagGet(FLAG_ASHEN_HOME_LETTER)'),
    ('LINE RESTORED', 'Repair every CORE SHUTTLE stop.', 'FlagGet(FLAG_ASHEN_SHUTTLE_DONE)'),
    ('RINGSIDE', 'Win seven in a row in the ASHEN CIRCUIT.', 'VarGet(VAR_CIRCUIT_BEST) >= 7'),
    ('UNBROKEN', 'Win 21 in a row in the ASHEN CIRCUIT.', 'VarGet(VAR_CIRCUIT_BEST) >= 21'),
    ('IRON WILL', 'Become CHAMPION with the nuzlocke password on.', 'VarGet(VAR_ASHEN_STORY) >= 37 && FlagGet(FLAG_ASHEN_PW_NUZLOCKE)'),
    ('WELL OFF', 'Save up ¥500,000.', 'GetMoney(&gSaveBlock1Ptr->money) >= 500000'),
    ('LONG ROAD', 'Play for 20 hours.', 'gSaveBlock2Ptr->playTimeHours >= 20'),
    # round 12
    ('SURVEYOR', 'Follow RAINE\'s survey stakes to the end.', '((VarGet(VAR_ASHEN_INQUIRY) >> 8) & 0xF) >= 8'),
    ('COLLECTOR', 'Catch 250 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 250'),
    ('WIDE NET', 'See 500 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_SEEN) >= 500'),
    ('RINGMASTER', 'Win 49 in a row in the ASHEN CIRCUIT.', 'VarGet(VAR_CIRCUIT_BEST) >= 49'),
    ('SCRAPHEAP', 'Beat WREN in the BRINEWORKS gym.', 'FlagGet(FLAG_DEFEATED_WREN_GYM)'),
    ('SPILLWAY', 'Catch the legend at the head of the falls.', 'FlagGet(FLAG_ASHEN_SUICUNE_CAUGHT)'),
    ('THE GROVE', 'Catch the legend in NORTH REACH\'s grove.', 'FlagGet(FLAG_ASHEN_HO_OH_CAUGHT) || FlagGet(FLAG_ASHEN_CELEBI_CAUGHT)'),
    ('HOUSE CALL', 'Bring the family ARCANINE home with you.', 'FlagGet(FLAG_ASHEN_HOME_ARCANINE)'),
    ('THE FOUNDER', 'Meet the man behind HALCYON NET\'s back doors.', 'FlagGet(FLAG_ASHEN_RELAY_ROTOM)'),
    # round 13
    ('GREEN AGAIN', 'Grow a SITRUS in all six of ALBA\'s places.', '(VarGet(VAR_ASHEN_LETTERS) >> 14) & 1'),
    ('HOMESTEAD', 'Open the door of the family home.', 'FlagGet(FLAG_ASHEN_HOME_OPEN)'),
    ('DEEP WATER', 'Find what HALCYON sank in the bay.', 'FlagGet(FLAG_ASHEN_FOUND_RECORDER)'),
    ('FIELD KIT', 'Carry all eight field tools.', 'AshenMedalTools()'),
    ('SCRAP RIDER', 'Get the SCRAP BIKE from WREN\'s uncle.', 'CheckBagHasItem(ITEM_MACH_BIKE, 1)'),
    ('GONE FISHING', 'Own the SUPER ROD.', 'CheckBagHasItem(ITEM_SUPER_ROD, 1)'),
    ('ARCHIVIST', 'Catch 400 kinds of POKéMON.', 'GetNationalPokedexCount(FLAG_GET_CAUGHT) >= 400'),
    ('OLD HAND', 'Play for 50 hours.', 'gSaveBlock2Ptr->playTimeHours >= 50'),
    ('FULL PURSE', 'Save up ¥999,999.', 'GetMoney(&gSaveBlock1Ptr->money) >= 999999'),
    # round 14
    ('VIGIL', 'Light all six of MERE\'s vigil candles.', '(VarGet(VAR_ASHEN_VIGIL) >> 14) & 1'),
    ('DOUBLE TIME', 'Win 21 in a row in CIRCUIT doubles.', 'VarGet(VAR_CIRCUIT_BEST_DOUBLES) >= 21'),
    ('ALL CLEAR', 'Bring all six of TAMSIN\'s sirens back.', '(VarGet(VAR_ASHEN_SIRENS) >> 14) & 1'),
    ('BORROWED FISTS', 'Win 7 in a row with CIRCUIT rentals.', 'VarGet(VAR_CIRCUIT_BEST_RENTAL) >= 7'),
    ('GREEN HOLLOWS', 'Find all three hidden grottos.', '((VarGet(VAR_ASHEN_GROTTOS) >> 8) & 7) == 7'),
    # round 16
    ('DEEP ROOTS', 'Find six hidden grottos.', '(AshenGrottoFoundMask() & 0x3F) == 0x3F'),
    ('ROSE WINDOW', 'Bring ODILE all six window panels.', '(VarGet(VAR_ASHEN_GLASS) >> 14) & 1'),
    ('BIG CATCH', 'Win BRISBY\'s weigh-in on FLOODGATE ROAD.', '(VarGet(VAR_ASHEN_FISH) >> 15) & 1'),
    ('THE GAUNTLET', 'Beat the CIRCUIT\'s GAUNTLET.', '(VarGet(VAR_ASHEN_GAUNTLET) >> 4) & 1'),
    # round 17
    ('CURATOR', 'Bring TOMAS all six lost exhibits.', '(VarGet(VAR_ASHEN_EXHIBITS) >> 14) & 1'),
    ('LEGEND ON THE ROAD', 'Catch the roaming legend.', '(VarGet(VAR_ASHEN_ROAMER) >> 5) & 1'),
    ('BY THE RULES', 'Win seven of ORLEN\'s daily bouts.', 'VarGet(VAR_ASHEN_CHALLENGE_WINS) >= 7'),
    ('GREEN THUMB', 'Turn over WILLA\'s greenhouse beds.', 'VarGet(VAR_ASHEN_GREENHOUSE) & 1'),
    # round 18
    ('ENCORE', 'Get PIM\'s brass band back together.', '(VarGet(VAR_ASHEN_BAND) >> 14) & 1'),
    ('BONE DRY', 'Revive five kinds of fossil.', 'AshenMedalPopCount(VarGet(VAR_ASHEN_FOSSILS)) >= 5'),
    ('HOMEMAKER', 'Order four pieces from the catalogue.', 'AshenMedalPopCount(VarGet(VAR_ASHEN_DECOR_OWNED)) >= 4'),
    ('TITAN FALL', 'Bring down a CORE TITAN.', 'VarGet(VAR_ASHEN_RAID_WINS) >= 1'),
    ('CLOCKWORK', 'Wind all six town clocks for IVO.', '(VarGet(VAR_ASHEN_CLOCKS) >> 14) & 1'),
    ('FIRST LIGHT', 'Hatch an EGG from the farmhouse nursery.', 'GetGameStat(GAME_STAT_HATCHED_EGGS) >= 1'),
    ('MOST WANTED', 'Find all seven signatories.', '(VarGet(VAR_ASHEN_WANTED) >> 8) & 1'),
    # round 25
    ('UNDERGROWTH', 'Find all nine hidden grottos.', 'AshenGrottoFoundMask() == 0x1FF'),
    # rounds 32-33
    ('NIGHT CREW', 'Get all six night-crew signatures.', '(VarGet(VAR_ASHEN_CREW) >> 14) & 1'),
    ('GRADUATE', 'Pass all six night-school lessons.', '(VarGet(VAR_ASHEN_SCHOOL) >> 14) & 1'),
    # Build 47: the Cinderhall originals
    ('MOORING BOOK', 'Catch every new kind for HAWSER.', 'AshenNewcomersCount() == AshenNewcomersTotal()'),
]


def c_source():
    cases = ''.join('    case %d: return %s;\n' % (i, cond) for i, (_, _, cond) in enumerate(MEDALS))
    return '''// Ashen Requiem: MEDALS (tools/ashen/gen_medals.py). Worked out from state the game already keeps.
#include "global.h"
#include "event_data.h"
#include "money.h"
#include "overworld.h"
#include "pokedex.h"
#include "item.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/vars.h"

u32 AshenGrottoFoundMask(void);
u32 AshenNewcomersCount(void);
u32 AshenNewcomersTotal(void);

#define ASHEN_MEDAL_COUNT %d

static bool32 AshenMedalTools(void)
{
    static const u16 sTools[] = {ITEM_MACHETE, ITEM_SLEDGEHAMMER, ITEM_HAUL_GLOVES, ITEM_RAFT, ITEM_GRAPPLE_WINCH,
                                 ITEM_REBREATHER, ITEM_STORM_LANTERN, ITEM_SIGNAL_FLARE};
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sTools); i++)
        if (!CheckBagHasItem(sTools[i], 1))
            return FALSE;
    return TRUE;
}

static u32 AshenMedalPopCount(u32 v)
{
    u32 n = 0;
    for (; v; v >>= 1)
        n += v & 1;
    return n;
}

static u32 AshenMedalFlags(u32 first, u32 n)
{
    u32 i, c = 0;
    for (i = 0; i < n; i++)
        c += FlagGet(first + i) ? 1 : 0;
    return c;
}

static bool32 AshenMedalEarned(u32 i)
{
    switch (i)
    {
%s    }
    return FALSE;
}

// VAR_0x8004 = medal -> VAR_RESULT = earned
void AshenMedalTest(void)
{
    gSpecialVar_Result = AshenMedalEarned(gSpecialVar_0x8004) ? TRUE : FALSE;
}

// medals earned (the trainer card's back shows it too)
u32 AshenMedalsEarned(void)
{
    u32 i, n = 0;
    for (i = 0; i < ASHEN_MEDAL_COUNT; i++)
        n += AshenMedalEarned(i) ? 1 : 0;
    return n;
}

u32 AshenMedalsTotal(void)
{
    return ASHEN_MEDAL_COUNT;
}

// VAR_RESULT = medals earned
void AshenMedalCount(void)
{
    gSpecialVar_Result = AshenMedalsEarned();
}
''' % (len(MEDALS), cases)


def main():
    open('src/ashen_medals.c', 'w').write(c_source())
    p = 'data/specials.inc'; s = open(p).read()
    if 'AshenMedalTest' not in s:
        s = s.replace('\tdef_special AshenLedgerCount\n', '\tdef_special AshenLedgerCount\n\tdef_special AshenMedalTest\n\tdef_special AshenMedalCount\n', 1)
        assert 'AshenMedalTest' in s; open(p, 'w').write(s)
    print('medals:', len(MEDALS))


if __name__ == '__main__':
    main()
