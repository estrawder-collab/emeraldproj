# Ashen Requiem: Cinderhall species

Original POKeMON of the Cinderhall region. They are new creatures (never a redraw of an existing POKeMON) and live in
the custom range at the end of `include/constants/species.h`.

## The species so far

| name | species id | Pokedex no. | type | where | first build |
| --- | --- | --- | --- | --- | --- |
| MOURNAVEN, the Vigil POKeMON | 1573 | 1026 | Ghost / Flying | Hollow Road, new-row places 12 and 13 (4% + 4%, lv 44-45) | Build 47 |

MOURNAVEN: 72 / 58 / 66 / 98 / 86 / 90 (470), Cursed Body / Insomnia, hidden Flame Body, catch rate 75, 0.6 m,
3.4 kg, no evolution, egg groups Flying + Amorphous. A crow in an ash shawl with an ember at its chest that perches
on the chalked lists of the dead (the 412 NAMES). It watches the player on the map (`OWE_WATCH_PLAYER_NORMAL`) and
its ember flares in the front animation (`ANIM_GLOW_ORANGE`). Its name and numbers are a first draft and can change
freely; its species id and Pokedex number cannot (see below). If a species is renamed after players caught one,
theirs keep the old name as a nickname.

## Where they live: the new row of land places

A new species takes nobody's place. Every land (grass) list has 18 places: the classic twelve and a NEW ROW of six.

| place | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chance % | 16 | 16 | 8 | 8 | 8 | 8 | 5 | 5 | 4 | 4 | 1 | 1 | 4 | 4 | 2 | 2 | 2 | 2 |

- Place 12 + j takes its share from classic place j (16 + 4 = the old 20, 8 + 2 = the old 10). Places 6-11 are as
  they always were.
- A list in `src/data/wild_encounters.json` that names only the classic twelve is built with place 12 + j = a copy
  of place j (`tools/wild_encounters/wild_encounters_to_header.py`), and the game gives a new place exactly the
  rolls it took from its partner (`AshenLandSlotFromRoll`, `src/wild_encounter.c`). So a route with nothing in the
  new row spawns what it always did, roll for roll.
- To put a species on a route: add entries AFTER the twelfth in that map's `land_mons.mons` (the 13th entry is
  place 12, and so on). To leave a place of the row as it was, skip it with `{"species": "SPECIES_NONE"}` or stop
  the list before it.
- DexNav: a map with more than twelve kinds of land POKeMON shows a third row, and the land icons (and the cursor
  on them) are drawn at two thirds of their size so three rows fit the box (`src/dexnav.c`, `LandRowsCompact`).
  Every other map's screen is unchanged.
- Not touched: saves (wild lists are not saved), water / fishing / Rock Smash / hidden lists, the daily outbreak
  (it picks from classic places 4-11), a lure (it mirrors the classic twelve; a new place counts as its partner).
- Tests: `make check TESTS="Ashen wild"` (`test/ashen_wild_slots.c`): the chances, every roll of every land list
  in the game, and MOURNAVEN's two places.

## What never changes

A species id and a Pokedex number are inside saved POKeMON and Pokedex flags. Once a build with the species has
been played: never reorder, renumber or remove it, and add new ones AFTER the last one in `species.h` and
`pokedex.h`. Each shipped species has a line in the save layout lock (`AshenSpeciesMoved_<Name>` in `src/save.c`)
that stops the build if it moves. Room: 80 custom species, Pokedex numbers up to 1128
(`docs/ashen_requiem/save_layout.md`).

## What a species needs (MOURNAVEN is the worked example)

`tools/ashen/species/mournaven/` builds MOURNAVEN from two 64x64 source drawings (`src/`) and is re-runnable:
`build_all.py` (every graphic), `make_cry.py` (the cry), `apply_species.py` (every source edit below, each one
checked so a second run changes nothing). Copy the folder for the next species.

| what | where |
| --- | --- |
| species constant | `include/constants/species.h`, before `SPECIES_CUSTOM_END` |
| Pokedex number | `include/constants/pokedex.h`: end of `enum NationalDexOrder`, and `NATIONAL_DEX_COUNT` |
| stats, names, Pokedex text, picture sizes | `src/data/pokemon/species_info/ashen_families.h` |
| level-up moves | `src/data/pokemon/level_up_learnsets/ashen.h` |
| every move it can be taught | `src/data/pokemon/all_learnables.json` (the build picks its TMs and tutor moves from this) |
| graphics lines | `src/data/graphics/pokemon.h` |
| map sprite frames | `src/data/object_events/object_event_pic_tables_followers.h` |
| Pokedex sort orders (name, weight, height) | `src/data/pokemon/pokedex_orders.h` |
| cry | `include/constants/cries.h`, `sound/cry_tables.inc`, `sound/direct_sound_data.inc` |
| where it lives | `src/data/wild_encounters.json` |
| its line in the lock | `src/save.c` |

Art, in `graphics/pokemon/<name>/`, all indexed PNGs with index 0 see-through:

- `anim_front.png` 64x128 (two 64x64 frames), `back.png` 64x64, `normal.pal` + `shiny.pal` (16 colours each; the
  front and back pictures share them).
- `icon.png` 32x64 (two frames) drawn on one of the six shared icon palettes (`iconPalIndex`).
- `footprint.png` 16x16, 1 bit.
- `overworld.png` 192x32 = six 32x32 frames (south, south 2, north, north 2, west, west 2) with
  `overworld_normal.pal` + `overworld_shiny.pal`: the follower and the wild POKeMON walking on the map.

Cry: 8-bit mono WAV at 10512 Hz in `sound/direct_sound_samples/cries/`.

## Checks after adding or changing one

1. Build. The lock in `src/save.c` says so if the room ran out or an older species moved.
2. `make check TESTS="Ashen species"` (every Cinderhall species has all of its data) and
   `make check TESTS="Ashen save"`; the engine's own species-wide tests are in `test/species.c`, `test/daycare.c`,
   `test/text.c` (name widths) and `test/battle/front_anim.c`.
3. `python3 tools/ashen/check_save_layout.py`.
4. In the game: meet it on the map, fight it, catch it (Pokedex registration page), Pokedex list / area / cry /
   size pages, party icon, summary pages, follower, its back picture, shiny, a TM from the bag.
5. A generator that rewrites `src/data/wild_encounters.json` can drop it from its route: afterwards check with
   `grep SPECIES_<NAME> src/data/wild_encounters.json` (for MOURNAVEN, `make check TESTS="Ashen wild"` says so).

The bug reporter (`tools/ashen/gen_report_lua.py`) reads the species list from the source, so new species show up
by name in testers' reports without any change.
