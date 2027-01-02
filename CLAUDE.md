# Ashen Requiem (ROM hack) — working notes

Original Reborn-inspired story on pokeemerald-expansion 1.18.0 (was 1.17.3 until 30 Dec 2026). Author credit: Demon_Quingar91.
All work is on the `ashen-requiem` branch. Story bible (premise, cast, 10 gyms, chapter outline):
https://claude.ai/code/artifact/02960dca-3487-4c52-a5b5-2ad9002744f4

Never open PRs or issues upstream (rh-hideout): their CONTRIBUTING.md bans LLM-written contributions.
Commit author: `Demon_Quingar91 <estrawder-collab@users.noreply.github.com>`.

## Build
`make -j$(nproc)` → `pokeemerald.gba`. Needs arm-none-eabi toolchain (Linux/WSL: `gcc-arm-none-eabi
binutils-arm-none-eabi libnewlib-arm-none-eabi libpng-dev`). ROM is ~91% of 32 MB because
`OW_GFX_COMPRESS` is FALSE for overworld wild encounters; watch the size.

## Status
- Done: config pass, opening (ferry → pier → starter → Corin), badge 1 chapter in Saltgate Docks
  (smugglers, Dex Harrow's rain gym, Tide Badge, DexNav, TM Water Pulse, north gate), clinic/mart,
  landlady whiteout scene, player family name, overworld wild encounters.
- Done: badge 2 chapter — Old Rail Bridge (Route 110 layout, ground path; Saltgate connects up to it) and
  Rustline (Mauville layout): eviction scene + Wren, Wren's workshop, depot guard, wrecked Core Shuttle
  car (assessor fight, parent's engineer ID), Nadia's gym (Mauville barriers on her own floor plan, see RUSTLINE GYM; Tailwind, Rivet Badge,
  TM Steel Wing), clinic, mart. Built by `tools/ashen/gen_badge2.py` + hand-written scripts.inc files.
- Done: badge 3 chapter — Rustline west checkpoint (Wren's fake-truck distraction once story = 7),
  Withered Walk (Route 117 layout), Gardenshade (Verdanturf layout): Wren arrival scene, Halcyon decon crew,
  Fern's gym (rotating gates in her own hedge maze, see GARDENSHADE GYM; Grassy Terrain, Thorn Badge, TM Bullet Seed), Okonkwo lab (soil report:
  radiation, not fire), clinic, mart. Built by `tools/ashen/gen_badge3.py` + hand-written scripts.inc files.
- Done: badge 4 chapter — Rustline north gate (Bram vouches for you once story = 11), Glassfields (Route 111
  layout, ash weather, desert open, rock-smash rocks removed), The Kiln (own layout since the city redesign, joined to Glassfields'
  west junction at offset 54): clinic pledge scene, Halcyon Wellness Office, Furnace Tunnels (own layout,
  Voss + burn manifest), Bram's gym (own 1F/B1F since the gym redesign, see KILN GYM; buried trainers, WEATHER_DROUGHT = sun, Forge Badge,
  TM Overheat). Built by `tools/ashen/gen_badge4.py` + hand-written scripts.inc files.
- Done: badge 5 chapter — Glassfields slag roadblock (VAR_HIGHWAY_STATE, opened by Bram's badge), Old Highway
  (Route 113 layout), Lanternrow (Fallarbor layout): Corin + Covenant herald arrival battle (2 slots by starter),
  Lantern Press (manifest), black-market move tutor (¥2000 relearner), Vesper's gym (own floor plan, see LANTERNROW GYM; rotating
  statues, Psychic Terrain, Veil Badge, TM Calm Mind), then her reading warps to CoreMemory (Space Center 1F
  layout, sepia tint): the parent tries to vent the Core, "the DIRECTOR'S KEY" locks the safeties.
  Built by `tools/ashen/gen_badge5.py` + hand-written scripts.inc files.
- Done: badge 6 chapter — Lanternrow west gate (VAR_BRINE_ROAD_STATE, open from story 20), Floodgate Road
  (Route 121 layout, rain), Brineworks (Rustboro layout; joined to Floodgate Road's west edge at offset 0): twins
  break up a gang fight, Wren's home district, Tide Rat / Pipe King street trainers, Purification Tower (own
  water-works floors, see PURIFICATION TOWER: Covenant grunts, Corin DOUBLE battle at the tank intake, Sister Maelis' first appearance), twins' gym
  (Rustboro gym layout, double battle, Electric Terrain, Current Badge, TM Shock Wave).
  Built by `tools/ashen/gen_badge6.py` + hand-written scripts.inc files. Route 114 was skipped: it needs Surf.
- Done: HM-free field moves. Key items ITEM_MACHETE (Cut, from Fern after badge 3), ITEM_SLEDGEHAMMER (Rock Smash)
  and ITEM_HAUL_GLOVES (Strength) (both from Bram after badge 4), ITEM_RAFT (Surf, from Wren in Brineworks after
  badge 6). Items 874-877 in `include/constants/items.h` / `src/data/items.h` (reused icons). The tool paths are
  at the top of EventScript_CutTree / RockSmash / StrengthBoulder (`field_move_scripts.inc`) and EventScript_UseRaft
  (`surf.inc`); `GetInteractedWaterScript` (field_control_avatar.c) offers Surf when the Raft is in the bag, and
  `SurfFieldEffect_Init` (field_effect.c) skips the POKéMON cut-in when tMonId == PARTY_SIZE. Party POKéMON with
  the HM moves still work as in vanilla. The last three (`src/ashen_field_tools.c`, items 879-881, tests in
  `test/ashen_field_tools.c`): ITEM_GRAPPLE_WINCH (Waterfall: GetInteractedWaterScript + EventScript_UseGrappleWinch),
  ITEM_REBREATHER (Dive down and up: TrySetupDiveDown/EmergeScript + EventScript_UseRebreather / SurfaceRebreather),
  ITEM_STORM_LANTERN (Flash: SetDefaultFlashLevel lights any `requires_flash` map while it's in the bag, no menu).
  Tools skip the badge check and the POKéMON cut-in (mon slot PARTY_SIZE in the Waterfall/Dive field effects).
  The Lantern comes from the Lantern Press editor (story 17; saves past 17 get it on the next talk) and lights the
  Catacombs (B1F/B2F requires_flash). DexNav works at flash level 1 (lit), not in an unlit cave (`dexnav.c`).
- Done: postgame waters (`tools/ashen/gen_postgame.py` + hand-written scripts.inc). Story 39: Ilse on the Spire's south dock
  (62,34; FLAG_HIDE_SPIRE_ILSE set/cleared in HalcyonSpire_OnTransition) gives Rebreather + Grapple Winch
  (FLAG_RECEIVED_DIVE_TOOLS). Halcyon Spire's east edge -> HalcyonBay (own 80x40 layout + seabed from one mask, `tools/ashen/gen_halcyonbay.py` after gen_postgame.py; offset 0; dive -> HalcyonBay_Underwater,
  whose water door 38,22 (basin north wall; surface D = seabed floor, B surfaces) -> SunkenIntake_Underwater (own 18x12 trench, `tools/ashen/gen_intake_underwater.py`, door 6,10) -> surface into SunkenIntake (own 22x20 grotto, `tools/ashen/gen_sunkenintake.py`, emerge point 15,16, DARK): the cemented
  Halcyon crate = the Core's control recorder (parent's last words, Thane's order; FLAG_ASHEN_FOUND_RECORDER)).
  HalcyonBay's east edge -> Spillway (own 40x40 layout, `tools/ashen/gen_spillway.py` run after gen_postgame.py; offset 0): Winch up the falls; plateau has a Lantern Press medic
  (28,7, heals) in front of the Press's field TENT (`tools/ashen/gen_spillway_camp.py` after gen_spillway.py: new 3x2 canvas
  art in gTileset_EverGrande at 27-29,5-6 where Ever Grande's clinic was stamped), Suicune lv70 (12,1) in front of the sealed tunnel mouth (12,0; setmetatile on load; hidden by
  FLAG_ASHEN_SUICUNE_CAUGHT only when caught). The bay is open from badge 6 (Raft) but dive/falls need the postgame tools.
  check_reach can't follow rafting/diving/the falls, so these maps show UNREACHED/POCKET findings that are fine.
- Done: postgame Brineworks (`tools/ashen/gen_postgame_wren.py` + hand-written scripts). Story 39: the twins hand the gym to
  WREN (TRAINER_WREN_1 = recycled MAY_LILYCOVE_MUDKIP, lv 80-84 scrapheap team, Grafaiai ace; first win gives a Master Ball +
  FLAG_DEFEATED_WREN_GYM, then rematches any time via cleartrainerflag) and run the Purification Tower (stand at its door);
  CORIN fixes pipes at (9,19). Burn/Seal lines for Wren, the twins and Corin; gym sign + guide change. Visibility flags
  (FLAG_HIDE_BRINE_GYM_TWINS / _GYM_WREN / FLAG_HIDE_BRINE_POSTGAME, street Wren) are set on transition from VAR_ASHEN_STORY.
- Done: postgame rematches (`tools/ashen/gen_postgame_rematch.py`, re-runnable: script blocks sit between `@ >>> postgame
  rematch` / `@ <<<` markers). Story 39: every leader + Corin rematch any time (cleartrainerflag before each battle), lv 78-85,
  TRAINER_<LEADER>_REMATCH = recycled May/Brendan Route 103/110/119 battles. Dex/Nadia/Fern/Bram/Vesper have new 6-mon teams;
  twins (double, at the tower), Osric (0 Spe IVs), Skye, Mara (roof), Ilse (Spire dock, after the dive tools), Corin (2 starter
  variants, Brineworks pipes) keep story teams raised. Each leader's talk script starts with `goto_if_ge VAR_ASHEN_STORY, 39,
  <Leader>Postgame` (Fern's in her lab): a Burn or Seal line about their town, then the rematch offer.
  Rematch teams (and Wren) hold radioactive items by town tier (RAD dict in gen_postgame_rematch.py; Wren's in gen_postgame_wren.py).
- Done: radioactive items (double-edged, three tiers: Dim far from the Core, Glowing in the burn zone, Molten near it).
  Items 882-893 (`include/constants/items.h`, data in `src/data/items.h`, holdEffectParam = tier strength):
  CORE SHARD / RAD STIM / RAD TONIC: REDESIGNED Jan 2027, see "RADIOACTIVE ITEMS REDESIGNED" below,
  ASH CANDY (bag: 10k/30k/100k Exp. via the Exp. Candy path, EXP_100000 added; scars one random IV by 4/8/12,
  `AshenApplyAshCandyScar` in party_menu.c). Hold effects HOLD_EFFECT_ASHEN_* in `src/battle_hold_effects.c` + damage
  modifier in `GetAttackerItemsModifier` (battle_util.c); battle scripts BattleScript_AshenRadStim/RadTonic; tests in
  `test/battle/hold_effect/ashen_radioactive.c` (add it to TEST_SRCS_IN). 24 hidden spots by `tools/ashen/gen_rad_items.py`
  (flags FLAG_HIDDEN_ITEM_ASHEN_RAD_01-24 = 0x27B-0x292; re-run after map edits). ITEM_DOWSING_MACHINE is renamed GEIGER
  COUNTER; Fern gives it with the soil report (story 11; saves past that get it on the next talk).
- Done: ending-dependent postgame (`tools/ashen/gen_postgame_reach.py` + hand-written scripts.inc). NORTH REACH (own layout since
  the postgame redesign, `tools/ashen/gen_northreach.py`, run after gen_postgame_reach.py) joined to Brineworks' top edge (offset 0); Brineworks' north road is fenced (a real fence on row 2, taken down by Brineworks_OnLoad;
  VAR_NORTH_REACH_STATE 0x40B8 is still set at 39 but nothing reads it now). BURN: grey ASH tint (`AshenEndingTint`, fieldmap.c: every withered map +
  North Reach), WEATHER_VOLCANIC_ASH set on transition, Covenant elder/settler at NEW CINDERHALL's hearth (sign 16,64), trainers
  FLINT/VESTA/GRIT. SEAL: withered maps at half tint strength, North Reach full colour; Lantern Press volunteer, soil tester,
  trainers PIPPA/MASON/OKORO. Both: CALLOWAY (fled the Spire) at the grove (13,7), lv 83-85 (Burn team holds rad items); beating
  him gives Sacred Ash (Burn) / Gold Bottle Cap (Seal) and shows HO-OH (Burn) or CELEBI (Seal) lv 70 at 13,6 (hidden only once
  caught, like Suicune). Visibility flags 0x293-0x298 set on transition; 0x299 Calloway beaten, 0x29A/0x29B caught. Wild table:
  MAP_NORTH_REACH = Burn set; after the Seal `GetCurrentMapWildMonHeaderId` reads the unused MAP_ROUTE115 entry (Seal set).
  New plan (40x80, General + Fallarbor): sea west (shore autotiler, primary pieces only), rock wall east (General mountain
  autotiler), forest between; a walkable road winds the whole way (x 20-21 from the Brineworks, rows 70-71, x 24-25, rows
  40-41, x 14-15, rows 14-15, x 20-21 to the grove). Hearth field rows 60-79, burnt woods 40-59 (Rock Smash 26,51 -> Full
  Restore pocket), cliff road 28-39 (sealed cave sign 29,37; raft-only islet with the Leftovers 2,30), meadow 12-27, grove
  0-11. check_reach's only finding is the islet. BizHawk: fence, both endings' people, signs,
  weather/tints, both Calloway fights, Ho-Oh/Celebi appearing and Ho-Oh staying after a KO all ran; the catch path is Suicune's.
- Done: MIREWOOD (`tools/ashen/gen_postgame_mire.py`, re-runnable, + hand-written scripts.inc): the swamp where Halcyon drained
  the Core's coolant. Gardenshade's tunnel (8,1) warps there; Gardenshade_OnLoad puts the cave mouth back from story 39 (it stays
  boarded before; gen_boards.py keeps it boarded). LAYOUT_MIREWOOD 40x54 (own copy of the VANILLA Fortree
  tileset, gTileset_Mirewood: gen_ruins/gen_scars had reused Route 119's river/cliff metatiles for scar art) is REDRAWN by
  `tools/ashen/gen_mirewood.py` (run it AFTER gen_postgame_mire.py, which still crops Route 119): General pieces only, pond
  shores by the autotiler learned from Route 102/120 ponds. The BLACK POOL (8-28, 5-19) with a west arm (2-7, 5-9); below the
  arm the raft-only SHELF (2-6, 10-17; Maelis/Voss/legendary 4,12, Focus Sash 2,16, Ash Candy 4,15), closed by the pool's west
  bank and trees; trail from the arrow warp (17-19,53, Fortree 782/783) north on x 18-19, east trail rows 24-25 to the PUMP
  HOUSE (General house, door 33,23, LAYOUT_HOUSE1 / own house layout): medic heals, Fern's aide, Halcyon's outfall log
  ("Authorized: A. THANE"); east-bank path x 30-31 to the lookout (35,6); west trail rows 38-39; reeds and marsh pools.
  BURN: ash tint + VOLCANIC_ASH, trainers TALLOW/CASK/BRACKEN, SISTER MAELIS on the shelf (4,12; class CHANNELER_FRLG renamed
  "SISTER" in battle_main.c, Channeler pic, lv 83-86) -> Ability Patch, ENTEI lv70 appears on her tile. SEAL: swamp-murk tint
  (ASHEN_TINT_MIRE) + rain, trainers SEDGE/TOLLAN/MARSH, VOSS (Halcyon decon) -> Ability Patch, PECHARUNT lv70. Wild table:
  MAP_MIREWOOD = Burn set, Seal reads the unused MAP_ROUTE119 entry. Flags 0x2A0-0x2A8. Fern's postgame line points there.
  Checked headless with tools/ashen/hl.c (both endings: tunnel, arrival, pump house, raft to the beach, both bosses, both
  legendaries appearing and starting their battles, NPC/trainer lines).
- Done: OLD CINDERHALL (`tools/ashen/gen_postgame_ashfall.py`, re-runnable, + hand-written scripts.inc): the old town north
  of the Spire. HalcyonSpire_OnLoad takes the two trees at 14-15,0-1 down from story 39 (connection offset -1: Spire x 14-15 =
  town x 15-16); check_reach can't see that, so Old Cinderhall shows UNREACHED (fine). LAYOUT_OLD_CINDERHALL 32x30 on
  gTileset_OldHighway (asphalt avenue x 14-17, plaza x 11-20 rows 8-16, cross streets rows 12-14 / 21-23, six shut houses
  with door signs, the NW one = the family home (mailbox 2,10 reads the family name), ash grass yards, wrecks, medic 13,26).
  BURN: ash tint + VOLCANIC_ASH, Covenant pilgrims, CASS/OREN/DREG, KEEPER EMBRY (15,11, lv 84-86, Fire/Ghost) -> Life Orb,
  camera shake, HEATRAN lv70 at 15,10. SEAL: half tint + sun, Lantern Press archivist reading the 412 names, TESS/HOLT/IVY,
  SURVEYOR PELL (Halcyon Renewal office, demolition order, lv 84-86) -> Leftovers, CRESSELIA lv70. Trainers recycle unused
  slots (CINDY_2, DUDLEY, KAYLEE, TERRY, LUCAS_2, MIKE_1, GRUNT_UNUSED, GINA_AND_MIA_2). Wild: MAP_OLD_CINDERHALL = Burn set,
  Seal reads the unused MAP_ROUTE116 entry. Flags 0x2D9, 0x4E0-0x4E8. Headless: crossing, both bosses, both legendaries.
- Done: THE ASHEN CIRCUIT (`tools/ashen/gen_postgame_circuit.py`, re-runnable; run it after gen_door_lines.py, which no
  longer owns the club door's sign): postgame battle hall in the old GILDED CLUB (Halcyon Spire door 31,23; HalcyonSpire_OnLoad
  puts METATILE_Lilycove_Door back from story 39; the sign reads ASHEN CIRCUIT from then). HalcyonSpire_Circuit on
  LAYOUT_ASHEN_CIRCUIT 18x14 (Building + BattleArena art on a new plan: wall, host's desk with LIORA 9,3 reached only from
  9,4, scoreboard cabinet 1-3,3-4 = best streak, the ring x 5-12 rows 6-11 between spectator benches, mat 9,13). A run =
  sets of seven: battles 1-6 drawn without repeats from 15 (leader rematch teams, Corin by starter, Wren, the four
  Meridian Elites) by `AshenCircuitPrepare` (src/ashen_circuit.c; sets VAR_RESULT + VAR_OBJ_GFX_ID_0 from
  src/data/ashen_circuit.h, the foe appears in the ring as OBJ_EVENT_GFX_VAR_0 at 11,8, you stand at 6,8), the seventh is
  LIORA (recycled TRAINER_TUCKER, lv 89-90). Healed after every win; a loss doesn't white out (B_FLAG_NO_WHITEOUT =
  FLAG_ASHEN_CIRCUIT_NO_WHITEOUT, set only during a run, cleared on transition) and ends the streak. Run state in
  VAR_TEMP_1 (used mask) / _2 streak / _4 wins in set / _5 sets; VAR_CIRCUIT_BEST (0x40F8). Prize per set: Bottle Cap x2,
  Ability Capsule, Gold Bottle Cap, Ability Patch, Molten Ash Candy x2, PP Max x3, Master Ball (once, 0x4EB), then 3-6
  again. Spectators have Burn/Seal lines. Headless: door, rules, battles, streak/best, Liora, set prize, retire, loss.
- Done: THE UNDERTOW (`tools/ashen/gen_postgame_undertow.py`, re-runnable): Director Thane's private berth in the sea cliff
  east of the Spire, through the old Aqua Hideout WATER DOOR at Halcyon Spire 70,5 (raft in; you come back out on the raft).
  Before story 39 a drawn HALCYON chain fence (new FENCE / FENCE_SIGN metatiles in gTileset_Cave, palette 5; the generator resets
  the cave tileset from git first) is set across row 24 (x 11-18, sign plate 14,24 = its bg sign) by Undertow_OnLoad, a Halcyon
  guard stands at 12,25 (FLAG_TEMP_11, hidden from 39), the medic only shows from 39 (FLAG_TEMP_12), and the cave has no wild
  POKeMON before 39 (GetCurrentMapWildMonHeaderId, wild_encounter.c). LAYOUT_UNDERTOW 30x30
  (General + Cave, Seafloor Cavern art; rock by an autotiler learned from Seafloor Cavern rooms): entrance hall (exit = 207
  arrow warp 14,27 under the 2e5-2e7 notch; medic 12,21), west/east tunnels to two tide chambers (trainers 3,11 / 26,11,
  PP Max 27,15), gallery, the BERTH (boss 15,5, legendary 15,4, tide pool set in the north wall x 12-18 rows 1-3, the
  berth log sign 9,5: the Director's launch was fuelled at 02:40, so he meant to run). BURN: Covenant HESTA/CORM + HIGH
  KINDLER VARN (Fire/Ground sun, lv 85-87) -> Choice Band, GROUDON lv70. SEAL: Halcyon salvage SKIFF/ISOLDE + COUNSEL
  REIN (Water/Steel rain) -> Choice Specs, KYOGRE lv70. Trainers = the six unused Frontier Brain slots (Tucker = Liora).
  Cave OWEs lv 66-71 (one set). Flags 0x468, 0x470, 0x472, 0x4EC-0x4EF, 0x4F9, 0x4FA, 0x4FF. Headless: raft in/out, fence
  at story 36, both bosses, Groudon and Kyogre appear and their battles start.
- Done: THE LAST EDITION, postgame finale (`tools/ashen/gen_postgame_finale.py`, re-runnable: Lanternrow_Press objects +
  an `@ >>> finale` / `@ <<< finale` block, MapScripts header with ON_TRANSITION + ON_FRAME). From story 39 the Lantern Press
  editor counts the six postgame bosses (Calloway at North Reach 0x299, Mirewood 0x2A6, Old Cinderhall 0x4E5, the Relay
  0x2AF, Aurel at the Meridian 0x2B8, the Undertow 0x4EF) and hints the first one missing. With all six, entering the Press
  plays the finale: Wren, Ilse, Corin and Mara (FLAG_TEMP_11 objects) gather, the last edition prints with a Burn or Seal
  headline and the family name, gift Shiny Charm (Gold Bottle Cap if owned), FLAG_ASHEN_FINALE_DONE (0x479), ending card.
  After it the cast stays in the Press with their own lines. Headless: both endings ran to the card.
- Done: THE FAMILY HOME, postgame side quest (`tools/ashen/gen_family_home.py`, re-runnable; run it after
  gen_postgame_ashfall.py and gen_oldhighway.py). Four pages of the parent's notebook (item-ball objects, scripts
  EventScript_AshenParentPage1-4, flags FLAG_ASHEN_PAGE_1-4 = 0x881-0x884): the Core Shuttle wreck (Rustline_RailCar 7,2),
  THE CORE's control housing (12,5), the SUNKEN INTAKE by the recorder (6,3), the UNDERTOW berth (10,6). OLD CINDERHALL's
  family door (4,8) gives the count + a hint for the first missing page; with all four it opens (FLAG_ASHEN_HOME_OPEN 0x885).
  A door metatile with a warp opens whatever its collision (TryDoorWarp), so the layout holds a SHUT copy of the door (same
  art, no door behaviour, gTileset_OldHighway) and OnLoad sets the real door 0x2A5 back once open. Inside:
  OldCinderhall_FamilyHome (12x8 GenericBuilding room): the parent's desk = the LAST LETTER (02:50 that night; Burn/Seal line
  after, FLAG_ASHEN_HOME_LETTER 0x887), the child's drawing, the TV, and the family's ARCANINE (lv 65, joins you;
  FLAG_ASHEN_HOME_ARCANINE 0x886). Flags 0x881-0x887 are system-range slots that Emerald never used.
- Done: THE CORE SHUTTLE, postgame side quest + fast travel (`tools/ashen/gen_shuttle.py`, re-runnable; run after the town
  generators and gen_static.py; original cells under the signs are kept in tools/ashen/shuttle_cells.json). From story 39
  Wren's UNCLE (Rustline Workshop; hook at the top of his script) takes the job and fixes RUSTLINE's stop. Seven stops =
  sign posts (General 0x003) placed beside each town's road: Saltgate 30,12, Rustline 7,17, Lanternrow 34,12, Brineworks
  29,11, Old Quarter 32,19, Skyway 7,14, Halcyon Spire 45,19 (each map's <Map>_EventScript_ShuttleStop sets VAR_0x8008 and
  jumps to EventScript_AshenShuttleStop in data/scripts/ashen_shuttle.inc). An unfixed stop gets fixed when read; a fixed one
  offers a dynmultipush menu of the other fixed stops (ids 0x1000+i, warp to the cell south of that sign). All seven: the
  uncle gives a LUCKY EGG and the CORE LOOP (menu entry 0x1010: Burn/Seal narration ride, back where you started).
  Flags 0x88E quest, 0x8E3 done, stops 0x8E5-0x8EA + 0x88F. Headless: offer, fixing, a ride Lanternrow -> Rustline, the
  reward, the full menu, CORE LOOP.
- Done: OLD CINDERHALL polish (`tools/ashen/gen_cinderhall_polish.py`, after gen_postgame_ashfall / gen_oldhighway /
  gen_family_home): the five other houses are the same Fallarbor house in palettes 9 / 11 / 6 of gTileset_OldHighway (new
  metatiles, same tiles; red-brown with glowing windows, ash grey, brown), so only the family home keeps its colours; the
  memorial plaques (15-16,8) stand in a bed of flowers. Brineworks gym WREN now hands over the RAFT if the player never took
  it from her on the street (street Wren is gone from story 39).
- Done: THE 412 NAMES, side quest (`tools/ashen/gen_names412.py`, re-runnable; data/scripts/ashen_names412.inc). Twelve
  lists of the dead chalked on walls in the burn zone (bg signs, player faces north; Withered Walk 37,5, Gardenshade 6,4,
  Glassfields 30,88, The Kiln 5,19, Old Highway 50,7, Lanternrow crater 34,15, Floodgate Road 35,6, Brineworks 9,20, Hollow
  Road 11,52, Hollow Wood 20,23, Pylon Walk 19,4, Spire Road 7,87; the last one ends with the family name). Reading one
  copies it (FLAG_ASHEN_NAMES_1-12 = 0x8EB-0x8F6). From story 39 Old Cinderhall's memorial counts them, gives Rare Candy x5
  / PP Max x3 / Ability Patch at 4 / 8 / 12 lists (0x8F7-0x8F9) and hints the first missing one; with all twelve the Core
  memorial (Seal stone or Burn pilgrim) reads them out, Gold Bottle Cap, 0x8FA. Headless: both endings, list, gift, Core.
- Done: LANTERN PRESS BOUNTIES, mid-game side content (`tools/ashen/gen_bounties.py`, re-runnable; data/scripts/ashen_bounties.inc).
  The poster on the Press's back wall (Lanternrow_Press 6-7,1, read facing north) opens at story 17: seven Halcyon
  ASSESSORS (class HALCYON, talk to battle; before story 17 they wave you off) stand off the road: KELL Withered Walk 20,14
  (lv 36-37), ODA Glassfields 25,91 (37-38), FENWICK Old Highway 66,10 (37-38), LYSANDRA Floodgate Road 54,5 (43-44),
  BRANNOCK Hollow Road 26,55 (49-50), MERRIT Pylon Walk 40,5 (55-56), QUILL Spire Road 28,68 (61-62). Trainers recycle
  Victory Road slots (EDGAR, HOPE, VITO, SHANNON, OWEN, CAROLINE, SAMUEL). Reading the board pays each beaten one once
  (money + Rare Candy x3 / PP Up x2 / Bottle Cap / Ability Capsule / Bottle Cap x2 / Gold Bottle Cap / Ability Patch;
  FLAG_ASHEN_BOUNTY_1-7 = 0x8FB-0x901), hints the first still posted, and with all seven gives an Amulet Coin (0x902).
  Headless: two assessors beaten, board paid both, count and hint shown.
- Done: THE THANE RESIDENCE, postgame (`tools/ashen/gen_postgame_residence.py`, re-runnable; run after gen_spire_waterfront.py
  and gen_door_lines.py). The villa on the Spire's east terrace ("HALCYON EXECUTIVE RESIDENCE", door 52,6 = shut 0x284) gets
  METATILE_Lilycove_Door from story 39 (HalcyonSpire_OnLoad) and a warp into ThaneResidence (LAYOUT_THANE_RESIDENCE 18x12,
  GenericBuilding house art: portraits, cabinets, the Director's desk 7-10,4-5 = Thane's unsent letter to MARA, signs on both
  desk rows; FLAG_ASHEN_RESIDENCE_LETTER). BURN: Covenant ASHA/BRAND/MARL + THE HERALD (the Lanternrow preacher, lv 84-86)
  at 8,3 -> Choice Scarf, MOLTRES lv70 lands in the villa garden (Spire 56,7). SEAL: Halcyon liquidators GRAVES/ELLIS/MORROW
  + STEWARD HOLLIS -> Weakness Policy, LUGIA lv70 on the promenade sea wall (Spire 61,7). The legendaries are Spire objects
  shown by HalcyonSpire_EventScript_SetResidenceLegends (OnTransition). Flags 0x903-0x90D; trainers recycle FELIX,
  MICHELLE, JULIE, DECLAN, DAISY, VIOLET, CHIP, FOSTER. Headless: door, both bosses, letter, both legendaries' battles.
- Done: HALL OF FAME as a memorial hall (`tools/ashen/gen_hof.py`, re-runnable): the last vanilla-looking room we reach. Same
  back wall, monitors and machine (the record effect lights are fixed screen spots), new bronze runner x 6-8 rows 6-15 and six
  name steles (x 3 / 11, rows 7-8, 10-11, 13-14), new metatiles in gTileset_CableClub (cable club rooms are unused). Every
  map we can reach is now on its own floor plan.
- Tester kit: `tools/ashen/make_bps.py CLEAN_EMERALD.gba pokeemerald.gba AshenRequiem.bps` (numpy-only BPS encoder +
  `--apply` checker; refuses a base that isn't the clean US Emerald, SHA-1 f3ae088181bf583e55daf962a92bb46f4f1d07b7).
  Tester guide (Docs): https://claude.ai/artifact/2dX6fGdkrq6jpxQpaAyosu (patching, emulator settings, how to report).
- Done: GAME SPEED (in-game speed-up that keeps the music's tempo). OPTION menu's last row (CANCEL is gone; B or START
  saves and leaves) = GAME SPEED 1x/2x/3x in VAR_ASHEN_GAME_SPEED (0x40F9). AgbMainLoop (src/main.c) runs the main callbacks
  again inside the same frame (newKeys / newAndRepeatedKeys cleared, sprite copy requests cleared, the way vanilla does it for
  link play) only in the overworld (CB2_Overworld) and non-link battles; m4aSoundMain runs in VBlank, once per real frame, so
  songs keep their tempo. Every frame must run an ODD number of passes: at 2 passes per frame Night Shade's background froze
  (something flips once per pass and expects the VBlank in between), so 2x alternates 1 and 3 passes, 3x runs 3. Headless:
  walking 4 / 8 / ~10 tiles in 64 frames, wild battles at every speed, connection crossings clean, beat period of a recorded
  song identical at 1x and 3x.
- Done: MUSIC (`tools/ashen/gen_music.py`, re-runnable; needs `pip install mido`). Twelve songs appended to the song table
  after MUS_RG_TEACHY_TV_MENU (559-570; END_MUS 570, the PH_* phonemes renumbered after them). REWORKS of vanilla tracks
  (slower, major key turned into its parallel natural minor by flattening degrees 3/6/7 on pitched tracks; Krumhansl key
  finding, a minor reading is taken as the relative major's): MUS_ASHEN_BURNT_TOWN (Fallarbor: Lanternrow, Gardenshade),
  _RAILYARD (Rustboro: Rustline, Brineworks), _ASH_ROAD (Route 119: Withered Walk, Pylon Walk, Hollow Road, Mirewood),
  _HIGHWAY (Route 113: Glassfields, Old Highway, Old Rail Bridge), _SKYWAY (Fortree), _FOREST_ROAD (Route 120: Floodgate
  Road, Spire Road, North Reach, Spillway), _GYM (every gym). ORIGINALS written in the generator (Song class: tracks of notes,
  loop markers `[`/`]`, 24 ticks per beat) on our voicegroup `ashen` (sound/voicegroups/ashen.inc, GM-style numbers built
  from the game's samples: piano, strings, choir, organ, oboe, horn, brass, bells, synth bass, rs drumset): MUS_ASHEN_TITLE
  (title_screen.c), _MEMORIAL (Old Cinderhall, the family home, the Catacombs), _CORE (The Core, Furnace Tunnels),
  _VS_HALCYON (battles with class HALCYON = TEAM_ROCKET_FRLG, pokemon.c GetBattleBGM), _REQUIEM (Maelis's choice at the Core,
  playbgm/fadedefaultbgm, and the Last Edition's ending card). Previews: hl.c `bgm SONG` (mailbox 9, ASHEN_HARNESS_PLAYBGM)
  + `rec FILE.wav` / `recstop` (32768 Hz stereo); `mem 0x03005608` (gMPlayInfo_BGM's song header) tells which song plays.
  BATTLE THEMES (same generator): reworks with the key given by hand (tonic + degrees to flatten; only notes an eighth or
  longer are flattened, so chromatic runs survive): MUS_ASHEN_VS_WILD / _VS_TRAINER / _VS_LEADER (C Phrygian), _VS_CORIN
  (rival, natural minor), _VS_ELITE (Elite Four + Frontier Brain classes), _VS_COVENANT (Aqua/Magma classes and SISTER =
  CHANNELER_FRLG: Maelis, Kindle, Embry); original _VS_AUREL (Champion class; the Requiem melody at half speed in its second
  half). GetBattleBGM (pokemon.c) returns them. ROUND 3 (same generator): MUS_ASHEN_VS_LEGEND (FRLG legend theme; every
  legendary but Kyogre/Groudon, pokemon.c + battle_setup.c), _VS_TITAN (Kyogre/Groudon), _VICTORY_WILD / _TRAINER / _LEADER /
  _LEAGUE (major -> Mixolydian: battle_main.c, battle_script_commands.c; Aqua/Magma victory = _TRAINER), _CLINIC and _MART
  (slower, lower; every *_Clinic / *_Mart map of ours).
- Done: CINDERHALL REGION MAP (`tools/ashen/gen_region_map.py`, re-runnable): one painting -> the Town Map / Fly map
  (graphics/pokenav/region_map/map.*, affine 64x64 u8 tilemap) and the Pokedex AREA map (graphics/pokedex/region_map.*,
  32x32 u16), 230 tiles after merging rare ones, palette entries 112-144. The road rings THE CORE (crater in the middle):
  Saltgate (south coast) north to Glassfields, west along the top to Brineworks, down Hollow Road, east through the Skyway,
  down Spire Road to the Spire; Halcyon Bay between the Spire and Saltgate. LAYOUT in the script = map-section grid
  (region_map_layout.h) and x/y/size in region_map_sections.json. Fly: our nine clinic towns replace Hoenn's in
  sFlyLocations / GetMapsecType / sMapHealLocations; "visited" reuses the nine Hoenn FLAG_VISITED_* flags (set by
  AshenSetVisitedTownFlags in overworld.c on every map load, and for towns the story has passed). The LANDLADY gives the
  TOWN MAP with the Pokedex (saves past that get it on the next talk). gText_Hoenn / gText_DexHoenn = "CINDERHALL".
- Done: BATTLE BACKGROUNDS (`tools/ashen/gen_battle_bgs.py`): Emerald's scenes are flat (sky stripes + ground ellipses),
  so their palettes were remapped (hazy amber sky, straw grass, murky teal water, ash-glass sand, darker rock/cave); the
  gym/leader and League (stadium) palettes are vanilla. battle_bg.c puts the map's tint on BG palettes 2-4
  (AshenTintBgPalettes), so a burn-zone battle matches the map it started on.
- Done: CAST SPRITES (`tools/ashen/gen_cast_sprites.py`, run after the map generators: they write vanilla gfx ids back):
  WREN, CORIN, ILSE, MARA, MAELIS, AUREL have TRAINER_PIC_ASHEN_<NAME> (recoloured base pics, ashen_<name>.png) and
  OBJ_EVENT_GFX_ASHEN_<NAME> (base frames on palette OBJ_EVENT_PAL_TAG_ASHEN_<NAME> 0x1170-0x1175, ashen_<name>.pal).
  The script points map objects whose local id names the character (plus the Champion room / Hall of Fame objects),
  trainers named after them and the Circuit table at the new graphics.
- Done: ASH-AND-EMBER UI (`tools/ashen/gen_ui_theme.py`, re-runnable from git REV): the 20 text window frames, message/sign/
  name boxes, party menu, summary screen, bag menu palettes, battle text box + action menu, main menu background remapped in
  HSV (cool panels -> warm ash, saturated accents -> ember, brightness kept; text palettes untouched).
- Done: TOWNSFOLK (`tools/ashen/gen_townsfolk.py`): npc_1..4_ash.pal; `AshenObjectPalette` (event_object_movement.c) hands
  them out for the NPC_1-4 tags while `AshenIsBurnZoneMap()` (fieldmap.c: withered/ash tint at 160+ strength, so not after the
  SEAL and not on the edge towns). Every object palette load goes through it.
- Done: CAST PORTRAITS in Gen 3 style (`tools/ashen/gen_cast_portraits.py`, run by gen_cast_sprites.py): each 64x64 battle
  picture is a different vanilla trainer picture than the one the character used to borrow, recoloured by palette index,
  plus hand-placed pixel edits: Wren = Picnicker (rust jacket/cap, welding goggles), Corin = Pokemon Ranger M (ash grey,
  red shirt), Ilse = Agatha FRLG (navy dress, storm lantern on her stick), Mara = Cooltrainer F (platinum, Halcyon white
  and teal), Maelis = Channeler (ash robe, ember sash/eyes), Aurel = Rich Boy (charcoal suit, silver hair, teal tie).
  `--preview out.png`. Wren is a woman: her overworld sprite is the Picnicker's frames (palette tag 0x1170, from npc_3).
- Done: LEADER / ELITE / BOSS PORTRAITS (`tools/ashen/gen_npc_portraits.py`, re-runnable): same kitbash method, PEOPLE dict =
  key -> (base pic, palette ramps, trainer Names). Dex fisherman (yellow slicker), Nadia breeder F (rust bandana, steel
  coveralls), Fern painter (field khaki), Bram hiker (leather apron), Vesper hex maniac FRLG (teal + gold), Juno & Tal cool
  couple (electric yellow), Osric expert M (black cassock), Skye ranger F (aviator leather), Sable rocket grunt (navy, the
  letter painted into a police shield), Moira parasol lady (black), Vera psychic F (ice glow), Varrick dragon tamer (slate
  air force), Calloway rich boy FRLG (burgundy), Herald magma admin (ash hood, emblem painted out, an ember), Hollis, Hask,
  Odo, Varn, Quent, Pell, Voss, Kindle, Embry, Rein, Liora, Selwyn, Vale. TRAINER_PIC_ASHEN_<KEY> added one by one; every
  trainer whose Name matches gets `Pic: Ashen <Key>`. Trainer generators (gen_postgame_*.py, gen_league, gen_badge*) write
  vanilla pics back, so RE-RUN gen_npc_portraits.py AFTER any of them.
- Done: CAST OVERWORLD BASES (gen_cast_sprites.py CAST, its struct sync step rewrites each OBJ_EVENT_GFX_ASHEN_* from its
  base on every run): Wren picnicker, Corin camper, Ilse old woman, Mara woman 4, Maelis woman 5, Aurel Devon employee,
  each on its own recoloured palette.
- Done: PLAYER LOOK (`tools/ashen/gen_player_look.py`, from git REV): Brendan/May overworld, reflection and battle palettes
  recoloured by index (Brendan: ash cap, charcoal jacket, ember strap, mustard shirt; May: ash bandana, ember top, brown
  shorts). Underwater palette left vanilla. SUPERSEDED by ROUND 40 (original player art): do not re-run it.
- Done: ITEM ICONS (`tools/ashen/gen_item_icons.py`): 24x24 icons drawn from shapes (auto-shaded + outlined like Gen 3
  icons) for the eight field tools / MON TOOLS and the twelve radioactive items (one picture per kind, tier = colour).
  Declares gItemIcon_Ashen* in src/data/graphics/items.h + include/graphics.h, points src/data/items.h at them.
- Done: THE HOLDING CAMP, postgame (`tools/ashen/gen_postgame_camp.py`, re-runnable; then gen_npc_portraits, gen_seam_tiles,
  gen_border_subst, gen_edge_extend): HalcyonNorthStrand 44x40 (General + Lilycove, MAPSEC_HALCYON_BAY) on the Spire's top
  edge at offset 31 (Spire x 31-74; forest carries the Spire's tree line on, the sea channel Spire x 62-65 = x 31-34, the
  Undertow headland's rock runs up the east side as a ridge x 35-43; border = forest). By RAFT: the camp's pier tip 22,14.
  The camp where Halcyon held the survivors for forty days: PROCESSING (chained), DORMITORY B, INFIRMARY (boarded), the
  intake board 9,13 ("INTAKE 917 / RELEASED 905 / TRANSFERRED 12"), the wall of wishes 14,19, notice 17,13. BURN: ash,
  Covenant PYRE / HUSH, CANTOR SELWYN (detainee 214) 9,18 -> Rocky Helmet, DARKRAI 9,20. SEAL: rain, Halcyon DUNMORE / PRUE,
  REGISTRAR VALE -> Heavy-Duty Boots, JIRACHI. Hide flags = FLAG_TEMP_11-16 (set on transition); 0x918 beaten, 0x919/0x91A
  caught, 0x91B PP Max ball (31,3). Trainers recycle CEDRIC, IRENE, HUEY, EDMOND, LEONARD, ATHENA. Headless at 3x: both
  bosses, Darkrai/Jirachi battles, raft back to the Spire (64,2). The Spire has no free top edge left.
- Done: MUSIC round 4 (gen_music.py): the vanilla map tracks still playing are reworked (Halcyon halls = hideout, harbor =
  abandoned ship, circuit = battle arena, cable = cable car, Spire city = Lilycove kept major, museum, Kiln = Mt Chimney,
  cathedral = Mt Pyre, Hollow Wood = Petalburg Woods, office = Silph, open sea = sailing (ferry, bay, breakwater), depths =
  sealed chamber, underwater, workshop = Verdanturf, Meridian = Victory Road), plus MUS_ASHEN_RAFT (replaces MUS_SURF in
  overworld.c / field_effect.c), MUS_ASHEN_UNDERWATER, and the 14 trainer approach themes (MUS_ASHEN_ENC_*,
  src/data/trainer_approach_music.h). Minor-key sources keep their mode (only slower and lower). mido loads with clip=True
  (mus_encounter_suspicious has out-of-range bytes). Map generators write vanilla music back: re-run gen_music.py after.
- Done: GENERIC TRAINER PICTURES (`tools/ashen/gen_trainer_pics.py`, from git REV): the 41 vanilla pictures our trainers use
  are recoloured by colour family (townsfolk: ember / ochre / moss / slate ash / maroon; HALCYON grunts, scientists,
  engineers: corporate teal, the grunts' chest letter painted out for a small emblem; COVENANT hex maniacs, kindlers,
  psychics: ash robes, ember accents); skin, greys, white and black kept. The kitbash portrait tools read the vanilla
  pictures from git (vanilla_pic, PIL_REV) so they don't pick up these colours.
- Done: BAG, MEDICS, CLERKS, STARTER SCREEN, DIVING: `gen_bag_art.py` (bag.pal leather + soot blotches on both sheets),
  `gen_clinic_people.py` (NURSE / MART_EMPLOYEE get their own palettes, tags 0x1176 / 0x1177: auburn medic in sage scrubs,
  clerk in a brown apron; starter_choose tiles: Ilse's ink-navy case on dry ash grass, which the credits and the save-failed
  screen share), gen_player_look.py also recolours player_underwater.pal.
- Done: START MENU FIELD NOTES (src/start_menu.c ShowAshenInfoWindow): a box at the top left beside the start menu with the
  map name, BADGES n/10 + the clock, PLAYED h:mm (not in the Safari Zone / Pyramid; sAshenInfoShown, reset on menu init).
  POKEDEX + TRAINER CARD (`gen_dex_screens.py`, from git REV): dex palettes (list, search, cry, size) and card palettes
  (plain, female, star tiers) remapped to ash/charcoal/parchment/ember; interface.png's HOENN label beside SEEN/OWN is
  redrawn as LOCAL in the same pixel font.
- Done: WILD REVIEW (`gen_wild_review.py`, re-runnable): raft-only water on Saltgate / Old Rail Bridge / Withered Walk
  raised to 38-44, those maps' Good Rod slots 38-44 and Super Rod slots 55-62; new water + fishing tables for Floodgate
  Road's canal (Wooper/Chinchou lines, Basculin, Eelektross) and Hollow Road's dead lake and sea (Frillish line, Mantine).
- Done: THE LAST POST, mid-game side quest (`gen_letters.py`, re-runnable; data/scripts/ashen_letters.inc, src/ashen_letters.c
  specials AshenLetterTest / Mark / Count over VAR_ASHEN_LETTERS 0x40FA bits; FLAG_ASHEN_LETTERS_STARTED / _DONE 0x91C /
  0x91D). POSTMISTRESS GALE on the Old Highway (48,14) gives HAL's satchel (his van went off the road the night of 03:12);
  seven letters to new townsfolk placed like the Static: MRS. ODELL Lanternrow, MAE Brineworks, BROTHER AMMON Old Quarter,
  SIGNALMAN PIKE Skyway, SMITH TOVE the Kiln, OLD ROWAN Gardenshade, CONDUCTOR AMSEL Rustline (each letter a story beat:
  vents, alarm panel "down for maintenance", shredded inspections, the 02:30 shuttle suspension); an item each; the
  seventh opens the last letter, to the player's family (the parent's note), Leftovers + Rare Candy x5. Gale counts and
  hints. giveitem clobbers VAR_0x8006/7, so the count is kept in VAR_0x8009. Headless: the whole round.
- Done: SCREENS round 4. PC BOXES (`gen_box_wallpapers.py`, from git REV): the 16 wallpapers keep their drawings, get a
  place's palette and name (HOLLOW, HALCYON, GLASSFIELD, WITHERED / THE KILN, THE CORE, ASHFALL, CATACOMBS / SALTGATE,
  UNDERTOW, FLOODGATE, SKYWAY / EMBERS, CLINIC, RELAY, ASH; sets ROADS / BURN ZONE / COAST / OTHER, names in
  pokemon_storage_system.c) and the storage screen's own palettes get the ash remap. HP BOXES (`gen_battle_hud.py`):
  ball_status_bar.png's palette (healthboxes, EXP bar, ball tray: parchment, charcoal-brown frame, ember EXP) and
  ball_display.png's (HP bar frame) are the only ones the game loads; every picture on those palettes is rewritten.
  TRANSITIONS (`gen_transitions.py`): the rolling Poke Ball and the big Poke Ball weave are a glowing CINDER; the Magma logo
  = COVENANT SIGIL (Magma/Aqua classes + SISTER), the Aqua logo = HALCYON's mark (sun over waves, TEAM_ROCKET_FRLG), chosen
  in GetTrainerBattleTransition (battle_setup.c). NAMING / OPTION / SHOP: gen_ui_theme.py also remaps the naming screen's
  BG palettes and the shop menu, and sets the keyboard page colours (keyboard.pal 13-15) and the top bar (text_pal2.pal
  11-15) by hand (those palettes hold text colours too); OPTION backdrop = sOptionMenuBg_Pal (option_menu.c). The field
  message box palette (message_box.png) is text palette 0, so narration "BLUE" has shown ember since the UI theme.
- Done: THE STRAYS, mid-game side quest (`gen_strays.py`, re-runnable; after gen_static / gen_letters). KENNEL KEEPER BRIGID in
  Saltgate (16,19) gives shelter tags; six pets with collar tags: BISCUIT Lillipup Withered Walk, MOTH Skitty Glassfields,
  DUCKY Psyduck Floodgate Road, PIP Eevee Hollow Wood, VOLT Pikachu Pylon Walk, DUCHESS Meowth Spire Road (M. THANE's).
  Talking to one tags it and it turns up in Brigid's yard (Saltgate). She pays per stray (Rare Candy x2, Ability Capsule,
  PP Up x2, Bottle Cap, EXP. CHARM, Gold Bottle Cap) and with all six gives PIP (Eevee lv 30, Soothe Bell). All state in
  VAR_ASHEN_STRAYS 0x40FB (found 0-5, paid 8-13, done 14, started 15; specials AshenStray* in src/ashen_letters.c); route
  strays hide with FLAG_TEMP_1E, yard strays FLAG_TEMP_18-1D, set in each map's ON_TRANSITION. Headless: the whole round.
- Done: POKEDEX ENTRIES (`gen_dex_entries.py`, re-runnable): 25 entries in Cinderhall's voice (the three starter lines,
  Arcanine, Eevee, Rotom, Magearna, Aegislash, Magnezone, Larvitar, Tyranitar, Genesect, the postgame legendaries); shared
  texts (Eevee, Genesect) are edited in shared_dex_text.h.
- Done: ROUND 5 screens + sound. MAP POPUPS (`gen_map_popups.py`): the theme PNGs (80x24 plate + 30-tile outline in
  DrawMapNamePopUpFrame's order, 16-colour palettes: a 256-colour PNG breaks the .gbapal array) redrawn as CINDER PLANK
  (wood slot: burn-zone towns, Saltgate), HALCYON steel/teal glass (marble: Spire, bay, Relay, Meridian), SLAG with ember
  cracks (stone: routes, Core, tunnels, Mirewood, Undertow), SOOT BRICK (brick: Kiln, Old Quarter, Old Cinderhall),
  murky teal (underwater/stone2 + underwater.pal); our MAPSECs are mapped in `// >>> ashen popups` (map_name_popup.c).
  VS SCREENS (`gen_mugshots.py`, re-run after trainer generators): band palettes ASH / VERDIGRIS / FROST / STORM / BRONZE
  (the purple/green/pink/blue/yellow slots) + MUGSHOT_COLOR_EMBER / _TEAL (3-bit field: 7 is the last), player bands
  charcoal / ember; `Mugshot:` lines for the leaders, Corin, Calloway, Maelis, Wren and the Elites/Aurel (rematches too).
  EVOLUTION (`gen_evolution_screen.py`): bg_anim.pal runs black -> maroon -> ember -> pale gold, warm-ash intro, gold
  sparkles. MUSIC round 5 (gen_music.py): fanfares reworked at their own tempo (sound.c times them in frames) and played
  through `AshenFanfareSong` (sound.c; scripts still name the vanilla fanfares), on the source's player (level up / heal
  are SE2 prio 2: register() copies each source's song_table player + priority); MUS_ASHEN_EVOLUTION, _HALL_OF_FAME,
  _HOF_ROOM (Hall of Fame map), _CREDITS / _END (same tempo: the credit pages are timed to the song). 'mixo' in REWORKS =
  only the leading tone flattened.
- Done: CLINIC + SHOP LINES (`gen_shop_lines.py`): the nurse texts (data/text/pkmn_center_nurse.inc), the clerk's
  greeting/goodbye (data/scripts/mart_clerk.inc) and the shop menu lines (src/strings.c) rewritten in Cinderhall's voice.
- Done: ROUND 6 screens + sound + content. SAVE / CONTINUE + NEW GAME (`gen_save_screens.py`): main menu box colours (parchment,
  ember/rose frames, main_menu.c), the new-game narration shows ILSE (graphics/birch_speech/birch.png = her portrait) on a dusk
  backdrop (bg0-2.pal). HALL OF FAME record (`gen_hof_screen.py`): bronze wash, gold/ember backdrop, ember confetti, the PC
  viewer's top bar (hof_pc_topbar.pal 11-15). TYPE + STATUS ICONS (`gen_type_icons.py`): dusted (less saturated, white ->
  parchment). FIELD EFFECTS (`gen_field_fx.py`): grass rustle/cut grass straw, water teal, rain sooty grey, ash grey. MUSIC:
  MUS_ASHEN_INTRO (intro.c) and MUS_ASHEN_NEWGAME (main_menu.c) reworks; eleven common sound effects (door, exit, PC on/login/
  off, select, window, ledge, ding-dong, use item, repel) reworked IN PLACE from git (gen_music.py `sfx()`, SFX_REV).
  FIELD JOURNAL (ITEM_FIELD_JOURNAL 894, key item, `gen_journal.py` -> data/scripts/ashen_journal.inc, EventScript_AshenJournal
  via ItemUseOutOfBattle_FieldJournal): chapters LETTERS / WITNESSES / THE PARENT / HALCYON PAPERS / THE NAMES, entries show once
  their flag/story/quest bit is set; the landlady gives it (with the Pokedex, or on the next talk for older saves).
  POKEDEX ENTRIES round 3: `dex_wild_notes.py` (one line per wild species + where it lives) -> 279 entries. BATTLE LINES
  (`gen_battle_lines.py`, battle_message.c): prize money, whiteout, run-away lines in Cinderhall's voice.
- Done: ROUND 7. MAIN MENU backdrop dark ash (gen_ui_theme.py POST). CLINICS + MARTS (`gen_room_palettes.py`, from REV):
  gTileset_PokemonCenter palettes 6-11 = muted brick walls, pale sage floor, ochre stools; gTileset_Shop = warm ash stone
  floor, grey-teal walls. FIELD OBJECTS (`gen_field_objects.py`): the item ball is a leather SATCHEL (ball_poke.png frames
  0-2, npc_3 colours; the Poke Ball frames 3-4 stay), the cut tree a charred thornbush, Rock Smash rocks and Strength
  boulders grey slag with ember flecks (moved to the NPC_3 palette). MAP ICONS (`gen_map_icons.py`): player heads with
  the ash cap (heads redrawn in ROUND 41: do not re-run it without keeping them), ember fly squares, ember cursor ramp (cursor.pal), warm frame. SOUND (gen_music.py): SFX list grew by the
  battle set (throw, ball, bounces, tray, faint, low HP, hit feedback, flee, shiny, stat up/down, Exp.) and menu/field set
  (save, switch, wall hit, warps, shop, dex, card, click, success/failure, unlock, Geiger counter, sliding door, rotating
  gate); MUS_ASHEN_CAUGHT (Gotcha!; `{PLAY_BGM X}` needs X in charmap.txt, wire() writes it), _CAUGHT_INTRO
  (battle_anim_throw.c), _EVOLUTION_INTRO (evolution_scene.c / egg_hatch.c). No other vanilla track is reachable.
  TRAINER LINES (`gen_trainer_lines.py`): 91 route/gym lines given Cinderhall detail. ITEM DESCRIPTIONS
  (`gen_item_descs.py`): 101 vanilla items we give/sell/hide, 3 lines of <= 20 chars, numbers match this config (Fresh
  Water 30 HP). POKEDEX round 4: `dex_more_notes.py` (gifts, trade evolutions, legendaries, Wonder Trade favourites;
  gen_dex_entries falls back to the first form, e.g. DEOXYS_NORMAL) -> 347 entries.
- Done: ROUND 8. WEATHER (`gen_weather_fx.py`, from REV, after gen_field_fx.py): fog.pal greys warm haze, flake colour pale
  ash, entries 9/10 embers (every fifth ash.png flake glows); sandstorm = brown-grey soot; sunny clouds = smoke. FLOWERS
  (`gen_flower_anim.py`): General's flower animation frames use dusty brown-red / dark peach indices (palettes untouched).
  DOORS: their frames are drawn with the building's own palette, which the burn-zone tint already recolours; no change.
  BALLS (`gen_ball_art.py`): battle POKe BALL, party menu balls and the clinic machine's balls (pokeball_glow.pal) in ember +
  parchment with a gold flash. TRAINER CARD BACK (trainer_card.c AshenPrintRecordsOnCard, own card only, not FRLG/link):
  NAMES COPIED n/12, LETTERS DELIVERED n/7, STRAYS BROUGHT HOME n/6, PRINTS RECOVERED n/6, CIRCUIT BEST STREAK; the link /
  trade / contest rows are skipped. SOUND (gen_music.py SFX): rain / downpour / thunder / thunderstorm (+ stops) slower and
  darker, the 32 most used move sounds (battle_anim_scripts.s counts) 2 semitones down at the same tempo. STOCK LINES
  (`gen_field_lines.py`): field-tool prompts and fallbacks (dead sapling, slag lump, glass boulder, raft, winch), PC boot
  lines (HALCYON NET), the spray wearing off, every gym statue (before/after plaque) and guide-after line.
  LEDGER: the FIELD JOURNAL's sixth chapter (gen_journal.py; entries may carry a prep line) lists each started side quest
  with its count (special AshenLedgerCount, VAR_0x8004 = 0 letters, 1 strays, 2 inquiry, 3 prints, 4 return, 5 names,
  6 bounties, 7 family pages, 8 shuttle stops, 9 circuit best).
  FIX: graphics/starter_choose/tiles.png had a 256-colour palette (gen_clinic_people.py padded it); starter_choose.c loads it
  with sizeof(), which overwrote BG palette 14 and made the starter label black on dark brown. It is 32 colours again.
  Any PNG whose .gbapal is loaded with sizeof() must keep its vanilla palette length.
  FIX: the Town Map's title window (field_region_map.c, 7 tiles = 56 px) cut CINDERHALL's last L; it prints in FONT_NARROW now.
- Done: ROUND 9. RAFT (`gen_raft_sprite.py`): the surf blob is a lashed-log raft on its own palette (OBJ_EVENT_PAL_TAG_ASHEN_RAFT
  0x1178, loaded in FldEff_SurfBlob instead of the player's). EMOTES (`gen_emotes.py`, from REV): the trainer ! / ? / heart /
  !! / X bubbles are parchment with an ember glyph, own palette OBJ_EVENT_PAL_TAG_ASHEN_EMOTE 0x1179 (trainer_see.c's two
  templates). FISHING (`gen_fishing_art.py`): the rod is a wooden pole with an ember lure (rod pixels found by fitting the
  rod's line per frame). SHADOWS: fog.pal entry 9 is the blended shadow colour (vanilla black, now soot brown); round 8 had
  put an ember there, so every shadow was orange (gen_weather_fx.py now uses 10/11 for the ash embers). BERRY TREES
  (`gen_berry_trees.py`): withered-leaf speckle; FIX: SetBerryTreeGraphicsById indexed sObjectEventSpritePalettes by
  "slot - 2", which picked Wren's / Corin's palettes once ours were inserted after NPC_1; it looks the NPC tag up now (and
  goes through AshenObjectPalette, so burn-zone trees get the ash colours). HALCYON'S MARK (`gen_halcyon_logo.py`, after
  gen_clinic_mart.py): sun over waves in a ring replaces the Poke Ball emblem on every clinic and mart roof (General primary
  tiles 0x134 / 0x144, mirrored), the clinic sign reads CARE (tiles 0x147 / 0x148), and a seal is inlaid in the clinic floor
  (6-7,6-7) and the mart floor (5-6,6-7). SIGNAL FLARE (ITEM_SIGNAL_FLARE 895, key item): Fly with no POKeMON; SKYE gives it
  after her badge (checkitem, no flag; saves past 30 get it on the next talk). From the bag or SELECT it opens the fly map
  (CB2_AshenOpenFlyMapWithFlare, gAshenFlyTool in src/ashen_field_tools.c, IWRAM: the harness mailbox must stay the first
  EWRAM symbol), Task_UseFly passes mon slot PARTY_SIZE (no cut-in), backing out returns to the field. THE TOY BOX
  (`gen_toys.py`): TEACHER HARTE (Gardenshade) and six class dolls (Rustline, Glassfields, Lanternrow, Floodgate Road,
  Hollow Wood, Old Quarter), VAR_ASHEN_TOYS 0x40FF (found 0-5, paid 8-13, done 14), dolls hide with FLAG_TEMP_1D, rewards
  then TOGEPI lv 25. TOWNSFOLK 2 (`gen_townsfolk2.py`): 16 new people on the emptiest maps, each with story/Burn/Seal lines.
  ANIMATIONS (`gen_anim_colors.py`): impact spark and orbs ember, shiny stars white-hot ember, sleep Zs ash, confusion
  ducks ash birds (type colours left alone). TEXT (`gen_text_tint.py`, after gen_ui_theme.py): DARK_GRAY ink and its shadow
  are warm charcoal / warm ash in message_box.png and std_menu.pal. 48 more move sounds reworked (gen_music.py SFX).
  POKeNAV: never given in our game (FLAG_SYS_POKENAV_GET is only set in Rustboro's Devon Corp), so nothing to reskin.
  FIX: Saltgate's two open-water boats were missing their hull's bottom row (Slateport 348-34a; gen_saltgate.py adds it).
  FIX: item descriptions are checked in pixels (`check_desc_width.py`, the shop window is 112 px: <= 104 per line);
  gen_item_descs.py asserts it. hl.c: `vrec FILE` / `vrecstop` dump raw RGB24 frames (pipe them into ffmpeg), `poke ADDR V`
  writes a byte (the teaser set gSaveBlock2Ptr->localTimeOffset.hours, +0x9A, for daylight), SB1PTR comes from the map.
  TEASER: 62 s spoiler-free trailer built from headless captures (scratchpad vid/make_video.py).
- Done: ROUND 10. TITLE (`gen_title_credit.py`): press_start.png's lower row reads "2026 DEMON_QUINGAR91" (5x6 outlined font);
  ENABLE_QUICKSTART FALSE (no SEL New Game badge). ROOFS (`gen_roof_colors.py`, run after gen_halcyon_logo.py, metatiles from
  REV): clinic and mart roof tiles copied into free General primary tile slots re-indexed to palette 3 (clinic ash grey, mart
  teal; only the roof palette entries change, so grass corners keep their colours; tools/ashen/roof_tiles.json), emblem redrawn.
  HOUSES (`gen_house_weather.py`, after gen_roof_colors.py): General palette 1 entries 11-14 = rust (also the MART/CARE/GYM sign
  letters and the 0x003 sign post), soot specks on the common house's own tiles. Run order: gen_halcyon_logo -> gen_roof_colors
  -> gen_house_weather (gen_halcyon_logo rewrites tiles.png from REV). SUMMARY (`gen_summary_style.py`): contest data hidden,
  IV/EV view on A (P_SUMMARY_SCREEN_IV_EV_INFO), pages FIELD FILE / CONDITION / MOVES, TRAINER MEMO label = FIELD NOTES.
  SCRAP BIKE: ITEM_MACH_BIKE renamed, Wren's uncle gives it from story 7 (Rustline_Workshop TryGiveBike); allow_cycling on
  Hollow Wood, Skyway, Halcyon Spire, The Core, Spillway, North Strand. THE LONG TRADE (`gen_barter.py`, VAR_ASHEN_BARTER
  0x40BB = next trade 0-7): CULL Saltgate (Pearl) -> NIX Rustline -> TEG Kiln -> SOREL Lanternrow -> IDA Brineworks -> VANCE
  Old Quarter -> MAREN Gardenshade (Ability Patch + Big Nugget). POKEDEX round 5: `dex_evo_notes.py` (81 evolved forms) -> 428.
  OPTIONS (src/option_menu.c): 10 rows in a scrolling 7-row view (sOptionScroll, scroll arrows, WINOUT/WININ now show OBJ):
  MUSIC VOLUME / SFX VOLUME 0-100 in 5s (hold), SCROLL SPEED SLOW/MID/FAST, GAME SPEED. Stored in SaveBlock2's old padding at
  0x14-0x17: ashenScrollSpeed:2 (0 MID, 1 SLOW, 2 FAST), ashenBgmQuiet:7 / ashenSfxQuiet:7 (= 100 - volume, so old saves read
  full volume). Volume: TrkVolPitSet (m4a.c) scales each track by the BGM player's or any other player's setting;
  AshenApplySoundVolume() flags every track VOLCHG (under the player's ident lock) when it changes. Scroll speed: ReadKeys
  (main.c) swaps the default 40/5 repeat delays for 20/4 MID, 40/6 SLOW, 12/2 FAST; screens that set their own delays keep them.
  MENUS: ListMenu_ProcessInput wraps on a fresh Up at the top / Down at the bottom (AshenListMenuWrap, skips headers, redraws);
  Menu_ProcessInput / NoWrap / _other repeat while held and wrap on a fresh press (AshenMenuStep, menu.c); the Pokedex list
  wraps too. Headless: options scroll/wrap/hold, music RMS halves at 50, bag pockets wrap with scrolling.
  PROMO: teaser v2 (82 s), thumbnail 1920x1080 + poster 1080x1350 (scratchpad vid/make_poster.py: gen_title's background +
  logo, framed captures). Tester guide got a Handy features section.
- Done: ROUND 11. SCRAP BIKE sprite (`gen_bike_sprite.py`, from REV): the Mach Bike frames' red frame (indices 12/13, rows
  21+) repainted as rust tubes with grey patches. GYM + LEAGUE BATTLE SCENES (gen_battle_bgs.py SCENES): gym/leader warm ash
  with soot / ember rings, Sable night-steel + siren red, Moira morgue grey, Vera frosted glass, Varrick slate, Aurel charcoal +
  Halcyon teal, aqua = Halcyon teal, magma = Covenant embers, frontier/link ash. GYM EXTERIORS (`gen_gym_exterior.py`, after
  gen_house_weather.py): General primary gym tiles (roof 153-177/0ca/186/187, emblem 156; gym-only, asserted) slate roof +
  flame emblem; the Kiln's round GYM sign (Lavaridge 29f/2a7) gets the flame as new metatiles (tools/ashen/gym_sign.json).
  GYM STATUES (`gen_gym_statues.py`, run AFTER the gym generators, which restamp layouts / reset gym tilesets): each gym's
  entrance statue becomes an iron brazier with a flame on the plinth, plaque instead of the League emblem; new metatiles via
  tsedit (bottom layer = the floor cell in front, top layer = the statue, floor-coloured pixels transparent; each quadrant takes
  whichever of the 13 palettes draws it best), state in tools/ashen/gym_statues.json. CLINIC MACHINE (`gen_clinic_machine.py`):
  PokemonCenter tiles 300-331 (machine-only) brass/copper with a teal cross.
  THE PIRATE SET (`gen_radio.py`, after gen_barter.py, then gen_item_icons.py): RADIO HAM CROFT (Rustline) + five part holders
  (ROSS Old Rail Bridge gives the VALVE, ESME the Kiln ¥1500 COIL, WYN Lanternrow shows-an-ELECTRIC DIAL, BRUNO Brineworks 2
  SUPER POTIONS BATTERY, TEO Skyway AERIAL); all five = ITEM_PIRATE_RADIO (896, key item, ItemUseOutOfBattle_PirateRadio ->
  EventScript_AshenRadio in data/scripts/ashen_radio.inc: LANTERN 88's broadcast by VAR_ASHEN_STORY tier + Burn/Seal) + PP Up x2.
  State in VAR_ASHEN_RETURN's free bits (6 started, 7-11 parts, 12 built; AshenReturnTest/Set, AshenRadioParts).
  MEDALS (`gen_medals.py` -> src/ashen_medals.c AshenMedalTest/Count, then gen_journal.py): 27 medals worked out from existing
  state (story, badges, dex counts, quest vars/flags, Circuit streak, nuzlocke, money, play time), the journal's MEDALS chapter
  lists all (locked = "??? (locked)" + hint). LEDGER cases 10-12 = pirate set / toy box / long trade.
  MON TOOLS LEARNABLE MOVES VIEW: after the mon is picked, SHOW (all / one type / physical / special / status / contact / no
  contact) and ORDER (name / strongest first / type then power) menus -> AshenMT_SetRelearnFilter (VAR_0x8008 show, VAR_0x8009
  type menu index, VAR_RESULT order) sets gAshenRelearnFilter/Type/Order (move_relearner.c AshenFilterAndSortMoves, stable
  insertion sort after the alphabetical one; reset on exit and in AshenMT_SetRelearnAll).
  ANY MOVE uses the same view: "By first letter" (old path) or "Filter and sort" -> AshenMT_EventScript_AskMoveView (shared
  subroutine; out VAR_0x8008 / _0x8009 / order in VAR_0x8007) -> AshenMT_PushFilteredMoves (every pickable move, through
  AshenFilterAndSortMoveList) -> dynmultistack with shouldSort FALSE (TRUE re-sorts by id). Dynamic multichoice item counts
  are u32 now (ScriptMenu_MultichoiceDynamic / DrawMultichoiceMenuDynamic took a u8, so lists over 255 were cut short) and
  MULTICHOICE_DYNAMIC_STACK_INC is 32.
  OPTIONS: TEXT SPEED SLOW/MID/FAST/INSTANT (narrow font row, OPTIONS_TEXT_SPEED_INSTANT is expansion's), RUNNING HOLD B /
  ALWAYS (SaveBlock2 ashenAutoRun:1 at 0x14, AshenWantsToRun in field_player_avatar.c: ALWAYS inverts B except during a DexNav
  search); 11 rows now. I_REUSABLE_TMS TRUE. POKEDEX round 6: `dex_gen1_notes.py` (Kanto + Dusclops/Misdreavus/Tangela/Yanma)
  -> 520 entries. Harness: hl `script N` (mailbox 10, ASHEN_HARNESS_SCRIPT: 0 MON TOOLS, 1 FIELD JOURNAL, 2 RADIO).
  PROMO: vertical 9:16 teaser (vid/make_vertical.py), CHANGELOG Docs page https://claude.ai/artifact/8tDKVX2ZeBToFjVTdefCou
  (add a section per build; the tester guide links it).
- Done: ROUND 12. MID-GAME REMATCHES (src/ashen_rematch.c): talking to a beaten trainer on an outdoor map of ours whose
  class is ordinary (no leaders, Elites, rivals, admins, SISTER) offers a rematch once the player's top level is 6+ above
  theirs (and no continueScript / second trainer / earlyRival / vanilla rematch). The offer replaces the intro line
  (EventSnippet_AshenOfferRematch in trainer_battle.inc, pushed in BattleSetup_ConfigureTrainerBattle before the
  "already beaten" exit; NO = their post-battle line). YES arms gAshenRematchLevel = min(player top - 2, level cap, 82);
  CreateNPCTrainerPartyFromTrainer then ramps the party up to it (AshenRematchApplyToParty: last mon = target, each earlier
  one a level lower), evolves by level (stones / trade at 36+), renames mons that weren't nicknamed, fresh moveset. One-shot.
  NICKNAME on the party screen (MENU_NICKNAME after SUMMARY, CursorCb_Nickname -> naming screen -> back to the party with
  the action menu, like SUMMARY). BAG: expansion's START sort was hidden; CLOSE BAG's description now says "START sorts
  items." and START works with the cursor on CLOSE BAG. TM names in the bag fit 76 px (TMs show no quantity), so long names
  keep FONT_NARROW (FONT_NARROWER draws "m" like "n": "Dazzling Gleam" read "Glean").
  THE SURVEY STAKES (`gen_markers.py`, re-runnable, block tag 'stakes'): SURVEYOR RAINE (Lanternrow 20,17, from story 17)
  hands out a riddle chain over six HALCYON survey stakes (bg signs, read facing north): Old Highway 92,7, Floodgate Road
  44,12, Brineworks 10,9, Hollow Road 26,3, Pylon Walk 3,4, Spire Road 25,63; each tag gives a reading and the next riddle;
  all six -> PP Max, Bottle Cap x2, Ability Capsule. State in VAR_ASHEN_INQUIRY bits 8-11 (0 none, k = next stake, 7 all
  read, 8 paid; AshenStakeGet/Set in src/ashen_letters.c). LEDGER case 13. MEDALS: 36 (SURVEYOR, COLLECTOR 250 caught,
  WIDE NET 500 seen, RINGMASTER Circuit 49, SCRAPHEAP, SPILLWAY, THE GROVE, HOUSE CALL, THE FOUNDER).
  POKEDEX round 7: `dex_gen23_notes.py` (Johto + Hoenn) -> 642 entries. MOVES: the five Starmobile "Torque" moves had "---"
  descriptions (the only placeholders left).
  DOME GYMS (`gen_dome_gyms.py`): Lanternrow's and Gardenshade's glass domes draw with General's palette 1 (every house's),
  so their metatiles move to secondary slot 12 (unused in Fallarbor and Gardenshade) = a copy of General palette 1 with
  amber glass (entries 2-4, 9, 10); the winged-ball emblem is a symmetric flame in a ring written into the dome's tiles
  (tiles checked dome-only, mirrored pixels checked; originals kept in tools/ashen/dome_tiles.json; Gardenshade's scorch
  index 8 stays on top). A secondary tileset's palettes 0-5 files are never loaded (primary slots).
  BATTLE MENUS (`gen_battle_menu.py`, after gen_ui_theme): the action menu, move list, PP/type box, YES/NO, level-up window
  are parchment with a warm-brown frame (textbox_1.pal 5-7, text.pal 13-15, text_pp.pal 6-7); the ability pop-up palette
  (also the L MOVE INFO / R last-ball tabs) warm browns + parchment. FIELD WINDOWS (gen_text_tint.py): std_menu.pal and
  message_box.png fill (WHITE, index 1) = parchment, every frame's pure-white inner strip = parchment, the default frame 1's
  greys warmed (fixed map FRAME1_WARM). PARTY ICONS (`gen_party_icons.py`, from REV): held-item tag leather + ember, mail
  parchment. DEXNAV (`gen_dexnav_screen.py`): gui.pal blues -> charcoal/browns, reds -> ember, green -> moss.
  PROMO: forum post draft (Docs) https://claude.ai/artifact/SRY9QjNSzWP6mEFSNxNYXR; screenshot pack (12 shots at 3x +
  contact sheet, scratchpad shotpack/). Saltgate's market stalls still look like Slateport's (an art item for later).
  Harness lesson: advw writes PP 30 into the lead's battle moves, which sticks in the save (`heal` before a screenshot).
- Done: ROUND 13. SALTGATE: `gen_saltgate_colors.py` (from REV fdb68c19) remaps gTileset_Slateport palettes 06-11 (blue/grey
  stone -> warm sandstone, glass -> grey-teal, the market stalls' blues -> rust/ochre) and Saltgate gets ASHEN_TINT_SALT
  (fieldmap.c, light 90/256 sea-salt wash). DOMES: gen_dome_gyms.py also does Saltgate's dome (slateport 13,9, palette
  index 8 kept), checks tile sharing only against OUR layouts, skips primary cells, and UNBOARD clears the planks drawn on
  Gardenshade's gym door (metatile 0x24d's top layer at 14,7). GENDER + STAT COLOURS: the ember remap had made the male
  symbol and the lowered-stat (nature) colour orange; gen_ui_theme.py PNG_POST puts blue back in the summary (tiles.png
  6,7/6,8/6,11/6,12) and party (bg.png 3,11/3,12), gen_battle_hud.py BOX entry 11 = slate blue (male symbol + EXP bar),
  gen_box_wallpapers.py UI_KEEP_COOL (scrolling_bg*.pal 4/5). SHOP money box parchment (shop/menu.png 0,1-3). DEX
  PAPER (gen_dex_screens.py paper()): the dex info/size pages' near-white is parchment. POKEDEX round 8: `dex_gen456_notes.py`
  + `dex_gen789_notes.py` -> 1012 entries (gen_dex_entries writes macro forms for SILVALLY / MINIOR / ALCREMIE / OGERPON
  via SHARED_ALL). GREEN AGAIN, side quest (`gen_green.py`, re-runnable): SEEDKEEPER ALBA (Gardenshade 3,14, from story 11)
  gives Sitrus x6 (3 more if the bag has none); plant one in any berry soil on Withered Walk, Glassfields, Floodgate Road,
  Hollow Road, Pylon Walk, Spire Road (src/data/ashen_green.h = their berry tree ids); she surveys (AshenGreenSurvey) and
  with all six gives Miracle Seed, Big Root, Rare Candy x3. State in VAR_ASHEN_LETTERS bits 8-13 (places), 14 done, 15
  started (AshenGreenState/Set). LEDGER case 14. BOUNTIES REHIRED (gen_bounties.py): once all seven bounties are paid
  (FLAG_ASHEN_BOUNTY_ALL), each assessor offers a daily rematch (AshenRematchArm, so they scale): ¥3000 + a Rare Candy,
  FLAG_DAILY_ASHEN_BOUNTY_1-7 = 0x935-0x93B (daily flags; 0x933, 0x93C+ still free; 0x929 daily code; 0x927 dig, 0x928 bug contest; 0x924 weigh-in, 0x925 daily bout, 0x926 greenhouse). MEDALS: 45 (GREEN AGAIN,
  HOMESTEAD, DEEP WATER, FIELD KIT = all 8 tools (AshenMedalTools), SCRAP RIDER, GONE FISHING, ARCHIVIST 400 caught,
  OLD HAND 50 h, FULL PURSE ¥999,999). FIX: GAME SPEED hung the post-battle evolution (see Fixed below). Repel re-use
  prompt was already there (expansion's Repel / Max Repel / Cancel menu). PROMO: itch.io page draft (Docs)
  https://claude.ai/artifact/6hJj52orMuKvuWQCRKkwrd; teaser v3 (82 s, scratchpad vid/make_video3.py; captures by
  vid/c_play2.py). Harness lessons: the bag list wraps now, so open a pocket and press Up once to reach CLOSE BAG (25
  Downs wrap round); Spire girl 11,16 wanders rows 15-17 (walk row 14); d.answer(True) instead of clear() at berry soil
  (clear's A presses plant Oran berries).
- Done: ROUND 14. PORCH LIGHTS (event_object_movement.c AshenSpawnPorchLights): in the evening and at night every door
  (animated or step-in) of an outdoor map of ours glows with expansion's LIGHT_TYPE_BALL sprite, spawned from the map's
  warps (no light objects in map.json); Old Cinderhall and the Core stay dark; UpdateLightSprite shows lights from
  TIME_EVENING. light.pal / light2.pal = ember-amber ramps. (Window glow by .pla palettes was tried: our glass colours share
  indices with water, sky and trims, so it would light the wrong things.) FLAMES (`gen_flames.py`, re-runnable):
  OBJ_EVENT_GFX_ASHEN_CANDLE (candle + 4 flicker frames), _FLAME (brazier flame matching gen_gym_statues' painted one) and
  _CANDLE_UNLIT on palette tag OBJ_EVENT_PAL_TAG_ASHEN_FLAME 0x117A, inanimate with sAnimTable_AshenFlame (two uneven
  loops; spawn starts loop (x ^ y) & 1). Placed on every gym brazier (gym_statues.json tops), six cathedral candles
  (LOCALID_OLDQ_GYM_CANDLE_1-6, FLAG_TEMP_11-16, lit when that acolyte is beaten: SetCandles on transition, LightCandleN in
  each XLit script), candles among the Catacombs graves. check_maps allows these on blocked cells. TITLE EMBERS
  (title_screen.c CreateAshenEmbers, 20 sprites, priority 2: over the city, under the logo). TRAINER CARD
  (`gen_card_front.py`, keeps the original in tools/ashen/card_front_orig/): the engraved POKe BALL is a flame in a ring,
  stripes warm parchment (green.pal / bronze.pal). BATTLE INTRO pulses blend to ember-ash RGB(15,8,5)
  (ASHEN_INTRO_FLASH_COLOR, battle_transition.c). THE VIGIL, side quest (`gen_vigil.py`): SEXTON MERE (Old Quarter 27,10)
  gives vigil candles; six empty holders (OBJ_EVENT_GFX_VAR_0, unlit/lit set on transition) on Withered Walk, Glassfields,
  Old Highway, Floodgate Road, Hollow Road, Hollow Wood; she pays per lit place, all six = Eviolite + Rare Candy x3.
  VAR_ASHEN_VIGIL 0x4052 (was the unused VAR_DEWFORD_TOWN_STATE): lit 0-5, paid 8-13, done 14, started 15. LEDGER case 15.
  CIRCUIT DOUBLES (`gen_circuit_doubles.py`, run AFTER gen_postgame_circuit.py): LIORA asks SINGLES / DOUBLES; doubles =
  VAR_TEMP_7 1 on the Circuit map, GetTrainerBattleType (include/data.h) returns DOUBLES via AshenCircuitForceDoubles
  (src/ashen_circuit_doubles.c); best streak VAR_CIRCUIT_BEST_DOUBLES 0x4056 (was VAR_PACIFIDLOG_TOWN_STATE). TOWNSFOLK 3
  (`gen_postgame_towns2.py`): 46 more people with Burn/Seal lines ('@ requiem2'). WONDER TRADE by badge tier
  (ashen_mon_tools.c): only first stages are drawn and evolved for the level; before the League no legendary / mythical /
  UB / paradox and BST <= 330 + 40 per badge. SUMMARY: "(Hidden)" after a hidden ability. PC: MOVE POKeMON opens in quick
  mode (A grabs, hold A for a block, SELECT toggles; description says so). MEDALS 47 (VIGIL, DOUBLE TIME). PROMO: devlog
  draft (Docs) https://claude.ai/artifact/Q3aX31DoSbB4YqXsh3Cshb; itch.io upload pack (cover 630x500, banner, 12 shots,
  PAGE-TEXT.txt; scratchpad itch/). Harness lessons: hl's `boot` then `d.fight()` before warps (ch7/ch8 saves start next
  to an OWE); `setflag 0x26E` (FLAG_ASHEN_NO_WILD) stops overworld battles in tests; localTimeOffset.hours (SB2+0x9A) is
  ADDED to the RTC hour (keep the sum under 24); goto can't cross maps (warp first); advw plays doubles too.
- Done: ROUND 15. LIT WINDOWS (`gen_window_lights.py`, re-runnable; cells it changed in tools/ashen/window_lights.json are put
  back first; run after the town/art generators, before gen_seam_tiles): DNS blends every colour with bit 15 (a `.pla`
  next to the `.pal`) towards a warm light instead of darkening it, and a secondary palette q (6-12) can have a night
  version in file (q + 9) % 16 (Tileset.swapPalettes; files 0-5 / 15 of a secondary are never loaded otherwise). Glass
  shares indices with water/sky/trims, so each town's window metatiles (explicit `only` lists per town) get COVERED copies
  whose second layer repaints just the glass pixels in palette q (free entries, same colours by day, amber in the night
  file); a quadrant whose layer 1 is opaque moves down, a see-through one is merged (glass + layer-0 colours in a q tile
  below, layer 1 minus glass on top). AshenTintBgPalettes keeps bit 15 now (it used to drop it). gTileset_Lilycove has no
  tile slots: the Spire's towers stay dark; Rustline's wrecked cars too. STREET LAMPS (same script): an iron lamp post
  (head = NORMAL top layer over the player, post = COVERED + solid) on up to 6 cells per town beside the walking routes
  (shortest paths between warps/edges; a spot is refused if blocking it cuts anything off), lantern glass is a light
  colour of q, and AshenSpawnPorchLights also spawns a LIGHT_TYPE_BALL on each head (src/data/ashen_lamps.h). Gardenshade
  got no lamps (no palette room). Headless night: offset hours = (RTC hour - wanted) mod 24, because RtcCalcLocalTime
  SUBTRACTS localTimeOffset; and gSaveBlock2Ptr moves on every warp, so read it again right before a poke.
  EMBERS (src/ashen_field_embers.c, called from OverworldBasic): up to 8 world-anchored ember sprites drift up in the
  burn zone (AshenIsBurnZoneMap, outdoors), palette tag 0x117B, colours are DNS lights so they glow at night.
  PARTY BG (`gen_party_bg.py`, originals in tools/ashen/party_bg_orig/): the khaki pinstripe (tile 14 pal 1, 488 cells) is a
  32x32 charred-ash pattern with embers (tiles 62-77: 0x4F on is the window frame; new palette 11, party_menu.c loads 12),
  palette 1's khaki = scorched leather. CARD BACK (gen_card_front.py now does both sides; tiles.png grows to 192 tiles =
  the 0x1800 LoadBgTiles): the flame-in-a-ring engraved at 0.72 scale right of centre; row 0 shows MEDALS EARNED n/50 until
  there's a Hall of Fame debut (AshenMedalsEarned/Total in ashen_medals.c).
  THE SIRENS (`gen_sirens.py`, after gen_vigil/gen_window_lights): SIRENWRIGHT TAMSIN (Skyway, from story 27) gives cable;
  six dead sirens (OBJ_EVENT_GFX_ASHEN_SIREN 16x32, _ON = blinking beacon; flame palette; OBJ_EVENT_GFX_VAR_C set on
  transition) in Rustline, Gardenshade, the Kiln, Lanternrow, Brineworks, Old Quarter; pays per siren, all six = the
  sirens sound once + Light Clay + Rare Candy x3. VAR_ASHEN_SIRENS 0x405F (was VAR_EVER_GRANDE_CITY_STATE): bits 0-5,
  paid 8-13, done 14, started 15. CIRCUIT RENTALS (`gen_circuit_rentals.py`, run after gen_circuit_doubles.py): LIORA's
  third mode; three lv 85 rentals drawn per run (src/ashen_rentals.c, pool of 42 + held items), the party is swapped only
  around each battle (In before trainerbattle, Out first in _After, Clear at the end), no Exp (BattleTypeAllowsExp);
  VAR_CIRCUIT_BEST_RENTAL 0x4062 (was VAR_ROUTE103_STATE). The file is ashen_rentals.c, NOT ashen_circuit_rentals.c: EWRAM
  data links in file order and gAshenHarness must stay the first EWRAM symbol (hl froze on text otherwise).
  HIDDEN GROTTOS (`gen_grottos.py`): three maps on LAYOUT_ASHEN_GROTTO (16x14, General pieces: 2x2 tree ring, clearing,
  pond, tall grass, flowers = metatile 4) reached by a root gap (bg sign) on Withered Walk 18,15, Hollow Wood 12,26, Spire
  Road 16,38; COMFEY 25 + Shiny Stone, ZORUA 45 + Dusk Stone, LARVESTA 55 + Big Nugget, each once; leave by the gap
  (coord events row 13). VAR_ASHEN_GROTTOS 0x4061 (was VAR_ROUTE102_STATE): met 0-2, item 4-6, found 8-10; hide flags
  FLAG_TEMP_11/12. Std_FindItem leaves VAR_RESULT = BufferTMHMMoveName: test VAR_0x8007 for "it fit". MEDALS 50 (ALL
  CLEAR, BORROWED FISTS, GREEN HOLLOWS); LEDGER cases 16 sirens, 17 grottos. PARTY: SELECT on a POKeMON holding an item
  starts ITEM > MOVE. SUMMARY moves page: with no move picked, the description box lists each move's power, accuracy,
  category, contact and priority (AshenPrintMovesOverview). PROMO: Build 14 devlog (Docs)
  https://claude.ai/artifact/Yc5V3oEX2NAeu8toYZJrf5, teaser v4 (night clips).
- Done: ROUND 16. LIGHT THE SPIRE (gen_window_lights.py): LAYOUT_HALCYON_SPIRE in TOWNS with `normal_ok` (NORMAL metatiles
  with a top layer may keep type 0); window metatiles are lit most-used first; lamps now get their palette entries and tiles
  BEFORE the windows (iron reuses a close colour already in q; glass folds into fewer shades if the lamps would otherwise
  get none). gTileset_Lilycove was full: `tools/ashen/dedupe_tiles.py` folds duplicate / flipped / blank tiles of a
  secondary tileset and repoints metatiles (21 freed, renders pixel-identical). Spire: 7 window metatiles + 6 lamps.
  RAIN RIPPLES (ashen_field_embers.c AshenRainRipplesUpdate, from OverworldBasic): in rain / downpour / thunderstorm a
  FLDEFF_RIPPLE pops on a random surfable or puddle cell near the player (every 6 / 3 frames, skipped over 48 sprites).
  INTERIOR NIGHT (fieldmap.c GetAshenTint): indoor maps of our group get ASHEN_TINT_LAMPLIT (warm) at night (256) and in
  the evening (128). STAT STAGES ON THE HUD (src/ashen_stat_stages.c, called from battle_interface.c after the indicator):
  two 32x8 sprites per battler show up to three changed stats ("AT^2" green / red, biggest first); the player's strip sits
  above its box, the foe's under its box, right-aligned (the R last-ball tab is on the left). QUICK HEAL (party_menu.c):
  R on a POKeMON in the field party menu uses the smallest potion that covers the missing HP (else the strongest) and stays
  in the menu. BATTLE SPEED-UPS at TEXT SPEED INSTANT: HP / EXP bars jump (MoveBattleBar), the stat-change animation is
  skipped (battle_gfx_sfx_util.c; not in link battles).
  HIDDEN GROTTOS 4-6 (gen_grottos.py): LAYOUT_ASHEN_GROTTO_B (pond west, grass east); Floodgate Road 50,3 GOOMY 40 + Damp Rock,
  Hollow Road 29,45 SINISTEA 45 + Reaper Cloth, Pylon Walk 38,3 TOGEDEMARU 50 + Electric Seed. Grottos 3-5 keep the same bits
  in VAR_ASHEN_GROTTOS2 (0x405B, was VAR_FORTREE_CITY_STATE), addressed as bit + 16; AshenGrottoFoundMask().
  THE ROSE WINDOW, side quest (`gen_glass.py`, after gen_photos.py; built from it): GLAZIER ODILE (Old Quarter 17,10) sent the
  cathedral window's six panels to workshops; six CATHEDRAL crates (OBJ_EVENT_GFX_MOVING_BOX, LOCALID_GLASS_<MAP>, FLAG_TEMP_1F)
  in Rustline 36,12, Glassfields 16,30, Lanternrow 28,10, Floodgate Road 60,8, Hollow Road 24,63, Spire Road 20,30; she pays
  per panel (Rare Candy x2, PP Up, Heart Scale x3, Ability Capsule, Star Piece x2, Bottle Cap), all six = CARBINK lv 35.
  VAR_ASHEN_GLASS 0x4055 (was VAR_VERDANTURF_TOWN_STATE): found 0-5, paid 8-13, done 14.
  THE WEIGH-IN, daily fishing contest (`gen_fishing.py` + src/ashen_fishing.c): WEIGHMASTER BRISBY (Floodgate Road 47,10).
  Fish of the day = RTC day % 8 over the canal's fishing list (any form), weight to beat = species weight x (1050 + day*37 %
  101)/1000; a fish's weight = species weight x Emerald's Lotad-contest size roll (personality + IVs, 0.29-1.7). A win pays
  the day's prize (8 rotate) once a day (FLAG_DAILY_ASHEN_FISH 0x924). VAR_ASHEN_FISH 0x4059 (was VAR_MAUVILLE_CITY_STATE):
  record hg 0-14, won 15. Headless trick: poke localTimeOffset.days (SB2+0x98, s16, SUBTRACTED) to pick the day.
  THE GAUNTLET, Circuit boss rush (`gen_circuit_gauntlet.py` + src/ashen_gauntlet.c, run after gen_circuit_rentals.py):
  LIORA's fourth mode once FLAG_ASHEN_FINALE_DONE; VAR_TEMP_7 = 3; your ending's six bosses (Calloway, Maelis/Voss,
  Embry/Pell, Kindle/Hask, Varn/Rein, Aurel) back to back, healed only at the start (AfterHeal skips the heal on a won bout);
  first clear Ability Patch x2 + Gold Bottle Cap x3 + Molten Ash Candy x5, later a Gold Bottle Cap. VAR_ASHEN_GAUNTLET 0x405C
  (was VAR_LILYCOVE_CITY_STATE): best 0-3, cleared 4, clears 8-15. MEDALS 54 (DEEP ROOTS, ROSE WINDOW, BIG CATCH, THE
  GAUNTLET); LEDGER 17 grottos /6, 18 rose window, + weigh-in record and gauntlet best rows.
  New .c files with no EWRAM data may sort before ashen_harness.c (ashen_fishing.c, ashen_gauntlet.c); any EWRAM_DATA must not.
- Done: ROUND 17. ASH FOOTPRINTS (event_object_movement.c GetGroundEffectFlags_Tracks): the player leaves prints on plain
  ground / ash grass on outdoor burn-zone maps; FldEff_SandFootprints gives them a soot-grey copy of the field-effect
  palette (tag 0x117C, AshenAshPrints in field_effect_helpers.c). LAMPS FINISHED (gen_window_lights.py): plain() accepts
  short grass (behaviour 7: Gardenshade's ground), so Gardenshade has 6 lamps; lamps take their entries/tiles first only for
  towns with `lamps_first` (the Spire), the rest after the windows; glass folds to fewer shades if the lamps would get none.
  tsedit.put_tile now reuses an existing in-game tile (any flip) with the same pixels before taking a free slot.
  ORDER MATTERS: gen_seam_tiles fills every free tile slot, so a window-lights re-run must first clear the seam tiles
  (gen_seam_tiles.clear_previous()), then gen_window_lights, gen_seam_tiles, gen_border_subst, gen_edge_extend (that is
  why the Spire lost 4 window types in round 16). A full run re-plans every town's lamps (some move): use
  `--only LAYOUT_X[,LAYOUT_Y]` to redo just those towns and keep the rest (round 27). Rustline's windows are all lit
  (0x20d/0x20e are the gym car's sign, no glass); the Core Shuttle wreck (0x250-0x256) stays dark on purpose.
  NIGHT BATTLE SCENES + BATTLE ASH (src/ashen_battle_ash.c): AshenBattleTimeOfDay (battle_bg.c, after the map tint)
  warms the scene at evening and turns it blue-grey at night, outdoors only; AshenBattleAshUpdate (BattleMainCB2,
  reset in CB2_InitBattle) spawns 12 sprites (9 ash falling, 3 embers rising, priority 3, tag 0xD7B1) on outdoor
  burn-zone maps. CATCH ODDS (ashen_stat_stages.c CreateCatchSprites, wild battles, first foe): "CATCH 34%" under the
  foe's stat tags for the R-tab ball (gBallToDisplay), from AshenCatchChance (battle_script_commands.c: ComputeCaptureOdds
  with that ball, about odds / 255), green >= 50, amber >= 15, red below.
  THE LOST EXHIBITS, side quest (`gen_exhibits.py`, built from gen_glass.py): ARCHIVIST TOMAS (Museum of Renewal 5,4) hid
  six exhibits in satchels: Halcyon Spire 8,18 / 31,27 / 41,20, Spire Road 19,60 / 20,88, Skyway 20,17 (hide flags
  FLAG_TEMP_1A/1B/1C, one per satchel on a map; blocks gathered per map). Pays Nugget, Rare Candy x2, Ability Capsule,
  Big Pearl, PP Up x2, Star Piece; all six = BRONZONG lv 45. VAR_ASHEN_EXHIBITS 0x4068 (was VAR_ROUTE109_STATE).
  ROAMING LEGEND (`gen_roamer.py` + src/ashen_roamer.c): from story 39 SPECTRIER (Burn) / GLASTRIER (Seal) lv 70 roams ten
  routes (Withered Walk, Glassfields, Old Highway, Floodgate Road, Hollow Road, Pylon Walk, Spire Road, North Reach,
  Mirewood, Old Rail Bridge). Each has LOCALID_ROAMER_<MAP> (OBJ_EVENT_GFX_VAR_D = OBJ_EVENT_MON + species, wanders,
  FLAG_TEMP_1C); AshenRoamerOnMapLoad (overworld.c, before AshenSetVisitedTownFlags in both load paths) places it the
  first time and moves it once you've been on its route and left; beaten or fled = it moves at once; caught = gone.
  The DexNav top bar shows "Spectrier : MIREWOOD" instead of the map name (dexnav.c PrintMapName, FONT_SMALL_NARROW).
  VAR_ASHEN_ROAMER 0x4064 (route 0-3, placed 4, caught 5, visited 6). EventScript_AshenRoamer in data/scripts/ashen_roamer.inc.
  THE DAILY BOUT (`gen_challenge.py` + src/ashen_challenge.c): REFEREE ORLEN (Brineworks 29,14). Rule = RTC day % 8 (mono
  fire / no items / mono water / level 50 / mono grass / three at most / mono electric / no items + level 50), checked
  on the party (AshenChallengeCheck); no-items days shut the Bag (B_VAR_NO_BAG_USE = VAR_ASHEN_NO_BAG 0x4065). Teams =
  recycled GARRET/LUIS/SPENCER/ROLAND (TRAINER_CHALLENGE_A-D), raised by gAshenRematchLevel (top - 2, or 50).
  No whiteout (B_FLAG_NO_WHITEOUT), healed before and after; one win a day (FLAG_DAILY_ASHEN_CHALLENGE 0x925), prize
  rotates; wins in VAR_ASHEN_CHALLENGE_WINS 0x4066.
  THE GREENHOUSE (`gen_greenhouse.py` + src/ashen_greenhouse.c): GREENKEEPER WILLA (Gardenshade 5,3) turns the NW bed over
  once story >= 11: rows 5 and 7 x 3-7 become berry soil (0x14b-0x14d, set in Gardenshade_OnLoad) with six berry trees
  (BERRY_TREE_ASHEN_GREENHOUSE_1-6 = 100-105, FLAG_TEMP_1B until restored); one rare seed a day (Lum, Sitrus, Liechi,
  Ganlon, Salac, Petaya, Apicot, Starf; FLAG_DAILY_ASHEN_GREENHOUSE 0x926). VAR_ASHEN_GREENHOUSE 0x4067 (restored bit 0,
  seeds given in bits 8-15). MEDALS 58 (CURATOR, LEGEND ON THE ROAD, BY THE RULES, GREEN THUMB); LEDGER case 19 exhibits
  + daily bout row. PROMO: Build 15 + 16 devlogs (Docs), teaser v5 (scratchpad vid/c_play5.py + make_video5.py).
  Harness lessons: IWRAM symbols move between builds (gLocalTime, gSaveBlock2Ptr): use d.sym() instead of fixed addresses;
  a new .c file with static (IWRAM) state is fine anywhere in link order, only EWRAM_DATA must sort after ashen_harness.c.
- Done: ROUND 18. BATTLE WEATHER (src/ashen_battle_ash.c): outdoors, rain / thunderstorm / downpour on the map = 20 slanting
  rain streaks in battle, fog = 16 drifting mist blobs + a pale haze on BG palettes 2-4 (AshenBattleTimeOfDay), else the
  burn-zone ash/embers. FIREFLIES (ashen_field_embers.c AshenFirefliesUpdate, tag 0x117D): blinking motes at night on the
  green maps (Saltgate, Old Rail Bridge, Spire Road, the Spire, Hollow Wood, North Reach, Mirewood, Spillway, North Strand)
  and from evening in the six grottos, never in rain. SHINY GLINT (AshenShinyGlintUpdate, tag 0x117E): a shiny overworld
  POKeMON (OBJ_EVENT_MON_SHINY) twinkles every ~20 frames. GEIGER COUNTER is a TOGGLE now (ItemUseOutOfBattle_GeigerToggle,
  item_use.c; VAR_ASHEN_TOGGLES 0x406E bit 0): while on, every unpicked hidden item within 8x6 cells shows a radiation-badge
  sprite with a twinkle (AshenGeigerUpdate, tag 0x117F, priority 2 so roofs cover it).
  WINDOWS FIX: gen_window_lights swaps window cells to copies, which made the originals look free, so gen_seam_tiles reused
  their slots (Rustline / Spire windows went blank in Build 17). gen_ruins.extra_metatiles now also reserves the original
  values in window_lights.json; `tools/ashen/restore_lost_metas.py REV [SECONDARY...]` restores metatiles our layouts use that
  are all-zero (from git REV, tiles re-added). Order for a window re-run: clear seam tiles -> gen_window_lights ->
  gen_seam_tiles -> gen_border_subst -> gen_edge_extend -> restore_lost_metas scan (expect none).
  BATTLE MENUS (playtest): the battle menu boxes are drawn with the user's window-frame palette (LoadBattleMenuWindowGfx
  loads it into BG palette 1 over textbox_1.pal) whose fill is entry 14; the text windows filled with text.pal 14, a
  slightly different parchment, so every move name sat in its own box. Now palette 5 entry 14 copies palette 1 entry 14
  at load, textbox.png tile 0x16 (the menu fill, 156 cells) is index 14, and the cursor tiles (1-2, 28-31) are drawn in
  palette 5 (ink 13, shadow 15, fill 14; src | 0x5000 in Action/MoveSelectionCreateCursorAt) instead of palette 0's white.
  GARDENSHADE (playtest, gen_art_fixes.py tail): the lab roof's middle row was gen_ruins' dark hole metatiles 256-258 (now
  390/391, this tileset's 392 was redrawn); the lab's shelf foot strips (220/221) and the open left wall-shadow column are
  floor; the dome gym's metatiles (12-16, 3-8) had rock / dark ground as their bottom layer (a square of rock behind the
  dome): now Gardenshade's ground, top row walkable; the gym guide stands at 7,22 (was in front of the right brazier); the three cottages' top roof rows are solid now (people
  stood behind them showing only their heads: Alba 2,15, Grandma 12,16, Maren 18,16, Beekeeper 26,16). Same sweep
  (objects whose cell's top layer covers the sprite): Lanternrow's dome top row drew over the cliff rock (Fallarbor 34a-34e
  bottom layer = ground 0x279 now), Old Quarter gym niches (DewfordGym 222/223) are layer type COVERED, the four Relay item
  satchels moved one row up, the Glassfields roamer spawn 21,38. FIX: gen_strays.add_transition only matched `Label::`, so maps whose ON_TRANSITION label had one colon never ran the
  added transitions (Lanternrow toy/siren/glass, Brineworks photo/siren, three Spire exhibits, the roamer on North Reach and
  Mirewood); calls inserted, and add_transition handles both now.
  THE BRASS BAND (`gen_band.py`): MAESTRO PIM (Lanternrow 33,6) asks you to find six players (OLA Saltgate, RUSS Rustline, KIT
  the Kiln, MAVIS Brineworks, EDDA Old Quarter, BEA Skyway; FLAG_TEMP_1E once signed up); pays per player, concert, ALTARIA
  lv 40. VAR_ASHEN_BAND 0x406A (found 0-5, paid 8-13, done 14, started 15). THE DIG (`gen_fossils.py`): PROSPECTOR HETTY
  (Glassfields 26,85) one dig a day (FLAG_DAILY_ASHEN_DIG 0x927) = a random fossil of 11; DR. NAOMI (Gardenshade_Lab 3,4)
  revives any fossil in the bag at lv 30; kinds in VAR_ASHEN_FOSSILS 0x406B. DECORATE THE FLAT (`gen_decor.py` ->
  src/ashen_decor.c): the DECOR CATALOGUE (flat sign 2,1) = four spots (CORNER / TABLE / NOOK / WALL) x three options, option
  0 free, others bought once; ON_LOAD special AshenDecorApply sets the metatiles; VAR_ASHEN_DECOR 0x406C (2 bits per spot),
  VAR_ASHEN_DECOR_OWNED 0x406D (3 bits per spot); `--preview out.png`. THE CORE TITAN (`gen_raid.py` -> src/ashen_raid.c):
  from story 39 a lv 80 pseudo-legendary (week = RTC days / 7 mod 8: Tyranitar, Dragonite, Metagross, Garchomp, Volcarona,
  Hydreigon, Kingambit, Baxcalibur; IVs 31, hidden ability, settotemboost +1 x5) lies at TheCore 28,22 (OBJ_EVENT_GFX_VAR_E,
  FLAG_TEMP_17); beat or catch once a week: Molten Ash Candy x2 + Bottle Cap, every 5th a Gold Bottle Cap.
  VAR_ASHEN_RAID_WEEK 0x4070 (week + 1), VAR_ASHEN_RAID_WINS 0x4073. MEDALS 62 (ENCORE, BONE DRY, HOMEMAKER, TITAN FALL);
  LEDGER 20 band, 21 fossils + titan row. DEX WHERE TO FIND (pokedex_area_screen.c): the AREA page names each of our maps
  the species lives on under the map, cycling every 2 s ("GLASSFIELDS  1/3"); only our group's wild tables count (the SEAL
  ending's borrowed Route 115/119/116 tables stand for North Reach / Mirewood / Old Cinderhall); no initialised statics in
  that file (its .data is discarded). PARTY EXP BARS (party_menu.c AshenDisplayPartyExpBar): a 1-px ember line along the
  HP bar's bottom row.
- Done: ROUND 19. HIDDEN SWEEP 2: Spillway medic 30,7 (was behind the tent), Glassfields Branden 34,90. SALTGATE MARKET
  (`gen_market_stalls.py`, re-runnable, originals in tools/ashen/market_stalls.json): the stall awnings (gTileset_Slateport,
  palette 9 roof pixels of 14 metatiles) are terra/cream stripes with scalloped eaves, as new metatiles used only in the
  market box x 27-40 rows 22-34. MARKET PEOPLE (`gen_market_people.py`, after gen_market_stalls / gen_band): people come back
  in waves, FLAG_TEMP_11 (story 10: fishwife BRYONY 30,26, fruit seller OTTO 37,26), _12 (story 23: potter WEN 29,30, rug
  trader SALIM 36,30, a shopper 35,28), _13 (story 39: flower girl LIESL 28,34, toolmaker GRAM 36,34, two shoppers); vendors
  stand in front of their counters facing down (under an awning they were hidden); Burn/Seal lines after the Requiem.
  Stall awning rows are walkable and covered: never put a person there. BATTLE SNOW / SAND (ashen_battle_ash.c): follows
  gBattleWeather every frame (B_WEATHER_SANDSTORM = blown grit, B_WEATHER_ICY_ANY = tumbling flakes, 12 sprites, gone when
  it ends); the particles respawn after the bag / party screen (they free every sprite). Particles are OAM priority 1 /
  subpriority 255 now: at priority 3 a battle animation left BG2 at priority 0 and they vanished. MOONLIGHT ON WATER
  (ashen_field_embers.c AshenMoonGlintsUpdate, tag 0x1180): at night, outdoors, not in rain/fog, short glints flare on surfable
  cells near the player. SCORCHED POKeMON (src/ashen_scorched.c): on a burn-zone map 1 OWE in 40 (ASHEN_SCORCHED_ONE_IN, a
  hash of map / spawn cell / slot / species / level, so overworld and battle agree) is SCORCHED: embers flicker off it (tag
  0x1181), the intro reads "A SCORCHED X appeared!", 3 perfect IVs (rest >= 15), hidden ability, holds Charcoal / Dim Ash
  Candy / Dim Core Shard / Rare Candy. Harness `wild SPECIES LV 2` makes a scorched one. THE FARMHOUSE NURSERY
  (`gen_daycare.py`): GRANNY FAY (Withered Walk 33,5) takes / returns POKeMON (vanilla day-care specials, chooseboxmon),
  OLD GIDEON (47,9) hands over eggs. Opens in steps: before badge 3 (story < 10) both only say the POKeMON stopped breeding
  after the ash; from badge 3 GIDEON gives a one-time SURPRISE EGG (MAREEP; VAR_ASHEN_NURSERY 0x4078 = 1) and the pens are
  'being mended'; full nursery from badge 5 (story 18). THE STOPPED CLOCKS (`gen_clocks.py`): CLOCKMAKER IVO (Old Quarter 22,5, story 26) gives
  his winding key; six town clocks = bg signs on a wall by each clinic (Rustline's by the mart): Saltgate 21,19, Rustline 25,9,
  the Kiln 12,11, Lanternrow 27,7, Brineworks 22,18, Skyway 15,7; once wound a clock reads the real time
  (AshenBufferClockTime); pays Quick Claw, Rare Candy x2, PP Up x2, Metronome, Ability Capsule, Bottle Cap; all six = KLINK
  lv 35. VAR_ASHEN_CLOCKS 0x4076 (wound 0-5, paid 8-13, done 14, started 15). MOST WANTED (`gen_wanted.py`, after
  gen_bounties.py): from story 39 with the first board cleared, the Press board's AllDone path shows a second sheet: the seven
  Renewal Plan signatories (lv 80-86, six mons, recycled HITOSHI/YUJI/DAISUKE/ATSUSHI/DREW/LARRY/SHANE): HESS North Reach,
  LINDQVIST Mirewood, ORME Old Cinderhall, KOTA Spillway 20,4, BASK North Strand 9,5, SELBY Breakwater 16,5, PELLAM Glassfields;
  hidden with FLAG_TEMP_19 until then; all seven = Master Ball. VAR_ASHEN_WANTED 0x4075 (paid 0-6, all 8). Generic specials
  AshenBitTest / AshenBitSet / AshenBitCount (VAR_0x8005 = the var, VAR_0x8004 = the bit / count; Count leaves the first
  clear bit in VAR_0x8006): new quests can use them instead of a special each. They live in ashen_letters.c after the ledger
  under a `// Ashen Requiem: ` header (gen_journal's ledger re-write swallows anything up to the next such header).
  REPEAT LAST BATTLE ITEM: SELECT in the battle action menu (when VAR_ASHEN_LAST_BATTLE_ITEM 0x4077, set in battle_main.c when
  the player uses a non-ball item, is still in the bag and the bag is allowed) opens the bag, which at once uses that item
  (AshenTryRepeatBattleItem, item_menu.c: party menu / battler), cancelling falls back to the bag. Before, SELECT only opened
  the debug battle menu (still does when there's nothing to repeat). MEDALS 65 (CLOCKWORK, FIRST LIGHT, MOST WANTED); LEDGER
  22 clocks, 23 wanted. PROMO: Build 18 devlog (Docs) https://claude.ai/artifact/QMztHGVdakoUaVd2hHZeTZ, teaser v6
  (scratchpad vid/c_play6.py + make_video6.py).
- Done: ROUND 20. CHIMNEY SMOKE (`gen_chimneys.py` -> src/data/ashen_chimneys.h, AshenChimneySmokeUpdate in
  ashen_field_embers.c, tag 0x1182, 16x16 puffs that grow, drift and thin): a chimney = the top row of the building above
  its door, one cell right; homes with a warp smoke from the start, shut houses (door-line signs) alternate story 23 / 39.
  BATTLE SNOW is outlined (palette 13) so it shows on pale scenes. GLASSFIELDS DUST STORMS (`gen_dust.py`, special
  AshenDustStormNow): by day (TIME_DAY) about one hour in three the map gets WEATHER_SANDSTORM on entry (it carries into
  battle). GLASSFIELDS SAND (`gen_desert_fix.py`, re-runnable, originals in tools/ashen/desert_fix.json; then gen_seam_tiles /
  gen_border_subst / gen_edge_extend): every cell whose metatile had General grass quadrants gets a copy with Glassfields
  sand there (two-layer pieces keep their art; one-layer grass and rim pieces become plain sand 0x251); single tree
  fragments (0x295, 0x290, 0x16) and the green oasis trees become whole charred bushes (0x28B on sand). Metatile slots only
  (no tile slots left). DAILY MASS OUTBREAKS (src/ashen_outbreak.c): AshenOutbreakOnMapLoad (overworld.c, both load paths)
  rolls one route a day (VAR_ASHEN_OUTBREAK_DAY 0x4079 = RTC day + 1) from those the story has opened (Old Rail Bridge 4 ...
  North Reach / Mirewood 39), species = one of its wild land slots 4-11, level = the route's best + 1, 40% of grass OWEs,
  through the engine's SaveBlock1 outbreak fields (StartMassOutbreak now in mass_outbreak.h). PRESS NEWSBOYS
  (`gen_outbreak_news.py`, data/scripts/ashen_news.inc) in Rustline, Lanternrow, Brineworks, Skyway, the Spire read it out.
  THE LAST LANTERN CAFE (`gen_cafe.py`, data/scripts/ashen_cafe.inc, src/ashen_meals.c): MARGO (Lanternrow 17,10) sells
  EMBER STEW (Exp x1.5, 600 steps, ¥1200), HONEY CAKE (+4 shiny rolls, 300, ¥3000), PEPPER BROTH (OWE spawn countdown
  halved, 400, ¥800), GLASS CRUMBLE (catch odds x1.5, 400, ¥1500); VAR_ASHEN_MEAL 0x407A (type bits 12-14, steps 0-11),
  counted down in TryStartStepCountScript, EventScript_AshenMealWoreOff when it ends; the start menu field notes show
  "STEW 594". EGG MOVE TUTOR: JEM (Withered Walk 44,9, from story 18) teaches egg moves free (setmoverelearnerstate
  MOVE_RELEARNER_EGG_MOVES + chooseboxmon + TeachMoveRelearnerMove). BATTLE FIELD INFO (src/ashen_field_info.c): START in
  the action menu (not link) shows three lines in B_WIN_MSG (FIELD weather/terrain/rooms/gravity with turns, YOU / FOE
  screens, tailwind, safeguard, mist, hazards) by scrolling BG0 to 0, with the HP numbers; START / A / B restores the menu
  (BG0_Y back to DISPLAY_HEIGHT). SPRITE SLOTS: CreateSprite ASSERTS when slots run out (it never returns MAX_SPRITES), and
  smoke + ash weather + embers crashed a map load ("OUT OF SPRITE SLOTS"). Every decor spawner now uses
  CreateSpriteUnchecked and spawns only with <= 46 slots used (AshenDecorHasRoom); AshenDecorSpriteBudget (first in
  OverworldBasic) destroys decor sprites (tags 0x117B-0x1182 but the Geiger's 0x117F) while more than 50 are used; battle
  particles do the same over 52 (KeepSpriteSlotsFree) and are fewer (rain 14, snow/sand 10, ash 10, mist 12). Any new
  decorative sprite must follow this.
- Done: ROUND 21. HEAT SHIMMER (ashen_field_embers.c AshenHeatShimmerUpdate, tag 0x1184): thin wavering 8x16 heat lines rise
  off rectangles in sAshenHeat (the Kiln's foundry roof, slag yard and hot spring, the Core's molten heart, the Furnace
  Tunnels' lava channel). FALLING LEAVES (AshenLeavesUpdate, tag 0x1183): green and brown leaves spin down on the green maps
  (Spire Road, Hollow Wood, Old Rail Bridge, North Reach, Mirewood, Spillway, North Strand) by morning/day, not in rain.
  IsDecorTag now covers 0x117B-0x1184. THUNDERSTORMS (`gen_storms.py`, special AshenThunderNow): about one hour in three the
  rain on Floodgate Road and the Brineworks becomes WEATHER_RAIN_THUNDERSTORM on entry; field lightning is capped at colour map
  12 (ASHEN_LIGHTNING_MAP, field_weather_effect.c: 19 whited the screen out); in battle (ashen_battle_ash.c UpdateLightning) a
  strike is a hardware brightness pulse on BG3 + backdrop (BLDCNT lighten, only while no animation runs and BLDCNT is free)
  with SE_THUNDER. THE BUG CONTEST (`gen_bugcontest.py` + src/ashen_bugcontest.c): JUDGE BARNABY (Hollow Wood 15,10, from
  story 23), once a day (FLAG_DAILY_ASHEN_BUG 0x928): 400 steps (VAR_ASHEN_BUG 0x407C: steps 0-9, active 15) in which every
  land OWE in Hollow Wood is from the contest pool (CreateEnemyPartyOWE hook, wild_encounter_ow.c); a caught bug is scored in
  CB2_EndWildBattle (level, IVs/6, HP%/5, rarity 10/20/30) and the best kept (VAR_ASHEN_BUG_SCORE 0x407D / _SPECIES 0x407E);
  leaving the wood or running out of steps ends it (step hook, EventScript_AshenBugContestTimeUp / _Left in
  data/scripts/ashen_bugcontest.inc); three regulars score 52-95 by the day; prizes stone (by day) / Silver Powder / Sitrus x3
  / Ultra Ball x2. THE PRESS RAFFLE (`gen_raffle.py`): TILLY (Lanternrow_Press 12,4) = the vanilla lottery corner
  (RetrieveLotteryNumber / PickLotteryCornerTicket, FLAG_DAILY_PICKED_LOTO_TICKET, VAR_POKELOT_PRIZE_*), prizes PP Up / Bottle
  Cap / Gold Bottle Cap / Master Ball (sLotteryPrizes). CIRCUIT POINTS (`gen_circuit_points.py`, run after the four circuit
  generators): +1 a win, +5 a set, +2 a Gauntlet bout, +10 a cleared Gauntlet (VAR_ASHEN_CIRCUIT_PTS 0x407F);
  QUARTERMASTER BRAMLEY (13,4) trades CP for held items, mints (6) and 14 tutor moves (10, through
  MoveTutor_EventScript_OpenBox, paid only once taught). dynmultistack's initialSelected is an item ID, not an index.
  THE GIRL IN GREY (`gen_ghost.py`): WATCHMAN CORDELL (Old Quarter 9,16, story 26) starts it; LIDA appears after dark
  (special AshenIsNightNow) in five places (LOCALID_GHOST_<MAP>, FLAG_TEMP_17 on all five maps and Catacombs_B2F): Old
  Quarter 14,10, Hollow Wood 20,18, Lanternrow 21,4, Brineworks 12,33, Old Highway 56,10; fades (Common_Movement_AshenGhostFade
  in data/scripts/ashen_ghost.inc). With all five the name on the chapel wall (Catacombs B2F 5,12) reads, she waits at 5,14,
  gives MIMIKYU lv 40 (Spell Tag). VAR_ASHEN_GHOST 0x4080 (seen 0-4, name 13, done 14, started 15).
  CURRENT OBJECTIVE (`gen_objectives.py` -> src/data/ashen_objectives.h): a second start-menu box (bottom left, 19x4 tiles,
  baseBlock after the field notes) with the next story step, after the Requiem the first of the six postgame bosses still
  standing, then the finale / side stories. MULTI-REGISTER (item_menu.c): up to four key items registered (slot 0 =
  registeredItem, VAR_ASHEN_REG_1-3 = 0x4081 / 0x407B / 0x4074, the last two aliasing vanilla Route 128/121 vars); SELECT
  with 2+ opens a small menu bottom right (Task_AshenRegisterMenu); registering a fifth replaces the last.
- Done: ROUND 22. DAWN + DUSK: gTimeOfDayBlend (overworld.c) MORNING pink-gold 0xC8D0F8, EVENING ember 0x84B0FF (Q8.8
  0xBBGGRR); battle scenes match (AshenBattleTimeOfDay: morning 248/210/200, evening 256/180/132). WIND-BLOWN ASH
  (field_weather_effect.c AshenAshWindOffset): on Glassfields and the Old Highway the ash lattice drifts with gusts (480-frame
  cycle, gust for 180; ashBaseSpritesX shifted mod 64, seamless). SPIRE NEON (`gen_neon.py` -> src/data/ashen_neon.h,
  AshenNeonUpdate in ashen_field_embers.c, tag 0x1185): clinic + mart roof emblems glow teal from evening, the Spire's facade
  mark (23,4) is steel by day and lit at night; rare flicker. QUICK SAVE (start_menu.c SaveConfirmSaveCallback): SAVE saves at
  once unless it's a different save file / the Pyramid. USE SEVERAL AT ONCE (item_menu.c AshenItemIsMultiUse: Rare Candy, Exp
  Candies, Ash Candies, vitamins, feathers): "Use how many?" before the party menu (gAshenUseCount); party_menu.c
  ItemUseCB_RareCandy loops (stops at the cap / 100 / empty bag, stat box shows the sum), ItemUseCB_Medicine repeats the
  effect until it does nothing. DAILY CODE (src/ashen_daily_code.c): newsboys read a HALCYON NET supply code (word + 3 digits
  from the RTC day); typed at a PC's PASSWORDS it gives the day's gift once (FLAG_DAILY_ASHEN_CODE 0x929). PHOTO SAFARI
  (`gen_safari.py`, src/ashen_photos.c, ITEM_PRESS_CAMERA 897 key item): INES gives the camera from story 17; it snaps the
  OWE in front (5 tiles) or the nearest (6); 12 returning species (src/data/ashen_safari.h); she pays Rare Candy / PP Up /
  Ultra Ball x3 per photo, all 12 = Wide Lens + Scope Lens + Ability Patch. VAR_ASHEN_SAFARI 0x4071 (taken 0-11, camera 12,
  done 13), VAR_ASHEN_SAFARI_PAID 0x4072. TREASURE MAPS (`gen_treasure.py`, data/scripts/ashen_treasure.inc): four map scraps
  (satchels, FLAG_TEMP_16) in Rustline 3,15 / the Kiln 3,12 / Brineworks 17,40 / Skyway 30,20 point to caches (bg signs)
  on the Old Rail Bridge 9,80 / Glassfields 23,116 / Hollow Road 15,55 / Spire Road 13,91; all four = Ability Patch + Comet
  Shard. VAR_ASHEN_TREASURE 0x4069 (scraps 0-3, dug 8-11, done 14). REBUILD OLD CINDERHALL (`gen_rebuild.py`,
  src/ashen_rebuild.c): from story 39 ROSALIND (Seal) / ASHFORD (Burn) at 18,12 take donations (money or valuables at full
  price) in four stages (¥10k / 30k / 60k / 100k cumulative): Seal clears wrecks and scrub, greens the yards, brings people
  home; Burn lights braziers, clears the pilgrim road, brings the faithful. VAR_ASHEN_REBUILD 0x406F (units of ¥100 in bits
  0-12, stages rewarded 13-15); the remaining money is in STR_VAR_3 (the money box prints through STR_VAR_1).
  FIX: battle YES/NO cursor tiles drawn in palette 5 (| 0x5000, BattleCreateYesNoCursorAt / CatchOrNot): a blue box showed.
  FIX: GAME SPEED + a POKeMON's field move (Surf/Cut/Rock Smash/Strength cut-in) left WIN0 at one line and BG0 scrolled, so
  every text box on that map drew as a single line: the banner restored its registers in a VBlank that two passes skipped.
  Extra passes now run only while VBlankCB_Field is installed (AshenFieldVBlankActive), and the banner's End writes the
  registers itself. Any effect that swaps in its own VBlank callback is safe from game speed now.
  FIX: CreateSprite no longer stops the game when slots run out: decor sprites are freed (AshenFreeDecorSprites) and, if
  still full, the dummy slot gSprites[MAX_SPRITES] is returned (a crowded Burn Old Cinderhall crashed a map load).
  Harness lessons: give a species that learns the field move by level (`give 72 40` = Tentacool with Surf) to test cut-ins;
  byte-poking an encrypted party mon makes a Bad Egg (the game reads it between pokes); the start menu wraps (SAVE = 5 Downs).
- Done: ROUND 23 (QoL only). CAUGHT MARKER (ashen_stat_stages.c DrawCatch): the catch strip under a wild foe's box adds an
  ember-and-parchment ball when the species is caught, shown even with no ball in the bag. MOVE POWER PREVIEW
  (MoveSelectionDisplayMoveType, battle_controller_player.c): the type box reads "Flying PW135" = power with STAB (x2 with
  Adaptability), "--" for status / variable power. FASTER BATTLE TEXT: holding B prints battle text at full speed (text.c, in
  battle) and skips waitmessage / pause (AshenBattleSkipHeld, battle_script_commands.c; not link/recorded). FONT FIX:
  FONT_NARROW's and FONT_NARROWER's 'm' read as 'n' ("Hyper Bean"): both redrawn 5 px wide, width 6 (latin_narrow.png,
  latin_narrower.png, fonts.c).
  RELEARN in the field party menu (MENU_RELEARN, shown when HasMoveToRelearn level-up): opens the relearner
  (RELEARN_MODE_PSS_PAGE_BATTLE_MOVES) and comes back to the party menu (gAshenRelearnFromParty, move_relearner.c quit);
  actions[] is 10 now and field moves are capped so the menu stays <= 9 rows. EVOLUTION INFO (pokemon_summary_screen.c
  AshenAppendEvolutionLine): FIELD NOTES join nature + met level on one line when it fits and add "Evolves at Lv30." /
  "Evolves with <item>" / "Evolves when it trusts you." / "Evolves with a LINKING CORD." / several ways / "Fully evolved."
  REMEMBER BAG SPOT (item_menu.c AshenRestoreBagSpot): the item last picked (VAR_ASHEN_BAG_LAST 0x4053, was
  VAR_LAVARIDGE_TOWN_STATE) puts the first bag of a session (field or battle) on its pocket and row. DAILY CHECKLIST
  (start_menu.c ShowAshenDailyWindow, rows 9-12 between the field notes and the objective): CODE / DIG / SEED (once the
  greenhouse is restored) / RAFFLE / JOB / WEIGH / BOUT / BUGS by story, dark = to do, light grey = done today. The save
  path now removes the start-menu boxes too (SaveConfirmSaveCallback; the save info box only covered part of them).
  QUEST MARKERS (src/ashen_quest_marks.c, tag 0x1186, NOT a decor tag, spawned while <= 58 sprites): a parchment "!" bobs
  over Brigid, Ines (prints + safari), Pim, Odile, Mere, Ivo, Harte, Tamsin, Tomas when a find is unpaid or a finished
  round's prize is waiting, and over Odalys when a caught line is unreported (AshenReturnHasUnpaid). REPEL CENSER
  (ITEM_REPEL_CENSER 898, key item, ItemUseOutOfBattle_RepelCenser): VAR_ASHEN_TOGGLES bit 1 stops OWE spawns
  (wild_encounter_ow.c) and scatters the ones about; fishing / Rock Smash / DexNav / scripted battles still work; the
  LANDLADY gives it from story 4 on the next talk. "DAD's advice..." (gText_DadsAdvice) reworded.
  hl.c now calls core->deinit at the end so in-game saves reach the .sav file (only the `save` mailbox did before).
- Done: ROUND 24 (QoL). PARTY INFO LINE (party_menu.c AshenPrintPartyInfoLine): in the field party menu's choose-a-POKeMON
  box the POKeMON under the cursor shows its ability (GetMonAbility, so MON TOOLS overrides count) and held item ("No item"
  dimmed); CANCEL / eggs show the normal prompt. NEW TAGS (item_menu.c): AddBagItem (item.c) calls AshenMarkItemNew; the 16
  newest items carry an ember "NEW" pill after their name until the bag is opened again after their pocket was shown
  (session-only, IWRAM statics; COLORID_ASHEN_NEW = bag palette 1 entries 10 on 5). BASE VIEW (pokemon_summary_screen.c):
  the skills page's A cycle is STATS -> IVs -> EVs -> BASE; BASE lays a window over bg0 tiles 10-29 rows 6-12 (baseBlock 830,
  palette 7 entries 9-12 = bar colours red/amber/green/teal at <60/<90/<120/120+, bars scaled to 180) with the six base
  stats and the total; AshenHideBaseOverlay puts the label/value windows back on any other view, page or POKeMON change.
  MINER'S LINE (ITEM_MINERS_LINE 899, key item, ItemUseOutOfBattle_EscapeRope, never used up: ItemUseOnFieldCB_EscapeRope skips
  it; I_KEY_ESCAPE_ROPE is GEN_7 since round 27, so a plain Escape Rope is a ¥1000 consumable again): BRAM gives it
  after the Sledgehammer/Haul Gloves (TheKiln_Gym_EventScript_GiveTools; saves past badge 4, postgame included, get it on the
  next talk). allow_escaping is now TRUE on the Furnace Tunnels, Catacombs B1F/B2F, Purification Tower 1F-3F, Spire 1F-5F,
  Meridian 1F-4F and the Cooling Stack (its sign warp does `setescapewarp MAP_GLASSFIELDS, 5, 55` first: scripted warps
  don't set the escape warp). RAFT SPEED: surfing uses PlayerWalkFaster (bike speed, 2x the old surf), field_player_avatar.c.
- Done: ROUND 25. TUTOR MEMORY: a script's POKeMON choice opens on the last one picked (session only). chooseboxmon's
  storage chooser (pokemon_storage_system.c sAshenPickArea/Pos/Box, set at MENU_SELECT): a party pick reopens with the party
  panel out and the cursor on that slot (InitStartingPosData / InitCursor, OPTION_SELECT_MON only), a box pick on that box
  and position; party_menu.c sAshenChooseSlot does the same for ChoosePartyMon, ChooseMonForMoveRelearner and
  ChooseMonForMoveTutor (keepCursorPos TRUE). QUICK CLINIC: at TEXT SPEED INSTANT EventScript_PkmnCenterNurse_TakeAndHealPkmn
  skips the machine and jingle (special AshenIsTextInstant, ashen_field_embers.c; SE_USE_ITEM + heal), about half the time.
  GROTTOS 7-9 (gen_grottos.py): OLD RAIL BRIDGE 4,34 FOMANTIS 18 + Leaf Stone (layout A), GLASSFIELDS 7,45 (the rock's
  foot) GLIMMET 32 + Hard Stone (B), OLD HIGHWAY 36,3 VAROOM 36 + Metal Coat (A); EXTRA_TREES lets a route use its own
  solid pieces for the gap. Same bits in VAR_ASHEN_GROTTOS3 (0x4060, aliases vanilla VAR_ROUTE101_STATE, which only Route
  101's own scripts touch), addressed as bit + 32; AshenGrottoFoundMask is 9 bits; fireflies in all nine. LEDGER "of 9";
  DEEP ROOTS = the first six (mask & 0x3F), new medal UNDERGROWTH = all nine (66 medals). MINER'S LINE icon
  (gen_item_icons.py miners_line: rope coil + steel ring + rusted tag).
- Done: ROUND 26 (QoL). SELL ALL (src/shop.c Task_AshenSellAll): the mart menu is BUY / SELL / SELL ALL / QUIT; SELL ALL
  totals the valuables in the bag (sAshenValuables: nuggets, pearls, Stardust / Star Piece / Comet Shard, mushrooms, Rare
  Bone, Pretty Feather, the relics, bamboo shoots; never Bottle Caps, evolution items or berries) at the normal sell price,
  asks "N valuables ... for ¥X?" with the money box, sells on YES (capped at MAX_MONEY) and waits for a button; none = "nothing
  I'd buy as is". The shop menu comes back a frame after that button (the press leaked into BUY otherwise).
  ICONS (gen_item_icons.py): REPEL CENSER (brass censer, ember vents, smoke) and PRESS CAMERA (dark body, leather grip, lens).
- Done: ROUND 27. BUY THE MOST YOU CAN AFFORD (shop.c Task_BuyHowManyDialogueHandleInput): R in the "how many" box jumps to
  money / price (also capped by what the bag can still hold of that item, CheckBagHasSpace), R again back to 1; the clerk's
  line says "(R: all you can afford)" (gen_shop_lines.py). EGG STEPS: AshenStepsToHatch (daycare.c: egg cycles x cycle
  length minus the daycare step counter, incubators counted) shows in the egg's summary memo ("About 2670 steps to hatch.",
  rounded up to 10) and in the field party menu's info line ("EGG: about ... steps to go"); egg memos name the farmhouse
  nursery. AUTOSAVE (src/ashen_autosave.c, hooks AshenAutosaveOnMapLoad in both overworld.c load paths and
  AshenAutosaveUpdate in OverworldBasic): arriving in one of the nine towns (outdoor TOWN/CITY map of our group, map section
  different from the last outdoor map's; not the first map after power-on) saves once the player has stood still 20 frames
  with no script/menu/fade; the same town again only after 5 play minutes. Badge sprite top right (tag 0x1187, 64x32, two
  frames "SAVING..." / "SAVED" from gen_autosave_badge.py); the save itself is TrySavingData(SAVE_NORMAL) with the player
  locked, and holds the game like START > SAVE (about 150 frames in mGBA). OPTION > AUTOSAVE ON/OFF (12 rows now;
  SaveBlock2 ashenAutosaveOff = the old padding1 bit). Story >= 3 only, never with gDifferentSaveFile. ESCAPE ROPE: see
  MINER'S LINE. LEFTOVERS: dedupe_tiles.py on gTileset_Lilycove / Glassfields / Brineworks / Rustline (layouts render
  pixel-identical by day), the Spire's plaza houses, tower top and lobby windows lit too (17 window metatiles, 75 cells;
  gen_window_lights.py --only), check_maps reads OK (ON_SCENERY lists the cable cars and Vesper's dais; Samantha's sight 1).
  Harness: hl `pc` prints pc / lr / cpsr (hangs); hl key "R" is the d-pad RIGHT, the R shoulder is "RR" (L = "LL").
- Done: ROUND 28 (playtest fix). GARDENSHADE's north cliff (rows 0-1, x 0-10) was a patchwork of rock tops, pale rock floor
  and face edges that read as a block pasted into the forest: x 0-1 are trees now, x 2-10 one dark face (0a9 over 091)
  round the boarded tunnel at 8,1 (gen_art_fixes.py tail; Gardenshade_OnLoad still opens the tunnel from story 39).
- Done: ROUND 29 (playtest fix). PORCH / LAMP GLOW drew over the player and people (a semi-transparent sprite in front of
  another sprite replaces its pixels, so a head under a lit door vanished into the glow): LIGHT_TYPE_BALL is now OAM
  priority 2, subpriority 0xFF (behind every object; SpawnLightSprite, event_object_movement.c).
- Done: ROUND 30 (tests of the new male player + Mom/Dad story, Dec 2026). Headless: walk, run, Mach + Acro Bike, surf
  with a POKeMON's SURF (field-move pose), diving, fishing, battle back picture, trainer card front picture, the Field
  Journal's THE NIGHT SHIFT chapter and the Core flashback all draw the new art. FIXES: the flashback used FRLG-only
  WORKER_F / WORKER_M (crash in Emerald): own OBJ_EVENT_GFX_ASHEN_MOM / _DAD (FRLG worker frames copied as ashen_mom/dad.png,
  palette ashen_worker.pal = npc_white, tag OBJ_EVENT_PAL_TAG_ASHEN_WORKER 0x118A, PALSLOT_NPC_4); you now stand at 9,5
  (Lanternrow_Gym warpsilent, gen_rooms2.py) so Mom on row 2 and the stairs are on screen; Dad's path ends on the stairs
  (17,1, it ran into the wall at 18,1); Mom's line keeps the THEY KNEW clue ("And tell everyone: THEY KNEW."), Dad no
  longer calls her by the family name. FISHING OVER A RAIL (item_use.c CanFish): no walkable cell of Saltgate, Floodgate
  Road or the Brineworks touched water (stone curbs, the pier's railings), so the Old Rod, the Good Rod angler and the
  WEIGH-IN could not be used there; a solid cell in front with fishable water (collision 0, elevation 1) right behind it
  now counts. OLD RAIL BRIDGE (gen_art_fixes.py tail): the south gatehouse roof's back row (18-23,88) was walkable ocean
  water (you could SURF onto the roof): solid; the signal box roof's top corners (4,73 / 8,73) were water: grass. START
  MENU daily checklist: an opaque text background wiped the bottom row of the line above once three rows were in use
  ("DTG", "UFTGH"): transparent now. hl.c: `press B+RIGHT N` (keys joined with +). SB1 registeredItem is at +1174
  (offsetof via arm-none-eabi-gcc -S with the game's flags). Female player sheets: still May's (not started).
  (Player art superseded by ROUND 40.)
- Done: ROUND 31 (Dec 2026): the user didn't like the new male player art in game, so the four player commits (6175579f, 3919d268, 577e7c92, 400a3dfa) are reverted: Brendan's vanilla sheets and pictures with the PLAYER LOOK recolour (gen_player_look.py) are back, tools/ashen/player_sprites/ is gone (in git history). (Superseded by ROUND 40.) Mom/Dad sprites and the story stay. Headless: overworld, running, trainer card, battle back picture.
- Done: ROUND 32 (Dec 2026). QoL: every fishing cast bites (Fishing_CheckForBite, fishing.c) and the reel-in window is twice as
  long; walking into a dead sapling with the MACHETE or a slag lump with the SLEDGEHAMMER in the bag clears it at once
  (AshenTryAutoFieldTool in CheckForPlayerAvatarCollision, field_player_avatar.c -> EventScript_AshenAutoCut / AutoSmash,
  matched by the object's script pointer); the A-press tool paths have no prompt any more; boulders push on contact while
  the HAUL GLOVES are in the bag (TryPushBoulder). BOX LINK (ITEM_BOX_LINK 900, key item, ItemUseOutOfBattle_BoxLink ->
  EventScript_AshenBoxLink in data/scripts/ashen_boxlink.inc = PC storage anywhere): the LANDLADY gives it with the
  Pokedex (older saves on the next talk), and Wren's UNCLE gives it to any save that left Saltgate without it.
  TOWN HALLS (`gen_halls.py`, re-runnable, run AFTER every generator that places people in a town): the towns were
  crowded, so a shut door in each opens on a gathering room (gen_houses.Room, own layout) and the quieter side-quest
  people move inside (object moved from the town's map.json to the hall's, same local id): SaltgateDocks_Hall DOCKERS'
  HALL (door 12,19), Brineworks_Hall THE PUMP SHED (25,27), OldQuarter_Hall THE VIGIL HOUSE (23,21), Gardenshade_Hall
  GROWERS' HALL (4,17), HalcyonSpire_Hall STAFF CANTEEN (37,23), Skyway_Hall PYLON 9 LODGE (29,4, tree-house: its door is
  stepped onto, collision 0). The doors were gen_boards' boarded copies: the real door metatile goes back (found by
  matching the boarded copy's bottom layer), the door-line sign and its gen_door_lines DOORS entry go. Hall objects that
  no hall entry lists (THE NIGHT CREW's) are kept. People are placed on plain floor only (FLOOR), never on chairs, rugs
  or the bottom row, with every floor cell still reachable. Quest markers follow movers (quest_marks()).
  DISTRICTS (`gen_districts.py`, after gen_halls.py; then gen_seam_tiles / gen_border_subst / gen_edge_extend /
  gen_chimneys): RUSTLINE EAST YARD (Rustline_EastYard 30x22, Rustline's right edge offset 0; Rustline x 38-39 rows 3-16
  cleared, the tracks on rows 9/13 run on; the RAILMEN'S HALL car door 10,13 -> Rustline_Hall; the kid and old woman
  stand out here), LANTERNROW LOWER TOWN (Lanternrow_LowerTown 40x16, bottom edge offset 0; road x 22-23 through one
  whole south shrub to a lane rows 6-7; THE LAST LANTERN cafe door 9,5 -> Lanternrow_Hall, MARGO inside; the gentleman
  outside), THE KILN's BATHHOUSE (the furnace house copied to 9-12,3-6, door 10,6 -> TheKiln_Hall). Both districts are
  in GetAshenTint with their town. gen_art_fixes.py's old forest at Rustline's east edge must not be re-applied after it.
  THE NIGHT CREW, side quest (`gen_crew.py`, after gen_halls/gen_districts, then gen_journal.py): FOREMAN BECK
  (Rustline_Hall, from story 6) kept the real night-crew roster; six crewmates in the halls (PERCY Saltgate, DOT Kiln,
  SAMSON Lanternrow, LUZ Brineworks, OLLIE Old Quarter, RENATA Skyway) each remember your dad and sign; BECK pays per
  signature and with all six writes your dad in and gives GURDURR lv 30. VAR_ASHEN_CREW 0x4063 (aliases vanilla
  VAR_ROUTE104_STATE): signed 0-5, paid 8-13, done 14, started 15, through AshenBitTest/Set/Count. LEDGER case 24.
  Generated .string text: gen_halls.text_block wraps at 33 and turns straight double quotes into the game's “ ” (the
  charmap has no plain double quote). Headless: QoL (cut, smash, boulder, BOX LINK, six casts all bitten), every hall
  door in and out, both district crossings and halls, the Kiln bathhouse, the whole night-crew round (var 0xff3f).
  REGRESSION (ROM f0387097's text twin 77c614aa, scripts /home/claude/play/x5, run.sh + pg.py burn|seal + pg2.py): NEW GAME to
  the Requiem at 3x (every chapter, the League, Hall of Fame, credits, epilogue), then both endings: every postgame boss,
  every legendary's battle starts, the Breakwater, the Last Edition. No game bug. Harness lesson: arriving in a town
  autosaves and locks the player ~150 frames (free=0): wait ~300 frames before a walk after a town warp.
- Done: ROUND 33 (Dec 2026). QoL: FORGET in the field party menu (MENU_FORGET after RELEARN, only with 2+ moves: summary
  SELECT_MOVE mode -> CB2_AshenForgetMoveDone -> MoveDeleterForgetMove, back to the party menu; backing out forgets nothing);
  OPTION > NICKNAMES ASK/SKIP (13 rows; SaveBlock2 ashenNicknameSkip = an old padding2 bit; battle script
  ashenjumpifskipnickname -> BattleScript_AshenSkipNickname, which resets gBattleCommunication before givecaughtmon, or the
  give state machine starts mid-way and prints a bogus box message); the RAFT and GRAPPLE WINCH need no YES/NO (hl_drive.raft
  no longer answers). THE NIGHT SCHOOL (`gen_school.py`): TEACHER ADAEZE in THE PUMP SHED (Brineworks_Hall 8,3, at the
  blackboard), six lessons of three dynmultichoice questions (types, status, weather/terrain, ash items, speed/rooms, the
  chart), lesson k from story 21/23/26/30/34/36, a wrong answer explains and the lesson can be sat again; pays Rare Candy x2,
  PP Up x2, Ability Capsule, Rare Candy x3, Bottle Cap, Gold Bottle Cap; all six = PORYGON lv 30 + UP-GRADE.
  VAR_ASHEN_SCHOOL 0x4090 (aliases VAR_BRINEY_HOUSE_STATE): passed 0-5, graduated 14, met 15. LEDGER case 25; MEDALS 68
  (NIGHT CREW, GRADUATE). HALL POLISH (`gen_hall_styles.py`): every hall but the Skyway lodge has its own art (Kit class;
  build_hall takes h['kit']): DOCKERS' HALL shipyard, PUMP SHED Rustboro school, VIGIL HOUSE Mt Pyre stones + candle objects,
  GROWERS' HALL flower shop, STAFF CANTEEN Spire/Devon tables, RAILMEN'S HALL SS Tidal dining carriage, THE LAST LANTERN
  Seashore House cafe (MARGO fixed 8,2), BATHHOUSE Aqua Hideout quench pool. The notice sign goes on the nearest solid wall
  cell with a free cell below it. Run order: gen_hall_styles -> gen_crew -> gen_school -> gen_journal (natives on a blocked
  cell are dropped and re-placed by their generator; gen_crew.free_spot reads each kit's floor). Headless: FORGET, NICKNAMES
  SKIP vs ASK, raft boarding with one press, the whole school round (wrong answer, locked lesson at story 23, graduation),
  check_maps / check_reach on all halls clean. Regression rerun paused by the user (x6 copy in the scratch play folder).
- Done: ROUND 34 (Dec 2026, playtest: side-quest lines cut off mid sentence). gen_letters.py's wrapper (used by the Last Post,
  the Strays, the band, the clocks, the market people and other side quests) ended line 3 of a box with \n instead of \l,
  so after the scroll the third line printed below the window and was never seen. Fixed in the wrapper (\n only after a
  box's first line, \l after every other) and in place in 37 files (260 breaks) by `tools/ashen/check_text.py --fix-thirds`.
  check_text.py reads every labelled .string block of our maps, data/scripts and data/text the way the field message box
  shows it (27 tiles = 216 px, two lines, FONT_NORMAL; {PLAYER} / {STR_VAR_n} counted as 7 wide capitals) and reports WIDE
  (line cut off at the edge), THIRD (a hidden third line), NOEND (no '$') and EMPTY boxes; `--all` adds vanilla maps
  (only unreachable vanilla findings remain). RUN IT AFTER ANY TEXT GENERATOR. Headless: Brigid's intro reads in full.
- Done: ROUND 35 (Dec 2026). QoL: EVOLVE in the field party menu (MENU_EVOLVE after FORGET; AshenEvolveTarget: a due
  level / friendship evolution (EVO_MODE_NORMAL), or exactly ONE item in the ITEMS pocket whose field func is
  ItemUseOutOfBattle_EvolutionStone and that evolves it (stones, trade items, LINKING CORD; two or more candidates, as with
  EEVEE, means no EVOLVE: use the bag). An item asks "Use the X on Y?" then runs ItemUseCB_EvolutionStone; both paths come
  back to the party menu (gCB2_AfterEvolution = CB2_ReturnToPartyMenuFromSummaryScreen). LEVEL CAP in the start menu's field
  notes ("BADGES 6/10  CAP 50  02:04"; NO CAP once Champion); the box is 15 tiles wide now (objective / daily baseBlocks
  moved). HALL SIGNS (`gen_hall_signs.py`, re-runnable, after gen_halls / gen_districts): a sign post (General 0x003) beside
  every hall door, on the nearest cell that blocks no path with standing people counted (originals in
  tools/ashen/hall_signs.json, saved after each placement), reading "<HALL> - DOOR OPEN." + who's inside. The OLD QUARTER BOY
  moved from 26,22 to 31,22 (gen_oldquarter POS): he stood on the road's junction with the strip to the Vigil House.
  THE LOST RECIPES (`gen_recipes.py`, then gen_cafe.py and gen_journal.py): six recipe cards in satchels (LOCALID_RECIPE_<MAP>,
  FLAG_TEMP_15) on Withered Walk 50,10, Glassfields 23,61, Old Highway 85,15, Floodgate Road 69,10, Hollow Wood 9,16, Pylon Walk
  46,5; MARGO (EventScript_AshenCafe calls EventScript_AshenRecipesCheck first) pays Rare Candy / Big Mushroom / PP Up / Rare
  Candy x2 / Big Mushroom / Ability Capsule per card, and at 2 / 4 / 6 cards adds CINDER TEA (prize money x1.5, 500 steps,
  ¥1000), SALT PIE (battle EVs x2, 500, ¥1500), HEARTH BREAD (overworld wild POKeMON have their hidden ability 1 in 4, 400,
  ¥2000) to her board (meal types 5-7 in ashen_meals.c; hooks in battle_script_commands.c money, MonGainEVs, wild_encounter_ow.c);
  all six = MUNCHLAX lv 25 holding LEFTOVERS. VAR_ASHEN_RECIPES 0x408F (aliases VAR_DEVON_CORP_3F_STATE): paid 0-5, found
  8-13, done 14, started 15. LEDGER case 26. gen_cafe.py no longer re-places MARGO in Lanternrow (she lives in the cafe).
  Headless: EVOLVE by level (Charmander 40) and by Thunder Stone (Pikachu, YES/NO, back to the party menu), the whole recipe
  round (var 0xff3f, menu shows the three new dishes, CINDER TEA bought = meal type 5), field notes cap, a hall sign read.
- Done: ROUND 36 (Dec 2026; MOVED to the BATTLE FILE page, see BATTLE GIMMICKS). COVERAGE CALCULATOR (like the IronMON tracker's; pokemon_summary_screen.c AshenShowCoverage /
  AshenCoverageCompute / AshenDrawCoverageList): SELECT on the battle moves page (hint "SELECT COVERAGE" on the DESCRIPTION
  bar = sPageMovesTemplate[PSS_DATA_WINDOW_MOVE_ASHEN_HINT], 11x2 at 18,13, baseBlock 700) lays a 20x9 window (10,4,
  baseBlock 823, palette 7 like the BASE view) over the move list: for every POKeMON (FULLY EVOLVED by default, A = EVERY
  POKeMON) the best matchup any damaging move gets, counted in 4x / 2x / 1x / 0.5x / 0.25x / 0x with bars and percents;
  DESCRIPTION lists the picked bucket (L / R) strongest base stat total first, "+N more", regional forms marked A./G./H./P.
  It opens on the worst non-empty bucket. Types only: the move's shown type (SummaryScreen_GetDynamicMoveType), two-typed
  moves, EFFECT_SUPER_EFFECTIVE_ON_ARG, Scrappy / Mind's Eye; fixed-damage moves = 1x unless immune; foes' abilities are
  not counted. One entry per POKeMON: base forms + regional forms (no Megas, Gigantamax, Totems, Tera, cosmetic/battle
  forms). Up/Down recomputes for the next POKeMON (AshenPrintMovesOverview re-shows it), Left/Right/START drop it, SELECT
  or B closes. Works from the battle party menu. bg0 tiles 697-799 and 823-1022 were the free ones on this screen
  (700-721 hint, 823-1002 coverage); the per-species buckets are an Alloc(NUM_SPECIES) freed in FreeSummaryScreen.
- Done: ROUND 37 (Dec 2026). COVERAGE EXTRAS: A cycles four views (ashenCovMode bit 0 = EVERY POKeMON, bit 1 = TEAM = every
  damaging move of the whole party, each with its own user's dynamic type / Scrappy); START toggles foe ABILITIES (ashenCovAbil;
  the MOVES bar's RELEARN prompt window reads START ABILITY ON/OFF while COVERAGE is open, UpdateRelearnPrompt puts RELEARN
  back on drop): each species gets its worst ability for you (Levitate / Earth Eater, Flash Fire / Well-Baked Body, Water
  Absorb / Storm Drain / Dry Skin, Volt Absorb / Lightning Rod / Motor Drive, Sap Sipper, Wonder Guard, Thick Fat, Heatproof /
  Water Bubble, Purifying Salt halve); a Mold Breaker / Teravolt / Turboblaze user ignores them. Compute = a per-move table
  against the 19 defending types (struct AshenCovWork, Alloc'd per compute), then two lookups per species. A mode change that
  empties the picked bucket re-picks the worst non-empty one. BASE VIEW FIX: it showed SPEED's value under SP.ATK (base[]
  was filled by STAT_ index, whose order has SPEED fourth); the header now reads "BASE  EV +3 SPA ... TOTAL 680" (EV yield).
- Done: ROUND 38 (Dec 2026, QoL). DAMAGE PREVIEW (battle_controller_player.c AshenDamagePreviewText + src/ashen_dmg_preview.c
  AshenEstimateDamage): the FIGHT menu's type box shows a damaging move's lowest-highest roll against the foe across (doubles:
  the first foe still standing) as % of its max HP ("Dragon 34-41%", FONT_SMALL_NARROWER from x 33), green when the top roll
  KOs from current HP, green "KO!" when every roll does, grey "--" for no damage; status moves keep "PW--". It runs
  AI_CalcDamage with gAiLogicData's ability / hold-effect slots temporarily filled with the REAL values of every battler
  (the AI's own view hides unrevealed player abilities), no crit, then puts them back. Off in link / recorded battles and
  while a gimmick (Tera / Dynamax / Z) is active or picked. OPTION > DAMAGE ON/OFF (14 rows; SaveBlock2 ashenDmgPreviewOff =
  the last padding2 bit, so SaveBlock2's bitfield word is full now) brings back the power preview. BOX SORT
  (pokemon_storage_system.c Task_AshenSortBox): A on the box title -> JUMP / SORT / WALLPAPER / NAME; SORT by DEX NO. (then
  level), LEVEL (highest first), TYPE (first type, then dex), NAME (nickname A-Z); eggs after the POKeMON, empty slots last,
  equal keys keep their order (insertion sort over a heap copy of the box), icons rebuilt in place. Headless: Garchomp lv60 vs
  Snorlax (17-21 / 19-24 / 34-41 / 34-41%), vs Pikachu (KO! green), Mewtwo vs Tyranitar (Psystrike / Future Sight grey --,
  Mist / Recover PW--), OPTION row, a box sorted by LEVEL (70 61 45 40 20 8 5).
- Done: ROUND 39 (Dec 2026, art polish: the screens that still wore Emerald's / Imperium's cool colours). STAT EDITOR
  (`gen_stat_editor_theme.py`, from git REV 13d7acc4): background palette remapped by index (charcoal title bar, ember side
  panel, warm-ash table, parchment picture frame), selector arrows ember; text colours untouched. MOVE RELEARNER
  (`gen_relearner_bg.py` -> graphics/ashen_relearner/bg.png = gen_party_bg's charred-ash pattern a shade darker): the
  windows sat on black; move_relearner.c adds BG 2 (char base 2, map base 29, palette 13, priority 3) tiled every 4x4.
  EGG HATCH: the same pattern behind the platform (egg_hatch.c BG 2: char base 0 from tile 200, map base 10, palette 12)
  and the cream platform glows amber. `gen_screen_polish.py` (palettes from git REV fdb68c19, PNG entries in place):
  BERRY TAG mint tag + blue stripes -> parchment on the bag's ember stripes (check_berry.pal 0/3/4, berry_tag_screen.pal
  0/1 parchment), trade gba_pal2.pal entries 41-46 (the hatch platform), SUMMARY box fills (tiles.png palettes 0/2/3/5
  entry 5) and the header's lilac strip (4,8) -> parchment, markings.pal lilac -> warm ash. BAG: a NEW item whose name
  leaves no room for the pill ("No10 Sitrus Berry") gets an ember underline instead (the pill was drawn over the name).
  Checked: the female player (overworld, battle back, trainer card) already wears the PLAYER LOOK colours; mail screens
  stay vanilla (no mail can be had). hl `script 3` = EventScript_AshenHarnessHatchEgg (data/scripts/ashen_harness.inc:
  gives a Togepi egg and hatches it at once).
- Done: ROUND 40 (Dec 2026, commit 33091d72): ORIGINAL PROTAGONISTS. He = the storm trainer (spiky brown hair, orange
  goggles on the forehead, grey scarf, charcoal coat with orange trim, mustard shirt, lantern + satchel), she = the ember
  girl (dark brown high ponytail with a grey tie, orange tank top, charcoal shorts, brown boots + pouch). Map sprites are
  hand-built on the Ace Trainer M/F frames, at most 20 px tall: walking, running, Mach + Acro Bike, surfing, fishing, field
  move, watering, decorating, underwater. Battle front pictures + waist-up back pictures with the four-frame throw (Retro
  Diffusion drafts + hand edits); palettes in graphics/object_events/palettes/{brendan,may}*.pal and the trainer palettes.
  File names and constants are still BRENDAN / MAY. GO-GOGGLES alternate look: see `gen_alt_look.py` under Helper tools.
  VS STRIP: the boy's picture is flipped so he faces the foe. This replaces PLAYER LOOK and ROUNDS 30 / 31's player art.
  Headless: walk, run, map sprite, trainer card, back picture + throw, GO-GOGGLES from the bag as both, the landlady's
  hand-out. Not checked in play: fishing frames, her bike frames, both surf sets, the alternate look on bike / raft / rod,
  the SELECT-registered GO-GOGGLES, a late-game save.
- Done: ROUND 41 (Dec 2026, commit 93e54f65). CINEMATIC RIDERS (`tools/ashen/gen_cine_riders.py [--preview out.png]`,
  re-runnable from git REV e6b373d3's stock sheets): the intro's and credits' bike riders are the two protagonists
  (graphics/intro/scene_2/brendan.png / may.png 4 pedalling frames, *_credits.png + 3 look-back frames), one shared
  16-colour palette (also written to scene_2/player.pal, which the intro loads for both; indices 1-6, 8, 9, 15 must stay
  bike-compatible because bicycle.png's wheels draw with the rider's palette; 13 = lamp light). A LANTERN hangs on the
  handlebars with a dithered glow (index 13 on transparent pixels, bigger on even frames so it flickers). Default look
  only (no GO-GOGGLES variant). TOWN MAP HEADS: graphics/pokenav/region_map/{brendan,may}_icon.png redrawn by the same
  script. CREDITS SLIDES (credits.c): no yellow / red / blue square behind the pictures (ASHEN_CREDITS_MON_BG FALSE); the
  list opens with the party in order (eggs skipped), then POKeMON from the PC boxes at random, each once before any
  repeats (pool refilled when empty; an empty PC loops the team); real forms / shininess are read from the party or box.
  Slide ids: ASHEN_SLIDE_PARTY 0x8000 | slot, ASHEN_SLIDE_BOX 0x4000 | (box * IN_BOX_COUNT + pos), else a dex number.
  The 71st slide = the starter's line if on the team, else the lead (not seen to appear before THE END). Headless: both
  intros (poke sIntroCharacterGender; the emulator always rolls the girl), boy-save credits (look-back about frames
  4518-4734 after the start, she joins, night town), both Town Map heads, a full team + 9 PC POKeMON, a 3-mon team with an
  empty PC, and the girl-save credits (boy test save with playerGender poked to 1 before `credits`: she leads, looks back
  at the same frames, he rides in, night town, slides). Not checked: a shiny or alternate form in the slides.
- Done: ROUND 42 (Dec 2026). PLAYER ART CHECK (round 40's open items, headless on the story-39 save, both genders, both
  looks): fishing frames, Mach + Acro Bike (incl. wheelie), raft surfing, walking / running, GO-GOGGLES from SELECT all draw
  right. FIX: bike tire tracks in the burn zone were the vanilla sand-coloured bars on ash ground: FldEff_BikeTireTracks now
  goes through AshenAshPrints (soot grey, like the footprints). QoL: TM CASE dots (item_menu.c AshenDrawTMLearnerDots): one
  3x3 dot per party POKeMON after each TM's name, party order: ember = can learn, ink = knows it, faint = can't / egg (a
  NEW pill there is limited to x 94). L in the field party menu starts SWITCH on the POKeMON under the cursor
  (ASHEN_QUICK_SWITCH, not in L=A mode; R = quick heal, SELECT = move item as before). NOT CAUGHT YET (ashen_field_embers.c
  AshenUncaughtMarkUpdate, tag 0x1188, not a decor tag but spawns only while AshenDecorHasRoom): an overworld wild POKeMON
  (IsOverworldWildEncounter) whose species isn't caught carries a small cinder-ball mark over its head (bobs 1 px), up to 8,
  once the POKeDEX is owned. THE FLARE RUN, daily time trial (`gen_beacon.py`, re-runnable; writes src/ashen_beacon.c): VESNA
  (Old Highway 5,9, from story 16) lit road flares down the highway the night of 03:12; light her five ROAD FLARES
  (LOCALID_FLARE_1-5 at 20,10 / 39,5 / 63,9 / 76,9 / 95,14 = OBJ_EVENT_GFX_VAR_1-5, unlit / lit candle, AshenBeaconSetGfx on
  transition) in any order and come back. The clock = game frames (AshenBeaconTick in OverworldBasic, per pass, so GAME SPEED
  is fair; battles stop it); leaving the map calls the run off. Pars from the shortest tour (220 tiles): GOLD 1340 (1650 since round 43) frames
  (bike; 1650 since round 43), SILVER 2280 (running), BRONZE 4160 (walking); first BRONZE Rare Candy x2, SILVER Quick Claw + Ability Capsule,
  GOLD Choice Scarf (a faster tier pays the unpaid slower ones), then a Rare Candy once a day within BRONZE
  (FLAG_DAILY_ASHEN_RUN 0x933, the start menu's daily list shows RUN). VAR_ASHEN_RUN / _TIME / _BEST alias the vanilla-only
  VAR_PETALBURG_CITY_STATE / _SLATEPORT_ / _RUSTBORO_ (0x4057 / 0x4058 / 0x405A). Headless: intro, start, all five lit,
  finish (2:16.0 by the harness's slow walk = no tier, best kept), called off after a warp out, RUN in the daily list.
- Done: ROUND 43 (Dec 2026). THE ASHFALL: the night the CORE went up has a name (see Conventions; gen_ashfall_names.py,
  ~60 script messages + 32 dex entries + the FIELD JOURNAL description; check_text.rewrap keeps {COLOR ...} codes whole).
  QoL: OPTION > FOLLOWER ON/OFF (15 rows; the task's data[] is full, so a static holds it; it writes FLAG_FOLLOWERS_OFF =
  B_FLAG_FOLLOWERS_DISABLED, which no script uses; the follower leaves on return and comes back on the next step).
  TRAINERS STILL STANDING (ashen_field_embers.c AshenTrainerPipUpdate, tag 0x1189, every 32 frames, up to 8): a sight
  trainer (TRAINER_TYPE_NORMAL / SEE_ALL_DIRECTIONS, not buried, not a neighbour map's) whose trainerbattle (found by the
  same script dry-run trainer_see.c uses) still has its flag clear carries an ember pip over the head.
  FLARE RUN GOLD = 1650 frames (27.5 s; gen_beacon PAR gold (6, 330)): a headless Mach Bike run of the 220-tile tour has
  38 turns and each turn costs the bike its speed (perfect line ~1320, careful ~1650, running ~1850, the harness's own
  run 36.5-37.2 s = SILVER); the reward chain (SILVER pays the unpaid BRONZE first) checked on screen. The Mach Bike
  coasts ~3 tiles after release; top speed ~2.7 frames a tile. gen_beacon no longer touches vars.h on a re-run.
  hl.c `hold KEY N` keeps the key down after N frames (`hold - N` lets go; `press` releases for a frame, which stops a
  bike); hl_drive.pos() reads negative coords and names an off-table map CREDITS (the save block holds junk mid-credits).
  REGRESSION (cur134/135, scripts /home/claude/play/x8 = x7 pointed at the new ROM): NEW GAME to the Requiem at 3x, both
  endings' postgames, every log line the same as x7's; ch11 (League -> credits -> epilogue) failed once on a pos read
  during the credits (harness), passed on the rerun. Harness lessons: ch12 saves are at GAME SPEED 3x (setvar 0x40F9 0
  for timing tests); warps can land the player on a wreck cell (no bike there); `talk` can leave the FIFO one reply behind.
- Done: ROUND 44 (Dec 2026, playtest fixes). HOLLOW ROAD shores (`tools/ashen/fix_hollow_water.py`, re-runnable, then
  gen_edge_extend): gen_hollowroad's autotiler mixed Route 104 coast and Route 102 pond pieces, so the sea by the boarded
  house and the dead lake had wrong corners. The sea (x 0-6 from row 46, x 7 from row 56) is redrawn from Route 104's coast
  set (water 123/12c/145/12b/170, cliff 079/088/090/089), the lake (x 26-36 rows 8-20 + x 28-34 rows 6-7) from Petalburg's
  pond set (0b0-0b2, 0b8/0ba, 0c0/0c2, 0a1, grass lip 002). PURIFICATION TOWER 3F: MAELIS stepped along row 2 onto the
  console at x 10-11; she now steps down off the stairs and walks row 3 to 10,3 (gen_purification.py too). DOUBLES FIGHT
  MENU: the left name windows are 16 tiles wide (Z-move names) and their tiles share graphics with the right-hand windows;
  recolouring the names for a target (AshenColorMoveNames) reprinted them without the cursor redraw, so bits of the right
  names showed at tile x 10 and the cursor vanished; that column is saved and put back. NIGHT FADES: FadeSelectedPals'
  fade to black copies the shown (time-blended) colours over gPlttBufferUnfaded, so a scripted fadescreen out and back on
  the same map blended the night a second time (map half as bright until the next door; vanilla expansion bug). The real
  unfaded palettes are kept (sAshenUnfadedKeep, field_weather.c) and put back on the fade in for every palette that still
  holds the copied colours (per-palette hash), so palettes loaded while black stay as loaded. Headless: Willa's fade at
  20:00 (brightness 72 -> 68, was 72 -> 42), Corin's double battle (target choice keeps the cursor, no marks), Maelis.
- Done: COVENANT ROBES (Dec 2026, playtest request): the grey robes finally wear grey robes. Two original 16x32 sheets (graphics/object_events/pics/people/ashen_robe.png = hood up, dark face with ember mask eyes, cord belt; ashen_robe_rank.png = the same with an ember stole; palette ashen_robe.pal, tag OBJ_EVENT_PAL_TAG_ASHEN_ROBE 0x118B). OBJ_EVENT_GFX_ASHEN_ROBE / _ROBE_RANK are ALIASES of the FireRed-only ids OBJ_EVENT_GFX_RED_VS_SEEKER / _BIKE (event_objects.h; the pointer table fills them under `#if !IS_FRLG`): a new id at the end would move OBJ_EVENT_GFX_VARS and the VAR graphics in saves. `tools/ashen/gen_covenant_robes.py` (re-runnable; RE-RUN IT AFTER any generator that rewrites one of its maps) dresses 49 Covenant people on 20 maps (story: ferry, Lanternrow, Purification Tower, Hollow Wood, Old Quarter + mart, Catacombs, the Core; postgame Burn casts); ranks (stole) = the Lanternrow HERALD, the Reach elder, SISTER KINDLE, KEEPER EMBRY, HIGH KINDLER VARN, the Residence herald, LAMPLIGHTER ODO, CANTOR SELWYN, STOKER MAGDA. MAELIS keeps her own sprite. Headless: Lanternrow, Old Quarter, Catacombs, Old Cinderhall (Embry), the Core. ROUND 2 (playtest: the first sheet read as a rounded column): `tools/ashen/robe_art/robe2.py` draws a person's shape (hooded head with the face showing, neck pinch, shoulders and sleeves off the body, cord belt, flared hem; walking = the hem swings); the ranked robe is charcoal with ember trim at the collar, belt and hem. BATTLE PICTURES `tools/ashen/robe_art/robe_pics.py` (drawn from shapes, original; 64x64): ashen_cov_acolyte, _acolyte_f (fringe, narrower), _kindler (charcoal, ember trim + stole); gen_covenant_robes.py registers TRAINER_PIC_ASHEN_COV_* and points the robed trainers at them by party entry (women _F, men plain, ranks kindler = MAGDA; bosses with their own portrait keep it): 28 trainers. Re-run it after trainer generators and gen_npc_portraits.py. ROUND 3 (playtest: the faces were unacceptable): the map sprites' three heads (pointed hood, face in black shadow, two ember eyes) come pixel for pixel from a Retro Diffusion rd_animation__small_sprites draft (32x32 walk sheet, $0.07; tools/ashen/robe_art/rd_hood_draft.png), bodies unchanged. Retro Diffusion's output host is blocked from the workspace AND from the PC's shell; with the owner's approval the image is opened in the built-in browser and read back as a data URL (canvas.toDataURL in javascript_tool). ROUND 4 (the owner's own AI-generator drafts, from prompts that asked for real faces): `tools/ashen/robe_art/robe_drafts.py` builds everything from tools/ashen/robe_art/drafts/ (the JPEGs snapped to one pixel per art pixel, grid ~7.06 px): both map sheets (the ranked one derived: charcoal, ember face rim, stole, hem), ashen_robe.pal, and four battle pictures. The owner kept the BOTTOM ROW of the draft grid (acolyte F = ashen_cov_acolyte_f, and the bearded kindler = ashen_cov_kindler, for male ranks) and turned down the top row. ROUND 5: ashen_cov_acolyte (young man, ash cross, ember coal) and ashen_cov_kindler_f (MAGDA: charcoal robe, ember stole and trim, flame in hand) come from his second drafts, drafts/acolyte_m_full.png / kindler_f_full.png (512x512, about twice a 64x64 picture's detail): `full_draft()` cuts them at the knees (top 70%), shrinks them by the most common draft colour per cell (outline colours win from 30%) and outlines them. ROUND 6: the owner asked why the faces no longer matched his drawings (a knee cut made them too small, so round 5 had redrawn them by hand); they are now cut at the WAIST (FULL = draft, fraction 0.5, height 62 / 54) and keep his faces, no redrawing. Seen in battle: Mark (Catacombs B1F) and Magda (Cooling Stack, Burn save x8/pg_burn.sav). MAP SPRITES are now HAND-DRAWN (`tools/ashen/robe_art/robe_walkers.py`, letter grids per frame, called by robe_drafts.py): a person's shape (hood narrower than the shoulders, peaked hood that narrows to a point at the back, sleeves with hands, flared hem, boots), a face in the hood opening; ember on the hood edge round the face, the sleeve cuffs and the hem (one row grey robe, two rows ranked); ranked = charcoal + ember stole and belt. Both sheets share one 15-colour palette (colours() asserts it). His draft walking sheets were dropped (drafts/overworld_snapped.png removed). BRISK (Cooling Stack, class Kindler) wears the ranked robe. robe.py / build.py / robe2.py / robe_pics.py are gone (git history).
- Done: OPTION > NAMES UPPER / Title (Dec 2026, 16 rows; VAR_ASHEN_TOGGLES bit 4, applied the moment it is flipped so the menu redraws in the new case). Done as the text is DRAWN (text.c AshenNameCaseChar, from RenderText's glyph path and GetStringWidth so centred text stays centred), so no saved or script text changes. UPPER: POKeMON names, which the data keeps mixed case ("Bollermit", nicknames that equal a species name), and the word "Pokémon" are drawn in capitals (one-word species names from an EWRAM hash table built on first use, 4 KB; names with a space / dot / symbol stay as written; hyphen and apostrophe names work: HO-OH, FARFETCH'D). Title: every word written all in capitals (people, NPCs, trainer names and classes, places, menus, POKeMON nicknames typed in capitals) gets one capital (WREN -> Wren, POKéMON -> Pokémon, HO-OH -> Ho-Oh); kept: one-letter words, words with a small letter, the acronyms in sAshenKeepCaps (HP, PP, TM, EXP, EV, IV, PC, OK, KO, ATK/DEF/SPA/SPD/SPE, LR, SFX ...; add new ones there). TextPrinter padding[0] = word state, padding[1] = low byte of the last letter's address (a control code or line break starts a new word). The naming screen (AshenInNamingScreen) and gAshenNameCaseSuspend (the option's own UPPER choice) draw as written. Headless: dialogue, battle text, the OPTION screen in both modes.
- Done: MAP SPRITES MATCH THEIR BATTLE PICTURES (Dec 2026, `tools/ashen/gen_ow_match.py`, re-runnable; RE-RUN IT AFTER the map /
  trainer generators, gen_cast_sprites.py and gen_covenant_robes.py; `--preview out.png` draws portrait / old / new). (1) The
  four shared NPC palettes npc_1..4 get gen_trainer_pics.py's town rule (from vanilla at git fdb68c19; it re-runs
  gen_townsfolk.py for the burn-zone _ash variants), so every ordinary person and trainer wears their battle picture's colour
  family at no palette cost (the item satchel, slag rocks and berry trees on npc_3 shift a little too). (2) 22 leaders,
  Elites and bosses with a gen_npc_portraits picture get OBJ_EVENT_GFX_ASHEN_OW_<KEY> = the base sheet's frames on palette
  ashen_ow_<key>.pal (the townsfolk palette with their clothes / hair set to the portrait's colours, PEOPLE dict): DEX, NADIA,
  FERN, BRAM, VESPER, MOIRA, JUNO, TAL, OSRIC, SKYE, SABLE, VERA, VARRICK, CALLOWAY, HOLLIS, VALE, HASK, PELL, VOSS, QUENT,
  REIN, LIORA (the Circuit host). The Covenant ranks keep their robes. (3) FACTIONS: HALCYON trainers (rocket-grunt /
  scientist / engineer pictures) on the Black Belt, Woman 5, Scientist 1 / 2 sheets wear Halcyon teal on indices 5-10 (hair
  kept), hex maniacs the Covenant's ash. Objects are found by the trainer their script reaches (or the name in the local id;
  EXTRA / SKIP_IDS for the rest), only when they still wear the base sheet. The Circuit foe table (src/data/ashen_circuit.h)
  and the Gauntlet's bosses (src/ashen_gauntlet.c: Burn Embry / Kindle / Varn = ASHEN_ROBE_RANK now) follow. New graphics ids
  would move OBJ_EVENT_GFX_VARS, so every new sprite ALIASES a FireRed-only id (the FRLG Pokemon dolls SPEAROW ... ARTICUNO,
  unused in src/ and data/scripts), like the robes; palette tags 0x118C-0x11A6. 85 map objects changed. Seen in play: the
  gyms of Nadia, Dex, Bram, Vesper, Skye, Osric, the twins at the tower, the Spire 4F scientists, Liora, Fern's lab.
  (The two edge tests that failed then tested cells of the pre-redesign Saltgate / Old Rail Bridge; rewritten 1 Jan 2027, see
  the WEATHER LOG round: `make check TESTS="Ashen"` is 95 of 95.)
- Fixed: SPRITES IN THE WRONG COLOURS after a trainer walked up or a scene ran (playtest, 28 Dec 2026: a black person at
  night, a washed-out follower or townsperson). On a busy night map the 16 object palette slots filled up (follower,
  wild POKeMON, townsfolk, field effects + the decor palettes: embers, glints, fireflies, trainer pips, uncaught marks),
  so the next palette the game needed failed to load and the sprite drew with slot 15's colours. Decor palettes now load
  only with 3 slots free (AshenLoadDecorPalette, ashen_field_embers.c; every decor spawner uses it), and LoadSpritePalette
  (sprite.c) frees them, least important first (AshenFreeDecorPalette, its sprites go too), after the wild POKeMON.
  UpdateSpritePaletteWithWeather ignores a failed load (0xFF wrote past the palette buffers). NEW DECOR SPRITES: load
  their palette with AshenLoadDecorPalette and add the tag to sAshenDecorPalTags. Headless: Withered Walk night trainer
  approach (follower + trainer fine), six night routes walked with checks (old ROM 8 broken sprites, new 0).
- Fixed: NADIA'S GYM electric gates flashed bright cyan / dark navy every 2 frames (vanilla Mauville; a photosensitivity
  risk, and screenshots caught a black scribble). `tools/ashen/gen_gate_shimmer.py` (re-runnable) rebuilds anim frame 1
  as frame 0's bright beam with a third of its pixels shaded; TilesetAnim_MauvilleGym swaps frames every 8 frames.
- Fixed: DEXNAV POKeMON IN CAVES GOT AWAY (playtest, 29 Dec 2026, Furnace Tunnels under the Kiln): upstream made a cave or
  water POKeMON hop to a new spot (up to twice) once you came within 2 tiles, and ended the search ("got away") when no
  spot turned up, so walking up never reached it (old ROM 0 of 6 searches, new 5 of 6; the sixth met a crew trainer). Now a
  cave POKeMON stays put; a water one hops once and stays where it was if no spot turns up (OnStep_DexNavSearch). Also the
  tile pick read the elevation of gObjectEvents[gPlayerAvatar.spriteId] (a sprite id) instead of objectEventId. Harness:
  sDexNavSearchDataPtr's tileX / tileY (offsets 18 / 20) are map coords + 7.
- Fixed: DEXNAV CRASH on a high search level (playtest, 29 Dec 2026, a TREADILLO search on the Old Highway): from search
  level 5 a find may carry an egg move (21-83%), and GetRandomEggMove (dexnav.c) picked one of ZERO for a species with no
  egg moves (every Cinderhall species): a random-address read in a release build (crash), random.c's assert screen in a
  dev build. It returns MOVE_NONE now (the caller keeps the first move). Old ROM 19 of 25 searches at level 60 hit it,
  new 0 of 25. The search level of a custom species = SaveBlock2 + 0x18 + 0x28 + (species - 1573). hl.c: HL_LOG=1 prints
  mGBA's error messages (MGBA lines).
- Fixed: SALTGATE's HARBOR MASTER office lit the wrong pixels at night (playtest, 29 Dec 2026): gen_window_lights' HOUSE
  glass test took its pale grey-blue wall panels (the house-window colours) for glass, so the diamond band, a wall plate and
  half the left porthole turned lamp-gold while the portholes stayed dark. Saltgate's entry now lights only the two
  portholes (268 / 2bd, 26d / 269) with the STRICT test (new per-town `strict` list in TOWNS) and `normal_ok` (268 / 269
  are NORMAL with a top layer; solid wall cells). Re-run with --only LAYOUT_SALTGATE_DOCKS in the usual order; lamps kept.
- Fixed: NIGHT ON SHADE / RAIN MAPS (playtest, 29 Dec 2026, Rustline after the eviction scene): SHADE (Rustline, Gardenshade,
  Withered Walk, Hollow Road / Wood, Old Quarter, Pylon Walk, Spire Road, Old Cinderhall) and rain put a contrast colour map
  (index 3) on top of the night blend, so those towns went nearly black at night. AshenTimeColorMap (field_weather.c, used by
  ApplyColorMap and ApplyColorMapWithBlend) drops maps 1-3 to 0 at night and to 1 in the morning / evening; lightning and
  drought maps are kept. BG about 17% brighter at night there. The tester's phone showed far darker than the game draws (his
  save in mGBA: ground RGB 33,49,57; his Pizza Boy screenshot 0,2,15): his emulator crushes dark colours on top.
- Fixed: THE KILN's ROCK RIM (playtest, 1 Jan 2027, `tools/ashen/fix_kiln_rim.py`, re-runnable, then gen_border_subst): gen_kiln
  had walled the bowl with Lavaridge's boulder-MOUND pieces (0x268-0x27F), which only tile as a lone mound (ridged strips,
  floating corners, a jut at x 2-3 rows 3-6). The rim (x <= 3, x >= 27, y <= 2, y >= 20) is now the General mountain
  autotiler (same rules as gen_northreach), the jut is ground, border = 0x071. The clinic's and mart's top rows (Lavaridge
  roofs drawn over rock) are General roof tops 048/049 and 028/029 with mirrored right ends (new Lavaridge metatiles).
  Re-running gen_kiln.py brings the mound walls back: run fix_kiln_rim.py after it.
- Fixed: TOWN ART SWEEP (1 Jan 2027, after the Kiln rim): every outdoor map rendered and looked over. `tools/ashen/fix_roof_tops.py`
  (re-runnable; after the town generators): the clinic / mart top rows in Lanternrow, Brineworks, Gardenshade, Halcyon Spire,
  the Old Quarter and Saltgate were the stamped city's own roof pieces (a brown or blue strip, rock behind) or missing (Old
  Quarter mart); now General 048 049 04a 04b / 028 029 029 02b over the town's ground, and on paved towns the body rows' grass
  corners show the town's ground (new metatiles per secondary; a re-run reuses them). `fix_glassfields_stamps.py`: the sealed
  ruins' floating corner rocks and dune outline, the oasis' rock column / rock tops / the survey station's rock plinth corners
  = plain sand. `fix_route_art.py`: Withered Walk's dead grove edge halves and a green leaf, Pylon Walk's lone tree top over the
  Skyway road and two trunks with no top. Left as drawn: gen_ruins' black roof holes (Skyway tree houses, Old Highway), the
  charred 2x2 clumps in the Fallarbor ash woods. Then gen_seam_tiles / gen_border_subst / gen_edge_extend.
- Done: THE WEATHER LOG, mid-game side quest (`tools/ashen/gen_weather_log.py`, re-runnable; then gen_journal.py, check_text.py).
  FORECASTER AUDRA (Old Rail Bridge 8,83, by SIGNAL BOX 3) read the wind for HALCYON: at 03:12 it blew east over the city, the
  log says west. Six weather stations (OBJ_EVENT_GFX_ASHEN_GAUGE = alias of the FireRed-only OBJ_EVENT_GFX_TRAINER_TIPS, 16x32,
  cups turn, gen_flames' palette): Old Rail Bridge 11,43 and Withered Walk 30,5 any time, Glassfields 26,7 a dust storm,
  Floodgate Road 39,4 rain, Brineworks 37,21 a thunderstorm, Spire Road 25,12 after dark (special AshenWeatherLogCheck,
  ashen_field_embers.c). Pays Heat / Smooth / Damp / Icy Rock, Rare Candy x2, Ability Capsule; all six = CASTFORM lv 30
  (Mystic Water). VAR_ASHEN_WEATHER 0x40A2 (aliases VAR_SEAFLOOR_CAVERN_STATE, only Seafloor Cavern used it): read 0-5, paid
  8-13, done 14, started 15. Quest "!" over AUDRA (MARK_FOUND_PAID), LEDGER case 27. Headless: intro, all six stations (dust
  storm at 10:00, thunder at 01:00, Spire Road shut by day / open at 22:00), payment and CASTFORM.
- Done: THE COLOR WALL, mid-game side quest (`tools/ashen/gen_mural.py`, re-runnable; then gen_journal.py, check_text.py).
  LUCE (sign painter, Artist sprite, RUSTLINE EAST YARD 15,10 facing the rusted boxcar) paints the city as it was before the
  ASHFALL; the ash gives her grey / brown / black / white, the other six she matches from a party POKeMON of that Pokedex body
  colour (gSpeciesInfo.bodyColor): RED YELLOW GREEN BLUE PINK PURPLE, any order, several per talk; pays Fire / Thunder / Leaf /
  Water / Moon / Dusk Stone; all six = KECLEON lv 30 (Silk Scarf). PINK is the late one (MUNNA, Old Highway). The wall = bg
  signs 16-18,9 (primed + colours so far / finished mural). VAR_ASHEN_MURAL 0x40D2 (aliases VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE,
  only vanilla Slateport / Mauville scripts; FireRed name is the plain VAR_0x40D2): painted 0-5, done 14, started 15.
  src/ashen_mural.c (AshenMuralFind / Missing / Painted, AshenMuralReady = quest "!" MARK_MURAL while a needed colour is in the
  party). LEDGER case 28. Headless: intro, five colours one by one with their stones, the hint line, the finale + KECLEON, wall.
  Harness lesson: mailbox `give` twice in a row lands only the last one (talk in between); to free party slots, poke zeros over
  gParties + 100*slot (100 bytes) and set gPartiesCount.
- Done: LEVEL SCALING (Jan 2027, src/ashen_scaling.c; OPTION > LEVELS, 17 rows, row after NAMES). VAR_ASHEN_SETTINGS 0x40BF
  (aliases VAR_METEOR_FALLS_STATE, only vanilla Meteor Falls; FireRed name VAR_0x40BF) bits 0-1: 0 FIXED (as built), 1 BADGES
  (raise only: ordinary trainers' top to cap - 3, leader / Elite / rival / admin / SISTER classes to the cap; wild lists so their
  top = cap - 5), 2 TEAM (trainers' top = your top level (held to the cap) - 2, bosses + 1; wild top = yours - 3; up or down, min
  2). Trainers keep their own gaps; a raised mon evolves like a rematch one (AshenEvolveForLevel, ashen_rematch.c) and, if its
  moves weren't hand-picked in trainers.party, gets its new level's moves. Hooks: AshenScaleTrainerParty in
  CreateNPCTrainerPartyFromTrainer (before AshenRematchApplyToParty) and ChooseWildMonLevel (wild_encounter.c, whole list moved
  by one shift; OWEs go through it too). Off when gAshenRematchLevel is armed (rematches, the daily bout), after FLAG_IS_CHAMPION
  and off our map group. Static legendaries / givemon keep their levels. Test test/ashen_scaling.c; headless: BOONE's Lv 6
  Poochyena = Lv 20 Mightyena on BADGES (3 badges), Lv 21 on TEAM.
- Done: CHAMPION PERKS (Jan 2027, `tools/ashen/gen_champion.py`, re-runnable; src/ashen_champion.c, data/scripts/ashen_champion.inc).
  Once FLAG_IS_CHAMPION: marts 20% off every buy price (AshenChampionPrice in src/shop.c's five price spots); the nurse heals
  at once with a CHAMPION greeting (no YES/NO, no machine; EventScript_PkmnCenterNurse_Champion, goto from
  Common_EventScript_PkmnCenterNurse). From story 39 one leader a day (RTC day % 9: DEX, NADIA, FERN, BRAM, VESPER, WREN,
  OSRIC, SKYE, MARA) waits in their town's clinic at 12,7 (LOCALID_<MAP>_CHALLENGER, FLAG_TEMP_11 cleared on transition when
  it's their day) with their rematch team; one win a day (FLAG_DAILY_ASHEN_CHALLENGER 0x920, was FLAG_UNUSED_0x920) pays a
  prize; the nurse names today's challenger and town. AshenChallengerToday RETURNS its value: `specialvar` stores the
  function's return, so a void special read through specialvar gives garbage (the bug of the first try).
  Headless: nurse line + instant heal, Skye in the Skyway clinic, battle, prize, the done line, Ultra Ball 800 -> 640.
- Done: SIGNATURE MOVES 2 (Jan 2027, the owner's mutant specs; numbers 855-857, pinned in save.c; tests in
  test/battle/ashen_signatures.c, `make check TESTS="Ashen signature"` 22 pass). ISOTOPE VENT (Poison special 85/100, 30% bad
  poison, super effective on Steel: EFFECT_SUPER_EFFECTIVE_ON_ARG with argument TYPE_STEEL, which overrides Steel's immunity),
  PACKET LOSS (Ghost special 75/100: MOVE_EFFECT_TOPSY_TURVY (preAttackEffect: the flip lands BEFORE the damage, as the spec
  asks) + MOVE_EFFECT_TAUNT at 100% after the hit, a 2-turn taunt (battle_set_effect.c)), SLAG BURST (Steel physical 90/95,
  EFFECT_STONE_AXE = Stealth Rock on the foe's side). No owners yet: they belong to the planned Cinderhall mutant forms.
- Done: GO-GOGGLES thin the weather (Jan 2027): with FLAG_ASHEN_ALT_LOOK on, volcanic ash, both fogs and sandstorm draw half
  as thick (Weather_SetTargetBlendCoeffs halves EVA and adds it to EVB; AshenGogglesRefreshWeather re-aims it when the goggles
  are toggled). Headless: Glassfields ash BLDALPHA 10/12 -> 5/16.
- Done: GEIGER HOTSPOTS + DISTILLATION RIGS + FIELD STILL (Jan 2027, the owner's gameplay-loops spec; `tools/ashen/gen_hotspots.py`,
  re-runnable, src/ashen_hotspots.c, data/scripts/ashen_hotspots.inc, src/data/ashen_hotspots.h). Twelve hotspots (bg signs,
  EventScript_AshenHotspot_NN) on Withered Walk (Dim), Glassfields x2, the Kiln, Furnace Tunnels, Old Highway, Lanternrow, Floodgate
  Road, Hollow Road (Glowing), Old Quarter, the Core, Mirewood (Molten). Dig one with the GEIGER COUNTER in the bag (without it
  the ash is only "warm"): once a day (FLAG_DAILY_ASHEN_NODE_01-12 = daily 0x940-0x94B); a storm on the map (ash, downpour,
  thunderstorm, sandstorm) brings that map's spent ones back once a day (FLAG_DAILY_ASHEN_NODE_STORM 0x94C; so the Burn
  ending's permanent ash refills once, not forever). Loot (AshenHotspotRoll): tier Ash Candy x1-2 50%, tier Rad Stim / Tonic
  30%, 20% a wild POKeMON from the map's land list (level max + 3) holding a tier Core Shard (CreateScriptedWildMon +
  dowildbattle). The Geiger marks live hotspots like hidden items (GeigerEventLive), and switching it on reads the nearest
  hidden item or hotspot (AshenGeigerNearest, Manhattan: >8 static, 5-8 faint, 2-4 rapid, 0-1 CRITICAL). DISTILLERS
  (Scientist, EventScript_AshenDistiller) in Gardenshade_Hall, Lanternrow_Hall (THE LAST LANTERN) and the Holding Camp
  (HalcyonNorthStrand 6,16); from story 11 the first talk gives the FIELD STILL (ITEM_FIELD_STILL 906, key item, Fresh Water
  icon, ItemUseOutOfBattle_FieldStill -> EventScript_DistillationRig anywhere). Rig (AshenRigPushRecipes lists only what the bag
  can make): RAD STIM = 2 Ash Candy (tier) + Tamato Berry, RAD TONIC = 3 + Fresh Water, CORE SHARD = 5 + Hard Stone, G-MAX
  CATALYST = 3 Molten Ash Candy + any Core Shard -> TryInfusePartyMonGigantamax (a party POKeMON with a G-Max form). Also the
  spec's generic specials CheckSpeciesCaught / CheckExactSpeciesOwned (VAR_0x8004 = species). Headless: a Glassfields
  hotspot (2 Glowing Ash Candy, the ash refill on the next try), the Lanternrow distiller (Field Still, recipes, Dim Rad Stim
  made: 5 -> 3 candies, Tamato used).
- Fixed: CRASH ON BUSY MAPS (playtest, 1 Jan 2027, the owner's save on the Old Highway; "game crashed" in Pizza Boy, in builds
  since late Dec). With all 16 object palette slots full, LoadSpritePalette (sprite.c) removed the oldest wild POKeMON; its
  despawn puff (FldEff_OWE_SpawnAnim -> FieldEffect_LoadFadedPalette) loaded a palette, found no slot, removed the next
  POKeMON, whose puff loaded again... endless recursion down the IWRAM stack over gIntrTable / gMain, then the next interrupt
  jumped into ROM data. Now decor palettes are freed FIRST (no side effects), OWEs are removed only from the outermost call
  (static sRemovingOWEs), and FieldEffect_LoadFadedPalette / FieldEffectScript_LoadFadedPalette skip colouring a failed load
  (slot 0xFF indexed past the colour-map table). Headless on the owner's save: old ROMs crashed every run, the new one 0 of 5.
  Harness lesson: the harness frame counter (gAshenHarness+20) only ticks in the overworld, so a battle looks "frozen";
  a real crash shows pc outside code (085ee890 = inside gFieldEffectScriptFuncs) and garbage in gIntrTable.
- Done: RADIOACTIVE ITEMS REDESIGNED (Jan 2027, the owner's spec; tiers still scale). CORE SHARD: +20/35/50% to SPECIAL moves
  and to Poison / Fire moves only (GetAshenRadioModifier, battle_util.c); at the end of each turn it sears the holder AND every
  foe on the field for 1/16, 1/12, 1/8 max HP (min 1), sparing Poison / Steel types, LEAD LINED and MAGIC GUARD
  (AshenRadImmune; BattleScript_AshenCoreShardBoth / _Aura loop with BS_AshenCoreShardAuraTarget, message "X was hurt by the
  radiation!"). RAD STIM: no longer on entry; like a Gem it fires when the holder, at half HP or less, uses a damaging move
  (gSpecialStatuses.ashenRadStim set in SetTypeBeforeUsingMove; AshenRadStimActivate from the canceler after the damage calc):
  that move x1.2 (Dim) / x1.3, Atk / Sp.Atk / Speed +1 (Molten +2), used up, holder POISONED; a Poison / Steel type, an
  already-statused holder or IMMUNITY loses 1/4 max HP instead (never fatal); LEAD LINED pays nothing. RAD TONIC: at 1/4 HP
  (was half) heals 35 / 50 / 65 % (params changed), cures any status, Def and Sp.Def -1 (LEAD LINED: no drop); no more poison.
  Descriptions rewritten. Tests: test/battle/hold_effect/ashen_radioactive.c (11) + the LEAD LINED ones in ashen_signatures.c;
  `make check TESTS="Ashen"` 103 pass.
- Done: CONTAMINATED ZONES (Jan 2027, src/ashen_zones.c, include/ashen_zones.h). A battle on THE CORE, the FURNACE TUNNELS,
  the SUNKEN INTAKE, the COOLING STACK (both floors) or MIREWOOD is a RADIATION zone; on FLOODGATE ROAD or in the BRINEWORKS an
  ACID RAIN zone, only while it rains in the battle. AshenBattleZoneInit (CB2_InitBattle; off in link / recorded / Frontier)
  picks it; FIRST_TURN_EVENTS_ASHEN_ZONE (battle_main.c) announces it ("The air here is thick with radiation!" / "The rain
  here is laced with acid!"); ENDTURN_ASHEN_ZONE (battle_end_turn.c, right after weather damage) takes 1/16 max HP from each
  POKeMON that isn't immune: Poison / Steel types, MAGIC GUARD, underground / underwater, plus LEAD LINED (radiation) or
  OVERCOAT / SAFETY GOGGLES (acid rain). The battle FIELD info (START) lists RADIATION / ACID RAIN. gAshenZoneForce (IWRAM,
  1 + zone) forces a zone for tests / the harness. Tests test/battle/ashen_zones.c. Headless: Furnace Tunnels wild battle
  (message, Mewtwo 342 -> 321, Poison Zubat untouched).
- Done: SUSPICION, the HALCYON file (Jan 2027, src/ashen_suspicion.c, data/scripts/ashen_suspicion.inc). A hidden 0-100 count in
  VAR_ASHEN_SUSPICION 0x409E (aliases the vanilla-only VAR_MOSSDEEP_SPACE_CENTER_STAIR_GUARD_STATE; FireRed name is the plain
  VAR_0x409E), live only while story < 37 and not Champion. Rises: a Geiger hotspot dug +4 (AshenHotspotRoll), a rig / FIELD STILL
  brew +3 (AshenRigMake), a bounty cashed at the Press +6 (special AshenSuspicionBounty in each AshenBounty_PayN; gen_bounties.py
  writes it). Falls: -10 a new day (AshenSuspicionDaily from DoDailyEvents, clock.c), -20 per clinic screening fee, 0 when the
  STATIC OPERATOR (Lanternrow_Press; gen_static.py HOOK) "loses" it for ¥3000. Tiers CLEAR < 40 <= WATCHED < 70 <= FLAGGED.
  WATCHED: mart buy prices +25% (AshenSuspicionPrice around AshenChampionPrice in shop.c's five spots), the nurse warns.
  FLAGGED: +50%; the nurse asks a screening fee (¥500 + ¥250 a badge) before healing, and heals anyway if you can't pay (no
  soft-lock); NO = no heal. Hook: Common_EventScript_PkmnCenterNurse calls EventScript_AshenNurseSuspicion after the Champion
  check. FIELD JOURNAL ledger row HALCYON FILE (CLEAR / WATCHED / FLAGGED / CLOSED, AshenSuspicionBuffer). Patrols that battle on
  sight and Rustbreaker camps come with the factions. Test test/ashen_suspicion.c; headless: flagged nurse + fee (80 -> 60),
  WATCHED mart (Great Ball 750), the STATIC's scrub (50 -> 0).
- Done: THE ARCHIVE, evidence terminals + interrogations (Jan 2027, `tools/ashen/gen_terminals.py`, re-runnable; then
  gen_journal.py, check_text.py; data/scripts/ashen_terminals.inc, specials AshenArchive* in src/ashen_suspicion.c).
  VAR_ASHEN_ARCHIVE 0x409F (aliases the vanilla-only VAR_MOSSDEEP_SPACE_CENTER_STATE): bits 0-5 partitions read, 8-10 keycard
  tier, 11 clerk confessed, 12 curator confessed, 13 STATIC master key. ITEM_DECRYPTION_KEYCARD 907 (key item "Keycard",
  Devon Scope icon; from the bag it shows tier + partitions). Six existing bg events now run EventScript_AshenTerminal_N:
  an ENCRYPTED PARTITION (YES/NO) on top, then the old public text (goto the original label): Rustline_RailCar wreckage
  (tier 1, 02:30 shuttle suspension), Gardenshade_Lab PC (1, the caesium reading renamed "brush fire" by the Wellness Office),
  Skyway_Hangar logbook (2, airspace closed 02:10), HalcyonSpire_4F monitors (2, siren INHIBIT 02:05 console A.T.), TheCore
  control housing (3, SPIRE FEED 96% from the CORE SIPHON, "containment active": the Act II hook), Mirewood_PumpHouse log (4,
  "keep it asleep"). Keycard: the STATIC OPERATOR gives tier 1 from story 17 (EventScript_AshenStaticHooks = keycard + the
  suspicion scrub; gen_static.py HOOK) and tier 4 after the SPIRE FEED partition; the KILN WELLNESS CLERK confesses with
  SHUTTLE + SOIL -> tier 2, the MUSEUM CURATOR with AIRSPACE + SIRENS -> tier 3 (`call EventScript_AshenInterrogate_N @ >>>
  archive` at the top of their talk scripts). Half the evidence = stonewalled + 15 on the HALCYON file. FIELD JOURNAL:
  six HALCYON PAPERS entries + ledger row THE ARCHIVE. MON TOOLS lists the keycard once tier > 0. SAMPLE partitions
  (gen_terminals.py SAMPLES, any keycard tier, offered after the main partition or its public text): OKONKWO's PC with a
  Cinderhall PARAS / PARASECT owned (CheckExactSpeciesOwned; bit 6), the CORE's console with 5 of the 8 mutant lines owned
  (special CountCinderhallMutantsCaught, ashen_hotspots.c: lines with any Cinderhall form in party or PC, since a form
  shares its base's caught flag; bit 7, the SEEDBED registry dated before the ASHFALL). Headless: both on a tier-1 card. Headless: keycard from the STATIC, both tier-1 partitions, the clerk's
  stonewall (+15) and confession (tier 2).
- Done: WYNNE'S NOTES + the SANITIZED POKeDEX (Jan 2027, `tools/ashen/gen_wynne_notes.py`, re-runnable; writes
  src/data/ashen_wynne_notes.h, read by src/ashen_wynne_notes.c; then gen_journal.py). On a CAUGHT Cinderhall POKeMON's HGSS
  INFO page (pokedex_plus_hgss.c PrintMonInfo / TryHandleInfoScreenInput_HGSS) a small "SELECT NOTES" hint sits under the
  picture; SELECT swaps the entry for NATURALIST WYNNE's field notes (category line reads WYNNE'S NOTES, hint SELECT ENTRY),
  reset on every page load (sAshenShowWynneNotes). Seen-only = SE_BOO, no hint. One note per family (31, every form of the
  species folders' evolves_from chain, 53 species; Mega / G-Max forms have none). A new Cinderhall family NEEDS a NOTES row
  (the script refuses to run without it). EVIDENCE: RIVETPUP (clue 0 shuttle), STRAWISP (1 soil), MOURNAVEN (2 airspace),
  KLAXOWL (3 sirens), HEARTHULK (4 Spire feed), NEWTRON (5 outfall): until that VAR_ASHEN_ARCHIVE bit is set the entry is a
  "HALCYON REGISTRY" cover story (AshenWynneOfficialText) and the notes a torn-out page. FIELD JOURNAL: chapter UNREDACTED
  LOG (one entry per restored family, with HALCYON's old line) and ledger row WYNNE'S NOTES (special AshenWynneNotesReadable
  = families with a form caught and the pages not torn out). WYNNE's sketch lines point at SELECT (gen_sketch.py). Test
  test/ashen_wynne_notes.c. Headless: BOLLERMIT toggle + reset on Up, RIVETPUP before / after the shuttle log, the journal.
  Harness: the dex list opens at sLastSelectedPokemon (EWRAM, `nm pokeemerald.elf`); on a Champion save index = dex No. - 25.
- Done: FACTIONS round 1, RUSTBREAKER CAMPS + HALCYON PATROLS (Jan 2027, `tools/ashen/gen_factions.py`, re-runnable; then
  gen_ow_match.py (the patrols' HALCYON teal sheets), gen_npc_portraits.py, gen_journal.py, check_text.py; logic src/ashen_factions.c,
  shared scripts data/scripts/ashen_factions.inc, map blocks `@ >>> factions`). VAR_ASHEN_FACTIONS 0x40A5 (aliases the vanilla-only
  VAR_TRICK_HOUSE_BEING_WATCHED_STATE; FireRed name is the plain VAR_0x40A5): camps found 0-2, reported 3-5, drives 6-8, patrols
  beaten 9-11. CAMPS (dealer + medic, LOCALID_RUST_<MAP>_DEALER / _MEDIC, hidden by a per-map FLAG_TEMP until the chapter and after
  a raid, AshenCampStands on transition): Rustline East Yard (story 6, MAGGS 25,15 / PATCH 25,13), Glassfields (12, KESTREL 25,106 /
  SOLDER 25,111), Old Highway (16, DOYLE 87,13 / BRACE 90,14). The dealer: TRADE = pokemart with AshenBlackMarketOpen/Close
  around it (gAshenBlackMarket, ashen_suspicion.c: AshenSuspicionPrice skips the file), DATA DRIVE ¥2000 once = that camp's ARCHIVE
  partition (clue 0 / 1 / 2, Text_AshenTerminal_N, sets the VAR_ASHEN_ARCHIVE bit, no keycard needed), the intro only on the first
  talk. The medic heals free. REPORTING: the KILN WELLNESS CLERK asks first (call EventScript_AshenCampReport before the archive
  interrogation; NO / CANCEL returns to her usual talk): a found camp = ¥5000, file -30 (AshenSuspicionLower), the camp is gone
  for good, and the other dealers refuse drives (AshenCampSnitch). PATROLS (TRAINER_PATROL_WITHERED / _HIGHWAY / _PYLON = recycled
  NOLEN / STAN / BARRY, class HALCYON, sight 4): Withered Walk 26,8 (story 8, HARGROVE), Old Highway 58,10 (16, ROWE), Pylon Walk
  30,7 (27, VANCE); shown on transition only while the file is FLAGGED and not beaten today (AshenPatrolOut, cleartrainerflag
  each time), levels raised to your top - 1 (held to the cap) whatever OPTION > LEVELS says (AshenIsPatrolTrainer in
  ashen_scaling.c); a win = FLAG_DAILY_ASHEN_PATROL_1-3 (daily 0x94D-0x94F), file -15, the officer leaves. FIELD JOURNAL ledger
  row RUSTBREAKERS (AshenFactionsBuffer). Test test/ashen_factions.c. Headless: MAGGS intro + stock at file 85 (Full Heal ¥400),
  the drive (clue 0 read), PATCH's heal, the clerk's report (file 85 -> 55, east yard empty), KESTREL's refusal, HARGROVE's
  sight + battle + leaving (file 85 -> 70). Harness: other sight trainers on Withered Walk spot you first (setflag 0x500 + id).
  THE MYCELIAL CHOIR is round 2.
- Done: FACTIONS round 2, THE MYCELIAL CHOIR (Jan 2027, `tools/ashen/gen_choir.py`, re-runnable; then gen_npc_portraits.py,
  gen_journal.py, check_text.py; logic at the end of src/ashen_factions.c, shared data/scripts/ashen_choir.inc, map blocks
  `@ >>> choir`). Eco-cult, not the Covenant: the ASHFALL was the world's fever; proof keeps the machine alive, so they wipe
  evidence and guard the new kinds. GROVE in HOLLOW WOOD from story 23 (FLAG_TEMP_14): CANTOR HYSSOP 23,17 (creed; from story
  30 a duel, TRAINER_CHOIR_CANTOR = recycled RICHARD, lv 58-61, SCARABLOOM ace; win = COVERT CLOAK + the siphon hint; Burn /
  Seal lines) and TENDER MALLOW 25,18 (herbal shop). SABOTEURS (class TAMER_FRLG renamed CHOIR): ANISE Gardenshade_Lab 5,2
  (clue 1, story 23, GWEN), TANSY Skyway_Hangar 7,2 (clue 2, story 30, AUSTINA), BURDOCK Mirewood_PumpHouse 3,2 (clue 5, story
  39, DEAN); shown while that ARCHIVE partition is unread and they're unbeaten (AshenChoirSaboteurHere); while there the
  terminal is busy (gen_terminals.py CHOIR_GUARD adds `call EventScript_AshenChoirGuard_N`). VAR_ASHEN_FACTIONS bits 12-14
  saboteurs, 15 CANTOR. Ledger row THE CHOIR (AshenChoirBuffer). gen_terminals.py now puts its interrogation hook AFTER the
  camp report. Headless: the lab saboteur (busy terminal, battle, bit), the Cantor's Burn line and duel.
- Done: WASTELAND ITEMS round 1 (Jan 2027, items 908-913, src/ashen_wasteland_items.c header lists every hook; tests
  test/battle/hold_effect/ashen_wasteland.c, `make check TESTS="Ashen"` 119 pass). Held: LEAD-LINED VEST (HOLD_EFFECT_ASHEN_LEAD_VEST:
  no sand / hail chip, no radiation / acid-rain zone, no CORE SHARD sear, Poison moves x0.8, Speed x0.9), OVERCLOCK CELL =
  ITEM_OVERCLOCKED_CAPACITOR (Electric / Steel x1.25 in GetAshenRadioModifier, 1/16 recoil after such a hit, TryAshenCapacitor),
  SPORE FILTER (powder immune; cures sleep or poison once, then spent), INHIBITOR SEAL = ITEM_CONTRABAND_INHIBITOR (20-char
  name limit; ability off in GetBattlerAbilityInternal unless Ability Shield, Def / Sp.Def x1.2). Bag: FILTERED RATIONS 60 HP /
  100 for Poison or Steel (AshenRationsHeal in PokemonUseItemEffects + BS_ItemRestoreHP), DECON SPRAY (poison, burn,
  confusion). Vanilla icons (Assault Vest, Cell Battery, Safety Goggles, Ability Shield, Berry Juice, Full Heal). Sold: Rustbreaker
  dealers (vest / cell / spray / rations), Choir TENDER (Spore Filter); an officer's first loss drops an INHIBITOR SEAL
  (AshenRust_EventScript_PatrolDrop). Isotope Shard waits for the mutant forms.
- Done: BOOTLEG MOVES (Jan 2027, moves 858-863 pinned in save.c, tests test/battle/ashen_bootleg.c): every RUSTBREAKER dealer's
  menu has MOVE BURNER (gen_factions.py BURNER; shared AshenRust_EventScript_Burner, move info panel, vanilla tutor path
  MoveTutor_EventScript_OpenBox, ¥3000 only if it takes). All six are universalMoves + extraTutors in
  src/data/pokemon/special_movesets.json (any POKeMON can learn them). JURY-RIG = EFFECT_TIDY_UP with Def +2, own side's
  hazards only (TryTidyUpClear); ACID WASH = Poison 70 special, Steel super effective, CLEAR_SMOG resets only raised stats;
  BLACKOUT PULSE = Electric 65 special, x2 vs a held item, ends terrain (EFFECT_ICE_SPINNER); SCAVENGE = Normal Thief;
  PURGE PROTOCOL = Fire 85 special, x1.5 vs Poison / Grass, ends only Grassy / Misty (ICE_SPINNER case in
  battle_move_resolution.c); DATA WIPE = Ghost status Gastro Acid + resets the foe's stat changes (ability stays off until it
  switches, not 3 turns). Power hooks at the top of CalcMoveBasePowerAfterModifiers. Headless: MAGGS's menu, list, picker.
- Done: FORM GRAPHICS WIRING (Jan 2027, owner's spec; `tools/ashen/gen_form_gfx.py`, re-runnable): 20 folders graphics/pokemon/<base>/<sub>/
  (mournaven/mega, weirgeon/mega, <line>/cinderhall for weezing grimer muk parasect rookidee skarmory tangela tangrowth chinchou
  lanturn marowak porygon_z, weezing + marowak cinderhall_mega, muk / parasect / tangrowth / lanturn cinderhall_gmax) with front /
  back / normal.pal / shiny.pal / icon.png and gMon*_<Sym> arrays in the `// >>> ashen forms` block at the end of
  src/data/graphics/pokemon.h. Missing files are PLACEHOLDERS copied from the base species (a real file is never overwritten):
  drop the finished art in and rebuild. No externs (1.18 includes the graphics file from species_info); no species entries yet.
  REAL ART (1 Jan 2027, owner-approved) for the eight regional forms WEEZING MUK PARASECT SKARMORY LANTURN MAROWAK PORYGON_Z
  TANGROWTH (cinderhall/ front + back + normal/shiny.pal): `tools/ashen/species/cinderhall_forms/gen_art.py` (re-runnable, src/ =
  the Retro Diffusion drafts, backs drawn with the front as reference; Marowak's back club hand-painted to the ember club).
  Still placeholders: grimer / rookidee / tangela / chinchou and the Megas / G-Max forms. Drafts from RD must be read back at
  8x (the browser pane is DPR 1.5: a 3x capture blends edges into the key colour) and snapped to the output's own colours.
- Done: CINDERHALL REGIONAL FORMS as species (1 Jan 2027, `tools/ashen/species/cinderhall_forms/gen_species.py`, re-runnable):
  SPECIES_<BASE>_CINDERHALL 1634-1641 (WEEZING MUK PARASECT SKARMORY LANTURN MAROWAK PORYGON_Z TANGROWTH; `SPECIES_EGG` 1642,
  pinned in save.c) with the owner's stats / types / abilities / level-up lists, in their base's form table (new tables for
  Parasect, Lanturn, Porygon-Z, Tangrowth); a form shares its base's dex number, cry, footprint, teachable list and map
  sprite. Custom hidden abilities (FALLOUT AURA, MYCELIAL NETWORK, SLAG SCATTER, CHERENKOV GLOW, BIT ROT) are ABILITY_NONE
  until written. Moves 864-869: BRINE SURGE (30% bad poison, x1.5 in rain), SPORE LANTERN (Ghost Yawn; a party POKeMON that knows it lights dark caves like the STORM LANTERN, AshenHasFlashTool), REBAR DIVE (high
  crit, ignores Def boosts), RAZOR SNARE (binds), ABYSSAL PULSE (30% -1 SpDef, always hits in rain), CINDER TOLL (with a Thick Club or
  radioactive item it strikes twice, the second hit at half power: AshenCinderTollDoubles, battle_util.c). Tests loop to SPECIES_ASHEN_ORIGINALS_END (the first
  regional form). Round-2 draft request ids: the scratch /home/claude/mut_drafts.txt.
- Done: CINDERHALL FORMS ROUND 2 + WILD HOMES (1 Jan 2027, owner-approved art). gen_art.py FORMS now has a subfolder column
  and writes all 17 sets (src/ = snapped drafts; Tangela's greens pulled to Tangrowth's moss, raw drafts tangela_*_draft.png).
  FIRST STAGES (gen_species.py FORMS_2, ids 1642-1644, `SPECIES_EGG` 1651): GRIMER_CINDERHALL (Lv 38 -> Muk-C), TANGELA_CINDERHALL
  (knows RAZOR SNARE -> Tangrowth-C; learns it at 30), CHINCHOU_CINDERHALL (Lv 27 -> Lanturn-C); numbers from "species data
  drafts 3", level-up lists = the evolved form's moves below the evolution level. BATTLE FORMS (gimmick_forms/gen.py
  --forms=forms_cinderhall.py, ids 1645-1650): WEEZING_CINDERHALL_MEGA (holding a MOLTEN CORE SHARD; HEAVY METAL until
  MELTDOWN CORE exists), MAROWAK_CINDERHALL_MEGA (holding its THICK CLUB; FLASH FIRE until VIGIL PYRE), G-Max TANGROWTH /
  PARASECT / MUK / LANTURN Cinderhall with G-Max BARBWIRE (Grass, like Vine Lash) / SPOREFALL (Bug, like Befuddle) / OIL SURGE
  (Poison, like Malodor) / CHERENKOV (Dark, like Snooze); move names max 16 chars. gen.py now takes regional bases (`idtable`
  = the family's shared form table, `trigger` = a held item instead of a new stone, `art_done`). WILD (gen_night_wild.py FORMS,
  re-runnable; replaced species kept in tools/ashen/form_wild_slots.json): Skarmory-C Old Rail Bridge 15/30% (day/night),
  Weezing-C Furnace Tunnels 10/25, Grimer-C Floodgate Road 10/30, Parasect-C Mirewood + Route119 5/35, Tangela-C North Reach +
  Route115 10/25 and Tangrowth-C night 4, Old Cinderhall + Route116 Marowak-C 5/30, Weezing-C night 10, Porygon-Z-C night 15,
  Relay_Inside Porygon-Z-C night 15; water all day: Muk-C Spillway, Chinchou-C Halcyon Bay, Lanturn-C the seabed (~10%). Dawn /
  dusk use the day list. 12 MARCH VIGIL: AshenVigilSpecies (wild_encounter.c, TryGenerateWildMon) makes half of Old Cinderhall's
  land POKeMON Cinderhall Marowak on the Ashfall date (poke gAshenAshfallForce 1 to test). Headless: the three first stages as
  wild foes, both Megas from the FIGHT menu (Mega Ring + held item), the vigil's Marowaks by day. Not yet: rain boosts,
  Koffing / Paras / Rookidee / Cubone / Porygon first stages, the custom abilities, map sprites (forms look like their base).
- Fixed: tileset slots past a tileset's own tiles are cleared on load (DecompressTilesetDirectToVram, fieldmap.c): gTileset_Building
  has 502 of 512 tiles and some metatiles point past them, so they kept whatever the last screen left there. (A magenta Fern's
  lab on CONTINUE turned out to be a harness save with a stale saved map view: a save made in the lab on the game continues fine.)
- Fixed: the two failing edge tests in test/ashen_tilesets.c read cells of the old Saltgate (60 rows; now 44x52) and Old Rail
  Bridge layouts. Now: "Rustline strip uses look-alikes from the Old Rail Bridge" (Rustline 15,20 metatile 573 -> 517 seen
  from the bridge; Saltgate and the bridge meet on primary pieces only) and "the docks' forest carries on past the right edge"
  (Saltgate row 20, edge strip 198; sea past the south-east corner). `make check TESTS="Ashen"`: 95 of 95 pass.
- Fixed: OLD QUARTER GYM outline (playtest, Dec 2026, `tools/ashen/fix_oldquarter_gym_rims.py`, re-runnable): the
  autotiler had left pieces of vanilla Dewford's room frame floating in the dark (the stage's outer frame on row 0 /
  column 0, the double frame down column 17, frame corners 231 with a 20f stub under them, 207 / 20f stubs, 21b ticks).
  Only metatile ids change (collision kept). In this tileset 204 is a PLAQUE, not a corner: a wall block's left top end
  stays open, its right one gets 207.
- Done: BATTLE GIMMICKS + THE BATTLE FILE PAGE (Dec 2026). STORY: the four gimmicks are HALCYON field kit WREN lifts
  (data/scripts/ashen_gimmicks.inc): MEGA RING + Z-POWER RING + a Z-Crystal by starter (Ghostium / Poisonium / Fairium) +
  Normalium Z from Wren in the Rustline workshop after the depot (story 6, before Nadia's gym), TERA ORB + DYNAMAX BAND +
  Dynamax Candy x3 + MAX SOUP from Wren in the Kiln after Voss (story 14, before Bram's gym); Wren's UNCLE gives whatever a
  later save is missing (EventScript_AshenUncleGimmicks). Dynamax needs only the band (battle_dynamax.c gate),
  B_TERA_ORB_ALWAYS_CHARGED TRUE. KeyItemEarned lists the four for MON TOOLS. START in the FIGHT menu steps through every
  gimmick that can be used (off -> Mega / Z / Dynamax / Tera -> off; AshenNextPlayerGimmick, battle_controller_player.c:
  the engine itself only offers the first one). MAX SOUP = ITEM_MAX_SOUP 901 (Max Mushrooms icon, ItemUseCB_AshenMaxSoup:
  toggles the Gigantamax factor of a species with a G-Max form). Dynamax Candy ¥3000; Mega Stones ¥6000 and Z-Crystals
  ¥4000 (GetItemPrice fallback, item.c). The Lanternrow stall's clerk asks SUPPLIES / HALCYON SURPLUS (candy, soup, 18
  crystals, 82 non-legendary Mega Stones). TRAINERS: `tools/ashen/gen_gimmick_teams.py` (re-runnable, `--check`; RUN IT
  AFTER ANY TRAINER GENERATOR, after gen_newcomer_teams.py): one gimmick a fight for each leader from Nadia on (story +
  rematch), Corin (Tera Lanternrow, Mega Houndoom tower, Dynamax Tyranitar rim, Mega Tyranitar postgame), Calloway (Mega
  Metagross), Ilse (Mega Lucario / rematch Garchomp), the Elites (Mega Absol / Gengar / Abomasnow / Salamence) and Aurel
  (Dynamax Magnezone); a Z holder is checked for a move of its type. FIX: AI_FLAG_SMART_TRAINER includes SMART_TERA, which
  left every smart trainer's POKeMON its natural Tera type, so leaders Terastallized at random (Bram's Magcargo); a trainer
  POKeMON Terastallizes only with a "Tera Type:" line now (trainer_util.c). SUMMARY: CONDITION and MOVES are vanilla again
  (P_SUMMARY_SCREEN_IV_EV_INFO FALSE, no SELECT coverage, no move overview). Page 4 = BATTLE FILE (the hidden CONTEST
  MOVES slot, IS_ASHEN_KIT_PAGE; tilemap graphics/summary_screen/page_ashen_kit.bin from tools/ashen/gen_summary_kit_page.py):
  A cycles KIT (Dynamax Level pips, Gigantamax, Tera type, Mega stone, held Z-Crystal + the move it powers) / IVs (+ Hidden
  Power type) / EVs / BASE (+ EV yield) / MOVES (pow, acc, category, contact, priority beside the type icons) / COVERAGE
  (SELECT = fully evolved / every / team, START = abilities, L/R = bucket; list in the bottom box). Other views put two
  NOTES lines in the bottom box. Windows: view = sAshenCovWindow (823-1002), bottom box = windowIds[2] (617), header bars =
  windowIds[4] / [5] (722 / 760). Not reachable in SELECT_MOVE mode (max page = MOVES) or while moving moves.
  Headless: both hand-outs and the uncle path, a wild battle cycling Dynamax -> Tera -> off -> Tera (Terastallized), Bram's
  G-Max Centiskorch (no stray Tera), Max Soup on and off, the BATTLE FILE views on two POKeMON.
- Done: GRAPHICS NOTES (Dec 2026): docs/ashen_requiem/GRAPHICS.md = the short art-only version of these notes (look and
  colours, GBA size/palette rules, tints and day/night, palette tags in use, which generator owns which art, run-order
  rules, bringing in AI-tool art), about 8 KB so it fits in a paste. Keep it in step when art conventions change.
- Done: MEGA + GIGANTAMAX FORMS of Cinderhall species (30 Dec 2026, `tools/ashen/species/gimmick_forms/gen.py` + forms.py,
  re-runnable; art = Retro Diffusion drafts in gimmick_forms/src/, fronts + backs approved by the owner). SPECIES_<BASE>_MEGA /
  _GMAX = 1612-1619 after WEIRGEON (`SPECIES_EGG` 1620, pinned in save.c): MEGA LAMENTALON (Tinted Lens), CHARBROCK (Drought),
  TREADNOUGHT (Filter), PHAROPOD (Drizzle), +100 stats each; G-MAX HEARTHULK / KLAXOWL / OHMERON / WEIRGEON with new G-Max moves
  ASHFALL (Rock, traps; Melmetal owns "Meltdown") / SIREN (Psychic, confuses) / LIVE WIRE (Electric, paralyzes) / FLOODGATE
  (Water, -Speed), copies of vanilla G-Max moves added after G-Max Rapid Flow (LAST_MAX_MOVE moved). A form borrows its base's
  cry, icon, footprint and learnsets, no map sprite. Stones LAMENTALONITE / CHARBROCKITE / TREADNOUGHTITE / PHAROPODITE =
  items 902-905 (vanilla stone icons), HALCYON specimen cases from `tools/ashen/gen_mega_stones.py` on HOLLOW ROAD, HOLLOW WOOD,
  the OLD HIGHWAY, FLOODGATE ROAD (VAR_ASHEN_TOGGLES bits 5-8, FLAG_TEMP_13 / _14 on transition). Users (gen_gimmick_teams.py):
  OSRIC rematch (Golurkite moved off: Golurk holds Leftovers), HOLM, WREN's gym, JUNO & TAL rematch (Toxtricity no longer
  Gigantamaxes), CORM, VESTA, OKORO, SKYE rematch (Corviknight no longer Gigantamaxes), KOTA. gen_newcomer_teams.py keeps a Mega
  Stone and gimmick lines in full sets; add_species.py keeps the base's form-table lines (battle_forms()). Docs: the species
  notes' "Mega Evolutions and Gigantamax forms". Tests: test/battle/ashen_gimmick_forms.c. Headless: every form's front and back
  in battle, Drought / Drizzle on entry, a real Mega Evolution from the FIGHT menu (START) with the stone. hl `give SP LV ITEM`.
- Done: CINDERHALL FORM ABILITIES (2 Jan 2027, owner's implementation spec; numbers 322-328 after BRAMBLE, pinned in save.c; tests
  test/battle/ashen_cinderhall_abilities.c). FALLOUT AURA (Weezing-C slot 2): ENDTURN_ASHEN_FALLOUT (battle_end_turn.c, after the
  zones) takes 1/8 from every other non-Poison / Steel POKeMON while any weather or terrain is up. MYCELIAL NETWORK (Parasect-C
  hidden): heals 1/8 in Grassy Terrain or fog (FIRST_EVENT_BLOCK_ABILITIES). SLAG SCATTER (Skarmory-C hidden): Bramble with
  Stealth Rock. CHERENKOV GLOW (Chinchou-C / Lanturn-C hidden): +1 Sp. Atk on entry underwater, in a cave, in fog or outdoors at
  night (AshenCherenkovGlowLit; not covered by a test). BIT ROT (Porygon-Z-C hidden): 50% on a hit, the target's held item does
  nothing until it switches (volatile ashenBitRot, checked beside Embargo in GetBattlerHoldEffect). MELTDOWN CORE (Mega Weezing-C):
  counts as Neutralizing Gas everywhere the engine checks it + Stealth Rock on the foe's side on entry. VIGIL PYRE (Mega
  Marowak-C): Parental Bond's second hit at 35% (GetParentalBondModifier) + Flame Body's 30% burn on contact (the spec said
  "inflict Burn"; 30% is a guess, easy to raise). ASHFALL VEIL (329: sandstorm on entry like Sand Stream, Ghost / Dark x1.2 in sand) and HYDRO TURBINE
  (330: no entry hazards in IsBattlerAffectedByHazards, Water / Steel x1.3 in rain) go on MEGA LAMENTALON (was Tinted Lens)
  and WEIRGEON's hidden slot (was Marvel Scale; its G-Max form too): the spec's Mega Mournaven / Mega Weirgeon were never made. Species data edited in ashen_families.h (the generators skip species
  that exist) and in gen_species.py / forms_cinderhall.py for new runs.
- Done: AI FOR THE SIGNATURE MOVES + CORE SHARD (2 Jan 2027, owner's final systems checklist; tests test/battle/ai/ashen_ai.c).
  AI_CheckViability: PACKET LOSS +GOOD_EFFECT when the foe has more boosts than drops, -6 when more drops. EFFECT_TRICK /
  BESTOW scoring: a held CORE SHARD is -10 onto a foe radiation can't hurt (AI_AshenRadImmune, battle_ai_util.c: Poison /
  Steel, LEAD LINED, MAGIC GUARD, Lead-Lined Vest), +DECENT onto one it can. Smart-switching AI (ShouldSwitchIfBadlyStatused,
  secondary damage) switches a non-immune Core Shard holder out at <= 1/4 HP. ISOTOPE VENT vs Steel and SLAG BURST's
  first-turn hazard needed nothing: the damage calc and EFFECT_STONE_AXE scoring already cover them. Not built from that
  checklist: the Archive Field Unit (MON TOOLS covers it; its item name is now "Archive Field Unit", constants unchanged).
- Done: THE RADIO DIAL (2 Jan 2027, the checklist's Safe-House Radio, data/scripts/ashen_radio_channels.inc): the PIRATE
  RADIO (bag / SELECT, and hl `script 2`) opens EventScript_AshenRadioDial: LANTERN 88 (EventScript_AshenRadio, gen_radio.py),
  HALCYON CIVIC (story 0 / 7 / 15 / 23 / Champion), WEATHER (story 10+ storm + Geiger advisory; AshenAshfallDay = the 12 MARCH
  vigil advisory with SE_PIN), ENCRYPTED (static; from story 18 the STATIC's whisper; with the KEYCARD below tier 3 "CLEARANCE TOO LOW"
  and a broken fragment; at tier 3+ SE_SELECT + the SPIRE FEED / CORE SIPHON intercept, owner's call). Headless: menu, ENCRYPTED static, back to the field.
- Done: ILLUMINATE REWORK + WEATHER FORMS (2 Jan 2027). ILLUMINATE (every holder, owner's spec for Paras / Parasect-C): +20%
  accuracy (AccuracyCalc, beside Compound Eyes) on top of Gen 9's ignoring evasion; description "Sharper aim; sees past
  evasion." WEATHER FORMS (AshenWeatherFormSpecies, wild_encounter.c, before the vigil): in a thunderstorm / downpour a land
  list that has GRIMER-C turns 30% of its other rolls into it (Floodgate Road: ~37% by day, ~50% at night), in volcanic ash
  one with SKARMORY-C does the same (Burn-ending ash maps). Test in ashen_cinderhall_abilities.c (Illuminate only).
- Done: CINDERHALL FORM MAP SPRITES (2 Jan 2027, `tools/ashen/species/cinderhall_forms/gen_overworld.py`, re-runnable, `--preview out.png`):
  the 11 regional forms keep their base's overworld frames on their own palettes (graphics/pokemon/<base>/cinderhall/overworld_
  {normal,shiny}.pal: each base colour takes the form's battle colour at the same brightness rank), declared in the `// >>> ashen
  form overworld` block at the end of src/data/graphics/pokemon.h; OVERWORLD() in ashen_families.h points at them. Megas / G-Max
  have no map sprite. Headless: Grimer / Skarmory / Weezing / Marowak forms as followers.
- Done: CINDERHALL FIRST STAGES round 3 (2 Jan 2027; art = Retro Diffusion drafts, the owner said "Next" to my picks: Koffing A,
  Paras A, Rookidee B, Cubone A, Porygon A, Porygon2 B; backs drawn from the fronts; gen_art.py FORMS, gen_form_gfx.py FORMS,
  gen_overworld.py FORMS). gen_species.py FORMS_3, ids 1651-1656 (`SPECIES_EGG` 1657): KOFFING_CINDERHALL Poison/Steel (Lv 35 ->
  Weezing-C), PARAS_CINDERHALL Bug/Ghost (Lv 24 -> Parasect-C), ROOKIDEE_CINDERHALL Steel/Fire (the owner's drafts-3 numbers,
  Lv 26 straight to Skarmory-C: no Corvisquire form), CUBONE_CINDERHALL Ground/Ghost (Lv 28 -> Marowak-C), PORYGON_CINDERHALL
  (Up-Grade) -> PORYGON2_CINDERHALL (Dubious Disc) -> Porygon-Z-C, Electric/Ghost; stats of all but Rookidee are first drafts;
  FIELD_DEFAULTS covers Rookidee's missing anim fields. WILD (gen_night_wild.py FORMS): Old Rail Bridge Rookidee-C 15/25 +
  Skarmory-C night 5, Furnace Tunnels Koffing-C 10/20 + Weezing-C night 8, Mirewood / Route119 Paras-C 10/20 + Parasect-C night
  20, Old Cinderhall / Route116 Cubone-C 10/20 + Marowak-C 10 + Weezing-C 5 + Porygon-C 10 + Porygon-Z-C 5 at night, Relay_Inside
  Porygon-C 10 + Porygon-Z-C 5 at night. SAVE: the 80 custom DexNav search-level slots end at id 1652, so Rookidee-C, Cubone-C,
  Porygon-C and Porygon2-C have no search level (reads 0; AshenDexNavSearchLevelPtr returns NULL); save.c allows 8 past the
  slots and the save test only lets forms (GetBaseSpecies != species) go without one. Headless: all six fronts as wild foes.
  LEVELS (owner: lower): gen_night_wild.py FORM_LEVELS keeps first stages on late maps under their evolution level (Cubone-C
  22-26 in Old Cinderhall / Route116, Paras-C 18-22 in Mirewood / Route119); the places' own levels go in form_wild_slots.json
  ('label:area:i:lv') and come back on a re-run; the night-list test skips those places' levels.
- PP MAX DOUBLES PP (1 Jan 2027): CalculatePPWithBonus (pokemon.c) adds a third of the base per PP Up step (vanilla a fifth), so
  3 steps = 2x (Tackle 35 -> 70, 40 -> 80; pp fields are 7 bits, max 127). Nothing saved changes (ppBonuses keeps 0-3).
  PP Max description says so. Test test/ashen_pp.c.
- BIGGER BAG (1 Jan 2027, the owner started a new save): BAG_ITEMS_COUNT 60, BAG_KEYITEMS_COUNT 45, BAG_POKEBALLS_COUNT 30
  (include/constants/global.h; vanilla 30 / 30 / 16). SaveBlock1 grew 236 bytes to 15804 (flags 0x135C, vars 0x1488, dexSeen
  0x3684): saves from Build 46-52 NO LONGER LOAD. save.c's pins, test/save.c, save_layout_reference.txt ("Build 53"),
  hl.c OFF_FLAGS 4956 / OFF_VARS 5256 (rebuild hl; scratch play/hl5) and report_template.lua follow. Every older harness save
  (x10, fA, pg_burn ...) is dead: make new ones (play/x11 = ch0 + ch1c on the new ROM). Headless: new game to badge 1, 60
  kinds in the Items pocket, kept after save and reload.
- SAVE LAYOUT is locked to Build 53 (was Build 46, ROUND 44, commit 34539380): never move, resize or reorder a saved field,
  and add species only at the END of species.h / pokedex.h. Rules and where new species' Pokedex / DexNav data lives:
  `docs/ashen_requiem/save_layout.md`; after touching a saved structure run `python3 tools/ashen/check_save_layout.py`
  and `make check TESTS="Ashen save"`. Also fixed: the Hall of Fame ceremony froze at an EGG in the party (558f6f0b).
- Done: MOURNAVEN (ROUND 44, commit 2cdfffdd), the first original Cinderhall species: Ghost/Flying crow, species id
  1573, Pokedex No. 1026. Adding a species: `docs/ashen_requiem/cinderhall_species.md`; recipe
  `tools/ashen/species/mournaven/`; `make check TESTS="Ashen species"`. Also fixed: the summary screen's BASE view
  stayed on screen after a page change (6272022c).
- Done: THIRD ROW OF LAND PLACES (ROUND 44, commit 4816d5a1; it began as a test and was kept: 21 Cinderhall species live
  in the new row now, so it can no longer simply be reverted): every land list has 18 places, the classic twelve (16 16
  8 8 8 8 5 5 4 4 1 1 %) and a new row (4 4 2 2 2 2 %; place 12 + j takes its share from classic place j).
  `"classic_slots": 12` in the land field of wild_encounters.json. A list that names only the classic twelve is built
  with copies (`tools/wild_encounters/wild_encounters_to_header.py`) and spawns what it always did, roll for roll
  (`AshenLandSlotFromRoll`, src/wild_encounter.c). A new species goes AFTER the twelfth entry of a map's land list (skip
  a place with `{"species": "SPECIES_NONE"}`): MOURNAVEN = Hollow Road places 12 and 13 (8%), Murkrow keeps its own
  place. DexNav shows the land icons on two pages (page 2 = the third row; ShowLandPage, Dec 2026: they were shrunk to two thirds before, which looked broken), only on a map with more than twelve kinds
  (`LandRowsCompact`, src/dexnav.c). The daily outbreak picks from classic places 4-11; a lure mirrors the classic
  twelve. `make check TESTS="Ashen wild"` (test/ashen_wild_slots.c). A generator that rewrites Hollow Road's land list
  drops the crow: that test says so.
- Done: FOUR MORE CINDERHALL SPECIES (Dec 2026, commits 364ae026 + 6b53e049): PAPYRE (1574, No. 1027,
  Bug/Fire lantern moth, Old Highway lv 32-33), EMBADGER (1575, No. 1028, Ground/Fire hollow-log badger, Hollow Wood
  lv 44-45), PURRVEIL (1576, No. 1029, Steel/Normal camera cat, Spire Road lv 56-57), BEACONCH (1577, No. 1030,
  Water/Electric lighthouse snail, Floodgate Road lv 38-39). Single-stage, each in places 12 and 13 of its route's new
  row (8%), names and numbers first drafts, ids and Pokedex numbers pinned in src/save.c. A species is now three files
  in `tools/ashen/species/<name>/` (`src/` drawings, `art.py` = every graphic, `species.py` = data) plus shared
  `cinderlib.py`, `make_cries.py` and `add_species.py` (every source edit, re-runnable, in id order); MOURNAVEN keeps
  its own recipe, which no longer rewrites the shared files. Small pictures (map sprite, menu icon) are hand-drawn
  digit art in art.py. Also: a species with two places of the new row counts once for type-drawing abilities
  (`AshenIsLandSlotRepeat`, src/wild_encounter.c). Tests: `make check TESTS="Ashen"` (19). Cries were made without
  being heard. Notes: docs/ashen_requiem/cinderhall_species.md.
- Fixed: POKEDEX LINES past the page edge (Dec 2026, commit 756fd137). 43 lines of the rewritten entries were
  225-234 px wide (the page shows 224): `tools/ashen/gen_dex_entries.py` now wraps by pixel width as well as 42
  characters and re-wraps a hand-written entry that is too wide (only line breaks moved; LITWICK lost one word).
  `tools/ashen/check_desc_width.py` counted the apostrophe as 6 px (it is 3), which had made 17 more lines look too
  wide. The engine test "Species dex entries fit on Pokedex Screen" (test/text.c) passes now.
- Done: THE SECOND FOUR CINDERHALL SPECIES (Dec 2026, commit 527599e8): STRAWISP (1578, No. 1031, Grass/Fire chaff
  fox, Withered Walk lv 20-21), VITRELK (1579, No. 1032, Rock/Fairy glass stag, Glassfields lv 27-28), OHMERON (1580,
  No. 1033, Electric/Flying pylon heron, Pylon Walk lv 51-52), VOLEMBER (1581, No. 1034, Fire/Normal soot vole, Old
  Rail Bridge lv 12-13). Single-stage, places 12 and 13 of each route's new row (8%), names and numbers first drafts,
  pinned in src/save.c (`SPECIES_EGG` is 1582). OHMERON and VOLEMBER are the first Pokedex numbers past 1032: their
  seen / caught flags are bit 0 and bit 1 of SaveBlock2's `ashenDexSeen` / `ashenDexCaught` (checked in play: caught,
  saved, loaded on the dev and release ROMs). `add_species.py` measures Pokedex lines in pixels too. Tests:
  `make check TESTS="Ashen"` (21). TM17 from the BAG was taught to all four in play. Cries were made without being
  heard. Harness: Pylon Walk 12,6 is under PHIL's eyes (use 21,9); release ROMs have no mailbox, so drive them with
  `tap` only (`boot` writes the harness magic into RAM).
- Done: THE THIRD FOUR CINDERHALL SPECIES (Dec 2026, commit fcfda628): BOLLERMIT (1582,
  No. 1035, Water/Steel bollard crab, Saltgate Docks lv 5-6: the first one a new game meets), STOKROAK (1583, No. 1036,
  Fire/Ground bellows toad, Furnace Tunnels lv 27-28), NOCTALLY (1584, No. 1037, Ghost/Rock chalk bat with Levitate,
  Catacombs B1F + B2F lv 45-46; not Ghost/Flying because MOURNAVEN next door is), NEWTRON (1585, No. 1038, Ice/Poison
  coolant newt, Mirewood lv 67-68 in BOTH endings' lists: MAP_MIREWOOD and the Seal's MAP_ROUTE119). Single-stage,
  places 12 and 13 of each land list (8%), names / stats / typings first drafts, pinned in src/save.c (`SPECIES_EGG` is
  1586). Pokedex flags = bits 2-5 of SaveBlock2's first extra byte. A species with more than one land list has
  `homes=((map, lo, hi), ...)` in species.py instead of `home=` (`add_species.py`); a species for North Reach or Old
  Cinderhall needs the same pair (MAP_ROUTE115 / MAP_ROUTE116). Saltgate Docks has nine kinds, so its DexNav keeps two
  rows and the crab is the tenth icon. The crab's back draft came with a rust bollard: `clean_back()` in its art.py
  repaints it slate. Tests: `make check TESTS="Ashen"` (22). Cries were made without being heard. Harness: Saltgate
  has only 25 grass cells (count spawns from 15,11 / 34,42); the Catacombs need ITEM_STORM_LANTERN (881) in the bag
  to be lit; a mailbox `item` sent while a battle is starting is lost (set flag 0x26E first, then `count` it).
- Fixed: GEIGER COUNTER + REPEL CENSER went out on CONTINUE, Fly (Signal Flare), an escape rope (Miner's Line),
  Teleport and a whiteout (Dec 2026, commit ca117fcd). VAR_ASHEN_TOGGLES is var 0x406E, which
  the engine also knows as FireRed's VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE (include/constants/vars_frlg.h is
  included in every build), and src/overworld.c cleared it in five places whatever the build. The writes go through
  `ResetSafariZoneEntranceScene` now (FireRed builds only); `test/ashen_toggles.c` (make check TESTS="Ashen" = 24).
  RULE: before giving an Ashen var a number, look the number up in vars_frlg.h and grep src/ for the FireRed name
  (FireRed FLAG names are defined as 0 in this build, so they are harmless; var names are not). All 65 Ashen vars
  were checked: no other one is written by shared code.
- Done: HAWSER, the new-creatures NPC (Dec 2026, commit dbaaaf99; `tools/ashen/gen_newcomers.py`,
  re-runnable, run after gen_saltgate / gen_halls, then check_text.py). The old mooring man on SALTGATE DOCKS' quay
  (39,44: above the bollard at 39,45, beside the first tall grass, where BOLLERMIT lives; LOCALID_DOCKS_HAWSER,
  EXPERT_M, faces down). First talk = the bollards that walked off, "nobody saw the like before the ASHFALL", his
  mooring book (VAR_ASHEN_TOGGLES bit 2 = met him). Every talk = how many of the new kinds are CAUGHT (getcaughtmon)
  and a rumour about the first one not caught whose home the story has opened (KINDS, in this order: Bollermit 0,
  Volember 4, Strawisp 7, Vitrelk 11, Slagapace 11, Stokroak 13, Papyre 15, Treadillo 15, Beaconch 20, Mournaven 23,
  Embadger 23, Noctally 24, Ohmeron 26, Purrveil 30, Newtron 39, Klaxowl 39, Ferrocur 39; a route's second creature
  is told only once its first is caught); he describes each creature and never names it, so a rename changes nothing.
  All open ones caught: "that's every one the boats have brought word of"; all of them: the last page; + a BURN / SEAL line after
  the Requiem. His reward, ledger line and medal came later (see THE FOUR THAT GROW UP below); a grown form shares
  its first form's row in KINDS. A NEW SPECIES NEEDS A ROW IN KINDS (the script refuses to run without it;
  add_species.py prints a NEXT line). Script between `@ >>> newcomers` / `@ <<< newcomers` in SaltgateDocks/scripts.inc.
  Harness: a release ROM has no "free" flag (hl reads it from the harness struct), so read the screen instead
  (parchment share of the message-box area: `has_box` in the scratch r3.py); 300 frames a box at MID text speed.
- Done: THE FOURTH FOUR CINDERHALL SPECIES (Dec 2026, commit 63a482fd): TREADILLO (1586,
  No. 1039, Ground/Steel tread armadillo, Old Highway lv 32-33), KLAXOWL (1587, No. 1040, Psychic/Flying siren owl,
  North Reach lv 67-68 in BOTH endings' lists: MAP_NORTH_REACH and the Seal's MAP_ROUTE115), SLAGAPACE (1588, No. 1041,
  Fire/Rock slag tortoise, Glassfields lv 27-28), FERROCUR (1589, No. 1042, Steel/Dark rail hound, Old Cinderhall
  lv 67-68 in both lists: MAP_OLD_CINDERHALL and MAP_ROUTE116). Single-stage, names / stats / typings first drafts,
  pinned in src/save.c (`SPECIES_EGG` is 1590). Pokedex flags = bits 6-7 of SaveBlock2's first extra byte and bits 0-1
  of the second. NEW: A ROUTE'S SECOND CINDERHALL SPECIES. `add_species.py` appends its two entries after the first
  one's, so TREADILLO (behind PAPYRE) and SLAGAPACE (behind VITRELK) sit on places 14 and 15 = 2% + 2%, half as
  common; they take 2 rolls each from classic places 2 and 3 (the twelve become 16 16 8 8 10 10 5 5 4 4 1 1). A third
  would take places 16 and 17; there is no room for a fourth. DexNav shows both in the third row. FERROCUR learns JAW
  LOCK at 45 on purpose (a wild one's last four moves must not trap the player). Its lens eye is painted in art.py on
  two palette entries of its own. Tests: `make check TESTS="Ashen"` (26). Cries were made without being heard.
  Counted in play (dev ROM): Treadillo 19 of 421 wild POKeMON on the Old Highway (4.5%), Slagapace 20 of 449 (4.5%),
  Klaxowl 75 of 1091 (6.9%), Ferrocur 160 of 1684 (9.5%). Harness: Glassfields has NO tall grass (its encounters
  are on deep sand); catching a lv 68 one gives enough Exp. to evolve SHROODLE, and a mailbox `save` sent during the
  evolution scene is never run (wait until the harness frame counter at gAshenHarness+20 moves again).
- Done: THE LAST SEVEN CINDERHALL SPECIES + TWO NEW WATER PLACES (25 Dec 2026, commit e7206fba, pushed). Land: HEARTHULK
  (1590, No. 1043, Rock/Fighting Core warden, the Undertow lv 68-69), TOPIARCHIN (1591, No. 1044, Grass/Ground hedge
  hog, Withered Walk lv 20-21, the route's SECOND species behind STRAWISP = places 14 and 15), SCARABLOOM (1592, No.
  1045, Bug/Grass dome beetle, Spire Road lv 56-57, second behind PURRVEIL), REDACRANE (1593, No. 1046, Dark/Flying
  shred crane, Relay_Inside lv 68-69). Water: GASKEEL (1594, No. 1047, Water/Poison pipe eel, Floodgate Road's canal lv
  41-43), NETTLEBUOY (1595, No. 1048, Water/Fairy float jelly, Halcyon Bay lv 64-66), PINGLER (1596, No. 1049,
  Water/Steel recorder angler, MAP_HALCYON_BAY_UNDERWATER + MAP_SUNKEN_INTAKE lv 64-66). Single-stage, names / stats /
  typings first drafts, pinned in src/save.c (`SPECIES_EGG` is 1597). Pokedex flags = bits 2-7 of SaveBlock2's second
  extra byte and bit 0 of the third (24 of 80 custom species, 17 of 96 extra numbers used). THE WATER LIST HAS 7 PLACES:
  the classic five (56 26 5 4 1 %) + two new ones (4 4 %); place 5 takes its 4 from place 0, place 6 from place 1 (pairs
  keep 60 / 30). `"classic_slots": 5` in the water field of wild_encounters.json; a list that names only five is built
  with copies and gives what it always did, roll for roll (`AshenWaterSlotFromRoll`; land and water share
  `AshenSlotFromRoll` / `AshenIsSlotCopy` / `AshenIsSlotRepeat` in src/wild_encounter.c). `water_homes=((map, lo, hi),
  ...)` in a species.py = both new places (8%); a water list has room for ONE Cinderhall species; fishing lists are
  untouched. DexNav: a map with a sixth water kind draws the water icons full size, 21 px apart, in the same box
  (`WaterRowCompact`, src/dexnav.c). HAWSER has 24 kinds (Topiarchin 7, Gaskeel 23, Scarabloom 30, Nettlebuoy 31,
  Hearthulk / Redacrane / Pingler 39). Tests: `make check TESTS="Ashen"` (30). Cries were made without being heard.
  Counted in play (dev ROM): Hearthulk 11 of 103, Redacrane 10 of 98, Topiarchin 2 of 86, Scarabloom 6 of 144, Gaskeel 8
  of 49, Nettlebuoy 7 of 116, Pingler 4 of 17 in the Intake and 1 of 17 on the seabed. The seabed is a thin place to
  hunt for EVERY species there (21 seaweed cells on the whole map; a DexNav search there mostly says "couldn't be found
  nearby"): Pingler's better home is the Sunken Intake (lit by the STORM LANTERN; a DexNav search from the raft works
  there and on the canal). ROM: 95.4% of 32 MB used, 1.48 MB free; a species costs about 13 KB. Harness: warping onto a
  water cell puts the player on the raft (an underwater map: diving); DUCKY the stray Psyduck on Floodgate Road is
  counted by w1.py as a wild one; the first spot of a w1.py run still shows Hollow Road's objects; the party menu comes
  back from a summary with the action menu open (press B before moving on); the undertow has wild POKeMON only from
  story 39. Free land list left: the Sunken Intake's. Drafts not used: the second Core warden draft (9b).
- Tester kit Build 47 = ROM of commit e7206fba (SHA-1 b8ee90874151bcb9eb943d1f1b96c59ee15c684f; rebuilt 25 Dec 2026).
  New in it since Build 46, among other things: all 24 Cinderhall species, HAWSER, the third land row and the two new
  water places, the Geiger Counter / Repel Censer fix, the Pokedex line fix, and the playtest fixes of de5421c0. Patch
  AshenRequiem.bps 26,351,685 bytes (make_bps_nobase.py). CHECKED ON THE REAL CLEAN EMERALD ROM (the owner attached it;
  size, CRC32 1F1C08FB and SHA-1 f3ae0881... match): RomPatcher.js accepts the base in strict mode and
  `tools/ashen/make_bps.py --apply` gives the kit ROM byte for byte (make_bps.py with the real base would save only 14
  KB, so the kit keeps its patch). The kit's Bug Reporter/AshenReport.lua = tools/ashen/AshenReport.lua of commit
  5ba28488 ("Reporter: AshenReport.lua for Build 47", pushed). GitHub's ashen-requiem is at e3f20e33 ("Notes: all 24
  Cinderhall species are in the Build 47 kit": the two notes files' first-build columns say Build 47 now), which still
  builds the same ROM. The tester changelog page has its Build 47 section (25 Dec 2026: the 24 by place in two tables,
  then New / Handy / Fixed / Kit). START HERE.txt lists the 24 by place. Not sent to testers. Still open: the reporter
  has never run in a real BizHawk or mGBA; cries never heard.
- Done: THE FOUR THAT GROW UP, HAWSER'S REWARD, THE NEW KINDS ON TEAMS (25 Dec 2026, commits 69252b3d, 36af7586,
  07068d7e, pushed). The four kinds a player meets first evolve by level: BOLLERMIT -> CAPSTANCER (1597, No. 1050,
  Water/Steel) at Lv 22 with ANCHOR SHOT, VOLEMBER -> MARMOLDER (1598, No. 1051, Fire/Normal) at Lv 28 with FIRE PUNCH,
  STRAWISP -> STUBBLAZE (1599, No. 1052, Grass/Fire) at Lv 34 with MYSTICAL FIRE, TOPIARCHIN -> MAZEQUILL (1600,
  No. 1053, Grass/Ground) at Lv 36 with HORN LEECH. Names / stats / levels first drafts, pinned in src/save.c
  (`SPECIES_EGG` is 1601). Pokedex flags = bits 1-4 of SaveBlock2's third extra byte (28 of 80 custom species, 21 of 96
  extra numbers used). A grown form has no wild home and hatches as its first form. In its species.py:
  `evolves_from=(BASE_CONST, level)` and a level-0 move first in the level-up list (learned on evolving);
  `add_species.py` adds the `.evolutions` line to the first form. cinderlib: `flare()` (a second frame from flame
  pixels), `best_icon()` (the menu-icon palette with the least error). Art: $0.90 in Retro Diffusion (four fronts, four
  backs, one reroll: the first marmot front had flames on its head and back, too close to an existing POKeMON).
  HAWSER counts KINDS (24): a kind is in his book once its first OR grown form is caught (`AshenNewcomersCount`,
  src/ashen_newcomers.c; the list src/data/ashen_newcomers.h is written by gen_newcomers.py). With all 24 he gives the
  OVAL CHARM once (VAR_ASHEN_TOGGLES bit 3 = paid). FIELD JOURNAL: ledger line THE NEW KINDS (special
  AshenNewcomersCaught), medal 69 MOORING BOOK.
  TEAMS: `tools/ashen/gen_newcomer_teams.py` (re-runnable; RUN IT AFTER ANY TRAINER GENERATOR, like
  gen_npc_portraits.py) swaps one POKeMON on 44 teams: 21 route trainers on or beside each creature's home (first forms
  near home, grown forms on later routes, none in the opening chapter), 12 postgame-area trainers (one in each ending's
  cast; the Undertow's two have full sets), the ten leaders' rematch teams + WREN (full sets; OSRIC's MOURNAVEN is
  Sassy for his Trick Room). STORY FIGHTS ARE NOT TOUCHED. A mid-game rematch raises a first form past its level and it
  comes back evolved. Tests: `make check TESTS="Ashen"` (37); test/ashen_teams.c compiles the game's real teams from
  src/data/trainers.h (a test build has its own small gTrainers). Harness: hl `script 4` plays the cry of the species
  in VAR_0x8004 with the music faded out. Checked in play (dev + release ROMs): the four evolution scenes with the move
  learned, fronts / backs / shinies / Pokedex pages / followers, HAWSER at 23 and 24 kinds, the ledger line, the medal,
  DALE, MARCEL, CORM, SKIFF, DEX's rematch, DALE's mid-game rematch. Cries were made without being heard (two cry
  reels went to the owner: the 24, and the four grown forms). Harness lessons: the fA test save is STORY 23 (set var
  0x408B to 39 and an ending flag for postgame tests; clear FLAG_HIDE_DEX_IN_GYM 0x2B to find DEX in his gym; give a
  lv 100 lead before a rematch); the summary drops its "Evolves at" line when "<Nature> nature, met at LvN," is wider
  than 140 px (Bashful and other long names).
- Tester kit Build 47 REBUILT AGAIN (25 Dec 2026) = ROM of commit dda0c455 (SHA-1
  c5ac6101bab3fd6fb9e7cf322056a60d3318eef3): the kit above + the four grown forms, HAWSER's reward and the teams. Patch
  AshenRequiem.bps 26,397,377 bytes, checked on the real clean Emerald ROM (RomPatcher.js strict mode and
  `make_bps.py --apply` give the kit ROM byte for byte). A Build 46 save and a save made by the earlier Build 47 kit ROM
  both load. tools/ashen/AshenReport.lua = the kit's file (commit dda0c455). Checklist: 415 lines (it had stopped at
  ROUND 32; 53 lines added for ROUNDS 33-44, Builds 46-47 and this round); tester guide and the changelog's Build 47
  section updated. Not sent to testers. The opening (new game to the first badge) was played on the Build 47 code and
  on the kit ROM: no bug. Balance note for the owner: a SHROODLE starter's SCRATCH cannot hurt CORIN's LITWICK (ACID
  SPRAY does), and BOLLERMIT's Defence is high for level 5.
- Done: THE BUG REPORTER IN REAL EMULATORS (25 Dec 2026, commit 70a6b63c). Until now AshenReport.lua had only run
  against a mocked API. mGBA 0.10.2 and 0.11.0 and BizHawk 2.11.1 / 2.9.1 (on Mono) run in the workspace
  (`tools/ashen/realemu/`: README.md, mg.py, bz.py, `kitcheck.py LUA [mgba|bizhawk|both]`). Found: the L+R+SELECT
  combo also pressed those buttons in the game (L first = you RAN from a wild battle). Reporter v2
  (`tools/ashen/report_template.lua`, gen_report_lua.py, AshenReport_HOW_TO_USE.txt) keeps a short ring of
  in-memory savestates and goes back to just before the combo. kitcheck: ALL PASS on mGBA 0.10.2 / 0.11.0 and
  BizHawk 2.11.1; BizHawk 2.9.1 passes the field checks; BizHawk 2.8 could not be run here (the guide should say
  2.9 or newer). tools/ashen/AshenReport.lua in the repo is still the Build 47 kit's v1 file: regenerate it when
  the kit is rebuilt.
- Done: TEN MORE THAT GROW UP + THE NAMES-AND-STATS PASS (25 Dec 2026, commit b088ac47; release ROM SHA-1
  f0584aa29ead83103fc3c1b8a7165a55f7f9ce88 = the owner's test ROM AshenRequiem-families-test.gba).
  TEN MORE FAMILIES, each by level with one move learned on evolving: VITRELK -> VITRIARCH (1601, No. 1054, Lv 38,
  MIRROR SHOT), SLAGAPACE -> FURNAPACE (1602, 1055, Lv 40, HEAT CRASH), STOKROAK -> SMELTOAD (1603, 1056, Lv 38,
  SCORCHING SANDS), PAPYRE -> PYRIGAMI (1604, 1057, Lv 42, AIR SLASH), TREADILLO -> TREADNOUGHT (1605, 1058, Lv 42,
  HIGH HORSEPOWER), BEACONCH -> PHAROPOD (1606, 1059, Lv 46, FLASH CANNON), GASKEEL -> MORAYDUCT (1607, 1060, Lv 48,
  POISON JAB), MOURNAVEN -> LAMENTALON (1608, 1061, Lv 50, DARK PULSE), EMBADGER -> CHARBROCK (1609, 1062, Lv 50,
  SUPERPOWER), NOCTALLY -> CHALKULA (1610, 1063, Lv 50, LEECH LIFE). Pinned in src/save.c (`SPECIES_EGG` is 1611).
  Pokedex flags = bits 5-7 of SaveBlock2's third extra byte and bits 0-6 of the fourth (38 of 80 custom species,
  31 of 96 extra numbers used). Ten stay single-stage: OHMERON, PURRVEIL, SCARABLOOM, NETTLEBUOY, SONANGLER,
  NEWTRON, KLAXOWL, FERROCUR, HEARTHULK, REDACRANE.
  THE PASS (the owner said: change both, show after; every number is a first draft and can be reversed): FIRST
  FORMS are first stages now (totals 325-410 rising with their route, catch rate 90-190, Exp. 0.2 x total, 1 EV,
  a rare held item at 5%); GROWN FORMS total 490-520 (the first four came down a little; Exp. 0.35 x total, 2
  EVs); BOLLERMIT evolves at Lv 24 (was 22); the ten single-stage ones keep their numbers and get a rare held
  item; PINGLER IS RENAMED SONANGLER (it was one letter from an existing name; id 1596 and No. 1049 unchanged, a
  caught one keeps the old name as a nickname; folders, constants and cry renamed). A FAMILY SHARES ITS GROWTH
  RATE, gender ratio and types (test): a POKeMON keeps its Exp. when it evolves. Nothing of this is in a save.
  Before and after, per species: docs/ashen_requiem/cinderhall_species.md ("The names-and-stats pass").
  TOOLS: `add_species.py --refresh [--check]` rewrites a species' data block, level-up list and teachable list
  from its species.py (`--check` says "0 of 38 species differ" on a clean tree); new species.py keys `item_rare`,
  `item_common`, `back_y_note`, `cry_drive` (lifts a cry that measures quiet: PAPYRE's and PURRVEIL's were under
  95% of the stock cries); MOURNAVEN has a species.py too. cinderlib: holes / fill_holes, swapped, centred /
  padded, headroom / rise (`step()` drops the top row of art that reaches row 0). Art: 24 Retro Diffusion
  pictures, $2.40 (balance $17.56), the FIRST FORM as the one reference image; when the prompt also kept its pose
  the result was nearly the reference again (tortoise, armadillo, snail rerolled with a new pose and feature).
  HAWSER: gen_newcomers.py re-run (24 kinds, 14 with a grown form). TEAMS (gen_newcomer_teams.py, 49 swaps; a
  row's leaving POKeMON may be a tuple): VANESSA's VITRIARCH (Floodgate Road), DORAN's FURNAPACE and MARIS's
  MORAYDUCT (Pylon Walk), HOLM's CHARBROCK and ROOK's CHALKULA (Spire Road); the rematch teams of BRAM (SMELTOAD),
  VESPER (PYRIGAMI), JUNO & TAL (PHAROPOD), OSRIC (LAMENTALON) and WREN (TREADNOUGHT). Story fights untouched.
  Tests: `make check TESTS="Ashen"` (39; test/ashen_teams.c reads the evolution levels from the game's own data).
  The wider engine run has the same six known failures as before (four text widths, two test-runner timeouts).
  ROM: 96.3% of 32 MB used, 1.25 MB free.
  Checked in play (dev + release ROMs): the ten as wild foes with their shinies, back pictures, summaries with
  the BASE view, Pokedex and size pages, followers, all ten evolution scenes with the move learned and BOLLERMIT
  at Lv 24, HAWSER at 23 and 24 kinds with ten kinds caught only as grown forms, the five route trainers,
  VANESSA's mid-game rematch (her VITRIARCH came back at Lv 50), and by buttons on the release ROM: a save made
  by the Build 47 kit ROM, a save with a BOLLERMIT ("Evolves at Lv24."), a dev save with three grown forms.
  Cries were made without being heard (a third reel went to the owner: the ten, then PAPYRE and PURRVEIL).
  NOT IN A KIT: the Build 47 kit is still ROM c5ac6101.
  Harness lessons: clear a trainer's flag AFTER the warp to its map; a first form at Lv 47+ needs `wild 242 100`
  (a Lv 100 BLISSEY) to gain a level in one battle; advw always forgets the first move, so a form that learns a
  move at the level it evolves at can end without its evolution move (in play the player chooses); the fA save's
  party is 3; `sed` on CLAUDE.md is refused even to read (use grep or the Read tool).
- Tester kit Build 47 REBUILT A THIRD TIME (25 Dec 2026) = the release ROM above (SHA-1
  f0584aa29ead83103fc3c1b8a7165a55f7f9ce88): the kit before + the ten new grown forms, the names-and-stats pass and
  reporter v2. Patch AshenRequiem.bps 26,525,183 bytes, checked on the real clean Emerald ROM. tools/ashen/AshenReport.lua
  = the kit's file. Guide, checklist and the changelog's Build 47 section updated (BizHawk 2.9 or newer). Not sent
  to testers.
- Done: STARTER REBALANCE (25 Dec 2026, commit c14a9f89; `docs/ashen_requiem/starters.md` has the before / after).
  LITWICK evolves at Lv 22 (was 41) and LAMPENT at Lv 40 or with a DUSK STONE (was the stone only); the line learns
  FLAME BURST at 26 and CHANDELURE learns FLAMETHROWER on evolving. SHROODLE evolves at Lv 30 (was 28) into a stronger
  GRAFAIAI (485 -> 515: 73 / 105 / 70 / 80 / 77 / 110), BITE is its first move, DIG comes at 16 and KNOCK OFF on
  evolving. TINKATINK's line is unchanged (it was the yardstick). CORIN's pier teams: against LITWICK a Lv 4 TINKATINK,
  against SHROODLE a LITWICK holding an ORAN BERRY, against TINKATINK a LITWICK with NIGHT SHADE; every starter's first
  move works now. Real pier fights on the dev ROM: 37, 37 and 40 wins of 40. Summary screen: the first memo row falls
  back to the narrow font when it is too wide, so the "Evolves at ..." line is never dropped, and a level-or-item
  evolution reads "Evolves at Lv40 or by item.". `tools/ashen/starter_matchups.py` = a type tally against the 80
  leader / Elite / Champion POKeMON. Tests: `test/ashen_starters.c`. Harness: hl `script 5` = the pier fight
  (EventScript_AshenHarnessPier). Test POKeMON over the level cap disobey: set flags 0x86D, 0x86E, 0x20, 0x21, 0x87F.
- Done: SIGNATURE MOVES AND ABILITIES (25 Dec 2026, commit b8575590). Seven moves, numbers 848-854 at the END of the
  ordinary moves (`MOVE_DIRGE` ... `MOVE_STUBBLE_BURN`, before the Z-Moves; pinned in src/save.c: never renumber one
  that has been in a played build), each an existing effect under a new name with a borrowed animation: DIRGE
  (MOURNAVEN line: Ghost, twice as strong after an ally fainted), REDACT (REDACRANE: Dark, the foe's last move loses
  3 PP), SCRAM (HEARTHULK: Rock, wipes the foe's stat changes), DERAIL (FERROCUR: Steel, moves last, throws the foe
  out; a wild one does not have it), COOLANT LEAK (NEWTRON: Ice, 30% bad poison), KLAXON (KLAXOWL: Psychic sound,
  double on a sleeper and wakes it), STUBBLE BURN (STRAWISP line: Fire, burns the terrain away). Two abilities, 320
  and 321: LEAD LINED (SLAGAPACE line, NEWTRON, HEARTHULK, WEIRGEON: radioactive held items do it no harm;
  `AshenIsLeadLined`, src/battle_hold_effects.c) and BRAMBLE (TOPIARCHIN line: a physical hit lays SPIKES on the
  attacker's side; src/battle_util.c). Boss sets: OSRIC's rematch LAMENTALON has DIRGE, NADIA's FERROCUR DERAIL,
  FERN's MAZEQUILL BRAMBLE, CORM's HEARTHULK a MOLTEN CORE SHARD with LEAD LINED and SCRAM (gen_newcomer_teams.py
  rewrites a full set that changed). Tests: `test/battle/ashen_signatures.c` (18); the engine's animation leak tests
  pass for the seven (scratch tree only: ANIM_TEST_START/END_MOVE and T_SHOULD_RUN_MOVE_ANIM in all_anims.c). Adding
  one: docs/ashen_requiem/cinderhall_species.md, "Signature moves and abilities".
- Done: WEIRGEON, the spillway sturgeon (25 Dec 2026, commit 6bad1892): id 1611, No. 1064, Water / Dragon, 100 / 100 /
  110 / 60 / 80 / 55 (505), Battle Armor / Lead Lined / hidden Marvel Scale, single-stage, the Spillway's water places
  5 and 6 (8%, lv 64-66). `SPECIES_EGG` is 1612. Pokedex flag = bit 7 of SaveBlock2's fourth extra byte (39 of 80
  custom species, 32 of 96 extra numbers used). HAWSER HAS 25 KINDS now (row WEIRGEON, story 31, after the jelly);
  `gen_journal.py` reads the ledger's total from `gen_newcomers.KINDS` (re-run it after adding a kind). ENGINEER KOTA
  (the Spillway's MOST WANTED signatory) fields one for his KINGDRA (gen_newcomer_teams.py POSTGAME row; gen_wanted.py
  writes his own team back, so run the teams script after it). Art: $0.20 in Retro Diffusion (balance $17.36). Seen in
  play: 15 of 238 wild POKeMON on the Spillway's water, wild / shiny / back, summary, Pokedex pages, follower, DexNav's
  compact water row, a catch with a real ball, the save, and a Build 46 save, a Build 47 kit save and that save
  loading on the release ROM. Cry made without being heard. Tests: `make check TESTS="Ashen"` (76); the wider engine
  run has the same six known failures. ROM of commit 645b877a: release SHA-1
  792d9bf16c5b46dbcd58ee9dfddf99b0ea9848f8, 96.05% of 32 MB used. NOT IN A KIT: the Build 47 kit is still ROM f0584aa2.
- Tester kit Build 47 REBUILT A FIFTH TIME (28 Dec 2026) = release ROM of commit 44b7776c (SHA-1
  2a3b8432ed9479465de1492c7aee86acb03210e5): the kit before + the grey robes, OPTION > NAMES, the Old Quarter gym
  outline fix and the DexNav LAND pages. Patch AshenRequiem.bps 26,526,405 bytes (make_bps.py with the real clean
  Emerald base, `--apply` gives the ROM byte for byte). BUILD THE KIT'S RELEASE ROM WITH `make release
  USE_LTO_ON_RELEASE=0`: an LTO map has no per-file sections and gen_report_lua.py stops (KeyError ('script', 'bss')).
  gen_report_lua.py reads pokeemerald.gba / .map: copy the release pair over them, run it, put the dev pair back.
  kitcheck (mGBA 0.10.2) passed with a postgame save as play/dale.sav (its field check names the old Old Rail Bridge
  save, so it reads FAIL on another save; the report itself was right); no wild-battle fixture. A story-39 save from an
  earlier build loads. Kit = bps, START HERE.txt, guide + passwords PDFs, checklist .xlsx (438 lines), Bug Reporter.
  Not sent to testers.
- Tester kit Build 47 REBUILT A SIXTH TIME (30 Dec 2026) = release ROM of commit 568a3b0b (SHA-1
  a3cca86ced86ba19c70c4cdad4e7fb4eb2796a0f, 96.18% of 32 MB): the kit before + map sprites in their battle pictures'
  colours, the sprite-colour / night / DexNav / Nadia's-gates fixes, MON TOOLS Add items, the battle gimmicks in the
  story + BATTLE FILE page, and the Mega / Gigantamax forms. Patch AshenRequiem.bps 26,557,010 bytes (make_bps.py with
  the real clean base, `--apply` gives the ROM byte for byte). tools/ashen/AshenReport.lua = the kit's file. kitcheck
  in the real mGBA 0.10.2: the report is right, the field check reads FAIL only because dale.sav is the postgame save
  (as on 28 Dec); BizHawk was NOT re-run (the workspace's BizHawk install and the `tester` user are gone). A save of the
  28 Dec kit ROM loads (headless, party intact). Checklist 456 lines (18 new, the five COVERAGE / BASE / summary lines
  now name the BATTLE FILE); guide, changelog's Build 47 section and START HERE.txt updated; passwords PDF unchanged.
  Kit folder /home/claude/kit48. Not sent to testers.
- Done: EXPANSION 1.18.0 (30 Dec 2026, merge 03c77dba on side branch ashen-1.18, fast-forwarded into ashen-requiem).
  Merged with `git merge expansion/1.18.0` (tag fetched from rh-hideout; never push or open anything there). 20 files
  conflicted, resolved keeping our hooks beside upstream's: sprite.c AddSpriteCopyRequest now takes upstream's
  compressedFast + index (newest request per VRAM spot still wins), the Safari rework removed the FireRed var 0x406E
  clears (our ResetSafariZoneEntranceScene is gone; FireRed var names are 0 in an Emerald build now), whiteout keeps the
  landlady scene after upstream's Safari check, the box sort messages after upstream's list, summary ability text under
  BXPY_ShouldHideEnemyAbility. 1.18 renames we hit: ObjectEventGraphicsInfo `.compressed` -> `.compressionMode =
  OBJECT_EVENT_COMPRESSION_NONE` (gen_flames.py / gen_sirens.py write it now), PARTY_NOTHING_CHOSEN -> PARTY_SLOT_CANCEL
  (scripts and generators), PartyMenuInternal chooseHalf -> chooseNumber, GET_BASE_SPECIES_ID -> GetBaseSpecies,
  gEnemyParty -> gParties[B_TRAINER_OPPONENT_A] (gen_report_lua.py falls back to gParties + 600 / gPartiesCount + 1),
  TryHideLastUsedBall -> TryHideLastUsedBallAndBattleInfoMenu, BattleScript_ItemPopUp_Scripting -> ItemPopUpScripting,
  MOVE_EFFECT_CONFUSE_SIDE / PARALYZE_SIDE -> MOVE_EFFECT_CONFUSION / PARALYSIS + `.onSide = TRUE`, NamingScreenTemplate
  lost `.unused`, trysetspikes is gone (BRAMBLE sets spikesAmount + PushHazardTypeToQueue in C like Toxic Debris), a
  case fallthrough needs `[[fallthrough]];` (-Wimplicit-fallthrough), `typeof` can't take a bit-field (cast in tests).
  Configs: OW_GFX_COMPRESS = OGC_NONE (new enum; was FALSE), B_TERA_ORB_ALWAYS_CHARGED TRUE kept, B_INFO_ENABLED FALSE
  (upstream's Battle Info opens on L, our run-from-wild key; START is our field info): ask the owner before turning it
  on. 1.18 adds errorf checks that stop a DEBUG build: applymovement on an object not spawned (scenes move people still
  off screen, e.g. the Skyway car's second agent) is a DebugPrintf now (scrcmd.c), and EventSnippet_RevealTrainer skips
  when VAR_LAST_TALKED is 0 (battles a scene starts). Release builds compile errorf out. check_save_layout.py accepts an
  integer -> enum change with the same bits (Apprentice moveSlot u8 -> enum MoveSlot). Credits: PAGE_ASHEN_ENGINE =
  "Based off RHH's / pokeemerald-expansion 1.18.0 / github.com/rh-hideout/ / pokeemerald-expansion / and all its
  contributors" (README's request), PAGE_ASHEN_ENGINE_2 = pret's decompilation + the stat editor. On a future update,
  change the version line in src/data/credits.h. ROM 94.5% of 32 MB (was 96.2%). Checked: build, Ashen tests (92 pass,
  the 2 known edge tests fail as before), save layout, check_maps, the full regression (/home/claude/play/x9 = x8 on the
  new ROM: new game to the Requiem, both endings' postgames, every postgame log line the same as x8's), a 28 Dec kit save
  on the release ROM, the credit pages. Not new in play: 1.18's Battle Info, Rock Smash items, mining game are off.
- Tester kit BUILD 48 (30 Dec 2026) = release ROM of commit 126d08b3 (SHA-1 df8a07c38de912f914b4206def3fbe5d94ced17a),
  the first kit on expansion 1.18.0. Patch 26,588,555 bytes (make_bps.py with the real clean base, --apply byte for byte).
  AshenReport.lua "Build 48"; kitcheck mGBA 0.10.2: report right (the field check names the old Old Rail Bridge save, so
  it reads FAIL on dale.sav as before); BizHawk not run (no install in the workspace). Checklist 461 lines (5 engine
  lines), changelog Build 48 section, guide, START HERE. Kit folder /home/claude/kit49. Sent to the owner (v71 = dev ROM).
  BUG IN IT (found 30 Dec, fixed in f54e3e21): a Cinderhall species' menu icon (party, PC, team sheet) stops the dev ROM
  on a decompress error and is garbage in the release ROM (see 1.18 FEATURES below). Rebuild the kit.
- Tester kit BUILD 50 (1 Jan 2027) = release ROM of commit 5ba1f168 (SHA-1 e5a92ed719b1079e2a2c750174a3f785e027fc18):
  Build 49 + the eight third stages / first forms, night POKeMON, the Ashfall Vigil, berry mutations, the HGSS Pokedex and
  the longer entries. Patch 26,872,976 bytes (make_bps.py with the real clean base, round trip OK). AshenReport.lua "Build
  50"; kitcheck mGBA 0.10.2: report right, the field check FAILs only because dale.sav is postgame (kitcheck and mg.py load
  the ROM from /home/claude/mons/realemu/play/AshenRequiem.gba: copy the release ROM THERE, not to /home/claude/play).
  A Build 49-era save loads on the release ROM (Continue, party). Checklist 485 lines (12 new; dropdowns and colour rules
  extended to row 485), changelog Build 50 section, guide (Build 50, Pokedex / night / vigil / berries bullets), START
  HERE. Kit folder /home/claude/kit51. Lampent's HGSS EVO page shows both ways (Lv 40, Dusk Stone).
- Tester kit BUILD 51 (1 Jan 2027) = release ROM of commit adbd8d17 (SHA-1 d0a65e8f20a1710a5308998fb4dadcf3b1a77ece): Build 50 + area
  progress, repel steps, field sketches + marker, every Pokedex page for seen species, the walk-round trigger fixes. Patch 26,885,245
  bytes (round trip OK). kitcheck mGBA 0.10.2: report right (field check FAIL = dale.sav postgame). Checklist 492 lines (7 new;
  the online Sheets copy still has 480), changelog Build 51, guide, START HERE. Kit folder /home/claude/kit52.
- Tester kit BUILD 52 (1 Jan 2027) = release ROM of commit 03ceb42b (SHA-1 1852906f3154f95a6789c076d279e7871e9d5fae): Build 51 + the
  Kiln rim fix. Patch 26,883,805 bytes (round trip OK), reporter "Build 52" (kitcheck as before), checklist 493 lines, changelog
  Build 52, guide, START HERE. Kit folder /home/claude/kit53. The online Sheets checklist still has 480 lines.
- Done: HGSS POKEDEX + LONGER ENTRIES (1 Jan 2027). POKEDEX_PLUS_HGSS TRUE (include/config/pokedex_plus_hgss.h): pages INFO /
  AREA / STATS (base stats, abilities, every move: level, egg, TM, tutor; Up/Down) / EVO (each evolution with its method) /
  CRY / SIZE; every page opens for a seen species too (playtest, 1 Jan 2027: a seen-only one stopped on AREA; the gates in
  pokedex_area_screen.c, pokedex_plus_hgss.c and pokedex.c's cry screen are lifted, the STATS page dims what isn't known). The list, the national-from-the-start hook, list wrap and the
  AREA page's where-to-find are still pokedex.c / pokedex_area_screen.c (shared). `tools/ashen/gen_hgss_theme.py` (from git
  REV) = ash colours on graphics/pokedex/hgss/*.pal and LOCAL for HOENN in tileset_interface(_DECA).png. A level-0 move
  (learned on evolving) reads EVO instead of LVL 0 (pokedex_plus_hgss.c). ENTRIES: every note in dex_*_notes.py now fills
  the page (4 lines, about 150-165 characters; the wild notes no longer leave room for "Found on ..."). gen_dex_entries.py's
  wrap() writes a species name in mixed case ("Absol") in capitals, because OPTION > NAMES UPPER draws POKeMON names in
  capitals and GetStringWidth measures them that way (the test "Species dex entries fit on Pokedex Screen" caught 225-228 px
  lines, four vanilla forms too: rewrapped by hand). That test passes now.
- Done: AREA PROGRESS + FIELD SKETCHES (1 Jan 2027). TOWN MAP / FLY MAP: a section with something to count gets a taller
  box (12x6 tiles at 17,13, WIN_ASHEN_PROGRESS in region_map.c and field_region_map.c) with its name and, in the small font,
  CAUGHT n/m (species on its wild lists, any time of day, rods and the DexNav row included), TRAINERS n/m (sight and buried
  trainers) and ITEMS n/m (item balls with an obtained flag, hidden items). `tools/ashen/gen_map_progress.py` writes
  src/data/ashen_map_progress.h (re-run after adding trainers / items / wild lists); src/ashen_map_progress.c counts with
  conditions (Burn-only / Seal-only ending casts and tables, postgame maps only from story 39). FIELD NOTES: the REPEL /
  LURE steps left show beside the map name (or under the meal spot). FIELD SKETCHES (`tools/ashen/gen_sketch.py`):
  NATURALIST WYNNE in the DOCKERS' HALL (SaltgateDocks_Hall 11,8) asks each day for one Cinderhall kind you've caught
  (any form, in the party): a prize a day (Rare Candy, PP Up, Nugget, Rare Candy x2, Ability Capsule, Bottle Cap) and
  extras at 5 / 15 / 30 sketches (Ability Patch, Gold Bottle Cap, Master Ball). VAR_ASHEN_SKETCHES 0x40DE (was the
  never-read VAR_GIFT_UNUSED_1; no longer cleared with the Mystery Gift vars), FLAG_DAILY_ASHEN_SKETCH 0x93F; SKETCH in the
  daily list; a quest "!" over her (MARK_SKETCH, AshenSketchReady) while today's sketch is undrawn and today's kind is in the
  party. hl `script 10` = Town Map, `script 100` = fly map. REGRESSION x10 (Build 50 ROM): new game to the Requiem and
  both postgames, same as x9.
- Done: THIRD STAGES + FIRST FORMS (1 Jan 2027). Eight species, ids 1626-1633 / No. 1071-1078 (`SPECIES_EGG` 1634), art =
  Retro Diffusion drafts picked by the owner (fronts, then backs from the fronts; backs face up-right like the rest: two
  were mirrored), graphics by safari_kit.py. THIRD STAGES: BOLLERMIT -> CAPSTANCER (Lv 20) -> DERRICLAW (Lv 38, harbour
  crane crab), VOLEMBER -> MARMOLDER (22) -> KILNCHUCK (40, kiln groundhog), STRAWISP -> STUBBLAZE (26) -> WICKERVIX (44,
  wicker harvest-fire fox, two tails), TOPIARCHIN -> MAZEQUILL (28) -> LABYRINTHORN (46, hedge-maze boar); middles cut to
  450 (catch 90), finals 535 (catch 45, 3 EVs, a level-0 move: HEAVY SLAM / FIRE LASH / FIERY DANCE / SPIKY SHIELD).
  FIRST FORMS of four late species: RIVETPUP (Old Rail Bridge 12-13) -> FERROCUR Lv 36, SHUTTABBY (Saltgate 5-6) ->
  PURRVEIL 30, FUSELING (Floodgate Road 38-39) -> OHMERON 46, JARVA (Hollow Wood 44-45) -> SCARABLOOM 50; each is the
  route's second Cinderhall species (places 14-15), the adults keep their old homes. An adult's species.py says
  `evolves_from=` its baby. HAWSER: still 31 kinds; a kind can have three forms (sAshenNewcomerKinds[][3], gen_newcomers
  chain()); the four babies took the adults' rows. Teams (gen_newcomer_teams.py): DEX rematch DERRICLAW, FERN rematch
  LABYRINTHORN (Bramble, Spiky Shield), MARCEL Derriclaw, JENNA Wickervix, ELISE Kilnchuck, EDWARD Rivetpup, KALEB
  Shuttabby, CALE Fuseling, BILLY Jarva, TAMMY Capstancer, SOPHIE Stubblaze. Tests: ashen_species (22 lines; middle
  forms 430-469), ashen_teams (22 families), ashen_wild_slots (eight routes with a second species). Headless: all eight
  as wild foes, BOLLERMIT's evolution scene at Lv 20. Cries made without being heard. Art cost $2.60.
- Done: NIGHT WILD POKeMON (1 Jan 2027, `tools/ashen/gen_night_wild.py`, re-runnable, `--check`; RUN IT AFTER any generator that
  rewrites a route's land list: add_species.py, gen_wild_review.py, map generators). OW_TIME_OF_DAY_ENCOUNTERS TRUE: a
  `<label>_Night` entry is a route's TIME_NIGHT land list; every other time (and water, fishing, Rock Smash, the DexNav hidden
  row) falls back to OW_TIME_OF_DAY_FALLBACK = TIME_MORNING = the plain label. Nine routes: Saltgate (Hoothoot, Alolan
  Rattata, Spinarak, Gastly), Old Rail Bridge (Hoothoot, Noibat, Duskull, Misdreavus, Gastly), Withered Walk (Volbeat,
  Illumise, Hoothoot, Morelull), Glassfields (Galarian Yamask, Sableye, Golett), Old Highway (Drifloon, Noibat, Houndour,
  Murkrow, Misdreavus), Floodgate Road (Stunky, Purrloin, Inkay, Dusclops), Hollow Wood (Gourgeist, Dusclops, Spiritomb 1%),
  Pylon Walk (Noivern, Honchkrow, Drifblim), Spire Road (Morgrem, Hattrem, Sableye, Mismagius). A night list = the day list
  with a few classic places (0-11) swapped, levels kept; the Cinderhall places and the Return species (Budew, Cacnea, Natu,
  Shinx, Swablu, Phantump) never change (test "Ashen wild night"). Pokedex AREA page: keeps the no-time layout
  (ASHEN_AREA_TIMES FALSE in pokedex_area_screen.c) and counts a map if the species is on ANY of its time lists
  (AshenMapHasSpeciesAnyTime). add_species.py skips *_Night entries. Headless: Old Highway DexNav by day vs night.
- Done: THE ASHFALL VIGIL, yearly event (1 Jan 2027, `tools/ashen/gen_ashfall_day.py`, re-runnable; then check_text.py).
  The Ashfall's DATE is 12 March (03/12, chosen to match 03:12; ASHEN_ASHFALL_MONTH / _DAY in src/ashen_ashfall_day.c).
  The check reads the CARTRIDGE clock's date (RtcGetInfo: the phone's / PC's date on an emulator), not the game's local
  clock (days since the save began); a clock error = no vigil. Specials AshenAshfallDay (VAR_RESULT), AshenAshfallGiftDue /
  AshenAshfallGiftMark (year tag = two-digit year + 1 in VAR_ASHEN_TOGGLES bits 9-15). On the day: 4 candles each by the
  SALTGATE fountain lawn, the OLD QUARTER forecourt beds, the LANTERNROW crater rim, OLD CINDERHALL's plaque bed
  (LOCALID_ASHFALL_CANDLE_<MAP>_n, per-map free FLAG_TEMP set on transition: Saltgate 14, Old Quarter 11, Lanternrow 11,
  Old Cinderhall 16); CANDLE-WARDEN MARTA (Saltgate 24,27, same flag) gives a SACRED ASH once a real year; the newsboys cry
  the MEMORIAL EDITION (hook in ashen_news.inc; gen_outbreak_news.py writes it too); 12 townsfolk say a line for the day
  (two `@ ashfall` lines after their entry label: Saltgate dockworker, Rustline old woman, Gardenshade gardener, Kiln old
  man, Lanternrow lantern seller, Brineworks old hand, Old Quarter bell-ringer + sister, Hollow Road mourner, Skyway boy,
  Spire old couple, Core survivor). Harness: poke gAshenAshfallForce 1 (IWRAM) = any day is the day. Headless: off/on,
  Marta's gift and repeat, newsboy, bell-ringer.
- Done: BERRY MUTATIONS (1 Jan 2027): OW_BERRY_MUTATIONS TRUE (25%); the mutation bits already sit in the berry tree save data, so
  the save layout is unchanged. Two different berries side by side can cross (expansion's sBerryMutations, berry.c: e.g. Lum +
  Sitrus -> Tamato, Ganlon + Liechi -> Kee, Salac + Petaya -> Maranga, all seeds WILLA's greenhouse gives); WILLA says so when
  she hands out a seed (gen_greenhouse.py 'Plant' line). Not grown in play yet (it takes real hours).
- Tester kit BUILD 49 (1 Jan 2027) = release ROM of commit 119f4d29 (SHA-1 a7b15b53a410d703252585d7c8b33d4120ec3eb3):
  Build 48 + the menu-icon fix, the Breeders' Preserve and its six species, Rock Smash loot, Hetty's seam, PICK THREE,
  INVERSE, item descriptions, type icons, trainer slides, trainer pools. Patch 26,683,405 bytes (make_bps.py with the real
  clean base, round trip OK; the base is in /mnt/user-data/attachments/.../13648db3-Pokemon_-_Emerald_Version_USA__Europe.gba).
  AshenReport.lua "Build 49"; kitcheck mGBA 0.10.2: report right, field check FAIL only because dale.sav is postgame.
  Checked on the release ROM: a 30 Dec save loads, BOLLERMIT / SAPLYNX icons draw in the party menu. Checklist 473 lines
  (12 new), changelog Build 49 section, guide (Build 49, Preserve), START HERE. Kit folder /home/claude/kit50.
- Done: 1.18 FEATURES (30 Dec 2026). The owner kept Battle Info OFF. ROCK SMASH LOOT: OW_ROCK_SMASH_ITEMS GEN_4, chance
  25%, our table in src/data/rock_smash_items.h (Hard Stone, Revive, Charcoal, Heart Scale, Max Ether, Dim Ash Candy, Star
  Piece, Nugget); `tools/ashen/gen_slag.py` (re-runnable) puts 11 slag lumps (breakable rocks, no flag: back on every load)
  on open ground in the Glassfields, the Kiln, the Furnace Tunnels, the Old Highway, each with
  `rock_smash_item_table: ROCK_SMASH_ITEM_TABLE_DEFAULT` (without a table the engine asserts: dev builds stop). HETTY'S
  SEAM (`tools/ashen/gen_seam.py`): bg sign Glassfields 28,84 opens expansion's mining minigame (special StartMining) once
  a day from story 12, FLAG_DAILY_ASHEN_SEAM 0x93C; the start menu's daily list has a fourth column (window 17 wide, columns
  33 px). PICK THREE (`tools/ashen/gen_circuit_pick.py`, run after the other circuit generators; `gen_bxpy_theme.py` =
  the team-sheet screen's colours): LIORA's fifth mode, VAR_TEMP_7 = 4, every bout `bringxpicky BXPY_BATTLE_SINGLE, 6, 3`
  (needs six POKeMON: special AshenCircuitCanPick), best streak VAR_CIRCUIT_BEST_PICK = VAR_JAGGED_PASS_STATE (0x40C8,
  only vanilla Jagged Pass used it); B_FLAG_BXPY = FLAG_ASHEN_BXPY 0x93D (a daily-range slot: set only for one battle),
  clauses off, BXPY_RETAIN_CHANGES FALSE (the party is as it was after each bout), MUS_ASHEN_CIRCUIT. The weather indicator
  (B_SHOW_WEATHER_INDICATOR) was already on. MAKE_AUTO_UPDATE_ACTIVE FALSE. FIX: 1.18 draws POKeMON menu icons rl-fast
  compressed (".4bpp.rlfast"); our species' icons were raw ".4bpp" (add_species.py writes .rlfast now; upstream's Staraptor
  Mega too). hl `script 6` = the mining minigame.
- Done: 1.18 FEATURES round 2 (30 Dec 2026). ITEM DESCRIPTIONS ON PICKUP: OW_SHOW_ITEM_DESCRIPTIONS = ALWAYS, but the box only
  shows for an item that was NOT in the bag before (AddBagItem records gAshenLastAddedItem / gAshenLastAddedWasNew, read by
  GetSetItemObtained in overworld.c); FIRST_TIME needs a SaveBlock3 array (save layout is locked). Owned items show the icon only.
  TYPE ICONS in battle: B_SHOW_TYPES = SHOW_TYPES_SEEN ("?" for an unseen species). TRAINER SLIDES (`tools/ashen/gen_trainer_slides.py`,
  re-runnable, block in src/trainer_slide.c's sTrainerSlides; lines checked to fit 2 x 208 px): 59 trainers, 83 lines, a line when
  they send their LAST POKeMON and when they Mega / Z / Dynamax / Tera (leaders, Corin, Calloway, Ilse, Elites, Aurel, rematches,
  postgame bosses, Liora). 1.18 names them TRAINER_SLIDE_SELF_*. CIRCUIT INVERSE (`tools/ashen/gen_circuit_inverse.py`, run after
  gen_circuit_pick.py): LIORA's sixth mode, VAR_TEMP_7 = 5, B_FLAG_INVERSE_BATTLE = FLAG_ASHEN_INVERSE (0x93E, daily range, set
  for the run, cleared at the end and on transition), best streak VAR_CIRCUIT_BEST_INVERSE = VAR_RECYCLE_GOODS (0x4020, unused).
  TRAINER POOLS (`tools/ashen/gen_trainer_pools.py`, run after gen_postgame_circuit.py / gen_challenge.py): LIORA draws six of
  eleven (one Ace of Dragonite / Garchomp / Baxcalibur last), ORLEN's four DAILY BOUT teams draw 3 / 4 / 3 / 4 of seven.
  hl `script 7` = two giveitems (new + owned), `8` = Liora, `9` = Aurel. Headless: the description box (new) and icon only
  (owned), type icons in the FIGHT menu, Aurel's Dynamax and last lines, Liora's lead differing between two fights, the INVERSE
  menu, text and flag set in its first bout.
- Done: THE BREEDERS' PRESERVE, postgame Safari Zone (`tools/ashen/gen_preserve.py`, re-runnable; NOT gen_safari.py, which
  is the Photo Safari). From story 39 Withered Walk's farmhouse door (38,5; new door metatile 0x260 in
  gTileset_WitheredWalk set by WitheredWalk_OnLoad, warp 0) leads to WitheredWalk_Preserve: WARDEN MAGGIE (Granny Fay's
  granddaughter) 6,3, fee 2000 = 30 SAFARI BALLS + 600 steps, SAFARI_EVENT_ASHEN in src/data/safaris.h (FRLG BAIT / ROCK,
  catch x1.5, noEscape, a whiteout ends at the gate; exit warp = the gate's warp 0; gate OnFrame handles
  VAR_SAFARI_WARP_STATE). Three 40x30 grounds on General pieces (gTileset_Fortree secondary), untinted:
  SafariPreserve_Meadow (arrive 19,25; KEEPER ABE 20,26 = safari_exit), _Wildwood (up), _Lakeside (right; lake, RAFT, all
  rods). Wild tables = species nowhere else in Cinderhall (the 27 starters, pseudo-legends' first stages, regional forms,
  babies; lv 52-59) + a DexNav hidden row each. SIX CINDERHALL SPECIES live only here (ids 1620-1625, No. 1065-1070, `SPECIES_EGG` 1626): BLOSSALOPE Grass/Fairy jackalope + LOAMOLE Ground/Normal mole (Meadow), SAPLYNX Grass/Dark lynx + NECTRILL Fairy/Flying hummingbird (Wildwood), BEVELDAM Water/Fighting beaver (Lakeside land) + MANAGROVE Water/Grass manatee (Lakeside water); graphics by `tools/ashen/species/safari_kit.py` (map sprite + icon shrunk from the drafts, no digit art); on no trainer's team; HAWSER 31 kinds. add_species.py: 1.18's pokedex_orders.h says `const enum NationalDexOrder`.
  FIX (expansion 1.18.0 bug): EnterSafariMode set the step counter as the failure block of an assertf, so every safari
  started at 0 steps and wrapped to 65535; the Signal Flare is refused in a no-escape safari (AshenCanUseSignalFlare).
  Saving is off in a safari (OW_ALLOW_SAFARI_SAVING FALSE). Headless: door, fee, BAIT / ROCK battle, steps, time up,
  keeper exit.
- Bug reporter: BizHawk 2.9.1 (run as the user `tester`, with a wild-battle fixture made by that version) passes all
  six kitcheck checks with the Build 47 kit's AshenReport.lua (25 Dec 2026; tools/ashen/realemu/README.md). The
  checklist's "Not bugs" tab names the SIGNAL FLARE in its Fly line now.
- PROMO: cinderhall_evolutions.mp4 (75 s, 1920x1080, 60 fps): the 14 evolution scenes cut from headless recordings
  (party-menu EVOLVE, hl `vrec` / `rec`, the scene's task state logged per frame; a 320x180 pixel canvas scaled x6;
  the game's evolution music as the bed). Scratch: /home/claude/mons/evoclip (rec1.py, build.py, mix.py).
- Tester kit Build 47 REBUILT A FOURTH TIME (26 Dec 2026) = ROM of commit 645b877a (release SHA-1
  792d9bf16c5b46dbcd58ee9dfddf99b0ea9848f8): the kit before + the starter rebalance, the signature moves and
  abilities and WEIRGEON, so the entries above are in the kit after all. Patch AshenRequiem.bps 26,538,945 bytes,
  checked on the real clean Emerald ROM (`make_bps.py --apply` and RomPatcher.js in strict mode give the kit ROM byte
  for byte). tools/ashen/AshenReport.lua = the kit's file (commit 995ad9ba); kitcheck passes in the real mGBA 0.10.2
  and BizHawk 2.11.1. A Build 46 save and a save of the earlier Build 47 kit ROM load. START HERE.txt, the changelog's
  Build 47 section, the tester guide and the checklist (429 lines) name the 25 kinds, the new moves and abilities and
  the starter changes. Not sent to testers.
- REGRESSION on v42 (Dec 2026, ROM cur126 = commit 91e7de5c, scripts /home/claude/play/x7: all.sh = run.sh + pg.py / pg2.py
  burn|seal): NEW GAME to the Requiem at 3x, then both endings (every postgame boss, every legendary's battle, the Breakwater,
  the Last Edition): every chapter's and postgame log matches the x5 run line for line. No game bug. Harness lesson: a copied
  run.sh still cd's into the folder it came from (first line); fix the path or hl segfaults (no shots/ folder there).
- FUTURE (user, Dec 2026): NO PUBLISHING until the testers' feedback and filled checklists come back. Then put the TESTERS
  IN THE GAME AS NPCs (beyond the credits page), once their names are in.
- Done: THE RETURN, mid-game side quest (`gen_return.py`, re-runnable; after gen_photos.py): RANGER ODALYS (Rustline 26,17,
  the Press's wildlife census) pays for each of six returning lines you've CAUGHT (POKeDEX caught flags, any member of the
  line): BUDEW (Withered Walk), CACNEA (Glassfields), NATU (Old Highway), SHINX (Floodgate Road), PHANTUMP (Hollow Road),
  SWABLU (Pylon Walk): Great Ball x5, Revive x2, Rare Candy x2, Ultra Ball x5, PP Up, Ability Capsule; all six = CATCHING
  CHARM. VAR_ASHEN_RETURN 0x40FE (paid 0-5, done 14, started 15; AshenReturn* specials in src/ashen_letters.c).
- Done: BEFORE, mid-game side quest (`gen_photos.py`, re-runnable; after gen_strays/gen_jobs): PHOTOGRAPHER INES (Lantern
  Press photo desk, Lanternrow 6,14). Six courier satchels (item-ball sprite, FLAG_TEMP_1F set on transition once taken)
  hold her prints of the city before 03:12: OLD RAIL BRIDGE 8,43, GARDENSHADE 7,19, THE KILN 24,15, OLD HIGHWAY 74,12,
  BRINEWORKS 31,37, SKYWAY 33,20. She pays per print (Nugget, PP Up x2, Rare Candy x3, Ability Capsule, Big Nugget,
  Bottle Cap) and with all six hangs BEFORE in the Press window and gives her SMEARGLE (lv 30). VAR_ASHEN_PHOTOS 0x40FD
  (found 0-5, paid 8-13, done 14; specials AshenPhoto* in src/ashen_letters.c). Headless: intro, satchel, pay, count, all six.
- Done: THE COOLING STACK, postgame (`tools/ashen/gen_postgame_stack.py`, re-runnable): CORE COOLING STACK 2 in Glassfields'
  west bay. From story 39 the sign at 5,54 offers to climb in (YES/NO) -> CoolingStack_Base (LAYOUT_COOLING_STACK_BASE 19x14,
  the Purification Tower's Floor class: inspection board 6,1 "FAILED x3 ... TARRANT", medic 3,12, stairs 16,1, mat 9-10,13 back to
  Glassfields 5,55) -> CoolingStack_Top (19x12, condenser, welded valve sign 6,1 "02:49. A.T."). Crew guard the stairs (13,2 faces
  right, 17,3 faces left: both forced). BURN: Covenant BRISK / ADA, STOKER MAGDA (9,7, lv 85-87, Skeledirge) -> Loaded Dice,
  VOLCANION lv70 at 10,6. SEAL: Halcyon COLE / RENA, CHIEF ENGINEER TARRANT (Ice/Steel snow, Cetitan) -> Clear Amulet, KYUREM.
  Flags 0x4AF beaten, 0x91E / 0x91F caught; hide flags FLAG_TEMP_11-16. Trainers recycle VINCENT, LEROY, ALBERT, WARREN,
  KEIRA, JENNIFER. Headless at 3x: both endings, hatch, medic, crew, boss, legendary battle, back out to Glassfields.
- Done: THE INQUIRY, side quest (`gen_inquiry.py`, after gen_strays): ADVOCATE SOLANGE (Lantern Press legal desk) on the
  Old Rail Bridge's south bank (14,92) gives her notebook; six witnesses give statements: DORA Old Rail Bridge (11,84),
  HUGH Purification Tower 1F, NELL Hollow Road, ABEL Catacombs B1F, RHYS Furnace Tunnels, OONA Halcyon Spire. With all six
  she asks three dynmultichoice questions (02:51 coolant / ALL CLEAR board / key back at 03:20; wrong = come back): Big
  Nugget, Shell Bell, Rare Candy x5. VAR_ASHEN_INQUIRY 0x40FC (bits 0-5, 14 done, 15 started; AshenInquiry* specials).
  gen_letters.place() takes ok_beh (cave floors are MB_CAVE). Headless: whole round incl. a wrong answer.
- Done: PRESS JOB BOARD (`gen_jobs.py`): DISPATCHER JUNE outside the Lantern Press (Lanternrow 13,18) from story 17; one job a
  day (AshenJobToday = RTC day count mod 8): bring BURN HEAL x2 / POTION x3 / REPEL x2 / ANTIDOTE x2 / POKe BALL x3, or show a
  FIRE / WATER / FLYING POKeMON (AshenPartyHasType); pays 1000 + an item; FLAG_DAILY_ASHEN_JOB (0x923, a daily flag).
- Done: POKEDEX ENTRIES round 2: gen_dex_entries.py now has 56 (leaders' and bosses' aces, common burn-zone species).
- Done: HARBOR LIGHT / THE BREAKWATER (`tools/ashen/gen_postgame_breakwater.py`, re-runnable; then gen_seam_tiles /
  gen_border_subst / gen_edge_extend): HalcyonBreakwater 30x36 (General + Lilycove, MAPSEC_HALCYON_BAY, MAP_TYPE_OCEAN_ROUTE)
  joined to the Spire's top edge at offset 75 (Spire x 75-79 = map x 0-4, open sea east of the Undertow headland), reached by
  RAFT. Stone platform pieces (rails 055-067 solid, landing gaps 2,26-27 and 9-10,28), the island 14-27,1-9 with the keeper's
  hut (Spire house 40-43,9-12, door chained = sign) and the notice post. BURN (ash): FINCH 13,26 / WICK 21,17, LAMPLIGHTER ODO
  19,7 -> Expert Belt, LATIOS 22,7. SEAL (fog): SOREN 13,27 / NELL 20,17, HARBORMASTER QUENT -> Assault Vest, LATIAS 22,7.
  Flags 0x90E-0x917; trainers recycle DOMINIK, DOUGLAS, DARRIN, JEROME, MATTHEW, DAVID. Headless at 3x: both bosses, both
  legendaries, raft back south into the Spire.
- Fixed: GAME SPEED sped up the post-battle EVOLUTION scene (gMain.inBattle stays set there): its fade back from white needs a
  VBlank between passes, so at 2x/3x the new POKeMON stayed a white silhouette (Nickit -> Thievul, playtest). Extra passes now
  run only while callback2 is CB2_Overworld or BattleMainCB2 (AshenGameSpeedExtraPasses, main.c).
- Fixed: GAME SPEED lost sprites' frame uploads (the extra passes cleared the sprite copy queue; a legendary showed only its
  shadow at 3x). Now every pass's copies are kept, the newest per VRAM destination (`AddSpriteCopyRequest`, sprite.c).
- POSTGAME AT 3x (Dec 2026, both endings, headless): Calloway, Maelis/Voss, Embry/Pell, Kindle/Hask, Aurel (roof), Varn/Rein,
  the Herald/Hollis, Odo/Quent all beaten and every legendary's battle started; the Last Edition played. path.py's `!x,y` now
  also ignores an object on that cell (the other ending's trainer standing in the same spot).
- 3x PLAYTHROUGH (Dec 2026, ROM 911fd992; postgame at 3x on ROM 58cd54d2): NEW GAME to the Requiem at GAME SPEED 3x (VAR 0x40F9 = 2) headless, every
  chapter's scenes and leaders, the whole League on foot, Hall of Fame, credits, epilogue, Requiem: no game bug. Harness
  lessons: frame-timed `press DIR N` / `wait` scripts drift at 2x/3x (use `walk` / `talk` / hl_drive.goto); hl's `boot` can
  leave an extra A press that talks to whoever you face (clear text after boot); a save made with text open isn't written
  (`save 0`); hl segfaults without a `shots/` folder or with a missing save file (blank save = 131072 x 0xFF + 16 zero bytes).
- 3x PLAYTHROUGH again (Dec 2026, ROM 2c347d61, scripts in the scratchpad's play/x4): NEW GAME to the Requiem, the whole
  League on foot, plus the postgame in both endings (every boss, every legendary's battle, the Last Edition) and the Holding
  Camp: no game bug. Harness lessons: a scripted chapter that ends with text open saves nothing (check `save 1`); clear()
  can't pick a healthy POKeMON on a forced-switch party screen outside battle, so give a lv100 lead (`give 150 100`, `lead N`)
  before the Core rim; the redesigned Elite rooms need walking AROUND the Elite (8,5) to the exit (drive.goto ignores NPCs);
  FLAG_BADGE07_GET is 0x86D, FLAG_BADGE08_GET 0x86E; the Hall of Fame saves the game by itself.
- Done: playtest art fixes (`tools/ashen/gen_art_fixes.py`, re-runnable, then gen_edge_extend): Saltgate's gate awning got its
  legs (paving + post-top metatiles in gTileset_Slateport at 26,9 / 30,9); the mart's corner plant got its pot (gen_clinic_mart
  m[3][12]); INVISIBLE WALLS where walkable ground ran off an edge with no connection: Saltgate's west quay (sea column x 0-1
  rows 9-15 in gen_saltgate's plan), Rustline's east edge (forest x 38-39 rows 2-13; its item ball moved to 37,6), Mirewood's
  south edge (only the 18-19 arrow cells stay open), the Meridian roof's sides (sky 2c1) and Halcyon Bay's seabed channel
  (rock at 79,6-10). Check for more with: every reachable walkable cell on an edge that has no connection (outdoor maps).
- Done: balance pass (`tools/ashen/gen_balance.py`, re-runnable; run after gen_floodgate / gen_halcyonspire). Story trainers'
  levels climb steadily and every leader's ace sits on its cap (checked per chapter). Fishing had Good/Super Rod slots but
  only the Old Rod existed: an OLD ANGLER on Floodgate Road's pier (45,16) gives the GOOD ROD, a dockhand in the Spire
  harbor (the stone pier's end, 23,37, since the waterfront redraw) the SUPER ROD. With the EXP. SHARE on from the start, a simulated team of 3-6 (trainer exp only) still
  fell 2-9 levels under the caps from chapter 7, so B_LEVEL_CAP_EXP_UP is TRUE (up to double exp 4+ levels under the
  cap): teams then stay on the caps through badge 9 and 1-3 under for Ilse/League, where wild battles cover the rest.
  ASHEN CIRCUIT long run (headless): 8 sets in a row paid exactly Bottle Cap x2, Ability Capsule, Gold Bottle Cap, Ability
  Patch x2, Molten Ash Candy x2, PP Max x3, Master Ball once; retire walked you back, best streak recorded.
- Done: PASSWORDS (Reborn / Rejuvenation style; `src/ashen_passwords.c`, `include/ashen_passwords.h`,
  `data/scripts/ashen_passwords.inc`). Typed on NAMING_SCREEN_PASSWORD (15 chars, PC icon; the screen always opens on upper
  case and flips to lower after the first letter, as vanilla). Entered when a new game starts (the ferry asks first:
  AshenFerryDeck_EventScript_Intro calls EventScript_AshenPasswordsIntro) or at any PC: PASSWORDS is the third PC choice
  (`CreatePCMultichoice`, script_menu.c; pc.inc cases 0 storage, 1 player's PC, 2 passwords, 3 HoF or log off, 4 log off),
  with ENTER A PASSWORD / PASSWORDS ON. Case-insensitive except `Demon`. Re-entering an active toggle asks to turn it off.
  Toggles (FLAG_ASHEN_PW_* 0x493-0x4A4): noitems, stopitems, nopenny, moneybags, fullivs, emptyivs, noexp, stopgains,
  opp0iv, opp0ev, highstandard/opp31iv, fullevs/opp252ev, flatevs/85evs, nodamageroll (93%), gen5weather, omniscience/
  aicheats (AI_FLAG_OMNISCIENT), nuzlocke; rivals switch each other off. Packs: litemode, easymode, hardmode, casspack,
  qol (gifts). Gifts once (0x4A5-0x4A8): freeexpall (EXP. SHARE toggle item), shinycharm, mintyfresh (5 of each mint),
  powerpack. leveloffset / percentlevel = menus (VAR_ASHEN_PW_LEVEL_OFFSET / _PERCENT, s16). mono<type> or the type name =
  WONDER TRADE only gives that type (VAR_ASHEN_PW_MONO = type + 1). Built-in already, so just a message: easyhms, nopoisondam,
  hardcap, noevcap. Secrets: 0312, cinderhall. `Demon` = gifts + MON TOOLS + fullivs + moneybags (not Exp, Mono, Nuzlocke);
  entering it again turns its toggles off. NUZLOCKE: first wild encounter per area (area = our MAPSEC, flags 0x4B0-0x4DF =
  MAPSEC - MAPSEC_SALTGATE_DOCKS) is the only catch, dupes (already caught) and shinies don't count, scripted battles
  (legendaries) are free (`AshenIsNormalWildBattle`, battle_setup.c); fainted POKéMON aren't healed or revived unless the whole
  party is down. Hooks are marked "Ashen Requiem: password". Checked headless (hl.c): PC flow, typing, toggles off, Demon
  gifts, level menu (+10 seen in battle), noitems Bag lock, nuzlocke block + shiny clause, dead stays dead, ferry prompt.
  Difficulty check (Dec 2026, real trainer battle, enemy gBattleMons[1] = 0x020005B4 read with hl `mem`): highstandard +
  fullevs + leveloffset +5 -> Probopass lv 42, IVs 31, HP 141; opp0iv + opp0ev + percentlevel -20 -> lv 30, IVs 0, HP 76.
  Harness command `wild SPECIES LV [1]` (ASHEN_HARNESS_WILD) starts an ordinary wild battle (also in ashen_test.lua).
- Done: THE STATIC (`tools/ashen/gen_static.py`, re-runnable: LOCALID_STATIC_<MAP> objects + `@ >>> static` blocks at the end
  of each scripts.inc). The Lantern Press's hacker half: every PC runs on HALCYON NET (the PC's password menu header) and the
  passwords are Halcyon's maintenance back doors, leaked by word of mouth. 16 ordinary-looking members, one per district
  (Saltgate explains it; Lanternrow_Press has the operator; each other one hints a password that fits the place). Placed
  automatically: reachable open floor (8 reachable neighbours), 2+ tiles from warps/signs/triggers/people, out of trainer
  sight; check_reach findings unchanged. The Halcyon Spire member gives the 0312 hint, and from story 37 names the founder:
  DEMON (the man in the player's flat). Unknown passwords answer "ACCESS DENIED.". From story 39 (POST dict) the Spire member
  points to the Relay instead.
- Done: HALCYON RELAY (`tools/ashen/gen_postgame_relay.py` + hand-written scripts.inc): the Static's payoff, both endings.
  The Spire district's harbor door (12,32; boarded, HalcyonSpire_OnLoad puts the Lilycove door 0x2E7 back from story 39)
  -> Relay_Entrance (New Mauville entrance layout): WIRE (Static operator) opens the inner door (VAR_RELAY_STATE 0x40F7 = 1,
  same door metatiles as vanilla), LOOKOUT, and after the boss DEMON himself (gives ROTOM lv70, FLAG_ASHEN_RELAY_ROTOM).
  Relay_Inside (New Mauville inside layout, vanilla blue/green barrier switches renamed, no Voltorbs/red button): HALCYON NET's
  drives under the generator. BURN: Covenant CINDER/SOOTH + SISTER KINDLE (lv 84-86, Roaring Moon ace) came to burn them ->
  RAIKOU lv70. SEAL: Halcyon ONEIL/PRAKASH + ORIN HASK (built HALCYON NET, wiping it; Iron Valiant ace) -> MAGEARNA lv70
  (stamped PROPERTY OF A. THANE). Trainers recycle Route 123 slots. Flags 0x2A9-0x2B3, item balls reuse New Mauville's.
  Headless: door boarded at 38 / open at 39, Wire flow, sight, both bosses, both legendaries appear + battles start,
  walk back out, Demon + Rotom. check_reach can't press the barrier switches, so Relay_Inside's UNREACHED list is fine.
  REDRAWN on their own floor plans by `tools/ashen/gen_relay_maps.py` (run it AFTER gen_postgame_relay.py, which still
  points the maps at the vanilla layouts): LAYOUT_RELAY_ENTRANCE 21x11 (camp room, Spire door in its top wall at 4,2; a
  blue barrier at 11,4-7 is the maintenance lock WIRE lowers; second room's door 16,2 leads inside) and LAYOUT_RELAY_INSIDE
  38x32 (three bands of rooms; blue barrier 25,4-7, green 21,15-18; blue pads 3,8 + 34,4, green pad 34,18; generator stamped
  at 24,22; boss/legendary 18,27). New Mauville art drawn by an autotiler whose rules come from vanilla New Mauville (8
  neighbours + 2 above/below). Puzzle checked both ways with a two-state BFS and on foot headless (entry -> blue pad ->
  green pad -> boss).
- Done: THE MERIDIAN, postgame finale (`tools/ashen/gen_postgame_meridian.py`, re-runnable: rewrites its five maps, layouts and
  scripts). Halcyon's old siren mast behind the Museum of Renewal; at 03:12 the sirens never sounded. From story 39 the museum's
  boarded stairs (17,1; own museum layout, `tools/ashen/gen_museum.py` after gen_postgame_meridian.py) come back (HalcyonSpire_Museum OnLoad, metatile 0x20E; gen_boards keeps them boarded otherwise) and the
  curator stands aside (18,2). NOT vanilla maps: LAYOUT_MERIDIAN_1F-4F/_ROOF are built from Sky Pillar pieces (General +
  Pacifidlog) with new floor plans (`build()`: chasm rectangles, boulder lines, doors in the top wall). 1F SABLE (+ Lantern
  Press medic by the entrance), 2F MOIRA (crater ring, item inside), 3F VERA (split chasm, switchbacks), 4F VARRICK (rubble
  walls); each blocks the stairs up, steps aside after the win (flags 0x2B4-0x2B7, setobjectxyperm on transition) and offers a
  rematch after. ROOF: AUREL (lv 88-90). BURN: ash weather, RESHIRAM lv70 rises from the smoke; SEAL: rain (no lightning),
  MARA escorts him, he sounds the siren, ZEKROM lv70. Tints ASHEN_TINT_EMBER (Burn) / _STORM (Seal) on all five maps. The Hall of Fame takes ASHEN_TINT_MEMORIAL (old bronze). Trainers
  recycle Route 132 slots (GILBERT/DANA/RONALD/KIYO/PAXTON). Flags 0x2B4-0x2BB, 0x4A9-0x4AE. Headless: museum stairs, all five
  floors walked (path.py routes), Sable battle + step aside, every Elite's intro, both Aurel fights, both legendaries appear.
- Done: badge 7 chapter — Hollow Road (Route 104 layout, south of Brineworks at offset 0) with Hollow Wood (Petalburg
  Woods) in the middle, Old Quarter (Petalburg layout, Hollow Road's right edge at offset 50): Osric meets you at the
  gate, the ossuary (Wally's house door) leads to the Catacombs (Mt Pyre 1F/2F) where Maelis shows the control log
  (03:12 override, DIRECTOR'S KEY: A. THANE) and asks if you'll help burn the Core (yes/no, flavor only), Corin
  wavers (the Catacombs now have their own floor plans, see CATACOMBS below); Osric's cathedral gym (Dewford gym layout, dark until acolytes are beaten, Trick Room, Vigil Badge,
  TM Shadow Ball). Built by `tools/ashen/gen_badge7.py` + hand-written scripts.inc files.
- Done: badge 8 chapter — Old Quarter east gate (acolyte turns you back on story 24/25), Pylon Walk (Route 102 layout,
  Old Quarter's right edge at offset 10), the Skyway (Fortree layout, Pylon Walk's right edge at offset 3): Calloway
  (Halcyon fixer) invites you onto the Director's car; Skyway_Station (cable car station) -> Skyway_Car (SS Tidal
  corridor): two Halcyon agents (single battles back to back), Calloway uncouples the car, collapse; Skyway_Hangar
  (Fortree house 2): Skye saw Thane on the Core roof at 03:13 with his key, heals you, opens the gym (cordon at the old
  Kecleon spot 25,8 goes). Skye's gym = the parked express (own car yard since the gym redesign, see SKYWAY GYM), Tailwind (opponent, temporary), Gale Badge, TM Aerial Ace. Built by `tools/ashen/gen_badge8.py`.
  TRAINER_CLASS_TEAM_ROCKET_FRLG is renamed "HALCYON" in `src/battle_main.c` (unused in Emerald) for Halcyon security.
- Done: badge 9 chapter — Skyway east edge (sign turns you back on story 27-29) -> Spire Road (Route 120 layout, Skyway's
  right edge at offset 0; its right edge rows 52-61 lead to the city at offset 40, cave entrances sealed) -> Halcyon
  Spire district (Lilycove layout, now LAYOUT_HALCYON_SPIRE; UNTINTED: the only clean place): Wren's arrival plan; clinic (PC), mart (contest hall
  door), Museum of Renewal (museum 1F, propaganda). The Spire = own floors 1F-5F + roof (see SPIRE TOWER; elevator signs
  only): 1F lobby, Wren's truck fire draws off the escalator guard; 2F PR, 3F archives, 4F security (one forced trainer
  per floor on the escalator path); 5F Director's desk -> CINDERHALL RENEWAL PLAN (dated six months before the
  disaster), Calloway battle, he flees; roof garden: Mara (Misty Terrain, Bloom Badge = FLAG_BADGE09_GET, cap 68) reads
  the date and turns on her father. TM51 = DAZZLING_GLEAM (added to FOREACH_TM in `include/constants/tms_hms.h`;
  teachable learnsets regenerate on build). Built by `tools/ashen/gen_badge9.py`.
- Done: badge 10 chapter — Halcyon Spire's (36,6) door (old move deleter's house; guard turns you back on story 31-33)
  -> CoreLift_Spire (cable car station, ride = fade + warp) -> CoreLift_Rim: Corin's final rival battle (story 34, two
  starter variants, Tyranitar 66 ace), he leaves to hold the road -> TheCore (own layout, see THE CORE; warps only, no
  connections): Halcyon cement crews + Covenant zealots, Maelis (waits for the Requiem choice), Ilse at the old control
  housing (Maxie's spot 13,6; Wonder Room, Aegislash 68): confession (she signed the report naming the parent), Ash Badge
  = FLAG_BADGE10_GET (cap 75 via FLAG_IS_CHAMPION), TM Earthquake; Aurel signs the sealing order at the League tomorrow
  at noon. Built by `tools/ashen/gen_badge10.py`.
- Done: finale — the Core's south arrow path (vanilla Jagged Pass exit, 20/21,41) warps to the Ever Grande League
  maps (own floor plans since the League redesign, see LEAGUE), re-cast in place (MAPSEC_THE_CORE): lobby guards need FLAG_BADGE10_GET; Elites SABLE (Dark, police chief),
  MOIRA (Ghost, coroner: 412 dead), VERA (Ice, designed the one-key safety), VARRICK (Dragon, cleared the airspace) =
  TRAINER_SIDNEY/PHOEBE/GLACIA/DRAKE; Champion AUREL = TRAINER_WALLACE (Steven sprite/pic, Genesect lead, Magnezone 75
  ace). ChampionsRoom script rewritten: Ilse (rival object) reveals the Lantern Press wired the room, Mara (Birch object)
  takes her father out; Ilse guides the Hall of Fame (sets FLAG_HIDE_CORE_ILSE, story 37, respawn/continue at
  HEAL_LOCATION_HALCYON_SPIRE_CLINIC, also in `src/post_battle_event_funcs.c`). Post-credits: Wren's Lantern Press
  epilogue outside the Spire clinic (FLAG_TEMP_2 object, story 38); Maelis at the Core offers the Requiem choice:
  FLAG_REQUIEM_BURN or FLAG_REQUIEM_SEAL (story 39) + an ending card. Built by `tools/ashen/gen_league.py`.
- Done: the towns answer the Requiem (`tools/ashen/gen_postgame_towns.py`, re-runnable). WEATHER: `AshenEndingWeather`
  (field_weather_effect.c, our map group only): SEAL turns ash/shade into sun, BURN turns shade into falling ash.
  TOWNSFOLK: 27 ordinary NPCs across 17 burn-zone maps get a Burn and a Seal line (two `goto_if_set ... @ requiem` lines in
  front of their msgbox; new scripts/text between `@ >>> requiem towns` / `@ <<< requiem towns`; text auto-wrapped at
  33 chars). THE CORE (OnTransition): BURN hides the Halcyon crews (FLAG_HIDE_CORE_HALCYON_CREWS) and shows a Covenant
  pilgrim at 21,17; SEAL hides the zealots (FLAG_HIDE_CORE_COVENANT) and shows the seal stone (TRICK_HOUSE_STATUE) whose
  inscription ends with the family name (BufferPlayerSurname). Flags 0x29C-0x29F.
  BizHawk pass (both endings, v8 save flipped to Seal by flags): North Reach walked/rafted with raftgo.py, all 6 trainers,
  both Calloways, Ho-Oh and Celebi caught (hidden on re-entry), every townsperson's line seen in at least one ending,
  memorial text, Core crews/zealots/pilgrim, weather. The Kiln old man moved from (5,8) to (4,8): below (5,8) is an
  elevation-4 tile you couldn't talk from; at (4,8) all four sides work (checked headless with libmgba).
- Done: title screen, intro and credits.
  - TITLE (`tools/ashen/gen_title.py` rewrites graphics/title_screen/): BG2 logo "ASHEN" (charred serif, ember cracks, 8bpp,
    tile 0 must stay blank), the dropping banner sprite reads "REQUIEM" (centred: VERSION_BANNER_LEFT/RIGHT_X 88/152),
    BG0 = burnt city at dusk with the CORE's cooling-tower stack (rayquaza.png/.bin, palette 14; clouds = smoke, entries
    2/12); `UpdateLegendaryMarkingColor` pulses colour 15 as an ember glow. `--mock out.png` previews without writing.
  - INTRO (`tools/ashen/gen_intro.py`): scene-2 sprites rebuilt from follower sprites (left frames 4-5, native size):
    Torchic's sheet = GRAFAIAI (trip = rotated frames), Volbeat = CHANDELURE, Manectric = TINKATON, Flygon = HO-OH
    (the starters' final forms); scene 1's
    silhouette = Ho-Oh. The credits' bike scenes share these sheets. Scenes 1-2 get a dusk-and-ash colour grade
    (`AshenSetPaletteGrade`, palette.c: graded in TransferPlttBuffer and in the fade starters' direct PLTT copies, only
    changed colours re-graded, near-white kept so flashes stay white); on in Task_Scene1_Load, off in MainCB2_EndIntro.
    Scene 3 is replaced by the FLASH (`Task_AshenFlash_*`, intro.c): the title skyline at night (core_night.pal) + caption
    "CINDERHALL, EIGHT YEARS AGO / 03:12" (BG1), the stack's glow beats faster, the screen shakes, music cuts to
    SE_M_EXPLOSION and a white-out, then the same city in grey (core_ash.pal), fade to the title. Vanilla Task_Scene3_* stay
    in the file, unreached.
  - CREDITS: three pages before vanilla's (PAGE_ASHEN_TITLE/STORY/ENGINE in src/data/credits.h): ASHEN REQUIEM created by
    Demon_Quingar91; Story, Scripts and Code: Claude (Anthropic) with Demon_Quingar91; PLAYTESTING (PAGE_ASHEN_TESTERS);
    built on pokeemerald-expansion (Rom Hacking Hideout) + stat editor by iriv24. ASHEN_PAGE_HOLD is worked out from
    PAGE_COUNT (57 * (115 + 21) / PAGE_COUNT - 21) so THE END still lands on the music however many pages we add.
    TESTERS: every tester who sends back a filled copy of the Playtest Checklist (Sheets artifact
    https://claude.ai/artifact/3g7UCAbxFwba5zy3w7QFaw, name in cell F1 "Tester (username)") goes on the Playtesting page
    (src/data/credits.h, four names a page; add PAGE_ASHEN_TESTERS_2 etc. after it when it fills). Player-facing password
    list: Docs artifact https://claude.ai/artifact/13wnjhaoeF7VNbE1txqGDX (update it when passwords change). Harness: `credits` plays the roll from the overworld.
- BizHawk playtest (Dec 2026, v7/v8 builds, harness below): every chapter's story scenes, gyms 2-10, the League, Hall of
  Fame, credits, Wren's epilogue, the Requiem choice (Burn), the Raft, Rebreather (bay -> Sunken Intake -> recorder ->
  back), Grapple Winch (Spillway falls), Suicune, the Spillway medic, Wren's gym, Dex's rematch (rad items fire) and a
  hidden rad item ran with no soft-lock. Chapter 1 and some gym interiors were skipped with flags/warps. Found and fixed:
  invisible walls on Glassfields' bottom edge (15,137)/(16,139); blast scars that cut Floodgate Road (Lanternrow could
  not reach Brineworks) and Pylon Walk's east exit (no way to the Skyway); Halcyon Bay's west strip was cut off from the
  deep water and the Spillway by one solid water tile (Route 128 layout 20,17); the save/continue screens counted 8 badges.
  Second run (new game, Seal ending): chapter 1 played in full, every chapter walked with go.sh (warps only past Fern's
  gates, Bram's holes, Vesper's statues, Skye's rooms and out of Nadia's maze); Floodgate Road, Pylon Walk and Glassfields
  fixes confirmed on foot; Seal sets FLAG_REQUIEM_SEAL only; Seal lines checked for Maelis, Ilse, Mara and all leaders.
  Celina (Glassfields) and Vivian (Nadia's gym) were female trainers with male battle pics: now Pokemon Ranger F / Lass.
  Obedience now follows the level cap (`GetAttackerObedienceForAction`, battle_util.c): a POKeMON obeys while its level is at
  or below `GetCurrentLevelCap()` (ten badges, then the League; no limit once Champion), whoever its OT is, so Wonder Trade
  and MON TOOLS mons at the cap obey. Drought weather (Bram's gym) holds a steady glare instead of pulsing (field_weather.c
  DroughtStateRun, Drought_Main): the vanilla flicker was harsh and a photosensitivity risk. A big follower (e.g. Rayquaza) hides NPCs
  behind it and takes A presses meant for the tile it stands on.
- Done: release prep. The Rare Candy test NPCs (Lanternrow black-market fence, the flat's candy man) are gone; MON TOOLS
  still come from DEMON in the flat and the `Demon` password. PHOTOSENSITIVITY NOTICE (`src/ashen_notice.c`,
  CB2_AshenPhotosensitivityNotice = gInitialMainCB2 in ld_script_modern.ld): shown once at power-on before the copyright
  screen (the intro ends in a white flash), A/START after 1 s or on its own after 10 s. The art tools (gen_ruins,
  gen_boards, tsedit) now also reserve the tiles of each layout's border metatiles and of every `setmetatile` value
  (`extra_metatiles` in gen_ruins.py): gen_boards had drawn the museum's boarded stairs over its black border tile (magenta
  outside the walls); the board art moved to tiles 432-435 of gTileset_LilycoveMuseum.
- Done: Demon stat editor (`src/ashen_stat_editor.c`, `special OpenAshenStatEditor` after `ChoosePartyMon`): Emerald
  Imperium's full-screen Stat Editor ported from iriv24's pokeemerald-expansion `release` branch (`src/ui_stat_editor.c`,
  graphics in `graphics/ashen_stat_editor/`): mon pic + Stat/Actual/EV/IV table, L/R cycle party, A edit, Left/Right
  +-1 (hold), Up/R max, Down/L zero, plus a Nature row (MON_DATA_HIDDEN_NATURE, like a mint) and SELECT = all IVs 31.
- Done: MON TOOLS (ITEM_MON_TOOLS = 878, key item, registerable to SELECT; `ItemUseOutOfBattle_MonTools` runs
  `EventScript_AshenMonTools` in `data/scripts/ashen_mon_tools.inc`, specials `AshenMT_*` in `src/ashen_mon_tools.c`):
  port of the user's Imperium Demon QoL "Mon Tools" menu: Heal Party, Stat Editor, Moves ("Learnable moves" = vanilla relearner with gAshenRelearnAll set: every level-up move at any
  level incl. pre-evos, egg moves, all compatible TMs/HMs owned or not, tutors; MAX_RELEARNER_MOVES raised to 300; forget = vanilla), Ability
  (species slots or any ability), Any Move, Customize (nature/shiny/ball/nickname/gender/form), Add POKeMON (+ level,
  learn move, customize), Add items (Dec 2026: 15 groups = battle / heal / status / hold / berries / key / POKe BALLS / TMs and
  HMs / evolution / training (vitamins, feathers, mochi, candies, mints, Ability Capsule / Patch, Bottle Caps, PP Up / Max) /
  Mega Stones / Z-Crystals / Tera Shards / radioactive / everything else, by pocket + gItemsInfo sortType in GetItemGroup;
  lists A-Z (CompareNames), TMs by move "Calm Mind  TM04", lists over 40 ask the first letter, item info panel (TMs show the
  move's), count picker 1 to what fits (key items and TMs 1); KEY ITEMS only those earned and not in the bag: KeyItemEarned
  in ashen_mon_tools.c names each key item the game gives and its story / flag condition, add a case for a new one; expansion
  placeholders are left out: TM slots with no move (TM52-TM100) and items whose text is "?????"; group
  in VAR_0x800A, letter VAR_0x800B), Friendship, Field (wild encounters on/off = FLAG_ASHEN_NO_WILD via WE_FLAG_NO_ENCOUNTER;
  time of day via RtcCalcLocalTimeOffset, forward only; outdoors the script then reloads the map in place with
  AshenMT_RefreshMapInPlace (silent warp, keeps surf/bike + facing) so the new light shows at once), Wonder Trade, Release Box. Long lists = first letter then a
  dynmultistack (ids + 0x1000 so MULTI_B_PRESSED can't clash); move/ability lists use DYN_MULTICHOICE_CB_ASHEN_INFO
  (info panel over the message box: type, category, power, accuracy, PP, description / ability description). "Any ability" is stored in MON_DATA_ASHEN_ABILITY
  (9 spare bits of PokemonSubstruct0, 0 = none) and applied by `ApplyAshenAbilityOverride` in GetMonAbility,
  PokemonToBattleMon, both switch-in spots (battle_main.c, Cmd_switchindataupdate) and the summary screen.
  DEMON in the player's flat (LOCALID_FLAT_STAT_EDITOR at 8,3) gives it (FLAG_RECEIVED_MON_TOOLS), and so does the
  `Demon` password (see PASSWORDS).
- Done: CITY REDESIGN, tier 1 (towns get their own layouts instead of the vanilla city shapes; the user wants no map that
  looks like Emerald's). SALTGATE DOCKS (`tools/ashen/gen_saltgate.py`, re-runnable from the pre-redesign layout at git
  d818d2ae): 44x52 stone quay town, north forest + gate road (x 27-28; Old Rail Bridge offset -10 / Saltgate up +10), open sea
  west and south, harbor basin, pier + jetty (pier scene: player 38,49, Ilse 39,49, Corin 32,49; ferry warpsilent 38,49).
  Rule-drawn quay curb / water shading / lawn rim / forest (tables in the generator), buildings + gate + statue + market +
  boats stamped from the old layout. Smugglers stand off the main route (Boone 11,44 up, Rika 3,12 right, Tack 25,49 right).
  After a re-run: gen_seam_tiles, gen_border_subst, gen_edge_extend, gen_static (gen_rad_items only for that map: it reshuffles every map).
  THE KILN (`tools/ashen/gen_kiln.py`, re-runnable; stamps from the untouched LavaridgeTown layout): own LAYOUT_THE_KILN
  30x24 (General + Lavaridge), a foundry town in a rock bowl (autotiler from Lavaridge/Jagged Pass/Mt Chimney rock), open
  only east (rows 9-15; road rows 12-13; Glassfields connection offset 54 both ways). North row: Bram's foundry = gym door
  6,11 (sign 8,11), clinic 13,11, mart 19,11; hot spring on the NE terrace (soakers 24,5 / 25,5). South lane rows 20-21:
  Wellness Office 13,19, furnace house 19,19 (crew-only trigger 19,20 pushes you to 19,21). Slag yard SW (rad stim 4,19).
  RUSTLINE (`tools/ashen/gen_rustline.py`; re-run from a clean `git checkout data/tilesets/secondary/rustline
  src/data/tilesets/graphics.h`): a rail yard, 40x22. Two tracks (rows 9 and 13; new track-bed metatile drawn in palette 6)
  and every car stands ON them (car top layer over the track bed): gym 12,9, clinic 19,9, mart 26,9, workshop 31,13, the
  Core Shuttle wreck 6,13, condemned car, caboose, rusted car. Gateways where the connections expect them (north gate x 13-19,
  west checkpoint rows 7-10, south road x 12-19); the eviction scene plays on the open ground below the tracks (rows 14-17).
  GARDENSHADE (`tools/ashen/gen_gardenshade.py`): 32x24 hollow under the NW cliff (tunnel kept at 8,1 for Mirewood), Fern's
  dome gym (door 14,8) at the head of the avenue (rows 9-12, east edge rows 8-12 -> Withered Walk, offset 0), mart 23,5 and
  clinic 27,5 by the east gate, lab 15,18, fenced beds of dead stalks, broken hedges, two boarded cottages. Wren's arrival runs
  in from x 21 along row 10 (row 12 if the player came in below row 11) and stops beside the player at the east edge.
  LANTERNROW (`tools/ashen/gen_lanternrow.py`, own LAYOUT_LANTERNROW, stamps from vanilla Fallarbor): 40x21 town strung
  along one road (rows 8-10, both edges; back lane rows 17-18) under a north cliff. North: tutor 4,7, Vesper's dome 17,7,
  clinic 28,7; south: Lantern Press 10,16, mart 25,16, crater. Corin + herald at 34,9 / 32,9 (scene triggers x 37), west
  gate triggers x 1 (rows 4-10). Road pieces by neighbour rule (2e8-2fa). The back lane starts at x 4: x 0-3 rows 11-18 are solid
  woods because Floodgate Road has cliff and water on that stretch of the edge.
  BRINEWORKS (`tools/ashen/gen_brineworks.py`, stamps from the pre-redesign layout at git f041b18a): 40x50 (was 40x60)
  harbour slum behind a sea wall (west x 0-4 sea). Two-wide road grid: N-S x 20-21 full height (north edge -> North Reach,
  south edge -> Hollow Road) and x 30-31 rows 12-44; E-W rows 12-13 (east edge -> Floodgate Road) and rows 30-31.
  Purification Tower 12,10/13,10 (NW block), gym 26,10, clinic 23,18 (heal 23,19), mart 27,18 (both full 4-wide stamps).
  Arrival triggers x 37 rows 8-13 (rat 32,12, king 34,12, Juno 33,11, Tal 33,13, Wren 35,11). NORTH FENCE: a real iron fence
  across the north road (row 2, x 18-23, signs on it) that Brineworks_OnLoad replaces with road at story 39 (check_reach
  can't see that, so Brineworks shows SPLIT up-edge findings and North Reach UNREACHED: fine). Groves have even heights
  (top + trunk); stray stamp sign posts without a sign event become ground. Floodgate Road's west end bends down to rows
  11-13 to meet the cross street. Pipe King 32,41,
  postgame twins 11,12 / 14,12, Corin 9,11.
  OLD QUARTER (`tools/ashen/gen_oldquarter.py`, own LAYOUT_OLD_QUARTER; resets gTileset_Petalburg to REV first, then draws
  GRAVESTONE metatiles into it with tsedit: headstone, stone cross, broken stone, palette 3, COVERED layer): 36x30 cathedral
  precinct. Cathedral (gym building) door 18,7 over a paved forecourt; ossuary 6,6 in its churchyard (NW); hedge-walled
  graveyard (SW, gate x 9-10 row 15); memorial garden of crosses (NE, item inside); clinic 26,14 (heal 26,15), mart 30,13;
  two burnt houses on a lane (doors 23,21 / 29,21, LockedDoor) over the baptismal pool. Roads: west edge rows 12-13 (Hollow
  Road), east edge rows 16-17 (Pylon Walk); arrival triggers x 1 rows 12-13 (Osric 4,11), east-gate triggers x 35 rows 16-18.
  Scars use the gen_scars pieces (charred trees 22b-22e, scorched grass 234-240, scorched road 235-242).
  SKYWAY (`tools/ashen/gen_skyway.py`, own LAYOUT_SKYWAY, stamps from the Fortree layout at REV, no new tiles): 40x24.
  Long dirt road rows 9-10 (west entry rows 6-10 from Pylon Walk, east rows 7-10 to Spire Road). NW: station pylon (door
  4,4) + house on its walkway (11,4), ladder 4,6-7. North: clinic 16,7 (heal 16,8), mart 21,7. NE: two locked pylon homes
  (29,4 / 36,3), lookout on the far platform 35,4. SW: the parked express = gym 11,18, cordon at 11,19. SE: Skye's hangar
  pylon 28,15 (ladder 28,17-18). South lane rows 20-21; big dead trees. Arrival triggers x 1 rows 6-10 (Calloway 5,9),
  east triggers x 39 rows 7-10. Stamps skip forest/ground cells (BG set in the generator).
  HALCYON SPIRE (`tools/ashen/gen_halcyonspire.py`, own LAYOUT_HALCYON_SPIRE 80x40, stamps from Lilycove at REV): the core
  (x 0-47, rows 0-26) is one flat level; the harbor (rows 27+) and the east terraces/beach (x 48+) are the old cells, joined
  cell by cell (fence stubs where the old side is a ledge/cliff). Spire door 23,6 over a paved plaza; museum doors 6,5/7,5
  (steps flattened to level 3); Core Lift 35,6 (trigger 35,7); office 40,6, houses 41,12 / 37,23, hotel 20,24, club 31,23
  (LockedDoor); clinic 4,22 (heal 4,23, epilogue Wren 5,23); mart 13,25. Boulevard rows 15-17 from the Spire Road gate
  (x 0-3 rows 12-19, arrival triggers x 1 rows 12-19, Wren 4,16; (0,14) fenced: Spire Road has a ledge there). Relay door
  12,32 unchanged. WATERFRONT (`tools/ashen/gen_spire_waterfront.py`, run AFTER gen_halcyonspire.py; re-runnable on the current
  layout): everything south of row 26 and east of x 47 (Lilycove's old harbor, terraces and beach) is redrawn: EAST TERRACE
  (villa = core house stamp, locked door 52,6 + VillaSign 54,6; boarded house 55,15 kept; boulevard on to the PROMENADE x
  59-61), SOUTH QUAY rows 27-32 (lanes, lawns, Relay building kept at 9-15,27-32 with its forecourt rows 33-34), sea walls by
  the Route 110 stone-edge autotiler, a stone PIER x 21-24 rows 33-38 (General 055-067 platform pieces; docker 22,34, Super Rod
  angler 23,37), ILSE'S JETTY x 62-67 rows 29-31 (Ilse 66,30), the UNDERTOW headland (Lilycove sea-cave rock x 66-74 rows 0-5,
  water door 70,5) standing in open sea. Then gen_seam_tiles / gen_border_subst / gen_edge_extend / gen_static.
- ROUTE REDESIGN, tier 2 (routes get their own layouts too). WITHERED WALK (`tools/ashen/gen_witheredwalk.py`, stamps from its
  own layout at git 77aa62b4): 60x20 dead farm belt. Road in from Gardenshade rows 9-11, bends at x 12-14, out to Rustline
  rows 7-9. North: dead-flower plot (stamp), cut-tree pocket (Revive 2,2, tree 2,6), boulder, farmhouse (old day care,
  sign 36,5, boarded door 38,5), fenced tall-grass meadow (gate x 48-49). South: charred orchard (two rows of burnt trees),
  second plot, irrigation pond, dead grove with the berry planter (berries 39-41,15), tall-grass field. Trainers watch the
  road: Brandi 13,5 / Melina 21,4 (face down), Derek 23,11 / Aisha 34,11 (face up).
  OLD RAIL BRIDGE (`tools/ashen/gen_oldrailbridge.py`, stamps from its own layout at git c2475938): 40x100 canal valley.
  The HIGH LINE is a straight viaduct x 20-25 (sides 20/24, deck 21-23, shade 25) from the north gatehouse (18,6; door
  19,10) to the south gatehouse (18,88; door 19,92), boarded, with a collapsed span rows 62-70 (rock pile in the water).
  The low road: west embankment (x 2-13) -> crossing band rows 39-43 under the viaduct (vanilla Route 110 block) -> east
  island (x 27-37) -> band rows 55-59 -> signal-box island (SIGNAL BOX 3 at 4,73, door 6,78) -> south bank -> Saltgate
  (x 16-18). Shores by `tools/ashen/autotile.py` (learned from Route 110's stone canal edges). Raft-only islet 31-35,70-75
  holds the X Speed. Trainers: Dale 10,22, Edward 4,31, Joseph 17,40 (sight 2), Timmy 33,48, Kaleb 6,66.
  PYLON WALK (`tools/ashen/gen_pylonwalk.py`, own LAYOUT_PYLON_WALK + gTileset_PylonWalk = copy of Petalburg, reset to
  git da767010 on each run): 50x20. New art drawn into the copy (palette 3 greys): a 2x3 steel lattice PYLON, the same lying
  down (3x2, toppled), WIRE and a LOOSE wire end (top layer over grass, walkable). Pylons at x 3/11/27/35/43 rows 2-4, the
  fallen one at 18-20 rows 3-4. Road rows 6-7 from the Old Quarter, down x 21-22, rows 12-13 to the Skyway. Pond (stamped,
  3,10), berry soil 23-24,17. Phil 12,5, Maris 31,10, Doran 44,15, Jenna 36,6, kid 28,6, scavenger 20,8.
  OLD HIGHWAY (`tools/ashen/gen_oldhighway.py`, own LAYOUT_OLD_HIGHWAY + gTileset_OldHighway = copy of Fallarbor reset to
  git d9624964 each run): 100x20 four-lane highway. New art (palette 3 greys / palette 1 car colours): ASPHALT (3 variants),
  DASH (centre line on row 9), CRACK, guard RAIL / RAIL_BROKEN, three wrecked CARS (2x1, red/grey/burnt). Asphalt rows 8-11,
  rails rows 7 and 12 with gaps, ash drifts (ash grass) over the lanes, ash shoulders, ash woods rows 0-3/16-19, glass
  workshop stamped at 31-36,2-5 (sign 31,5, door 33,5). Dillon 12,8, Sophie 22,4, Coby 44,13 (sight 2), Jaylen 60,8,
  Lung 70,11, Wyatt 85,8. Art generators that copy a tileset must protect the metatiles the map will use: they write the
  OLD map's blocks into the layout before opening TilesetEditor (otherwise every slot looks free and the art overwrites
  the ground/tree metatiles). gen_pylonwalk does the same.
  FLOODGATE ROAD (`tools/ashen/gen_floodgate.py`, own LAYOUT_FLOODGATE_ROAD, Lilycove tileset, no new art): 80x20. Levee
  road rows 8-10 from Lanternrow, drops at x 18-20, rows 12-13 to the Brineworks. The walled CANAL rows 13-16 x 23-74 (Route
  110 stone edges by autotile.py), its outflow x 23-28 runs off the bottom edge (gen_edge_extend: SOURCE Route121). Sluice
  house stamped at 32,1 (door 34,6, sign 36,7), old pier into the canal at 43,12 (sign 42,11), berry rows 12-15,5 and
  60-63,11. Cut-tree pockets: (10,4) -> Carbos 10,2; (60,4) -> Revive 61,2; (18,15) -> Zinc 19,17 (a 0x0C6 canopy cell beside
  each cut tree). Cale 8,8, Tammy 6,15, pipefitter 24,11, Myles 40,7, Pat 54,11, Vanessa 63,6, Marcel 70,7 (sight 3).
  SPIRE ROAD (`tools/ashen/gen_spireroad.py`, own LAYOUT_SPIRE_ROAD, Fortree tileset, no new art): 40x100 forest road. All
  forest; clearings carved on an even grid (2x2 trees stay whole). In from the Skyway rows 6-11 (road rows 8-9), south at
  x 18-21 (road 19-20), out east to the Spire on rows 52-59 (road 55-56 = Spire rows 15-16). Clearings: pilgrims' rest
  24-37,2-15 (Kira 26,9, pilgrim 34,8), marsh 2-15,14-31 (Hayate 14,22, Nest Ball 6,15), meadow 24-35,20-45 (Brandt 24,36,
  Elise 31,43; pocket 36-37,40-41 behind cut tree 35,40 -> Revive 37,40), hollow 4-15,34-49 (Rook 13,40), pond 24-35,64-79
  (Holm 25,66, berries 26-29,65), sealed tomb 2-17,82-97 (stamp at 5,84, door/sign 8,87; berries 12-14,84/86). North pocket
  10-11,2-5 behind cut trees 10,5 / 11,5 (hidden Rare Candy 10,2).
  HOLLOW ROAD (`tools/ashen/gen_hollowroad.py`, LAYOUT_HOLLOW_ROAD on its Rustboro copy, stamps from its layout at the REV
  in the script): 40x80. North: the sunken lane x 20-21 from the Brineworks straight to Hollow Wood's north arch (20-21,29-31,
  warp row 30); west the shut-up village (shop stamp 4,6 door 6,9; berry rows 4-8,12-13; gravedigger 4,16, mourner 10,15),
  east the dead lake 26-36,6-20 (autotile rules from Route 104/102/120 ponds; Ivan 24,12 facing left; berries 28-30,22;
  pocket 36-37,24-25 behind cut tree 36,23). The wood is a tree wall rows 28-43; south arches 10-11 and 30-31 (warp row 42,
  arrive 10,43 / 30,43). South: sea x 0-7, boarded house 10,49 (door 12,52), meadow, road rows 62-63 east to the Old
  Quarter. Darian 17,62, Billy 23,57, girl 9,56, pilgrim 33,50. Expected check findings: SPLIT up<->right (the route goes
  through Hollow Wood).
  GLASSFIELDS (`tools/ashen/gen_glassfields.py`, LAYOUT_GLASSFIELDS on its Mauville copy, stamps from its layout at the REV in
  the script): 40x140 desert valley walled by solid rock. Rock edges by an autotiler whose rules come from vanilla mountain
  routes (Route 111/112/114/115/113, 8 neighbours + 2 above/below; pond-water metatiles excluded). Deep sand with scattered
  glass/slag pieces; road x 15-16 from Rustline (bottom x 13-19) north to rows 9-10 and west to the Old Highway (junction
  rows 6-13, roadblock 2,8/2,10 + triggers 4,8-10); branch rows 66-67 west to the Kiln (open rows 63-69). Stamps: rest stop
  28,15 (door 29,18, sign 28,19), berry soil 24-31,22, cooling stack 4,49 in the west bay (door 5,54; bay mouth = cut tree
  8,52 beside rock 8,53), sealed ruins 28,84 (door 31,88), boarded house 27,101 (door 30,106, sign 33,107), survey station
  32,112 (door 34,119), oasis pool 27-30,113-121. gen_door_lines' Glassfields keys follow these doors. Harness warps take
  y < 128 (signed byte).
- INTERIOR REDESIGN, tier 3. HOLLOW WOOD (`tools/ashen/gen_hollowwood.py`, own LAYOUT_HOLLOW_WOOD on General + Rustboro,
  re-runnable; run after gen_badge7.py, which still points it at Petalburg Woods): 40x40 forest burned from its heart, trees
  charred near the middle (gen_scars' Rustboro scar art: 1d4->209, 1d5->20b, 1dc->20a, 1dd->20c, 1d6->211, 1d7->210,
  1e6->212, 1e7->20f) and green at the rim. North gate warps 18-19,5 -> glade (sign 13,7, cut-tree pocket 22-23,2-5 with the
  Great Ball) -> trail down to THE HOLLOW (14-25,16-27) around the dead giant (18-21,20-23; hermit 17,24, Covenant scout
  23,23). West: ash drift (tall grass, LYLE 6,15) -> south-west clearing -> gate 8-9,34. East: the fallen line (logs
  d5/87/d6, boy) -> south-east clearing (sign 24,31) -> gate 30-31,34. No ledges; south gates are 204 arrow warps (press
  Down on the tile).
  PURIFICATION TOWER (`tools/ashen/gen_purification.py`, re-runnable): own LAYOUT_PURIFICATION_TOWER_1F/2F/3F on General +
  Facility in Aqua Hideout's art (was Devon Corp's office). Each floor = one hall drawn by rule (frame 2e0 / face 221 / shadowed
  229 first floor row and column / 228 floor; 2DF is a warp PAD, never floor) + stamps: stairwells in the north wall (2b3 up,
  2c3 down, warp = middle face cell), generators, wall cabinets, railed tanks (water forced solid), crates, the main tank
  (B1F reactor). 1F lobby 19x11 (mat 9-10,10; stairs 16,1; displays = signs 5,1 / 12,1), 2F filter hall 19x14 (two filter
  beds; stairs 16,1 down / 2,1 up), 3F main tank 19x12 (stairs 2,1; Corin 12,4 by the tank; Maelis walks 8 steps along row 2).
  FURNACE TUNNELS (`tools/ashen/gen_furnace.py`, re-runnable): own LAYOUT_FURNACE_TUNNELS 36x38 on General + Lavaridge (was
  Fiery Path). Rock by an autotiler learned from Fiery Path + Magma Hideout 1F, floor 0x308; machines from Magma Hideout 4F
  (tank 36d.., generator 386.., drills); lava channel 10-25,10-12 (347 top, 346/289 sides, 215/213 bottom corners, 3a3 rim).
  Entrance warp 18,36 -> gallery (generator, warning sign 21,24) -> shaft -> incinerator hall 4-31,10-18 (crew 27,17 / 8,15)
  -> east passage (guard 33,8 faces left, forced) -> burn chamber 16-33,2-6 (VOSS 19,4 faces right, collapsed-shaft sign
  15,4). West pocket behind Strength boulders 8,28/8,29 holds the Fire Stone.
  SPIRE TOWER (`tools/ashen/gen_spire_floors.py`, re-runnable): HalcyonSpire_1F-5F on own LAYOUT_HALCYON_SPIRE_TOWER_1F..5F
  (General + Facility, 20 wide; was Lilycove Dept Store). Devon art (wallpaper with windows, red carpet, sofa 349.., table
  3b8.., armchairs, glass cases 2dd/2e5, desks 3a3.., stools, bins) on 1F/2F/3F/5F, Space Center art on 4F security
  (grey floor, window wall, monitor bank; its stair door is 2BC, SC's own cell there is plain art). Devon secondary pieces
  look the same under the General primary (checked). Stairs zig-zag: 1F up 17,1; 2F down 17,1 / up 2,1; 3F down 2,1 /
  up 17,1; 4F down 17,1 / up 2,1; 5F down 2,1 / roof 17,1 (Calloway 17,2). Elevator doors are solid (signs). 1F guard
  17,2 runs down column 17. 5F Director's desk = table 7-11,3-7, signs 8-10,4. ROOF = LAYOUT_HALCYON_SPIRE_ROOF 22x15
  (Building + Shop, the store roof's pieces on a new plan): stair hut door 4,3, six garden beds (signs 11,7 / 12,7),
  vending 18-19,0-1, benches, Mara 12,5.
  THE CORE (`tools/ashen/gen_core.py`, re-runnable): own LAYOUT_THE_CORE 40x47 (General + Lavaridge; was Mt Chimney). The
  south rim (Core Lift station, fence, cable, path down to the League; rows 31-43, x 13-30) is stamped from Mt Chimney IN
  PLACE so warps 17-18,36 / 20-21,41 and the rim signs keep their cells; the bowl reaches it by the ladder at 26,32. Rock by
  an autotiler from Mt Chimney + Jagged Pass; ground 0x271 (walkable rock top). Molten core = lava 15-24, rows 0-7 (31c/289
  sides, 215/213 corners, 3a3 rim row 8); control housing 14,5-6 (Ilse 13,6 on the west platform). Halcyon's works (Magma
  machines) on the east platform; bowl rows 9-29 with outcrops; Maelis 24,19, memorial/pilgrim 21,17.
  CLINICS + MARTS (`tools/ashen/gen_clinic_mart.py`, re-runnable): every *_Clinic of ours uses LAYOUT_ASHEN_CLINIC (14x10)
  and every *_Mart LAYOUT_ASHEN_MART (13x9). The clinic keeps the vanilla counter block (nurse 7,2, machine, PC 10,1)
  because the heal animation is drawn at fixed screen offsets from the player at 7,4 (also the whiteout respawn,
  DEFAULT_POKEMON_CENTER_X/Y); new room: no escalator or emblem, stool bench west, table 10-11,5-6, door mat 6-7,9. The
  mart keeps the clerk's counter (clerk 1,3) and clock wall; new stock layout, door mat 5-6,8.
  HOUSES (`tools/ashen/gen_houses.py`, re-runnable): Lanternrow Press (14x9), Lanternrow Tutor (10x8), Mirewood Pump House
  (12x8) on own layouts in GenericBuilding house art (rule-built walls + stamped cabinets, drawers, TV, sink, fridge, tables,
  rug set, plants); Skyway Hangar (12x7) and Skyway House (10x6) in tree-house wood with the trunk pushed east. Skyway_Car's
  warpsilent into the hangar (2,4) is rewritten by the script.
  ROOMS (`tools/ashen/gen_rooms.py`, re-runnable): Gardenshade Lab (15x11, Lab art: shelves, PC desk, notes, the old
  starter machine as the soil analyser, towers, boxes; the 15 lab signs follow their furniture), Rustline Workshop (14x9,
  BikeShop art: counter east, uncle 10,2), Wellness Office (13x8, Shop art: counter, clerk 3,2, planters).
  ROOMS 2 (`tools/ashen/gen_rooms2.py`, re-runnable): Skyway_Car = LAYOUT_SKYWAY_CAR 20x7 dining carriage (InsideShip art;
  ride-in 2,4 via Skyway_Station's warpsilent; Calloway 9,4, agents 12,5 / 13,4; exit mat 18,5). The three cable stations
  share LAYOUT_CABLE_STATION 17x12 (platform stretched east, car 6,3 / operator 6,6 unchanged, mat 8-9,11). CoreMemory =
  LAYOUT_CORE_MEMORY 20x10 control room (consoles, desks, stairs 17,1; parent walks 15 right + 1 up from 2,2; you at 7,8).
- GYM REDESIGN, tier 4. BRINEWORKS GYM (`tools/ashen/gen_gym_brine.py`): LAYOUT_BRINEWORKS_GYM 11x22, three raised bars
  (218/219/21a top edge, 220-222 body, 228-22a face, vanilla's shadow pieces 237/203/22f/204 right of and below each bar)
  make a switchback; stage + statues stamped; door 5-6,21. OLD QUARTER
  GYM (`tools/ashen/gen_gym_oldquarter.py`): LAYOUT_OLD_QUARTER_GYM 18x28, one-wide aisles by an autotiler learned from
  Dewford gym (stage/hall excluded from learning; void far from aisles forced to 208; vanilla's lone rim end 204 -> void
  and the double rim 228 -> single 20f where no aisle is on its right, which left stray wall stubs); Brenden 15,9 / Lilith 13,5 /
  Jocelyn 11,7 stand in niches with sight 1 over the main aisle (forced); Takao, Laura, Cristian at side-aisle ends.
  KILN GYM (`tools/ashen/gen_gym_kiln.py`): LAYOUT_THE_KILN_GYM_1F/_B1F 19x24 in Lavaridge gym art. 1F = east-west bays
  (yellow walls), B1F = four north-south flues (pink walls), so every bay crosses every flue; each pit (1F hole 212/213/
  227/21d over a B1F vent 238/239/23b/23c/23a) is a two-way warp pair (1F warps 0-1 = door 9-10,23, pit i = 1F warp i+2 =
  B1F warp i). Rising pops you out ONE TILE EAST (LavaridgeGymB1FWarpExitEffect_PopOut), so the cell east of every pit must
  be clear 1F floor (the generator asserts it). Route: (11,20) -> (12,15) -> (16,14) -> (16,10) -> (7,10) -> (6,5) -> Bram
  9,2 on the stage; ledges at x 9 (rows 8/13/18) drop from Bram back to the hall. Buried trainers lie in warp-less pits.
  RUSTLINE GYM (`tools/ashen/gen_gym_rustline.py`): LAYOUT_RUSTLINE_GYM 16x30, Mauville dais + hall stamped, three signal
  lines (rows 11-12/16-17/21-22: pole every 3rd column, 2-wide gates green/red/dead poles) and pole fences (236 head, 246
  stack, 24e base) as lanes. The Mauville specials (field_specials.c) take switch coords + map size from
  `src/data/ashen_rustline_gym.h` (written by the generator) and scan the whole map on this map; never use FloorTile 0x21A as
  floor (it toggles). SetAltBarriers = `special MauvilleGymSetDefaultBarriers` (one flip). Puzzle from an annealing search
  (longest route, no soft-locks): switches 4 (0,19), 2 (14,24), 1 (14,10); Nadia 8,2; door 7-8,29.
  LANTERNROW GYM (`tools/ashen/gen_gym_lanternrow.py`): LAYOUT_LANTERNROW_GYM 28x36, rooms joined only by teleport pads,
  walls/shading by an autotiler learned from vanilla Mossdeep gym; Vesper's dais (x 21-25 rows 4-8, pad 21,6 =
  WarpToEntrance -> 13,33) stamped in place. Four 2x2 statue loops (two statues each, a switch press moves them one step
  round) guard one-wide passages: purple (8,22) x2, yellow (17,22) x1, green (22,15, west column) x2, red (11,13) x3;
  orange blocks (0x214) close the loop sides. The generator searches (position, presses mod 4): no soft-locks, 101-step
  route (ASHEN_ROUTE=file dumps it for a headless walk). CoreMemory's return warp follows Vesper (23,8). STONE LANTERNS
  (new art drawn into gTileset_MossdeepGym by the generator, which resets that tileset from git first) stand in 13 room
  corners (LANTERNS list; the search re-checks the puzzle with them, and none is in a trainer's line of sight).
  GARDENSHADE GYM (`tools/ashen/gen_gym_gardenshade.py`): LAYOUT_GARDENSHADE_GYM 20x25, 2x2 hedge blocks with one-wide paths
  (columns 1/4/7/10/13/16/18, rows 4/7/10/13/16/19), hedges by an autotiler learned from vanilla Fortree gym; Fern's stage
  (x 8-12) and the hall (x 7-12 rows 20-24) stamped. Seven gates (annealing search with rotgate.py, header written by the
  generator): 85 steps / six gate turns instead of 27, no soft-locks (checked on the finished layout). Fern 10,2; door 9-10,24;
  trainers at the dead ends (ASHEN_SPOTS=1 lists them).
  SKYWAY GYM (`tools/ashen/gen_gym_skyway.py`): LAYOUT_SKYWAY_GYM 39x52, the cars stand in a yard, one row per step (hall
  15,44 -> Tailwind/Crosswind row 33 -> Updraft/Gale/Downdraft row 22 -> Jet Stream/Storm row 11 -> cockpit 15,0), each car
  11x8 with its tatami (red/green/blue) placed differently and its doors where the next cars are. The generator moves every
  coordinate: door bg events + warps, arrival mats (2 cells, warp back), the scripts' mat setmetatiles and warpdoor targets,
  and `src/data/ashen_skyway_gym.h` (door table read by PetalburgGymSetDoorMetatiles on this map). Skye 19,2. PASSENGER
  SEATS (new art in gTileset_PetalburgGym, reset from git each run) fill the side columns beside each tatami, rows 4-6;
  a search checks every mat still reaches its car's doors.
  SALTGATE GYM (`tools/ashen/gen_gym_saltgate.py`): LAYOUT_SALTGATE_GYM 22x17 (General + Facility, was Stern's shipyard 1F):
  shipyard wall (hooks, monitors, parts bank), the flooded dry dock behind harbor railings (34d/34e/347/268/356, gap
  357/355), a yellow gangway (35b) over the water to Dex at its end (11,4), the yard with crate stacks; door 3-4,16.
  Every gym is now on its own floor plan (tier 4 done).
- LEAGUE (`tools/ashen/gen_league_rooms.py`, re-runnable, reads the vanilla layouts): LAYOUT_ASHEN_ELITE_SABLE/MOIRA/VERA/
  VARRICK 17x20 (one plan in Sidney's metatiles translated to each Elite's family: exit door 8,1-2, arena x 6-10 rows 4-9,
  Elite 8,5, capsules on both walls + a standing pair, entry doors 7-9,18-19, warp 8,19; data/scripts/elite_four.inc
  coordinates rewritten), LAYOUT_ASHEN_LEAGUE_HALL 15x14 / _HALL_LONG 15x24 (stairs climb the west side, landing runs
  east to the door 11,2; stair foot 2-4 = warps 0/2/3), LAYOUT_ASHEN_LEAGUE_LOBBY 23x14 (nurse counter kept in place for
  the heal anim + respawn 3,4; shop counter x 7-11, clerk 10,2; gate 16-17,1, guards 15,2 / 18,2, script thresholds
  moved; door 11-12,13), LAYOUT_ASHEN_CHAMPION 19x13 (the octagon widened: vanilla columns 4 and 8 repeated, everything
  3 east; Aurel 9,5). Headless: lobby -> Hall5 -> Sable walk-in, Hall4 -> the whole Champion scene into the Hall of Fame.
- Sweep after the gym redesign (Dec 2026): check_maps 6 known (0 since round 27), check_edges 0, check_reach / check_routes only the known
  exceptions (puzzle gyms, raft/dive/falls, scripted props, Brineworks fence, Hollow Road via Hollow Wood, Relay barriers);
  all 89 maps of our group load headless (warp in at their first warp, player free, on the right map).
  CATACOMBS (`tools/ashen/gen_catacombs.py`, re-runnable; run it after gen_badge7.py, which still points them at Mt Pyre):
  own layouts LAYOUT_CATACOMBS_B1F 30x22 / _B2F 26x20 in Mt Pyre's art (General + Facility), walls drawn by rule (two-row
  wall with a pillar every 3rd column above floor, end caps, shadowed top/left floor, void). B1F: stairs up to the Old
  Quarter ossuary (5,2; arrive 5,3) -> vestibule -> corridor -> gallery of names (keeper 14,4, mourner 24,7) -> south
  corridor -> lower crypt (MARK 15,15) -> west corridor -> descent chamber, dark passage down (3,13). B2F: stairs up (4,2)
  -> antechamber -> corridor (LEAH 10,5) -> hall of urns (Ultra Ball 23,3) -> corridor down (ZANDER 21,11) -> chapel,
  MAELIS 6,15 / CORIN 6,17 at the altar end. One warp per way (Mt Pyre had two surface exits and four B2F warps).
  DOOR LINES (`tools/ashen/gen_door_lines.py`, run AFTER the town generators, which write the shared LockedDoor /
  BoardedDoor signs): every locked/boarded door in Brineworks, Old Quarter, Halcyon Spire, Skyway, Gardenshade, Glassfields
  and Saltgate has its own line (<Map>_EventScript_DoorLine<N>, between `@ >>> door lines` / `@ <<<` in scripts.inc).
- Done: map art pass 1. Blank signposts removed; Rustline_RailCar has its own one-room layout (LAYOUT_RUSTLINE_RAILCAR);
  Old Rail Bridge's path below the signal box ends at its door. RUSTLINE: every building is a rail car
  (`tools/ashen/gen_rustline_cars.py`, tileset gTileset_Rustline + LAYOUT_RUSTLINE; cars in palette 6; doors are
  MB_NON_ANIMATED_DOOR step-ins). RUINS: 32 unused buildings look wrecked (`tools/ashen/gen_ruins.py`: holes, scorch,
  cracks, smashed windows; heavier in the tinted maps; edits tilesets IN PLACE, so re-run only from a
  clean checkout of the files it touches). BOARDS: `tools/ashen/gen_boards.py` (run right after gen_ruins, same clean-
  checkout rule) nails wooden planks over every door tile with no warp on any reachable map (61 doors: houses, caves,
  ferry/monorail cabins, Spire elevators) and makes those cells solid; a new door without a warp needs a re-run.
  SCARS: `tools/ashen/gen_scars.py` (run third, same rule; MAPS dict = map -> severity) puts burn zones on the 16
  tinted maps + Old Rail Bridge: charred trees, scorched ground/tall grass (behaviors kept, so encounters still work),
  solid craters (2x2) and rubble, walkable debris. Solid pieces avoid events/trainer sight and are reach.py-checked so
  nothing reachable gets cut off (reach starts = edge cells facing a walkable cell of the connected map; the first version
  counted every edge cell and walled off Gardenshade's lab and the middle of Floodgate Road, fixed by hand since). Glassfields and Brineworks have no tile slots left after it. `tools/ashen/tsedit.py`
  = shared add-tiles/metatiles-to-a-tileset helper. All three generators keep secondary tile slots 496-511 free (field_door.c
  copies door animation frames there) plus the tileset's animation slots. Full regen: reset every tileset/layout file
  they touch to d425e1a4~1 (own-tileset copies re-copied from Mauville/Rustboro), then gen_ruins -> gen_boards -> gen_scars. Maps with their own tileset copy (`tools/ashen/own_tileset.py`, also listed in
  field_door.c sAshenTilesetCopies so doors animate): OldRailBridge, WitheredWalk, Gardenshade, Glassfields (from
  Mauville), Brineworks, HollowRoad (from Rustboro); each now has LAYOUT_<MAP>. `tools/ashen/mapedit.py` = layout edit +
  preview helpers (render with tint='withered').
- The main story is complete. Open: more ending-keyed postgame beyond North Reach and Mirewood (FLAG_REQUIEM_BURN / FLAG_REQUIEM_SEAL); playtesting. Free edges: none left on the Spire's top (x 14-15 = Old Cinderhall, x 31-74 = the North Strand, x 75-79 = the Breakwater). (Harbor door = Halcyon Relay now.) (Brineworks north = North Reach now.) (Halcyon Spire's east edge = Halcyon Bay now.)
  Gardenshade's tunnel (8,1) = Mirewood now (postgame). The Spire's villa = the Thane Residence now.
- LOCALID names are global: check `include/constants/map_event_ids.h` for clashes (e.g. vanilla LOCALID_TOWER_*).
- Corin's teams switch on `VAR_STARTER_MON` (0 Litwick player -> Corin's Tinkatink line, else Litwick line).
- Corin's pier teams use hand-picked moves for fair lv5 fights (see trainers.party comment).

## Conventions
- Maps live in group `gMapGroup_AshenRequiem`. Map script includes go next to
  `AbandonedShip_Deck/scripts.inc` in `data/event_scripts.s` — NOT inside the `.if IS_FRLG` block.
- Story progress: `VAR_ASHEN_STORY` (0 ferry, 1 pier, 2 after Corin, 3 got Pokedex, 4 badge 1,
  5 met Wren in Rustline, 6 found parent's ID in the rail car, 7 badge 2, 8 past the Rustline west
  checkpoint, 9 Wren in Gardenshade, 10 badge 3, 11 got Fern's soil report, 12 Bram opened Rustline's north
  gate, 13 Kiln clinic pledge scene, 14 got Voss's burn manifest, 15 badge 4, 16 beat Corin in Lanternrow,
  17 gave the manifest to the Lantern Press, 18 badge 5, 19 saw the Core flashback, 20 Vesper's aftermath,
  21 Brineworks arrival, 22 beat Corin in the Purification Tower, 23 badge 6, 24 Osric at the Old Quarter gate,
  25 Maelis showed the control log, 26 badge 7, 27 Calloway's invitation at the Skyway, 28 monorail
  collapse, 29 Skye's rescue (gym opens), 30 badge 8, 31 Wren's plan at the
  Spire, 32 lobby guard drawn off, 33 took the Renewal Plan + beat Calloway, 34 badge 9 (Mara turns),
  35 beat Corin at the Core rim, 36 badge 10 (Ilse's confession), 37 Champion (Hall of Fame),
  38 Wren's epilogue, 39 Requiem choice made).
  `VAR_SALTGATE_STATE` 1 = north gate open; `VAR_RUSTLINE_STATE` (0x409B) 1 = west checkpoint open;
  `VAR_KILN_STATE` (0x409D) 1 = north gate open, 2 = furnace door open; `VAR_HIGHWAY_STATE` (0x40A1) 1 = old
  highway open; `VAR_BRINE_ROAD_STATE` (0x40A8) 1 = Lanternrow's west road open.
  New flags reuse `FLAG_UNUSED_0x0xx` slots in `include/constants/flags.h`; 0x04E-0x068, 0x0E9, 0x1AA, 0x1AB, 0x1DA, 0x1DE-0x1E3, 0x264-0x2BB, 0x2D9, 0x468, 0x470, 0x472, 0x493-0x4EF, 0x479, 0x4F9, 0x4FA, 0x4FF are used now; the 0x4xx range is full (then
  the system range: 0x863 = FLAG_ASHEN_ALT_LOOK (GO-GOGGLES), 0x881-0x887 = the family home, 0x88E/0x88F/0x8E3/0x8E5-0x8EA = the shuttle now, 0x8EB-0x91F used (412 names, bounties, residence, breakwater, camp, last post, cooling stack; DAILY_FLAGS_START is pinned to 0x920), so the system range is full too; 0x920+ are DAILY flags cleared every day; hide flags can be FLAG_TEMP_11+ set on transition) (grep `FLAG_UNUSED_`).
  Free vars: check `VAR_UNUSED_` in `include/constants/vars.h` (0x40BB barter, 0x409D, 0x40A1, 0x40A8, 0x40B8, 0x40DB, 0x40DC, 0x40E5, 0x40F7, 0x40F8, 0x40FA, 0x40FB, 0x40FC, 0x40FD, 0x40FE, 0x40FF are taken now; the vanilla "Unused Var" slots 0x4052 = VAR_ASHEN_VIGIL and 0x4056 = VAR_CIRCUIT_BEST_DOUBLES too, 0x405F = VAR_ASHEN_SIRENS, 0x4061 = VAR_ASHEN_GROTTOS, 0x4062 = VAR_CIRCUIT_BEST_RENTAL, 0x4055 = VAR_ASHEN_GLASS, 0x4059 = VAR_ASHEN_FISH, 0x405B = VAR_ASHEN_GROTTOS2, 0x405C = VAR_ASHEN_GAUNTLET, 0x4064 = VAR_ASHEN_ROAMER, 0x4065 = VAR_ASHEN_NO_BAG, 0x4066 = VAR_ASHEN_CHALLENGE_WINS, 0x4067 = VAR_ASHEN_GREENHOUSE, 0x4068 = VAR_ASHEN_EXHIBITS, 0x4075 = VAR_ASHEN_WANTED, 0x4076 = VAR_ASHEN_CLOCKS, 0x4077 = VAR_ASHEN_LAST_BATTLE_ITEM, 0x4078 = VAR_ASHEN_NURSERY, 0x4079 = VAR_ASHEN_OUTBREAK_DAY, 0x407A = VAR_ASHEN_MEAL, 0x407C-0x4081 = bug contest / circuit points / ghost / registered items, 0x407B and 0x4074 = registered items now; 0x406F = VAR_ASHEN_REBUILD, 0x4071 / 0x4072 = safari, 0x4069 = VAR_ASHEN_TREASURE, 0x4053 = VAR_ASHEN_BAG_LAST, 0x4060 = VAR_ASHEN_GROTTOS3, 0x4063 = VAR_ASHEN_CREW, 0x4090 = VAR_ASHEN_SCHOOL, 0x408F = VAR_ASHEN_RECIPES).
- Palette tints: `GetAshenTint()` in `src/fieldmap.c` maps a map to a tint in `sAshenTints` (WITHERED dry brown:
  Withered Walk, Gardenshade, Glassfields, The Kiln, Old Highway, Lanternrow, Floodgate Road, Brineworks, Hollow Road, Hollow Wood, Old Quarter, Pylon Walk, Skyway, Spire Road, The Core; MEMORY sepia: CoreMemory; PARTIAL withered: Old Rail Bridge 80/256, Rustline 160/256, so the walk into the burn zone is a
  gradient). After the Requiem `AshenEndingTint` turns every withered map grey ASH (Burn) or halves its strength (Seal). Crossing a connection blends the old tint into the new one over 48 frames (`Task_AshenTintBlend`). Add a case to tint a map; preview with `ASHEN_TINT=200,250,205,170` before
  `render_map.py`. Anything that writes tileset colors to `gPlttBufferUnfaded` must call `AshenTintBgPalettes`.
- Rotating gates are keyed by map in `src/rotating_gate.c` (`MAP_GARDENSHADE_GYM` has its own table, `src/data/ashen_gardenshade_gates.h`).
  `tools/ashen/rotgate.py` = the gate puzzle in Python (step/solve/softlocks) for checking gate mazes offline.
- Trainers: free trainer slots are used up (855–863 are ours). New trainers RECYCLE unused vanilla
  Hoenn trainers in `src/data/trainers.party`: rename the constant in `include/constants/opponents.h`
  add an alias, and log it in `docs/ashen_requiem/trainer_slots.md`. Never recycle anything in `gRematchTable`.
- `trainers.party` goes through the C preprocessor: comments must be `/* */`, never `#`.
- Badges 9–10 are story flags (`FLAG_BADGE09_GET`, `FLAG_BADGE10_GET`). Badge art: `tools/ashen/gen_badges.py` (ten 16x16
  designs on one palette) -> `graphics/trainer_card/badges.png` (160x16) + `graphics/ashen_badges/badges_big.png` (2x, for the
  popup). The trainer card shows all ten (`ASHEN_CARD_BADGES`, slots at x = 5 + 2i in `graphics/trainer_card/front.bin`);
  every leader's defeat script wraps the badge message + fanfare in `special AshenShowBadgePopup` (VAR_0x8004 = 1-10) /
  `AshenHideBadgePopup` (`src/ashen_badge_popup.c`).
- No 510 EV total: `MAX_TOTAL_EVS` in `include/constants/pokemon.h` is `MAX_PER_STAT_EVS * NUM_STATS` (252 on every stat),
  for battles, vitamins and the stat editor alike.
- Level caps: `src/caps.c` `sLevelCapFlagMap` (14/20/26/32/38/44/50/56/62/68, league 75). `B_RARE_CANDY_CAP` is TRUE, so
  Rare Candy stops at the cap too.
- Every leader's defeat script `settrainerflag`s that gym's trainers (skipped ones stand down, as in vanilla); new gyms
  must do the same.
- Family name: `gSaveBlock2Ptr->playerSurname`; scripts `special BufferPlayerSurname` → `{STR_VAR_1}`.
- Action/narration text is blue: `{COLOR BLUE}{SHADOW LIGHT_BLUE}`.
- THE ASHFALL = the night the CORE went up (Dec 2026, `tools/ashen/gen_ashfall_names.py`, re-runnable). 03:12 is only the
  TIME (control log, clocks stopped at 03:12, the bells, "a bang at 03:12"); never write "since 03:12" / "the night of
  03:12". Townsfolk say "the ASHFALL"; HALCYON people and papers say "the INCIDENT" (museum plaque, archive, Quent,
  Hollis, Aurel via Ilse); the COVENANT says "the KINDLING" (Herald, Maelis, Kindle, Embry, the HO-OH dex entry).
  SOLANGE (Old Rail Bridge) says both side by side. "Since the burn" in post-Requiem lines means the BURN ending, not
  the Ashfall. The gen_badge*/gen_league story texts are reference-only and still have the old words.
- Water must be elevation 1 (surf only): vanilla Route 121 had 0x170 water at elevation 3 (walkable from Lanternrow's lane);
  fixed there and in Brineworks' sea. A full object table / no palette or tile room now skips an OWE spawn quietly
  (wild_encounter_ow.c; upstream's assertf stopped debug builds with an error screen), and no OWE spawns while fewer than
  5 object slots are free, so map people, items and trees always have room (Floodgate Road's east end filled up).
- Trade evolutions without trading: I_USE_EVO_HELD_ITEMS_FROM_BAG is TRUE (Metal Coat, King's Rock, Up-Grade etc. are used
  from the bag like stones), the plain trade evos use the LINKING CORD (expansion's EVO_ITEM entries; Karrablast/Shelmet got
  one too, gen_5_families.h). The Lanternrow market stall sells the Cord and every trade item; its shopper explains.
  Harness: hl.c `give SPECIES LV` (mailbox ASHEN_HARNESS_GIVEMON).
- Wild Pokemon are overworld-only: `WE_VANILLA_RANDOM` FALSE (no random grass/cave/surf battles; fishing and Rock Smash
  stay). `TryDespawnOWEsCrossingMapConnection` (wild_encounter_ow.c) only clears OWEs when you cross INTO a town/city
  (upstream ran it every step, wiping Saltgate's spawns); standing in tall grass halves an OWE's view distance (sneaking).
- DexNav (expansion's port of the CFRU DexNav Radical Red uses; Start menu after Dex Harrow gives it, FLAG_DEXNAV_GET):
  search levels on (`USE_DEXNAV_SEARCH_LEVELS`, SaveBlock3 1574/1624 bytes), detector on whenever the DexNav is owned
  (`DexNavDetectorOn`; fixed upstream's inverted sDexNavSearchDataPtr check that kept hidden Pokemon from ever appearing),
  hidden row = `hidden_mons` (3 per route, 50/40/10) in wild_encounters.json, hidden check every 50 steps, opens on maps
  with no wild data (empty grid). R in the field searches the registered species; chain bonus as upstream.
  Every species on the map shows and can be searched even if never seen (`DexNavKnowsSpecies`).
  Searching: walking is sneaking (`DEXNAV_REQUIRE_CREEPING` FALSE; vanilla made you hold A within 2 tiles or it fled);
  running/biking within 4 tiles scares a revealed/searched one (an unrevealed rustle ignores running); 30 s timeout.
  Land spawns only go on tiles the player can walk to (`DexNavReachableTiles`, BFS over collision + elevation).
- Move effectiveness in the FIGHT menu: the move NAMES are coloured (`AshenDrawMoveName`, battle_controller_player.c):
  green super effective, red not very effective, grey no effect, normal colour neutral/status/unseen species
  (B_SHOW_EFFECTIVENESS = SEEN; seen flags are set at battle end, so a first encounter shows no colours). No symbol after
  "PP" any more. Colours are entries 5-10 of graphics/battle_interface/text.pal (BG palette 5). Choosing a target in a
  double battle recolours for that target.
- L in the battle action menu runs from a wild battle (`HandleInputChooseAction`, battle_controller_player.c; off in
  L=A button mode); R throws the last used Ball.
- Running is always available (B to run; `FLAG_SYS_B_DASH` check bypassed in `field_player_avatar.c`), and
  `B_MOVE_REARRANGEMENT_IN_BATTLE` is GEN_3 so SELECT reorders moves in battle.
- Starter choice without the Zigzagoon battle: `special ChooseStarterNoBattle`.
- Saves made before a map layout changes put the player in the wrong place; test from new games or savestates.
- `OW_UNION_DISABLE_CHECK` must stay TRUE: our clinics reuse the nurse script without the Pokémon Center's
  `InitUnionRoom`, so the Union Room name buffer is unterminated and the copy overflows `gStringVar1`,
  zeroing `gFonts` (all battle text vanishes). Any `StringCopy` into `gStringVar1`-`3` needs a terminated source.
- Overworld sprites inside the `#if IS_FRLG` block of `object_event_graphics_info_pointers.h`
  (POLICEMAN, SWIMMER_F_LAND, ...) don't exist in this Emerald build and crash the game.
  Run `python3 tools/ashen/check_maps.py` after any map edit.
- Intro strings partly live in `src/strings.c` (e.g. `gText_ThisIsAPokemon`), not only `data/text/birch_speech.inc`.

## Helper tools (`tools/ashen/`)
- `render_map.py REPO LAYOUT_ID out.png [scale]` — render a layout to PNG (works for Emerald and FRLG tilesets).
- `route.py MAP sx sy tx ty [x,y blocked...]` — BFS over collision, prints BizHawk `press` commands
  (turning in place can lose a tile: check position with `state` and correct).
- `gen_opening_maps.py`, `gen_badge1.py` — the generators that built the current maps (already applied;
  kept for reference, re-running them overwrites hand edits).
- `ashen_test.lua` — BizHawk harness. Put it beside the ROM, load via Tools → Lua Console. Write
  `cmd.txt` (`id N` first line; then `tap A 3`, `press Up 20`, `wait 60`, `shot name`, `state`,
  `save name`, `load name`, `fast on`, ... full list at the top of the file). Write to a temp file then rename, or a
  half-written file runs. Results: `log.txt`, `status.txt` (`done N`), `shots/`, `states/`. Debug builds carry a mailbox
  (`gAshenHarness`, `src/ashen_harness.c`, polled in CB1_Overworld while DEBUG_OVERWORLD_MENU is on) for `warp G N X Y`,
  `give SPECIES LV`, `heal`, `credits` (hl.c has `credits`, `bgm SONG`, `rec FILE.wav`/`recstop` too); `walk U3,L2 FU` steps tile by tile and stops on a script or a block; `adv`/`advw` tap A until
  the player is free (advw also weakens foes and keeps the lead alive). After a build run `tools/ashen/harness_addrs.py`
  to refresh its RAM/ROM addresses from `pokeemerald.map` and its map-name table from map_groups.json. Savestates don't survive a rebuild (code pointers move):
  save in-game, flush Save RAM, copy `GBA/SaveRAM/<old rom>.SaveRAM` to the new ROM's name, then open the new ROM.
- Device-side driver (copy to the playtest VM's home next to `run.sh`, which writes cmd.txt and waits for status.txt):
  `export_walk.py walk.json` dumps every map's cells/objects/warps; `walkpath.py` (needs walk.json beside it; args `adj`,
  `surf`, `x,y` blocked, `!x,y` unblocked) is path.py without the repo; `go.sh MAP X Y [adj]` walks there, fighting or
  clicking through interruptions and routing around NPCs that block; `talk.sh MAP X Y` = go adj + A + advw;
  `peek.sh MAP X Y TAG N` screenshots the next N text boxes and declines with B; `elite.sh` runs one League room.
  `raftgo.py MAP X Y [adj]` = go.sh that may cross water on the RAFT (plans walk/raft legs from the live position and
  loaded NPCs, boards with A/YES, clears battles with advw, replans). Harness `item ID [QTY]` adds a bag item. Mailbox
  commands (warp/give/heal/item/credits) are fire-and-forget: put a `wait 30` between two of them or the second
  overwrites the first. A big follower (Rayquaza) blocks talking; `lead N` a small one first.
  Yes/no prompts: adv/advw always answer YES, so step those by hand (the Requiem choice: NO to Burn, YES to Seal, YES).
- `path.py MAP sx sy tx ty [x,y ...] [!x,y ...] [adj]` — on-foot route (check_reach rules) printed as a `walk` command
  (`!x,y` = a cell a script opened, e.g. a lowered barrier);
  `surfpath.py` the same over water. A ledge jump counts as two steps (the position changes twice).
- `reach.py` — on-foot reachability with Gen 3 elevation rules (0/15 tiles connect any level; stepping on a 0 tile
  drops the walker to level 0, which is how Fortree-style ladders work); importable.
- `test/ashen_tilesets.c` — mGBA tests that our own tileset copies decompress and land in VRAM intact (incl. 300 frames of
  tileset animation). Fast run: `make check TEST_SRCS_IN="test/ashen_tilesets.c test/test_runner.c test/test_runner_args.c
  test/test_runner_battle.c test/test_test_runner.c" TESTS=Ashen` (first build ~10 min on 2 cores).
- Map tiles load straight into VRAM (`DecompressTilesetDirectToVram`, fieldmap.c). The vanilla path needed a free 16 KB heap
  block and silently skipped the load without one, leaving the previous map's tiles (glitched custom art after a
  connection or door). Save states from an older build can still show stale tiles until the next map load.
  Crossing a map connection redraws the whole view (`CameraUpdate`, field_camera.c): vanilla only redrew the new edge,
  so cells drawn with the previous map's metatiles stayed on screen (garbage when the two maps' secondary tilesets differ).
  The new secondary tiles are staged in EWRAM (`sAshenStagedTiles`, fieldmap.c) and queued with the redrawn tilemap, and
  palette transfers wait (`AshenBeginConnectionSwap` / `AshenFinishConnectionSwap`), so all three land in one VBlank (it
  used to show 2-3 frames of the old view with the new tiles at every border).
  People/items of a connected map show past the edge before you cross (`AshenSpawnNeighbourObjectEvents`,
  event_object_movement.c: spawned as that map's own objects); they can't be talked to and trainers don't see you until
  you're on their map (`AshenIsOtherMapObject`); after crossing, ones the OnTransition script hid or moved are dropped and
  respawned (`AshenRefreshObjectsAfterCrossing`).
- `gen_seam_tiles.py` — run BEFORE gen_border_subst (and after anything that edits tilesets): copies every neighbour
  metatile that can be seen past a map edge into the current map's secondary tileset (tiles recoloured to its palettes,
  existing tiles reused, nearest the seam first; when the tileset has no tile slots left it builds the metatile from the
  closest existing tiles), so the strip looks exactly like the next map and nothing changes when you cross. Slots used
  are listed in `tools/ashen/seam_tiles.json` (with the neighbour -> copy mapping gen_border_subst reads first); a re-run
  clears them, and gen_ruins.extra_metatiles reserves them from the other art tools.
- `gen_border_subst.py` — a connected map's 7-cell strip (8 on the east side) is drawn with the CURRENT map's tilesets, so where two joined maps
  have different secondary tilesets the neighbour's secondary metatiles are swapped for look-alikes from the current
  tilesets (colour + shape match, same behaviour; structures with no look-alike such as rail cars fall back to the edge's
  own ground). Writes `src/data/ashen_border_subst.h`, applied in `MapGridGetMetatileIdAt` (fieldmap.c) for cells in a
  connection strip. Re-run after editing tilesets or layouts near a connection, or after joining new maps.
- `gen_edge_extend.py` — map edges whose vanilla connection we cut (or whose edge cells we edited) and whose edge doesn't
  match the 2x2 border (sand/river running into open sea or a tree wall) draw a precomputed 8-deep strip past the edge
  instead of the border: tiles the original maps repeat in that direction keep repeating, stairs/rocks/buildings become
  the plain ground around them. Visual only (collision past the edge stays blocked). Writes `src/data/ashen_edge_extend.h`,
  read by `AshenEdgeMetatile` in `MapGridGetMetatileIdAt` (fieldmap.c). Re-run after cutting a connection or editing an edge.
  Covers: Saltgate Docks down/right, Rustline right, Old Rail Bridge left, Brineworks up, Hollow Road down/left,
  Floodgate Road down, Halcyon Bay up/down, North Reach right. New layouts must be added to SOURCE (layout -> the vanilla
  map it replaces) or their cut edges are skipped. Needs `tools/ashen/fix_shores.py` (vanilla-blob helpers).
- Paths across map borders: a path that reaches a border must continue on the other side (sand path family = General
  primary 280-298: 280/281/282 top, 288/289/290 middle, 296/297/298 bottom; pale road = 256-274 the same way). Joined so
  far: Saltgate<->Old Rail Bridge, Brineworks<->Floodgate Road, Brineworks<->Hollow Road, Hollow Road<->Old Quarter,
  The Kiln<->Glassfields. Rustline has no roads (open ground); Glassfields' road ends at its south junction.
- `check_reach.py [MAP...]` — playtest sweep without an emulator: on every reachable map, from the real entrances (warps +
  border tiles facing walkable ground next door), with one-way ledges, water (needs the Raft) and standing NPCs, reports
  TRAP tiles (you can get in but never out), UNREACHED triggers/signs/NPCs and POCKET warps. Known leftovers that are fine:
  ferry deck (scripted), cable-car props, surf/Rock Smash item balls, the Kiln hot-spring soakers, Nadia (the barrier
  puzzle is checked by `check_nadia_gym.py` instead: 98 steps, switches 4-2-1, no soft-locks), the postgame waters
  (rafting/diving/falls). Also reports SPLIT when one connection edge can't be walked to from another (HollowRoad's is
  fine: the route goes through Hollow Wood's warps). Ledge jumps ignore elevation (ShouldJumpLedge), the walker takes the
  landing tile's level. `fix_splits.py MAP` reopens a route that blast scars cut, restoring the fewest scar pieces from
  before the art pass. Elevation 1 counts as water only on
  water tiles (Dewford-layout floors use it as plain floor). Osric's dark gym (own maze since the gym redesign) traced:
  door (5,26) -> Osric (4,3) is 42 steps and passes three acolyte niches (forced), every acolyte is reachable.
- `hl.c` — headless libmgba harness (no BizHawk): a script of boot/warp/walk/tap/peek/advw/setflag/getflag/shot/type/wild
  commands against a save; build notes at the top (run with HL_MAP=pokeemerald.map so battle addresses follow the build).
  Good for quick checks of a new map in both endings, and `type` drives the naming screen (passwords). `save` (mailbox 7)
  saves the game (TrySavingData). advw's lead alternates Night Shade / Seismic Toss (one of them hits every type) and,
  when a forced switch opens the party menu (Destiny Bond, Perish Song), sends in the second POKeMON.
- `hl_drive.py` — drives hl.c live from Python through a FIFO (`D(rom, sav, hl=...)`: `c(cmds)`, `pos()`, `var()`,
  `goto(map, x, y, adj)` = path.py route from the live position, clearing battles/scripts on the way and re-planning).
  STORY PLAYTHROUGH (Dec 2026, this build): a fresh save from NEW GAME (name, family name, ferry passwords NO, starter,
  Corin) through every chapter to the Requiem (Burn) with no soft-lock or script break: chapters by warping next to
  each scene/leader; the Spire 1F-roof, the Core rim -> Ilse and the whole League (lobby guards, four Elites, Champion,
  Hall of Fame, credits, Wren's epilogue) on foot. Double battles need a second POKeMON (`give 25 40`).
  `d.answer(yes)` taps through text to the next YES/NO box (found by Task_HandleYesNoInput in gTasks via hl's `mem`)
  and answers it. SEAL PLAYTHROUGH (same save, Seal chosen at Maelis: NO, YES, YES): North Reach on foot from the
  Brineworks (three trainers, Calloway, Celebi), Mirewood (five trainers, Voss, Pecharunt), Old Cinderhall (trainers,
  Pell, Cresselia), the Relay (Wire, blue then green pad, Hask, Magearna, Demon's Rotom), the Meridian (all four floors
  + Aurel with Mara, Zekrom), Ilse's dive tools, Wren's gym, the seal stone: all ran. hl `lose` makes the player's side
  lose the current battle (for testing no-whiteout paths); advw no longer revives a lead that already fainted.
  `count ITEM_ID` (mailbox 8, ASHEN_HARNESS_COUNTITEM) prints how many of an item are in the bag (only while the
  player is free).
  Reliability (Dec 2026): `face KEY` now checks the player's facing (gObjectEvents[player] +0x18) and retries; `talk KEY` =
  face + A and reports `ok` only if a script or battle started; `walk` takes `FU`/`FD`/`FL`/`FR` (face) like the BizHawk
  harness (hl used to read `FU` as a 0-step walk, so "talk from below" silently did nothing); `follow 0/1` and HL_NOFOLLOW=1
  (hl_drive's default) set FLAG_FOLLOWERS_OFF, because a big follower blocks doors and eats A presses; advw's forced-switch
  handler picks the first healthy bench slot (gBattlerPartyIndexes) instead of always pressing Down once. hl_drive adds
  `talk(d)`, `fight()` (advw until free) and `raft(d)` (talk, YES, tap through "pushed off", wait until on the water),
  plus `mapfile=` for a build's own pokeemerald.map. Keys are A B SELECT START UP DOWN LEFT RIGHT or U D L R.
- `hl.c` warp coordinates are signed bytes: warp to y < 128 and walk the rest.
- `check_routes.py [MAP...]` — ledge-aware (one-way) reachability between every pair of a map's entrances; check_reach only
  asks "can you get in and out", which missed a gen_scars crater in Hollow Wood (26-27,20-22) that cut the only south->north
  path (the ledges only go south), so coming back from the Old Quarter you couldn't get through. Fixed by hand.
- `check_edges.py` — every map connection, from cells a player can reach: WALL (walkable edge cell faces a solid cell the
  border substitution draws as ground = invisible wall), ELEV (both walkable, elevations can't cross), ROAD (a General
  path/road cell ends at the seam). Dec 2026 sweep fixed: the Skyway road ran into Pylon Walk's charred tree (PW 48-49,12-13
  cleared), Hollow Road's north spur (moved from x 15-16 to x 20-21 under Brineworks' avenue), scar craters at Old Rail
  Bridge (15-16,98-99) and Glassfields (13-14,138-139) restored to ground. Run it after any edge or tileset change.
- `gen_report_lua.py [BUILD_LABEL]` — run after every release build: writes `AshenReport.lua` (from `report_template.lua`,
  addresses from pokeemerald.map, build fingerprint + name tables from the ROM/sources), the playtesters' one-button
  reporter (BizHawk 2.8+ / mGBA 0.10+; F13 / Insert or L+R+SELECT): screenshot + savestate + text report (map, story,
  party decrypted, battle, last message, nearby objects, script pointer = global ScriptContext at script.o .bss + 8,
  resolve it with pokeemerald.map) into AshenReports/. It ships in the tester kit's "Bug Reporter" folder: copy the
  new one there each build. Tested against headless RAM dumps with a mocked BizHawk API (overworld + wild battle).
- `check_text.py [--all] [--fix-thirds]` — message-box check of every script text (see ROUND 34).
- `gen_alt_look.py` — the protagonists' ALTERNATE LOOK data (re-runnable; BEGIN/END markers in the three
  `src/data/object_events/` headers). The GO-GOGGLES key item (in the bag from a new game; the LANDLADY gives it on the next talk to saves
  from before it existed, SaltgateDocks_PlayerFlat LateGoggles; `ItemUseOutOfBattle_GoGoggles`)
  toggles `FLAG_ASHEN_ALT_LOOK` (0x863): he swaps his forehead goggles for sunglasses, she pushes goggles up onto her hair.
  Art = a second copy of every player sheet (`<name>_alt.png` beside `<name>.png`, same palette; walk/run have rules in
  spritesheet_rules.mk) and `graphics/trainers/{front,back}_pics/{brendan,may}_alt.png` (TRAINER_PIC_BRENDAN_ALT/MAY_ALT,
  same trainer palettes). `GetObjectEventGraphicsInfo` asks `AshenAltLookGraphicsInfo` for the player's own gender;
  `GetEmeraldTrainerPic`, `PlayerGenderToFrontTrainerPicId` and the trainer card follow the flag. The dive sheet has no
  alternate. THE PLAYER ART IS ORIGINAL NOW (storm trainer / ember girl on the Ace Trainer overworld frames, 20 px tall;
  battle pictures from Retro Diffusion + hand edits): do NOT re-run `gen_player_look.py`, it would overwrite those sheets.
  The same goes for `gen_bike_sprite.py` (Mach Bike sheets), `gen_fishing_art.py` (fishing sheets) and `gen_map_icons.py`
  (Town Map heads): each rewrites player art from the old Brendan / May sheets. If one is needed for its other output,
  restore the player files from git afterwards (and re-run `gen_cine_riders.py` after gen_map_icons.py).
  The art build scripts (apply_protagonists.py, veh_heads.py, run_frames.py, alt_battle.py ...) live outside the repo in the
  owner's `AshenReqiuem/sprite drafts/hand_built` folder. Checked headless: item use from the bag as both genders, map
  sprite, trainer card, battle back picture + throw. Not checked: the registered (SELECT) path, bike/surf/fishing in play.
- `gen_cine_riders.py [--preview out.png]` — intro / credits bike riders with the lantern glow, scene_2/player.pal and the
  two Town Map head icons (see ROUND 41). Run from the repo root.
- `check_roadblocks.py` — every coord-trigger group (story scenes, roadblocks) that can be walked round. Jan 2027 fixes (playtest:
  Glassfields slag roadblock skipped by going above/below): Glassfields 4,6-13, Rustline west checkpoint 2,6-10, the eviction scene
  = all of row 17, Lanternrow west gate + 1,3, Corin scene + 37,3 / 37,19, Skyway arrival + 1,11-12, Brineworks arrival + 37,4-7.
  Map generators that rewrite these maps' coord events drop them: re-run it after one. Remaining findings are fine (listed at its top).
- `check_maps.py` — run from repo root: FRLG-only sprites, NPCs on blocked tiles, blocked trainer sight, events off-map.
- `watch.lua` — BizHawk write watchpoint (logs PC/LR of every write to one address, pauses and savestates
  when the value turns bad). Look PC/LR up in `pokeemerald.map`. BizHawk .State = zip; `Core.bin.zst`
  decompressed has IWRAM at +0x19004 and EWRAM at +0x21004 for offline RAM inspection.
- Text boxes need one A press after printing finishes; menus open a few frames late, so wait before d-pad input.
