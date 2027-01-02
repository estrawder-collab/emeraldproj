# Ashen Requiem: save layout rules

Players' saves have to keep loading in every later build. A save is read straight into the NEW build's structures
(`struct SaveBlock1`, `SaveBlock2`, `SaveBlock3` in `include/global.h`, and the PC boxes), so nothing that is already
saved may ever move, change size or change meaning. The baseline is **Build 53** (1 Jan 2027: the owner started a new save,
so the bag pockets grew in place: Items 60, Key Items 45, Poke Balls 30 slots; SaveBlock1 moved by 236 bytes and saves
from Build 46-52 no longer load. Before that the baseline was Build 46).

## Rules

1. Never insert, remove, reorder or resize a member of the save structures.
2. New saved data goes into bytes that are unused and zero in older saves: a `VAR_` / `FLAG_` slot, a filler, or a new
   member at the very end of a block (then update that block's size in `src/save.c` and `test/save.c`).
3. A NEW GAME started over a loaded save does not wipe SaveBlock2. Anything new kept there has to be cleared by hand
   (`src/new_game.c`, `ResetPokedex` in `src/pokedex.c`).
4. Species ids and Pokedex numbers are inside saved POKeMON and Pokedex flags. Custom species are only ever added at
   the END of the custom range (`include/constants/species.h`) and of `enum NationalDexOrder`
   (`include/constants/pokedex.h`). Never reorder, renumber or delete one that has been in a build someone played.
   When a build with a new species goes out, pin it with one line in the lock (`AshenSpeciesMoved_<Name>` in
   `src/save.c`).
5. `SPECIES_EGG` is not a fixed number (it is "one past the last species" and grows with every new species): never
   store it in the save.
6. A POKeMON's four moves are saved by number (11 bits each, so 2047 at most). The engine's own moves end at 847;
   the Ashen signature moves follow them (848 on, `include/constants/moves.h`) and are only ever added at the END of
   that block. The Z-Moves and Max Moves after them move up with each addition: they are never saved. An ability is
   saved as its slot (0-2), except MON TOOLS' "any ability", which keeps the ability's number in 9 bits (511 at
   most): custom abilities (320 on) are added at the end too. The lock pins both (`AshenMoveNumbersMoved`,
   `AshenSignatureMovesMoved`, `AshenAbilityNumbersMoved`).

## Where the data of each species is kept

| data | which | where |
| --- | --- | --- |
| seen / caught flag | Pokedex numbers 1-1032 | `SaveBlock1.dexSeen` / `dexCaught` (129 bytes each, as in Build 46) |
| seen / caught flag | Pokedex numbers 1033-1128 | `SaveBlock2.pokedex.ashenDexSeen` / `ashenDexCaught` (12 bytes each) |
| DexNav search level | species ids 0-1572 (Build 46's) | `SaveBlock3.dexNavSearchLevels` (1573 bytes) |
| DexNav search level | species ids 1573-1652 (custom) | `SaveBlock2.pokedex.ashenDexNavLevels` (80 bytes) |
| DexNav chain | | `SaveBlock3.dexNavChain` at offset 1573, as in Build 46 |
| an EGG in a Hall of Fame record | | species 1573 with the name "EGG" (or "Bad EGG"), as in Build 46 |

The three `ashen...` arrays fill the 0x68 bytes of `struct Pokedex` that the engine marks "previously dex flags, feel
free to remove"; they are zero in every older save. All reads and writes go through `GetSetPokedexFlag`
(`src/pokedex.c`) and `AshenDexNavSearchLevelPtr` (`src/dexnav.c`): never index the arrays directly.

Hall of Fame: Build 46's `SPECIES_EGG` was 1573, which is the first custom species from now on. A record is saved
with 1573 for an EGG whatever `SPECIES_EGG` is in the build (`AshenHofTeamToSaved`), and when a record is read, 1573
counts as an EGG only if it carries an EGG's name (`AshenHofTeamFromSaved`, `src/hall_of_fame.c`). The one case this
gets wrong: a real species-1573 POKeMON nicknamed exactly "EGG" is shown as an EGG in the record viewer.

Room: Pokedex numbers up to **1128** (103 new numbers after Pecharunt's 1025) and **80** custom species. Species ids
have 11 bits in a saved POKeMON (up to 2047).

## Free space left (Build 46 layout)

- SaveBlock1: 68 bytes after its last member (304 before the bigger bag); `filler1`, 52 unused bytes at 0x988.
- SaveBlock2: 84 bytes after its last member.
- SaveBlock3: 48 bytes after its last member.

When the Pokedex or custom-species room runs out, add a second block in one of these and teach `AshenDexFlagByte` /
`AshenDexNavSearchLevelPtr` about it: no old save has to be converted, the new bytes read as zero.

## The lock, the tests, the check

- `src/save.c`, "SAVE LAYOUT LOCK": `STATIC_ASSERT`s stop the build when a block changes size, when the Pokedex or
  DexNav data moves, when the custom species range or a pinned species moves, or when the room above runs out. An
  engine update that adds species of its own trips it too: saved custom POKeMON would then need their ids remapped
  when an old save is loaded.
- `test/save.c`, `test/ashen_save_layout.c`: `make check TESTS="Ashen save"` (and `TESTS="SaveBlock"`).
- `python3 tools/ashen/check_save_layout.py` (after a build; needs `pip install pyelftools`): asks the compiler where
  every saved field is (1630 of them) and compares with `tools/ashen/save_layout_reference.txt`. Run it after any
  change to a saved structure, a config change or an engine update: the asserts pin sizes and the Pokedex data, this
  also catches two fields swapped or a field moved inside a block whose size stays the same. After a RELEASE that
  added saved fields, and only if the check passes, write a new reference
  (`--dump tools/ashen/save_layout_reference.txt --label "Build NN"`).

## Adding a species

Everything else a species needs (data, art, cry, checks) is in `docs/ashen_requiem/cinderhall_species.md`; this is
the save side of it.

1. `species.h`: after the last custom species. `pokedex.h`: after the last number, and `NATIONAL_DEX_COUNT`.
2. Build. The lock says so if the room has run out.
3. `make check TESTS="Ashen save"`.
4. When the build goes to players: add its `AshenSpeciesMoved_<Name>` line to the lock.

Pinned so far:

| species | id | Pokedex no. | first build |
| --- | --- | --- | --- |
| MOURNAVEN | 1573 | 1026 | Build 47 |
| PAPYRE | 1574 | 1027 | Build 47 |
| EMBADGER | 1575 | 1028 | Build 47 |
| PURRVEIL | 1576 | 1029 | Build 47 |
| BEACONCH | 1577 | 1030 | Build 47 |
| STRAWISP | 1578 | 1031 | Build 47 |
| VITRELK | 1579 | 1032 | Build 47 |
| OHMERON | 1580 | 1033 | Build 47 (the first number in SaveBlock2's extra flags) |
| VOLEMBER | 1581 | 1034 | Build 47 |
| BOLLERMIT | 1582 | 1035 | Build 47 |
| STOKROAK | 1583 | 1036 | Build 47 |
| NOCTALLY | 1584 | 1037 | Build 47 |
| NEWTRON | 1585 | 1038 | Build 47 |
| TREADILLO | 1586 | 1039 | Build 47 |
| KLAXOWL | 1587 | 1040 | Build 47 |
| SLAGAPACE | 1588 | 1041 | Build 47 (the first number in the SECOND extra flag byte) |
| FERROCUR | 1589 | 1042 | Build 47 |
| HEARTHULK | 1590 | 1043 | Build 47 |
| TOPIARCHIN | 1591 | 1044 | Build 47 |
| SCARABLOOM | 1592 | 1045 | Build 47 |
| REDACRANE | 1593 | 1046 | Build 47 |
| GASKEEL | 1594 | 1047 | Build 47 |
| NETTLEBUOY | 1595 | 1048 | Build 47 |
| SONANGLER | 1596 | 1049 | Build 47 (the first number in the THIRD extra flag byte) |
| CAPSTANCER | 1597 | 1050 | Build 47 (the kit's rebuild with the grown forms, 25 Dec 2026) |
| MARMOLDER | 1598 | 1051 | Build 47 (the kit's rebuild with the grown forms, 25 Dec 2026) |
| STUBBLAZE | 1599 | 1052 | Build 47 (the kit's rebuild with the grown forms, 25 Dec 2026) |
| MAZEQUILL | 1600 | 1053 | Build 47 (the kit's rebuild with the grown forms, 25 Dec 2026) |
| VITRIARCH | 1601 | 1054 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| FURNAPACE | 1602 | 1055 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| SMELTOAD | 1603 | 1056 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| PYRIGAMI | 1604 | 1057 | Build 47 (the kit's third rebuild, 25 Dec 2026; the first number in the FOURTH extra flag byte) |
| TREADNOUGHT | 1605 | 1058 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| PHAROPOD | 1606 | 1059 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| MORAYDUCT | 1607 | 1060 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| LAMENTALON | 1608 | 1061 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| CHARBROCK | 1609 | 1062 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| CHALKULA | 1610 | 1063 | Build 47 (the kit's third rebuild, with the ten more grown forms, 25 Dec 2026) |
| WEIRGEON | 1611 | 1064 | added the night of 25 Dec 2026: not in a kit yet (the last number in the fourth extra flag byte) |

`tools/ashen/species/add_species.py` writes a species' line into the lock as soon as it is added, so that test ROMs
handed to the owner are covered too.

## History

- Build 46: the baseline.
- Build 47: the Cinderhall species. Its first kit, of 24 Dec 2026, had the first five: MOURNAVEN, then PAPYRE,
  EMBADGER, PURRVEIL and BEACONCH. No saved field moved (Build 46 saves load as they are); `SPECIES_EGG` became 1578.
  The kit was rebuilt on 25 Dec 2026 from commit e7206fba with all 24 of the table above (ROM SHA-1
  b8ee90874151bcb9eb943d1f1b96c59ee15c684f); a Build 46 save still loads as it is. Neither kit had gone out to
  testers when this was written. The steps in between:
- After the kit of 24 Dec: STRAWISP, VITRELK, OHMERON, VOLEMBER (`SPECIES_EGG` 1582). OHMERON and VOLEMBER are the
  first to use the extra Pokedex flags in SaveBlock2.
- Then BOLLERMIT, STOKROAK, NOCTALLY, NEWTRON (`SPECIES_EGG` 1586): Pokedex numbers 1035-1038, bits 2-5 of the
  first extra flag byte (`test/ashen_save_layout.c` pins all six bits).
- Then TREADILLO, KLAXOWL, SLAGAPACE, FERROCUR (`SPECIES_EGG` 1590): Pokedex numbers 1039-1042 = bits 6 and 7 of
  the first extra flag byte and bits 0 and 1 of the second (pinned by the same test).
- Then the seven of 25 Dec 2026, HEARTHULK, TOPIARCHIN, SCARABLOOM, REDACRANE, GASKEEL, NETTLEBUOY, SONANGLER
  (`SPECIES_EGG` 1597): Pokedex numbers 1043-1049 = bits 2 to 7 of the second extra flag byte and bit 0 of the
  third (pinned by the same test).
- Then the four grown forms of 25 Dec 2026, CAPSTANCER, MARMOLDER, STUBBLAZE, MAZEQUILL (`SPECIES_EGG` 1601), which
  BOLLERMIT, VOLEMBER, STRAWISP and TOPIARCHIN evolve into: Pokedex numbers 1050-1053 = bits 1 to 4 of the third
  extra flag byte (pinned by the same test). The Build 47 kit was rebuilt with them the same day (ROM SHA-1
  c5ac6101bab3fd6fb9e7cf322056a60d3318eef3); it had still not gone out to testers when this was written. 28 of the
  80 custom species and 21 of the 96 extra Pokedex numbers are used.
- Then ten more grown forms the same day, VITRIARCH, FURNAPACE, SMELTOAD, PYRIGAMI, TREADNOUGHT, PHAROPOD,
  MORAYDUCT, LAMENTALON, CHARBROCK, CHALKULA (`SPECIES_EGG` 1611): Pokedex numbers 1054-1063 = bits 5 to 7 of the
  third extra flag byte and bits 0 to 6 of the fourth (pinned by the same test). 38 of the 80 custom species and 31
  of the 96 extra Pokedex numbers are used. The Build 47 kit was rebuilt a third time with them that day (ROM SHA-1
  f0584aa29ead83103fc3c1b8a7165a55f7f9ce88); it had still not gone out to testers.
- The names-and-stats pass of the same day changed base stats, catch rates, Exp. and EV yields, held items and the
  level BOLLERMIT evolves at, and renamed PINGLER to SONANGLER. None of that is in a save: species are saved by id,
  and a POKeMON's stats are worked out again from its species whenever it is looked at. A caught PINGLER keeps its old
  name as a nickname. A BOLLERMIT at Lv 22 or 23 in a save evolves at Lv 24.
- The starter rebalance and the signature moves and abilities of the same evening: evolution levels, base stats
  and level-up lists are not in a save. Seven moves were added as numbers 848-854 and two abilities as 320 and 321,
  at the end of their lists; the Z-Moves and Max Moves moved up by seven, which no save can notice. One ability
  slot of SLAGAPACE, FURNAPACE, NEWTRON, HEARTHULK, TOPIARCHIN and MAZEQUILL changed: a saved one keeps its slot
  and has the new ability. A saved LAMPENT at Lv 40 or more evolves at its next level (or from the party menu's
  EVOLVE). Not in a kit when this was written.
- Then WEIRGEON the same night (`SPECIES_EGG` 1612), the Spillway's sturgeon: Pokedex number 1064 = bit 7 of the
  fourth extra flag byte, the last bit of that byte (pinned by the same test). 39 of the 80 custom species and 32
  of the 96 extra Pokedex numbers are used. Not in a kit when this was written.
- The battle forms (30 Dec 2026, `SPECIES_EGG` 1620): MEGA LAMENTALON 1612, MEGA CHARBROCK 1613, MEGA TREADNOUGHT
  1614, MEGA PHAROPOD 1615, G-MAX HEARTHULK 1616, G-MAX KLAXOWL 1617, G-MAX OHMERON 1618, G-MAX WEIRGEON 1619. A form
  is never saved (it turns back at the end of every battle) and has no Pokedex number of its own; its id is pinned
  anyway so the ids after it stay put. They take 8 of the 80 custom species slots (47 used). Mega Stones = items
  902-905 (pinned); the G-Max moves came after G-Max Rapid Flow (Max Moves are never saved). VAR_ASHEN_TOGGLES
  bits 5-8 = the stones taken. Not in a kit when this was written.
- Crow test ROM (24 Dec 2026, one private copy, before this layout): SaveBlock3's search-level array had one entry
  more, which put the DexNav chain counter one byte later, and an EGG in an older Hall of Fame record was shown as
  the crow. Its saves load in later builds; the chain counter can start from a leftover number once.
