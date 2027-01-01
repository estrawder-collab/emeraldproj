# Trainer slots used by Ashen Requiem

Free slots ran out at 863. New trainers recycle unused vanilla Hoenn trainers: the vanilla constant
keeps its number (vanilla scripts still compile), its party in `src/data/trainers.party` is replaced,
and an alias in `include/constants/opponents.h` gives it a readable name. Never recycle a trainer that
appears in `gRematchTable` (src/battle_setup.c) or a gym-leader slot.

| Slot | Alias / name | Where |
| --- | --- | --- |
| 855-857 | TRAINER_CORIN_PIER_* | Saltgate pier |
| 858 | TRAINER_DEX_HARROW_1 | Saltgate gym |
| 859-861 | TRAINER_SMUGGLER_BOONE/RIKA/TACK | Saltgate Docks |
| 862-863 | TRAINER_DOCKHAND_MAEVE/OTTO | Saltgate gym |
| TRAINER_KALEB | TRAINER_RAILBRIDGE_KALEB | Old Rail Bridge |
| TRAINER_TIMMY | TRAINER_RAILBRIDGE_TIMMY | Old Rail Bridge |
| TRAINER_JOSEPH | TRAINER_RAILBRIDGE_JOSEPH | Old Rail Bridge |
| TRAINER_EDWARD | TRAINER_RAILBRIDGE_EDWARD | Old Rail Bridge |
| TRAINER_DALE | TRAINER_RAILBRIDGE_DALE | Old Rail Bridge |
| TRAINER_JACLYN | TRAINER_RUSTLINE_DEPOT_GUARD | Rustline depot door |
| TRAINER_ALYSSA | TRAINER_RUSTLINE_ASSESSOR | Rustline rail car |
| TRAINER_KIRK | TRAINER_RUSTLINE_GYM_KIRK | Rustline gym |
| TRAINER_SHAWN | TRAINER_RUSTLINE_GYM_SHAWN | Rustline gym |
| TRAINER_BEN | TRAINER_RUSTLINE_GYM_BEN | Rustline gym |
| TRAINER_VIVIAN | TRAINER_RUSTLINE_GYM_VIVIAN | Rustline gym |
| TRAINER_ANGELO | TRAINER_NADIA_KURZ_1 | Rustline gym leader |
| TRAINER_DEREK | TRAINER_WITHERED_DEREK | Withered Walk |
| TRAINER_BRANDI | TRAINER_WITHERED_BRANDI | Withered Walk |
| TRAINER_MELINA | TRAINER_WITHERED_MELINA | Withered Walk |
| TRAINER_AISHA | TRAINER_WITHERED_AISHA | Withered Walk |
| TRAINER_CLARK | TRAINER_GARDENSHADE_CLARK | Gardenshade |
| TRAINER_DAWSON | TRAINER_GARDENSHADE_DAWSON | Gardenshade |
| TRAINER_JARED | TRAINER_GARDENSHADE_GYM_JARED | Gardenshade gym |
| TRAINER_FLINT | TRAINER_GARDENSHADE_GYM_FLINT | Gardenshade gym |
| TRAINER_ASHLEY | TRAINER_GARDENSHADE_GYM_ASHLEY | Gardenshade gym |
| TRAINER_EDWARDO | TRAINER_GARDENSHADE_GYM_ROSA | Gardenshade gym |
| TRAINER_DARIUS | TRAINER_GARDENSHADE_GYM_DARIUS | Gardenshade gym |
| TRAINER_HUMBERTO | TRAINER_FERN_OKONKWO_1 | Gardenshade gym leader |
| TRAINER_CELINA | TRAINER_GLASS_CELINA | Glassfields |
| TRAINER_BEAU | TRAINER_GLASS_BEAU | Glassfields |
| TRAINER_HEIDI | TRAINER_GLASS_HEIDI | Glassfields |
| TRAINER_BECKY | TRAINER_GLASS_BECKY | Glassfields |
| TRAINER_BRYAN | TRAINER_GLASS_BRYAN | Glassfields |
| TRAINER_BRANDEN | TRAINER_GLASS_BRANDEN | Glassfields |
| TRAINER_GRUNT_MT_CHIMNEY_1 | TRAINER_FURNACE_CREW_1 | Furnace Tunnels |
| TRAINER_GRUNT_JAGGED_PASS | TRAINER_FURNACE_CREW_2 | Furnace Tunnels |
| TRAINER_GRUNT_MT_CHIMNEY_2 | TRAINER_FURNACE_GUARD | Furnace Tunnels |
| TRAINER_TABITHA_MT_CHIMNEY | TRAINER_FURNACE_VOSS | Furnace Tunnels boss (Voss again) |
| TRAINER_COLE | TRAINER_KILN_GYM_COLE | Kiln gym |
| TRAINER_GERALD | TRAINER_KILN_GYM_GERALD | Kiln gym |
| TRAINER_AXLE | TRAINER_KILN_GYM_AXLE | Kiln gym |
| TRAINER_DANIELLE | TRAINER_KILN_GYM_DANIELLE | Kiln gym |
| TRAINER_JACE | TRAINER_KILN_GYM_JACE | Kiln gym |
| TRAINER_KEEGAN | TRAINER_KILN_GYM_KEEGAN | Kiln gym |
| TRAINER_JEFF | TRAINER_KILN_GYM_JEFF | Kiln gym |
| TRAINER_ELI | TRAINER_KILN_GYM_ELI | Kiln gym |
| TRAINER_MAXIE_MT_CHIMNEY | TRAINER_BRAM_HOLLOWAY_1 | Kiln gym leader |
| TRAINER_WYATT | TRAINER_HIGHWAY_WYATT | Old Highway |
| TRAINER_LUNG | TRAINER_HIGHWAY_LUNG | Old Highway |
| TRAINER_JAYLEN | TRAINER_HIGHWAY_JAYLEN | Old Highway |
| TRAINER_DILLON | TRAINER_HIGHWAY_DILLON | Old Highway |
| TRAINER_SOPHIE | TRAINER_HIGHWAY_SOPHIE | Old Highway |
| TRAINER_COBY | TRAINER_HIGHWAY_COBY | Old Highway |
| TRAINER_BRENDAN_ROUTE_110_MUDKIP | TRAINER_CORIN_LANTERN_TINKATUFF | Lanternrow (player chose Litwick) |
| TRAINER_BRENDAN_ROUTE_110_TREECKO | TRAINER_CORIN_LANTERN_LAMPENT | Lanternrow (player chose Shroodle or Tinkatink) |
| TRAINER_PRESTON | TRAINER_LANTERN_GYM_PRESTON | Lanternrow gym |
| TRAINER_BLAKE | TRAINER_LANTERN_GYM_BLAKE | Lanternrow gym |
| TRAINER_MAURA | TRAINER_LANTERN_GYM_MAURA | Lanternrow gym |
| TRAINER_SAMANTHA | TRAINER_LANTERN_GYM_SAMANTHA | Lanternrow gym |
| TRAINER_VIRGIL | TRAINER_LANTERN_GYM_VIRGIL | Lanternrow gym |
| TRAINER_HANNAH | TRAINER_LANTERN_GYM_HANNAH | Lanternrow gym |
| TRAINER_NATE | TRAINER_LANTERN_GYM_NATE | Lanternrow gym |
| TRAINER_SYLVIA | TRAINER_LANTERN_GYM_SYLVIA | Lanternrow gym |
| TRAINER_CLIFFORD | TRAINER_LANTERN_GYM_CLIFFORD | Lanternrow gym |
| TRAINER_MACEY | TRAINER_LANTERN_GYM_MACEY | Lanternrow gym |
| TRAINER_KATHLEEN | TRAINER_LANTERN_GYM_KATHLEEN | Lanternrow gym |
| TRAINER_NICHOLAS | TRAINER_LANTERN_GYM_NICHOLAS | Lanternrow gym |
| TRAINER_MAXIE_MAGMA_HIDEOUT | TRAINER_VESPER_LANE_1 | Lanternrow gym leader |
| TRAINER_VANESSA | TRAINER_FLOOD_VANESSA | Floodgate Road |
| TRAINER_MYLES | TRAINER_FLOOD_MYLES | Floodgate Road |
| TRAINER_PAT | TRAINER_FLOOD_PAT | Floodgate Road |
| TRAINER_MARCEL | TRAINER_FLOOD_MARCEL | Floodgate Road |
| TRAINER_CALE | TRAINER_FLOOD_CALE | Floodgate Road |
| TRAINER_TAMMY | TRAINER_FLOOD_TAMMY | Floodgate Road |
| TRAINER_GRUNT_WEATHER_INST_1 | TRAINER_BRINE_TIDE_RAT | Brineworks street (gang) |
| TRAINER_GRUNT_WEATHER_INST_2 | TRAINER_BRINE_PIPE_KING | Brineworks street (gang) |
| TRAINER_GRUNT_RUSTURF_TUNNEL | TRAINER_TOWER_COVENANT_1 | Purification Tower |
| TRAINER_GRUNT_PETALBURG_WOODS | TRAINER_TOWER_COVENANT_2 | Purification Tower |
| TRAINER_GRUNT_MUSEUM_1 | TRAINER_TOWER_COVENANT_3 | Purification Tower |
| TRAINER_BRENDAN_ROUTE_119_MUDKIP | TRAINER_CORIN_TOWER_TINKATON | Purification Tower (player chose Litwick) |
| TRAINER_BRENDAN_ROUTE_119_TREECKO | TRAINER_CORIN_TOWER_CHANDELURE | Purification Tower (player chose Shroodle or Tinkatink) |
| TRAINER_JOSH | TRAINER_BRINE_GYM_JOSH | Brineworks gym |
| TRAINER_TOMMY | TRAINER_BRINE_GYM_TOMMY | Brineworks gym |
| TRAINER_MARC | TRAINER_BRINE_GYM_MARC | Brineworks gym |
| TRAINER_MAXIE_MOSSDEEP | TRAINER_JUNO_AND_TAL_1 | Brineworks gym leaders (double battle) |
| TRAINER_IVAN | TRAINER_HOLLOW_IVAN | Hollow Road |
| TRAINER_DARIAN | TRAINER_HOLLOW_DARIAN | Hollow Road |
| TRAINER_BILLY | TRAINER_HOLLOW_BILLY | Hollow Road |
| TRAINER_LYLE | TRAINER_HOLLOW_WOOD_LYLE | Hollow Wood |
| TRAINER_SHELLY_WEATHER_INSTITUTE | TRAINER_HOLLOW_WOOD_SCOUT | Hollow Wood (Covenant scout) |
| TRAINER_MARK | TRAINER_CATACOMB_MARK | Catacombs |
| TRAINER_ZANDER | TRAINER_CATACOMB_ZANDER | Catacombs |
| TRAINER_LEAH | TRAINER_CATACOMB_LEAH | Catacombs |
| TRAINER_TAKAO | TRAINER_OLDQ_GYM_TAKAO | Old Quarter cathedral |
| TRAINER_JOCELYN | TRAINER_OLDQ_GYM_JOCELYN | Old Quarter cathedral |
| TRAINER_LAURA | TRAINER_OLDQ_GYM_LAURA | Old Quarter cathedral |
| TRAINER_CRISTIAN | TRAINER_OLDQ_GYM_CRISTIAN | Old Quarter cathedral |
| TRAINER_LILITH | TRAINER_OLDQ_GYM_LILITH | Old Quarter cathedral |
| TRAINER_BRENDEN | TRAINER_OLDQ_GYM_BRENDEN | Old Quarter cathedral |
| TRAINER_ARCHIE | TRAINER_FATHER_OSRIC_1 | Old Quarter gym leader |
| TRAINER_PHIL | TRAINER_PYLON_PHIL | Pylon Walk |
| TRAINER_GRUNT_WEATHER_INST_3 | TRAINER_PYLON_DORAN | Pylon Walk (Halcyon sentry) |
| TRAINER_JENNA | TRAINER_PYLON_JENNA | Pylon Walk |
| TRAINER_GRUNT_WEATHER_INST_4 | TRAINER_PYLON_MARIS | Pylon Walk (Halcyon sentry) |
| TRAINER_GRUNT_WEATHER_INST_5 | TRAINER_SKYWAY_AGENT_HALE | Skyway monorail car (Halcyon agent) |
| TRAINER_GRUNT_MT_PYRE_1 | TRAINER_SKYWAY_AGENT_VANCE | Skyway monorail car (Halcyon agent) |
| TRAINER_RANDALL | TRAINER_SKY_GYM_RANDALL | Skyway gym (express cars) |
| TRAINER_MARY | TRAINER_SKY_GYM_MARY | Skyway gym (express cars) |
| TRAINER_PARKER | TRAINER_SKY_GYM_PARKER | Skyway gym (express cars) |
| TRAINER_ALEXIA | TRAINER_SKY_GYM_ALEXIA | Skyway gym (express cars) |
| TRAINER_GEORGE | TRAINER_SKY_GYM_GEORGE | Skyway gym (express cars) |
| TRAINER_JODY | TRAINER_SKY_GYM_JODY | Skyway gym (express cars) |
| TRAINER_BERKE | TRAINER_SKY_GYM_BERKE | Skyway gym (express cars) |
| TRAINER_TABITHA_MAGMA_HIDEOUT | TRAINER_SKYE_ARDEN_1 | Skyway gym leader |
| TRAINER_GRUNT_AQUA_HIDEOUT_1 | TRAINER_SPIRE_ROAD_KIRA | Spire Road (Halcyon patrol) |
| TRAINER_ALBERTO | TRAINER_SPIRE_ROAD_ROOK | Spire Road |
| TRAINER_RILEY | TRAINER_SPIRE_ROAD_HAYATE | Spire Road |
| TRAINER_WENDY | TRAINER_SPIRE_ROAD_ELISE | Spire Road |
| TRAINER_GRUNT_AQUA_HIDEOUT_2 | TRAINER_SPIRE_ROAD_BRANDT | Spire Road (Halcyon patrol) |
| TRAINER_FREDRICK | TRAINER_SPIRE_ROAD_HOLM | Spire Road |
| TRAINER_GRUNT_AQUA_HIDEOUT_3 | TRAINER_SPIRE_2F_LENA | Halcyon Spire (infiltration) |
| TRAINER_GRUNT_AQUA_HIDEOUT_4 | TRAINER_SPIRE_2F_ORSON | Halcyon Spire (infiltration) |
| TRAINER_GRUNT_AQUA_HIDEOUT_5 | TRAINER_SPIRE_3F_IVES | Halcyon Spire (infiltration) |
| TRAINER_GRUNT_AQUA_HIDEOUT_6 | TRAINER_SPIRE_3F_PRUITT | Halcyon Spire (infiltration) |
| TRAINER_GRUNT_AQUA_HIDEOUT_7 | TRAINER_SPIRE_4F_KAGE | Halcyon Spire (infiltration) |
| TRAINER_GRUNT_AQUA_HIDEOUT_8 | TRAINER_SPIRE_4F_SASHA | Halcyon Spire (infiltration) |
| TRAINER_MATT | TRAINER_SPIRE_CALLOWAY | Halcyon Spire 5F (Calloway) |
| TRAINER_TABITHA_MOSSDEEP | TRAINER_MARA_THANE_1 | Halcyon Spire gym leader (rooftop) |
| TRAINER_BRENDAN_LILYCOVE_MUDKIP | TRAINER_CORIN_CORE_TINKATON | Core rim lift (final rival battle) |
| TRAINER_BRENDAN_LILYCOVE_TREECKO | TRAINER_CORIN_CORE_CHANDELURE | Core rim lift (final rival battle) |
| TRAINER_GRUNT_SPACE_CENTER_1 | TRAINER_CORE_DUFF | The Core (Halcyon cement crew) |
| TRAINER_GRUNT_MT_PYRE_2 | TRAINER_CORE_EMBER | The Core (Covenant zealot) |
| TRAINER_GRUNT_SPACE_CENTER_2 | TRAINER_CORE_GRADY | The Core (Halcyon cement crew) |
| TRAINER_GRUNT_MT_PYRE_3 | TRAINER_CORE_SOOT | The Core (Covenant zealot) |
| TRAINER_GRUNT_SPACE_CENTER_3 | TRAINER_CORE_PIA | The Core (Halcyon cement crew) |
| TRAINER_GRUNT_MT_PYRE_4 | TRAINER_CORE_ASHE | The Core (Covenant zealot) |
| TRAINER_SHELLY_SEAFLOOR_CAVERN | TRAINER_ILSE_MARROW_1 | The Core (gym leader 10) |
| TRAINER_SIDNEY | TRAINER_ELITE_SABLE | League Elite 1 (Dark) (same role, re-cast; vanilla room scripts) |
| TRAINER_PHOEBE | TRAINER_ELITE_MOIRA | League Elite 2 (Ghost) (same role, re-cast; vanilla room scripts) |
| TRAINER_GLACIA | TRAINER_ELITE_VERA | League Elite 3 (Ice) (same role, re-cast; vanilla room scripts) |
| TRAINER_DRAKE | TRAINER_ELITE_VARRICK | League Elite 4 (Dragon) (same role, re-cast; vanilla room scripts) |
| TRAINER_WALLACE | TRAINER_CHAMPION_AUREL | League Champion (same role, re-cast; vanilla room scripts) |
| TRAINER_MAY_LILYCOVE_MUDKIP | TRAINER_WREN_1 | Brineworks gym leader (postgame, rematchable) |
| TRAINER_MAY_ROUTE_103_MUDKIP | TRAINER_DEX_REMATCH | postgame rematch: Saltgate gym |
| TRAINER_MAY_ROUTE_103_TREECKO | TRAINER_NADIA_REMATCH | postgame rematch: Rustline gym |
| TRAINER_MAY_ROUTE_103_TORCHIC | TRAINER_FERN_REMATCH | postgame rematch: Gardenshade lab |
| TRAINER_MAY_ROUTE_110_MUDKIP | TRAINER_BRAM_REMATCH | postgame rematch: The Kiln gym |
| TRAINER_MAY_ROUTE_110_TREECKO | TRAINER_VESPER_REMATCH | postgame rematch: Lanternrow gym |
| TRAINER_MAY_ROUTE_110_TORCHIC | TRAINER_JUNO_AND_TAL_REMATCH | postgame rematch: Brineworks, Purification Tower door (double) |
| TRAINER_MAY_ROUTE_119_MUDKIP | TRAINER_OSRIC_REMATCH | postgame rematch: Old Quarter gym |
| TRAINER_MAY_ROUTE_119_TREECKO | TRAINER_SKYE_REMATCH | postgame rematch: Skyway gym |
| TRAINER_MAY_ROUTE_119_TORCHIC | TRAINER_MARA_REMATCH | postgame rematch: Halcyon Spire roof |
| TRAINER_BRENDAN_ROUTE_103_MUDKIP | TRAINER_ILSE_REMATCH | postgame rematch: Halcyon Spire dock |
| TRAINER_BRENDAN_ROUTE_103_TREECKO | TRAINER_CORIN_TINKATON_REMATCH | postgame rematch: Brineworks pipes (player chose Litwick) |
| TRAINER_BRENDAN_ROUTE_103_TORCHIC | TRAINER_CORIN_CHANDELURE_REMATCH | postgame rematch: Brineworks pipes (player chose Shroodle/Tinkatink) |
| TRAINER_HECTOR | TRAINER_REACH_FLINT | North Reach (BURN: Halcyon scavenger) |
| TRAINER_KYRA | TRAINER_REACH_VESTA | North Reach (BURN: Covenant settler) |
| TRAINER_KOICHI | TRAINER_REACH_GRIT | North Reach (BURN: Halcyon scavenger) |
| TRAINER_HELENE | TRAINER_REACH_PIPPA | North Reach (SEAL: Lantern Press volunteer) |
| TRAINER_ALIX | TRAINER_REACH_MASON | North Reach (SEAL: rebuild crew) |
| TRAINER_MARLENE | TRAINER_REACH_OKORO | North Reach (SEAL: Fern's student) |
| TRAINER_JAIDEN | TRAINER_CALLOWAY_REACH_BURN | North Reach grove (BURN: Calloway, selling Core glass) |
| TRAINER_LENNY | TRAINER_CALLOWAY_REACH_SEAL | North Reach grove (SEAL: Calloway, selling land deeds) |
| TRAINER_BRENT | TRAINER_MIRE_TALLOW | Mirewood (BURN: Covenant burner) |
| TRAINER_DONALD | TRAINER_MIRE_CASK | Mirewood (BURN: Halcyon sludge hauler) |
| TRAINER_TAYLOR | TRAINER_MIRE_BRACKEN | Mirewood (BURN: bog scavenger) |
| TRAINER_GREG | TRAINER_MIRE_SEDGE | Mirewood (SEAL: Lantern Press reed planter) |
| TRAINER_DOUG | TRAINER_MIRE_TOLLAN | Mirewood (SEAL: drainage crew) |
| TRAINER_KENT | TRAINER_MIRE_MARSH | Mirewood (SEAL: Fern's student) |
| TRAINER_HUGH | TRAINER_MIRE_MAELIS | Mirewood beach (BURN: Sister Maelis) |
| TRAINER_FABIAN | TRAINER_MIRE_VOSS | Mirewood beach (SEAL: Voss, Halcyon decon) |
| TRAINER_BRAXTON | TRAINER_RELAY_CINDER | Halcyon Relay (BURN: Covenant burner) |
| TRAINER_DAVIS | TRAINER_RELAY_SOOTH | Halcyon Relay (BURN: Covenant burner) |
| TRAINER_JAZMYN | TRAINER_RELAY_ONEIL | Halcyon Relay (SEAL: Halcyon wipe crew) |
| TRAINER_JONAS | TRAINER_RELAY_PRAKASH | Halcyon Relay (SEAL: Halcyon wipe crew) |
| TRAINER_KAYLEY | TRAINER_RELAY_KINDLE | Halcyon Relay generator (BURN: Sister Kindle) |
| TRAINER_KINDRA | TRAINER_RELAY_HASK | Halcyon Relay generator (SEAL: Orin Hask, chief network engineer) |
| TRAINER_GILBERT | TRAINER_MERIDIAN_SABLE | Meridian 1F (Elite SABLE, postgame) |
| TRAINER_DANA | TRAINER_MERIDIAN_MOIRA | Meridian 2F (Elite MOIRA, postgame) |
| TRAINER_RONALD | TRAINER_MERIDIAN_VERA | Meridian 3F (Elite VERA, postgame) |
| TRAINER_KIYO | TRAINER_MERIDIAN_VARRICK | Meridian 4F (Elite VARRICK, postgame) |
| TRAINER_PAXTON | TRAINER_MERIDIAN_AUREL | Meridian roof (AUREL THANE, postgame finale) |
| TRAINER_CINDY_2 | TRAINER_CINDER_CASS | Old Cinderhall (BURN: Covenant kindle-bearer) |
| TRAINER_DUDLEY | TRAINER_CINDER_OREN | Old Cinderhall (BURN: Covenant ash monk) |
| TRAINER_KAYLEE | TRAINER_CINDER_DREG | Old Cinderhall (BURN: Halcyon scavenger) |
| TRAINER_TERRY | TRAINER_CINDER_TESS | Old Cinderhall (SEAL: Lantern Press, reads the names) |
| TRAINER_LUCAS_2 | TRAINER_CINDER_HOLT | Old Cinderhall (SEAL: rebuild crew) |
| TRAINER_MIKE_1 | TRAINER_CINDER_IVY | Old Cinderhall (SEAL: gardener) |
| TRAINER_GRUNT_UNUSED | TRAINER_CINDER_EMBRY | Old Cinderhall memorial (BURN: Keeper Embry) |
| TRAINER_GINA_AND_MIA_2 | TRAINER_CINDER_PELL | Old Cinderhall memorial (SEAL: Surveyor Pell) |
| TRAINER_TUCKER | TRAINER_CIRCUIT_LIORA | Ashen Circuit host (Frontier Brain slot; Frontier unused) |
| TRAINER_SPENSER | TRAINER_UNDERTOW_HESTA | Undertow (BURN: Covenant kindler) (Frontier Brain slot; Frontier unused) |
| TRAINER_NOLAND | TRAINER_UNDERTOW_CORM | Undertow (BURN: Covenant ash monk) (Frontier Brain slot; Frontier unused) |
| TRAINER_BRANDON | TRAINER_UNDERTOW_VARN | Undertow berth (BURN: High Kindler Varn) (Frontier Brain slot; Frontier unused) |
| TRAINER_LUCY | TRAINER_UNDERTOW_SKIFF | Undertow (SEAL: Halcyon salvage diver) (Frontier Brain slot; Frontier unused) |
| TRAINER_GRETA | TRAINER_UNDERTOW_ISOLDE | Undertow (SEAL: Halcyon auditor) (Frontier Brain slot; Frontier unused) |
| TRAINER_ANABEL | TRAINER_UNDERTOW_REIN | Undertow berth (SEAL: Counsel Rein) (Frontier Brain slot; Frontier unused) |
| TRAINER_EDGAR | TRAINER_BOUNTY_KELL | WitheredWalk (Halcyon assessor, Lantern Press bounty) |
| TRAINER_HOPE | TRAINER_BOUNTY_ODA | Glassfields (Halcyon assessor, Lantern Press bounty) |
| TRAINER_VITO | TRAINER_BOUNTY_FENWICK | OldHighway (Halcyon assessor, Lantern Press bounty) |
| TRAINER_SHANNON | TRAINER_BOUNTY_LYSANDRA | FloodgateRoad (Halcyon assessor, Lantern Press bounty) |
| TRAINER_OWEN | TRAINER_BOUNTY_BRANNOCK | HollowRoad (Halcyon assessor, Lantern Press bounty) |
| TRAINER_CAROLINE | TRAINER_BOUNTY_MERRIT | PylonWalk (Halcyon assessor, Lantern Press bounty) |
| TRAINER_SAMUEL | TRAINER_BOUNTY_QUILL | SpireRoad (Halcyon assessor, Lantern Press bounty) |
| TRAINER_FELIX | TRAINER_RESIDENCE_ASHA | Thane Residence (BURN: Covenant kindler) |
| TRAINER_MICHELLE | TRAINER_RESIDENCE_BRAND | Thane Residence (BURN: Covenant ash monk) |
| TRAINER_JULIE | TRAINER_RESIDENCE_MARL | Thane Residence (BURN: Covenant looter) |
| TRAINER_DECLAN | TRAINER_RESIDENCE_HERALD | Thane Residence desk (BURN: the Covenant herald) |
| TRAINER_DAISY | TRAINER_RESIDENCE_GRAVES | Thane Residence (SEAL: Halcyon liquidator) |
| TRAINER_VIOLET | TRAINER_RESIDENCE_ELLIS | Thane Residence (SEAL: Halcyon appraiser) |
| TRAINER_CHIP | TRAINER_RESIDENCE_MORROW | Thane Residence (SEAL: Halcyon records clerk) |
| TRAINER_FOSTER | TRAINER_RESIDENCE_HOLLIS | Thane Residence desk (SEAL: Steward Hollis) |
| TRAINER_DOMINIK | TRAINER_BREAKWATER_FINCH | Breakwater (BURN: Covenant deckhand) |
| TRAINER_DOUGLAS | TRAINER_BREAKWATER_WICK | Breakwater (BURN: Covenant wick-trimmer) |
| TRAINER_DARRIN | TRAINER_BREAKWATER_SOREN | Breakwater (SEAL: Halcyon harbor patrol) |
| TRAINER_JEROME | TRAINER_BREAKWATER_NELL | Breakwater (SEAL: Halcyon dock inspector) |
| TRAINER_MATTHEW | TRAINER_BREAKWATER_ODO | Harbor Light (BURN: Lamplighter Odo) |
| TRAINER_DAVID | TRAINER_BREAKWATER_QUENT | Harbor Light (SEAL: Harbormaster Quent) |
| TRAINER_CEDRIC | TRAINER_CAMP_PYRE | Holding Camp (BURN: Covenant torchbearer) |
| TRAINER_IRENE | TRAINER_CAMP_HUSH | Holding Camp (BURN: Covenant mourner) |
| TRAINER_HUEY | TRAINER_CAMP_DUNMORE | Holding Camp (SEAL: Halcyon records clerk) |
| TRAINER_EDMOND | TRAINER_CAMP_PRUE | Holding Camp (SEAL: Halcyon orderly) |
| TRAINER_LEONARD | TRAINER_CAMP_SELWYN | Holding Camp (BURN: Cantor Selwyn) |
| TRAINER_ATHENA | TRAINER_CAMP_VALE | Holding Camp (SEAL: Registrar Vale) |
| TRAINER_VINCENT | TRAINER_STACK_BRISK | Cooling Stack (BURN: Covenant stoker) |
| TRAINER_LEROY | TRAINER_STACK_ADA | Cooling Stack (BURN: Covenant bellows-keeper) |
| TRAINER_ALBERT | TRAINER_STACK_COLE | Cooling Stack (SEAL: Halcyon cement crew) |
| TRAINER_WARREN | TRAINER_STACK_RENA | Cooling Stack (SEAL: Halcyon site engineer) |
| TRAINER_KEIRA | TRAINER_STACK_MAGDA | Cooling Stack (BURN: Stoker Magda) |
| TRAINER_JENNIFER | TRAINER_STACK_TARRANT | Cooling Stack (SEAL: Chief Engineer Tarrant) |
| TRAINER_GARRET | TRAINER_CHALLENGE_A | Brineworks, the daily bout (ORLEN) |
| TRAINER_LUIS | TRAINER_CHALLENGE_B | Brineworks, the daily bout (ORLEN) |
| TRAINER_SPENCER | TRAINER_CHALLENGE_C | Brineworks, the daily bout (ORLEN) |
| TRAINER_ROLAND | TRAINER_CHALLENGE_D | Brineworks, the daily bout (ORLEN) |
| TRAINER_HITOSHI | TRAINER_WANTED_HESS | NorthReach (Halcyon signatory, MOST WANTED) |
| TRAINER_YUJI | TRAINER_WANTED_LINDQVIST | Mirewood (Halcyon signatory, MOST WANTED) |
| TRAINER_DAISUKE | TRAINER_WANTED_ORME | OldCinderhall (Halcyon signatory, MOST WANTED) |
| TRAINER_ATSUSHI | TRAINER_WANTED_KOTA | Spillway (Halcyon signatory, MOST WANTED) |
| TRAINER_DREW | TRAINER_WANTED_BASK | HalcyonNorthStrand (Halcyon signatory, MOST WANTED) |
| TRAINER_LARRY | TRAINER_WANTED_SELBY | HalcyonBreakwater (Halcyon signatory, MOST WANTED) |
| TRAINER_SHANE | TRAINER_WANTED_PELLAM | Glassfields (Halcyon signatory, MOST WANTED) |
| TRAINER_NOLEN | TRAINER_PATROL_WITHERED | WitheredWalk (HALCYON quarantine patrol, gen_factions.py) |
| TRAINER_STAN | TRAINER_PATROL_HIGHWAY | OldHighway (HALCYON quarantine patrol, gen_factions.py) |
| TRAINER_BARRY | TRAINER_PATROL_PYLON | PylonWalk (HALCYON quarantine patrol, gen_factions.py) |
| TRAINER_GWEN | TRAINER_CHOIR_LAB | Gardenshade_Lab (MYCELIAL CHOIR saboteur, gen_choir.py) |
| TRAINER_AUSTINA | TRAINER_CHOIR_HANGAR | Skyway_Hangar (MYCELIAL CHOIR saboteur, gen_choir.py) |
| TRAINER_DEAN | TRAINER_CHOIR_PUMP | Mirewood_PumpHouse (MYCELIAL CHOIR saboteur, gen_choir.py) |
| TRAINER_RICHARD | TRAINER_CHOIR_CANTOR | HollowWood (MYCELIAL CHOIR CANTOR, gen_choir.py) |
