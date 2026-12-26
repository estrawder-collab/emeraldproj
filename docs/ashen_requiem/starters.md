# Ashen Requiem: the three starters

ILSE's case on the pier holds LITWICK (left), SHROODLE (middle) and TINKATINK (right)
(`src/starter_choose.c`; `GetStarterPokemon(0..2)`, the pick is kept in `VAR_STARTER_MON`). CORIN takes the
counterpart: the TINKATINK line against a LITWICK player, the LITWICK line against the other two. He has no
SHROODLE-line teams.

They are no clean type triangle (Ghost and Normal moves do nothing to each other, Poison does nothing to Steel), so
the three are balanced by hand, not by a wheel.

## The pass of 25 Dec 2026

Every number here is a first draft and can be put back: the old values are in this table and in a comment beside
each changed line (search for "starter rebalance").

| | before | now |
| --- | --- | --- |
| LITWICK evolves | Lv 41 | **Lv 22** |
| LAMPENT evolves | DUSK STONE only (the first one is after badge 6) | **Lv 40**, or the DUSK STONE as before |
| CHANDELURE as it evolves | nothing | learns **FLAMETHROWER** |
| LITWICK, LAMPENT at Lv 26 | nothing: EMBER was its best Fire attack from Lv 1 to Lv 39 (FIRE SPIN is weaker) | learn **FLAME BURST** (CORIN's LAMPENT always had it) |
| LITWICK's first moves | SMOG, ASTONISH, EMBER (SMOG in slot 1 did nothing to CORIN's Steel TINKATINK) | **EMBER**, ASTONISH, SMOG at Lv 4 |
| SHROODLE evolves | Lv 28 | **Lv 30** |
| GRAFAIAI's stats | 63 / 95 / 65 / 80 / 72 / 110 = 485 | **73 / 105 / 70 / 80 / 77 / 110 = 515** (HP, Atk, Def, Sp.Def) |
| GRAFAIAI as it evolves | DOODLE | DOODLE and **KNOCK OFF** (was Lv 45) |
| GRAFAIAI's later moves | POISON JAB 33, TAUNT 37, SUBSTITUTE 40, GUNK SHOT 51 | 29, 34, 38, 46 (SHROODLE's own levels, a step later) |
| SHROODLE's first moves | SCRATCH, LEER, ACID SPRAY at 5 (SCRATCH in slot 1 did nothing to CORIN's Ghost LITWICK) | **BITE**, LEER, SCRATCH at 5, ACID SPRAY at 8 |
| SHROODLE, GRAFAIAI at Lv 16 | nothing (no answer to NADIA's Steel gym: Poison does nothing to Steel) | learn **DIG** |
| TINKATINK line | 24 / 38, GIGATON HAMMER as TINKATON evolves | unchanged: it was the benchmark |
| CORIN on the pier | movesets with MINIMIZE (a four-turn slog) | see "The opening fight" |

Where the three stand now:

| line | middle form | last form | total | as it evolves |
| --- | --- | --- | --- | --- |
| LITWICK | LAMPENT at Lv 22 (370) | CHANDELURE at Lv 40 | 520 | FLAMETHROWER |
| TINKATINK | TINKATUFF at Lv 24 (380) | TINKATON at Lv 38 | 506 | GIGATON HAMMER |
| SHROODLE | none: 290 until it evolves | GRAFAIAI at Lv 30 | 515 | DOODLE, KNOCK OFF |

Against the level caps (14 / 20 / 26 / 32 / 38 / 44 ...): LAMPENT and TINKATUFF arrive after badge 2, GRAFAIAI after
badge 3, TINKATON at the cap before badge 5, CHANDELURE after badge 5. SHROODLE is the weakest of the three for the
first three gyms and the first to reach its last form. CORIN's teams already fit: LAMPENT / TINKATUFF at Lv 35,
CHANDELURE / TINKATON at Lv 42.

Left alone on purpose: every type; the TINKATINK line; CINDRA's Lv 38 LITWICK (Hollow Wood) and WICK's Lv 82 LAMPENT
(the Breakwater), which trainers may keep unevolved; the wild LAMPENT of the Catacombs (Lv 46-47: a caught one can
evolve at once from the party menu's EVOLVE, or at its next level).

## The opening fight

CORIN's pier teams (`src/data/trainers.party`, IVs 0, "Basic Trainer" AI; the fight is `trainerbattle_earlyrival`,
so the story goes on whether you win or lose, and you are healed after it):

| you picked | CORIN sends | its moves |
| --- | --- | --- |
| LITWICK | TINKATINK, **Lv 4** | ASTONISH, FAIRY WIND, BABY-DOLL EYES |
| SHROODLE | LITWICK, Lv 5, holding an **ORAN BERRY** | EMBER, SMOG |
| TINKATINK | LITWICK, Lv 5 | NIGHT SHADE, ASTONISH |

Rules the movesets follow (checked by `test/ashen_teams.c`): his POKeMON and your starter can each hurt the other,
your starter's FIRST move is an attack that works on his POKeMON, every attack of his works on your starter, and he
has no MINIMIZE.

Why the Lv 4 and the berry: his TINKATINK's ASTONISH is super effective on a LITWICK and makes it flinch, and a
SHROODLE's BITE takes his LITWICK down in two hits. With both, the three fights come out close to each other.

Measured on the real engine (dev build, harness script 5 below, 40 fights per starter, the player pressing A only =
FIGHT and the first move):

| you picked | won | HP left when you win |
| --- | --- | --- |
| LITWICK | 37 of 40 | 12 of about 22 |
| SHROODLE | 37 of 40 | 14 of about 23 |
| TINKATINK | 40 of 40 | 15 of about 25 |

(The HP is out of the Lv 6 total: a win gives a level.) Before the Lv 4 and the berry: LITWICK 25 of 30, the other
two 30 of 30. Before the pass, by simulation: LITWICK always won in two turns with 17 HP left; TINKATINK won 97% of
a four-turn fight against MINIMIZE; SHROODLE won every time with ACID SPRAY and NEVER with SCRATCH, its first move.

## Against the leaders

`python3 tools/ashen/starter_matchups.py` counts, for each story fight, how many of the leader's POKeMON the
starter's form at that level cap hits hard with a move it has learned by level-up (super effective, or 2x or better
after STAB), and how many it is weak to. Types only: no stats, abilities, TMs or team-mates.

| | DEX | NADIA | FERN | BRAM | VESPER | JUNO & TAL | OSRIC | SKYE | MARA | ILSE | SABLE | MOIRA | VERA | VARRICK | AUREL | all 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LITWICK hits hard | 0/3 | 4/4 | 5/5 | 0/6 | 5/6 | 1/6 | 5/6 | 1/6 | 6/6 | 3/6 | 0/5 | 5/5 | 2/5 | 0/5 | 4/6 | 41 |
| LITWICK weak to | 3 | 1 | 0 | 3 | 0 | 1 | 6 | 0 | 2 | 5 | 5 | 5 | 3 | 0 | 1 | 35 |
| TINKATINK hits hard | 0/3 | 4/4 | 3/5 | 3/6 | 6/6 | 0/6 | 6/6 | 2/6 | 4/6 | 4/6 | 5/5 | 5/5 | 5/5 | 5/5 | 5/6 | 57 |
| TINKATINK weak to | 0 | 0 | 0 | 6 | 0 | 0 | 2 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 13 |
| SHROODLE hits hard | 0/3 | 4/4 | 2/5 | 5/6 | 5/6 | 5/6 | 5/6 | 0/6 | 6/6 | 3/6 | 5/5 | 5/5 | 1/5 | 0/5 | 4/6 | 50 |
| SHROODLE weak to | 0 | 1 | 0 | 0 | 6 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 13 |

Without DIG the SHROODLE line hit 32 hard (1 of 4 at NADIA, none at BRAM or JUNO & TAL).

How to read it: TINKATINK is the safe pick (but CORIN's Fire has the edge on it all game, and BRAM's gym is its
wall); SHROODLE starts slowest and is steady after Lv 30; LITWICK is the risky pick, weak to 35 of the 80. What
the count does not see is what LITWICK gets back: the earliest middle form, the highest total and Sp. Atk (145) of
the three, FLASH FIRE (one of its two abilities) against BRAM, and no damage from Normal or Fighting moves. The
types were not touched.

## The summary screen

`AshenAppendEvolutionLine` (`src/pokemon_summary_screen.c`):

- a POKeMON that evolves at a level OR with an item into the same POKeMON reads "Evolves at Lv40 or by item."
  (LAMPENT is the only one) where it used to read "Evolves in several ways.";
- the evolution line needs the nature and "met at" lines on one row. With a long nature name and a two-digit level
  ("Naughty nature, met at Lv21,") that row was too wide and the evolution line was dropped: 4 natures in 25 for a
  Lv 5 starter, 10 in 25 for a POKeMON met at Lv 10-99. The row now falls back to the narrow font instead.

## Checking it again

- `make check TESTS="Ashen starters"` (`test/ashen_starters.c`: the three on offer, evolution levels, the DUSK
  STONE still works, last forms within 15 points, the moves learned on evolving, the Lv 5 movesets, DIG, FLAME
  BURST, growth rates) and `make check TESTS="Ashen teams"` (the pier rules).
- Harness script 5 (debug builds; `data/scripts/ashen_harness.inc` EventScript_AshenHarnessPier, hl.c `script 5`):
  set `VAR_0x8004` to the starter (0 LITWICK, 1 SHROODLE, 2 TINKATINK); the party becomes that one Lv 5 starter
  (`AshenHarnessStarterOnly`) and CORIN's pier battle for it runs with no heal afterwards; `VAR_0x8005` = the
  outcome (1 won, 2 lost). Tap A until the player is free again and read the lead's HP (`partyhp 0`).
- In play (dev build of this pass): a new game for each pick through the pier fight; LITWICK Lv 21 to LAMPENT;
  LAMPENT Lv 39 to CHANDELURE with FLAMETHROWER; SHROODLE Lv 29 to GRAFAIAI with KNOCK OFF; the TINKATINK line as
  before; the party menu's EVOLVE on a Lv 46 LAMPENT; the summary lines above.
