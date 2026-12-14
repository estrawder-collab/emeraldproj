#!/usr/bin/env python3
"""Ashen Requiem: the game's stock lines in Cinderhall's voice (re-runnable; run from the repo root).

The lines everyone sees over and over that were still Emerald's: the field-tool prompts (MACHETE, SLEDGEHAMMER, HAUL GLOVES,
RAFT, GRAPPLE WINCH) and their "a POKeMON could..." fallbacks, the PC boot lines (every PC runs on HALCYON NET: see
gen_static.py), the spray wearing off, the gym statues (each a plaque in its own gym's words) and the gym guides' lines
after a win. Labels are replaced in place; the text is wrapped at 33 characters ('|' = new box).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import wrap, BLUE

LINES = {
    'data/scripts/field_move_scripts.inc': {
        'Text_WantToUseMachete': "A dead sapling, black and brittle. It snaps at a touch.|Would you like to use the MACHETE?",
        'Text_PlayerUsedMachete': "{PLAYER} swung the MACHETE! The charred wood split like kindling.",
        'Text_CantCut': "A dead sapling, black and brittle. A sharp blade would clear it.",
        'Text_WantToUseHammer': "A lump of slag, cracked through by the heat. One good blow would break it.|Would you like to use the SLEDGEHAMMER?",
        'Text_PlayerUsedHammer': "{PLAYER} swung the SLEDGEHAMMER!",
        'Text_CantSmash': "A lump of slag, cracked through by the heat. Something heavy could break it.",
        'Text_WantToUseGloves': "A boulder of fused glass and rock. It could be shoved aside with a good grip.|Would you like to put on the HAUL GLOVES?",
        'Text_PlayerUsedGloves': "{PLAYER} put on BRAM's HAUL GLOVES!|Boulders can be pushed around now.",
        'Text_CantStrength': "A boulder of fused glass and rock. Someone strong could push it aside.",
        'Text_StrengthActivated': "The HAUL GLOVES are on. Boulders can be pushed around.",
        'Text_WantToUseGrappleWinch': "A waterfall, roaring down the rock. Use the GRAPPLE WINCH?",
        'Text_CantWaterfall': "A wall of water crashes down the rock. There's no way up without gear.",
    },
    'data/scripts/surf.inc': {
        'Text_WantToUseRaft': "The water is grey and still. Would you like to use the RAFT?",
        'Text_PlayerUsedRaft': "{PLAYER} pushed off on WREN's RAFT!",
    },
    'data/text/pc.inc': {
        'Text_BootUpPC': "{PLAYER} booted up the PC. HALCYON NET, the screen says. It always says that.",
        'gText_WhichPCShouldBeAccessed': "HALCYON NET. Which account?",
        'gText_AccessedSomeonesPC': "Accessed the POKéMON STORAGE account. Nobody remembers whose it was.",
    },
    'data/scripts/repel.inc': {
        'Text_SprayWoreOff': "The {STR_VAR_1} has worn off. The wild ones can smell you again...",
    },
    'data/maps/SaltgateDocks_Gym/scripts.inc': {
        'SaltgateDocks_Gym_Text_Statue': "SALTGATE DOCKS POKéMON GYM|LEADER: DEX HARROW. \"We stayed when the ferries stopped.\"",
        'SaltgateDocks_Gym_Text_StatueBeaten': "SALTGATE DOCKS POKéMON GYM|LEADER: DEX HARROW|Scratched under it with a knife: {PLAYER} BEAT DEX. RAINING.",
    },
    'data/maps/Rustline_Gym/scripts.inc': {
        'Rustline_Gym_Text_Statue': "RUSTLINE POKéMON GYM|LEADER: NADIA KURZ. Welded from the wreck of the last train.",
        'Rustline_Gym_Text_StatueBeaten': "RUSTLINE POKéMON GYM|LEADER: NADIA KURZ|A new rivet in the base, stamped: {PLAYER}.",
        'Rustline_Gym_Text_GuideAfter': "You beat NADIA! The whole yard heard the switches go. They'll talk about it till the trains come back.",
    },
    'data/maps/Gardenshade_Gym/scripts.inc': {
        'Gardenshade_Gym_Text_Statue': "GARDENSHADE POKéMON GYM|The last green place in GARDENSHADE. Mind the roots.",
        'Gardenshade_Gym_Text_StatueBeaten': "GARDENSHADE POKéMON GYM|A seedling in a pot by the plaque, labelled in FERN's hand: {PLAYER}.",
        'Gardenshade_Gym_Text_GuideAfter': "You beat FERN! The whole garden's buzzing. Even the soil feels lighter.",
    },
    'data/maps/TheKiln_Gym_1F/scripts.inc': {
        'TheKiln_Gym_Text_Statue': "THE KILN POKéMON GYM|Cast in BRAM's foundry from the old furnace grate.",
        'TheKiln_Gym_Text_StatueCertified': "THE KILN POKéMON GYM|A new name is stamped into the iron, still warm: {PLAYER}.",
        'TheKiln_Gym_Text_GuideAfter': "You beat BRAM! The crew's going to tell this one over the pour for years.",
    },
    'data/maps/Lanternrow_Gym/scripts.inc': {
        'Lanternrow_Gym_Text_Statue': "LANTERNROW POKéMON GYM|A lantern burns in the statue's hands. It has never gone out.",
        'Lanternrow_Gym_Text_StatueCertified': "LANTERNROW POKéMON GYM|A card is tucked under the lantern. VESPER's writing: \"{PLAYER}. I saw it coming.\"",
    },
    'data/maps/Brineworks_Gym/scripts.inc': {
        'Brineworks_Gym_Text_Statue': "BRINEWORKS POKéMON GYM|Wired to the old CORE line. Don't lick it.",
        'Brineworks_Gym_Text_StatueCertified': "BRINEWORKS POKéMON GYM|Scrawled in marker by two hands: {PLAYER} BEAT US. BOTH OF US.",
        'Brineworks_Gym_Text_GuideAfter': "You beat the twins! Even the gangs on the sea wall are talking about it.",
    },
    'data/maps/OldQuarter_Gym/scripts.inc': {
        'OldQuarter_Gym_Text_Statue': "OLD QUARTER CATHEDRAL POKéMON GYM|\"For those the buses did not wait for.\"",
        'OldQuarter_Gym_Text_StatueCertified': "OLD QUARTER CATHEDRAL POKéMON GYM|A new candle burns by the plaque, with a name card: {PLAYER}.",
        'OldQuarter_Gym_Text_GuideAfter': "The cathedral's never been so bright. Every candle's lit. You did that!",
    },
    'data/maps/Skyway_Gym/scripts.inc': {
        'Skyway_Gym_Text_GuideAfter': "You beat SKYE! I haven't seen her smile like that since the sky closed.",
    },
}


def main():
    n = 0
    for p, table in LINES.items():
        s = open(p).read()
        for label, text in table.items():
            pat = re.compile(r'^(%s::?)\n(?:\t\.string ".*"\n)+' % re.escape(label), re.M)
            m = pat.search(s)
            assert m, (p, label)
            s = s[:m.start()] + m.group(1) + '\n' + wrap(text) + s[m.end():]
            n += 1
        open(p, 'w').write(s)
    print('stock lines: %d rewritten' % n)


if __name__ == '__main__':
    main()
