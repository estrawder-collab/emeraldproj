#ifndef GUARD_CONSTANTS_VARS_H
#define GUARD_CONSTANTS_VARS_H

#define VARS_START 0x4000

// temporary vars
// The first 0x10 vars are temporary--they are cleared every time a map is loaded.
#define TEMP_VARS_START            0x4000
#define VAR_TEMP_0                 (TEMP_VARS_START + 0x0)
#define VAR_TEMP_1                 (TEMP_VARS_START + 0x1)
#define VAR_TEMP_2                 (TEMP_VARS_START + 0x2)
#define VAR_TEMP_3                 (TEMP_VARS_START + 0x3) // Note: Used when the player checks a TV
#define VAR_TEMP_4                 (TEMP_VARS_START + 0x4)
#define VAR_TEMP_5                 (TEMP_VARS_START + 0x5)
#define VAR_TEMP_6                 (TEMP_VARS_START + 0x6)
#define VAR_TEMP_7                 (TEMP_VARS_START + 0x7)
#define VAR_TEMP_8                 (TEMP_VARS_START + 0x8)
#define VAR_TEMP_9                 (TEMP_VARS_START + 0x9)
#define VAR_TEMP_A                 (TEMP_VARS_START + 0xA)
#define VAR_TEMP_B                 (TEMP_VARS_START + 0xB)
#define VAR_TEMP_C                 (TEMP_VARS_START + 0xC)
#define VAR_TEMP_D                 (TEMP_VARS_START + 0xD)
#define VAR_TEMP_E                 (TEMP_VARS_START + 0xE)
#define VAR_TEMP_F                 (TEMP_VARS_START + 0xF)
#define TEMP_VARS_END              VAR_TEMP_F
#define NUM_TEMP_VARS              (TEMP_VARS_END - TEMP_VARS_START + 1)

// object gfx id vars
// These 0x10 vars are used to dynamically control a map object's sprite.
// For example, the rival's sprite id is dynamically set based on the player's gender.
// See VarGetObjectEventGraphicsId().
#define VAR_OBJ_GFX_ID_0           0x4010
#define VAR_OBJ_GFX_ID_1           0x4011
#define VAR_OBJ_GFX_ID_2           0x4012
#define VAR_OBJ_GFX_ID_3           0x4013
#define VAR_OBJ_GFX_ID_4           0x4014
#define VAR_OBJ_GFX_ID_5           0x4015
#define VAR_OBJ_GFX_ID_6           0x4016
#define VAR_OBJ_GFX_ID_7           0x4017
#define VAR_OBJ_GFX_ID_8           0x4018
#define VAR_OBJ_GFX_ID_9           0x4019
#define VAR_OBJ_GFX_ID_A           0x401A
#define VAR_OBJ_GFX_ID_B           0x401B
#define VAR_OBJ_GFX_ID_C           0x401C
#define VAR_OBJ_GFX_ID_D           0x401D
#define VAR_OBJ_GFX_ID_E           0x401E
#define VAR_OBJ_GFX_ID_F           0x401F

#if IS_FRLG

#include "constants/vars_frlg.h"

#else

// general purpose vars
#define VAR_RECYCLE_GOODS                                0x4020
#define VAR_REPEL_STEP_COUNT                             0x4021
#define VAR_ICE_STEP_COUNT                               0x4022
#define VAR_STARTER_MON                                  0x4023 // 0=Treecko, 1=Torchic, 2=Mudkip
#define VAR_MIRAGE_RND_H                                 0x4024 // Unused if OW_USE_DAILY_SEED_FOR_VANILLA_VARIABLES is TRUE
#define VAR_MIRAGE_RND_L                                 0x4025 // Unused if OW_USE_DAILY_SEED_FOR_VANILLA_VARIABLES is TRUE
#define VAR_SECRET_BASE_MAP                              0x4026
#define VAR_CYCLING_ROAD_RECORD_COLLISIONS               0x4027
#define VAR_CYCLING_ROAD_RECORD_TIME_L                   0x4028
#define VAR_CYCLING_ROAD_RECORD_TIME_H                   0x4029
#define VAR_FRIENDSHIP_STEP_COUNTER                      0x402A
#define VAR_POISON_STEP_COUNTER                          0x402B
#define VAR_RESET_RTC_ENABLE                             0x402C
#define VAR_ENIGMA_BERRY_AVAILABLE                       0x402D
#define VAR_WONDER_NEWS_STEP_COUNTER                     0x402E

#define VAR_FRONTIER_MANIAC_FACILITY                     0x402F
#define VAR_FRONTIER_GAMBLER_CHALLENGE                   0x4030
#define VAR_FRONTIER_GAMBLER_SET_CHALLENGE               0x4031
#define VAR_FRONTIER_GAMBLER_AMOUNT_BET                  0x4032
#define VAR_FRONTIER_GAMBLER_STATE                       0x4033

#define VAR_DEOXYS_ROCK_STEP_COUNT                       0x4034
#define VAR_DEOXYS_ROCK_LEVEL                            0x4035
#define VAR_PC_BOX_TO_SEND_MON                           0x4036
#define VAR_ABNORMAL_WEATHER_LOCATION                    0x4037
#define VAR_ABNORMAL_WEATHER_STEP_COUNTER                0x4038
#define VAR_SHOULD_END_ABNORMAL_WEATHER                  0x4039
#define VAR_FARAWAY_ISLAND_STEP_COUNTER                  0x403A
#define VAR_REGICE_STEPS_1                               0x403B
#define VAR_REGICE_STEPS_2                               0x403C
#define VAR_REGICE_STEPS_3                               0x403D
#define VAR_ALTERING_CAVE_WILD_SET                       0x403E
#define VAR_DISTRIBUTE_EON_TICKET                        0x403F // This var is read and written, but is always zero. The only way to obtain the Eon Ticket in Emerald is via Record Mixing
#define VAR_DAYS                                         0x4040
#define VAR_FANCLUB_FAN_COUNTER                          0x4041
#define VAR_FANCLUB_LOSE_FAN_TIMER                       0x4042
#define VAR_DEPT_STORE_FLOOR                             0x4043
#define VAR_TRICK_HOUSE_LEVEL                            0x4044
#define VAR_POKELOT_PRIZE_ITEM                           0x4045
#define VAR_NATIONAL_DEX                                 0x4046
#define VAR_SEEDOT_SIZE_RECORD                           0x4047
#define VAR_ASH_GATHER_COUNT                             0x4048
#define VAR_BIRCH_STATE                                  0x4049
#define VAR_CRUISE_STEP_COUNT                            0x404A
#define VAR_POKELOT_RND1                                 0x404B // Unused if OW_USE_DAILY_SEED_FOR_VANILLA_VARIABLES is TRUE
#define VAR_POKELOT_RND2                                 0x404C // Unused if OW_USE_DAILY_SEED_FOR_VANILLA_VARIABLES is TRUE
#define VAR_POKELOT_PRIZE_PLACE                          0x404D
#define VAR_DEXNAV_SPECIES                               0x404E // Ashen Requiem: DexNav
#define VAR_LOTAD_SIZE_RECORD                            0x404F
#define VAR_LITTLEROOT_TOWN_STATE                        0x4050
#define VAR_OLDALE_TOWN_STATE                            0x4051
#define VAR_ASHEN_VIGIL                                  0x4052 // Ashen Requiem: THE VIGIL (lit 0-5, paid 8-13, done 14, started 15)
#define VAR_LAVARIDGE_TOWN_STATE                         0x4053
#define VAR_ASHEN_BAG_LAST                               0x4053 // Ashen Requiem: the bag item last picked (round 23)
#define VAR_CURRENT_SECRET_BASE                          0x4054 // was probably allocated for VAR_FALLARBOR_TOWN_STATE at one point
#define VAR_ASHEN_GLASS                                  0x4055 // Ashen Requiem: THE ROSE WINDOW (panels 0-5, paid 8-13, done 14)
#define VAR_CIRCUIT_BEST_DOUBLES                         0x4056 // Ashen Requiem: best Ashen Circuit doubles streak
#define VAR_PETALBURG_CITY_STATE                         0x4057
#define VAR_SLATEPORT_CITY_STATE                         0x4058
#define VAR_ASHEN_FISH                                   0x4059 // Ashen Requiem: THE WEIGH-IN (record hg 0-14, won 15)
#define VAR_RUSTBORO_CITY_STATE                          0x405A
#define VAR_ASHEN_GROTTOS2                               0x405B // Ashen Requiem: HIDDEN GROTTOS 4-6 (same bits)
#define VAR_ASHEN_GAUNTLET                               0x405C // Ashen Requiem: THE GAUNTLET (best 0-3, cleared 4, clears 8-15)
#define VAR_MOSSDEEP_CITY_STATE                          0x405D
#define VAR_SOOTOPOLIS_CITY_STATE                        0x405E
#define VAR_ASHEN_SIRENS                                 0x405F // Ashen Requiem: THE SIRENS (spliced 0-5, paid 8-13, done 14, started 15)

// Ashen Requiem: THE FLARE RUN (gen_beacon.py) on vanilla-only state vars
#define VAR_ASHEN_RUN       VAR_PETALBURG_CITY_STATE // lit 0-4, paid 8-10, called off 12, met 13, running 15
#define VAR_ASHEN_RUN_TIME  VAR_SLATEPORT_CITY_STATE // frames this run
#define VAR_ASHEN_RUN_BEST  VAR_RUSTBORO_CITY_STATE  // best frames, 0 = none

#define VAR_ROUTE101_STATE                               0x4060
#define VAR_ASHEN_GROTTOS3                               0x4060 // Ashen Requiem: HIDDEN GROTTOS 7-9 (same bits; only Route 101 used it)
#define VAR_ASHEN_GROTTOS                                0x4061 // Ashen Requiem: HIDDEN GROTTOS (met 0-2, item 4-6, found 8-10)
#define VAR_CIRCUIT_BEST_RENTAL                          0x4062 // Ashen Requiem: best Ashen Circuit rental streak
#define VAR_CIRCUIT_BEST_PICK                            VAR_JAGGED_PASS_STATE // Ashen Requiem: best PICK THREE streak (0x40C8; only vanilla Jagged Pass's scripts used it)
#define VAR_CIRCUIT_BEST_INVERSE                         VAR_RECYCLE_GOODS     // Ashen Requiem: best INVERSE streak (0x4020; nothing reads or writes it in this build)
#define VAR_ROUTE104_STATE                               0x4063
#define VAR_ASHEN_CREW                                   0x4063 // Ashen Requiem: THE NIGHT CREW (signed 0-5, paid 8-13, done 14, started 15; only Route 104 used it)
#define VAR_ASHEN_ROAMER                                 0x4064 // Ashen Requiem: roaming legend (route 0-3, placed 4, caught 5, visited 6)
#define VAR_ASHEN_NO_BAG                                 0x4065 // Ashen Requiem: B_VAR_NO_BAG_USE (the daily bout)
#define VAR_ASHEN_CHALLENGE_WINS                         0x4066 // Ashen Requiem: daily bouts won
#define VAR_ASHEN_GREENHOUSE                             0x4067 // Ashen Requiem: the greenhouse (restored 0, seeds 8-15)
#define VAR_ASHEN_EXHIBITS                               0x4068 // Ashen Requiem: THE LOST EXHIBITS (found 0-5, paid 8-13, done 14)
#define VAR_ROUTE110_STATE                               0x4069
#define VAR_ASHEN_TREASURE                               0x4069 // Ashen Requiem: treasure maps (scraps 0-3, dug 8-11, done 14; vanilla Route 110 only)
#define VAR_ASHEN_BAND                                   0x406A // Ashen Requiem: THE BRASS BAND (found 0-5, paid 8-13, done 14, started 15)
#define VAR_ASHEN_FOSSILS                                0x406B // Ashen Requiem: fossil kinds revived (bits 0-10)
#define VAR_ASHEN_DECOR                                  0x406C // Ashen Requiem: flat decor (2 bits per spot)
#define VAR_ASHEN_DECOR_OWNED                            0x406D // Ashen Requiem: flat decor bought (3 bits per spot)
#define VAR_ASHEN_TOGGLES                                0x406E // Ashen Requiem: bit 0 = Geiger counter on, bit 1 = Repel Censer lit, bit 2 = met HAWSER (gen_newcomers.py), bit 3 = HAWSER paid, bit 4 = OPTION > NAMES Title (text.c), bits 5-8 = the Mega Stones taken (gen_mega_stones.py)
#define VAR_ROUTE116_STATE                               0x406F
#define VAR_ASHEN_REBUILD                                0x406F // Ashen Requiem: Old Cinderhall rebuilt (points 0-12 in ¥100, stage paid 13-15; vanilla Route 116 only)
#define VAR_ASHEN_RAID_WEEK                              0x4070 // Ashen Requiem: the Core titan, week of the last clear + 1
#define VAR_ROUTE118_STATE                               0x4071
#define VAR_ASHEN_SAFARI                                 0x4071 // Ashen Requiem: photo safari (photos 0-11, camera 12, done 13; vanilla Route 118 only)
#define VAR_ROUTE119_STATE                               0x4072
#define VAR_ASHEN_SAFARI_PAID                            0x4072 // Ashen Requiem: photo safari, photos paid (bits 0-11; vanilla Route 119 only)
#define VAR_ASHEN_RAID_WINS                              0x4073 // Ashen Requiem: the Core titan, clears
#define VAR_ROUTE121_STATE                               0x4074
#define VAR_ASHEN_REG_3                                  0x4074 // Ashen Requiem: fourth registered key item (vanilla Route 121 only)
#define VAR_ASHEN_WANTED                                 0x4075 // Ashen Requiem: MOST WANTED board (paid 0-6, all 8)
#define VAR_ASHEN_CLOCKS                                 0x4076 // Ashen Requiem: THE STOPPED CLOCKS (wound 0-5, paid 8-13, done 14, started 15)
#define VAR_ASHEN_LAST_BATTLE_ITEM                       0x4077 // Ashen Requiem: the last item used in battle (repeat button)
#define VAR_ASHEN_NURSERY                                0x4078 // Ashen Requiem: the farmhouse nursery (1 = surprise egg given)
#define VAR_ASHEN_OUTBREAK_DAY                           0x4079 // Ashen Requiem: daily mass outbreak, RTC day it was rolled + 1
#define VAR_ASHEN_MEAL                                   0x407A // Ashen Requiem: cafe meal (type bits 12-14, steps left 0-11)
#define VAR_ROUTE128_STATE                               0x407B
#define VAR_ASHEN_REG_2                                  0x407B // Ashen Requiem: third registered key item (vanilla Route 128 only)
#define VAR_ASHEN_BUG                                    0x407C // Ashen Requiem: bug contest (steps left 0-9, active 15)
#define VAR_ASHEN_BUG_SCORE                              0x407D // Ashen Requiem: bug contest, best entry's score
#define VAR_ASHEN_BUG_SPECIES                            0x407E // Ashen Requiem: bug contest, best entry's species
#define VAR_ASHEN_CIRCUIT_PTS                            0x407F // Ashen Requiem: Ashen Circuit points (CP)
#define VAR_ASHEN_GHOST                                  0x4080 // Ashen Requiem: the girl in grey (seen 0-4, secret 13, done 14, started 15)
#define VAR_ASHEN_REG_1                                  0x4081 // Ashen Requiem: second registered key item
#define VAR_LITTLEROOT_HOUSES_STATE_MAY                  0x4082
#define VAR_DEXNAV_STEP_COUNTER                          0x4083 // Ashen Requiem: DexNav
#define VAR_BIRCH_LAB_STATE                              0x4084
#define VAR_PETALBURG_GYM_STATE                          0x4085 // 0-1: Wally tutorial, 2-6: 0-4 badges, 7: Defeated Norman, 8: Rematch Norman
#define VAR_CONTEST_HALL_STATE                           0x4086
#define VAR_CABLE_CLUB_STATE                             0x4087
#define VAR_CONTEST_TYPE                                 0x4088
#define VAR_SECRET_BASE_INITIALIZED                      0x4089
#define VAR_CONTEST_PRIZE_PICKUP                         0x408A
#define VAR_ASHEN_STORY                                  0x408B // Ashen Requiem: main story progress
#define VAR_LITTLEROOT_HOUSES_STATE_BRENDAN              0x408C
#define VAR_LITTLEROOT_RIVAL_STATE                       0x408D
#define VAR_BOARD_BRINEY_BOAT_STATE                      0x408E
#define VAR_DEVON_CORP_3F_STATE                          0x408F
#define VAR_ASHEN_RECIPES                                0x408F // Ashen Requiem: THE LOST RECIPES (paid 0-5, found 8-13, done 14, started 15; only Devon Corp 3F used it)
#define VAR_BRINEY_HOUSE_STATE                           0x4090
#define VAR_ASHEN_SCHOOL                                 0x4090 // Ashen Requiem: THE NIGHT SCHOOL (passed 0-5, graduated 14, met 15; only Briney's house used it)
#define VAR_SALTGATE_STATE                                      0x4091 // Ashen Requiem: 0 north gate shut, 1 open
#define VAR_LITTLEROOT_INTRO_STATE                       0x4092
#define VAR_MAUVILLE_GYM_STATE                           0x4093
#define VAR_LILYCOVE_MUSEUM_2F_STATE                     0x4094
#define VAR_LILYCOVE_FAN_CLUB_STATE                      0x4095
#define VAR_BRINEY_LOCATION                              0x4096
#define VAR_INIT_SECRET_BASE                             0x4097
#define VAR_PETALBURG_WOODS_STATE                        0x4098
#define VAR_LILYCOVE_CONTEST_LOBBY_STATE                 0x4099
#define VAR_RUSTURF_TUNNEL_STATE                         0x409A
#define VAR_RUSTLINE_STATE                                      0x409B // Ashen Requiem: 0 west checkpoint shut, 1 open
#define VAR_ELITE_4_STATE                                0x409C
#define VAR_KILN_STATE                                    0x409D // Ashen Requiem: 0 north gate shut, 1 gate open, 2 furnace door open
#define VAR_MOSSDEEP_SPACE_CENTER_STAIR_GUARD_STATE      0x409E
#define VAR_ASHEN_SUSPICION                              0x409E // Ashen Requiem: the HALCYON file 0-100 (ashen_suspicion.c); aliases the vanilla-only Space Center guard var
#define VAR_MOSSDEEP_SPACE_CENTER_STATE                  0x409F
#define VAR_ASHEN_ARCHIVE                                0x409F // Ashen Requiem: THE ARCHIVE (gen_terminals.py); aliases the vanilla-only Space Center var
#define VAR_SLATEPORT_HARBOR_STATE                       0x40A0
#define VAR_HIGHWAY_STATE                                 0x40A1 // Ashen Requiem: 0 old highway blocked, 1 open (badge 4)
#define VAR_SEAFLOOR_CAVERN_STATE                        0x40A2
#define VAR_ASHEN_WEATHER                                0x40A2 // Ashen Requiem: THE WEATHER LOG (read 0-5, paid 8-13, done 14, started 15; only Seafloor Cavern used it)
#define VAR_CABLE_CAR_STATION_STATE                      0x40A3
#define VAR_SAFARI_WARP_STATE                            0x40A4 // see include/constants/safaris.h
#define VAR_TRICK_HOUSE_BEING_WATCHED_STATE              0x40A5
#define VAR_ASHEN_FACTIONS                               0x40A5 // Ashen Requiem: FACTIONS (camps found 0-2, reported 3-5, drives 6-8, patrols beaten 9-11; only the vanilla Trick House used it)
#define VAR_TRICK_HOUSE_FOUND_TRICK_MASTER               0x40A6
#define VAR_TRICK_HOUSE_ENTRANCE_STATE                   0x40A7
#define VAR_BRINE_ROAD_STATE                                 0x40A8 // Ashen Requiem: 0 Lanternrow west road shut, 1 open (after Vesper)
#define VAR_CYCLING_CHALLENGE_STATE                      0x40A9
#define VAR_SLATEPORT_MUSEUM_1F_STATE                    0x40AA
#define VAR_TRICK_HOUSE_PUZZLE_1_STATE                   0x40AB
#define VAR_TRICK_HOUSE_PUZZLE_2_STATE                   0x40AC
#define VAR_TRICK_HOUSE_PUZZLE_3_STATE                   0x40AD
#define VAR_TRICK_HOUSE_PUZZLE_4_STATE                   0x40AE
#define VAR_TRICK_HOUSE_PUZZLE_5_STATE                   0x40AF
#define VAR_TRICK_HOUSE_PUZZLE_6_STATE                   0x40B0
#define VAR_TRICK_HOUSE_PUZZLE_7_STATE                   0x40B1
#define VAR_TRICK_HOUSE_PUZZLE_8_STATE                   0x40B2
#define VAR_WEATHER_INSTITUTE_STATE                      0x40B3
#define VAR_SS_TIDAL_STATE                               0x40B4
#define VAR_TRICK_HOUSE_ENTER_FROM_CORRIDOR              0x40B5
#define VAR_TRICK_HOUSE_PUZZLE_7_STATE_2                 0x40B6 // Leftover from RS, never set
#define VAR_SLATEPORT_FAN_CLUB_STATE                     0x40B7
#define VAR_NORTH_REACH_STATE                            0x40B8 // Ashen Requiem: 1 = Brineworks north fence open (story 39)
#define VAR_MT_PYRE_STATE                                0x40B9
#define VAR_NEW_MAUVILLE_STATE                           0x40BA
#define VAR_ASHEN_BARTER                                 0x40BB // Ashen Requiem: THE LONG TRADE (next trade 0-7)
#define VAR_BRAVO_TRAINER_BATTLE_TOWER_ON                0x40BC
#define VAR_JAGGED_PASS_ASH_WEATHER                      0x40BD
#define VAR_GLASS_WORKSHOP_STATE                         0x40BE
#define VAR_METEOR_FALLS_STATE                           0x40BF
#define VAR_ASHEN_SETTINGS                               0x40BF // Ashen Requiem: bits 0-1 OPTION > LEVELS (0 FIXED, 1 BADGES, 2 TEAM); only vanilla Meteor Falls used it
#define VAR_SOOTOPOLIS_MYSTERY_EVENTS_STATE              0x40C0
#define VAR_TRICK_HOUSE_PRIZE_PICKUP                     0x40C1
#define VAR_PACIFIDLOG_TM_RECEIVED_DAY                   0x40C2
#define VAR_VICTORY_ROAD_1F_STATE                        0x40C3
#define VAR_FOSSIL_RESURRECTION_STATE                    0x40C4
#define VAR_WHICH_FOSSIL_REVIVED                         0x40C5
#define VAR_STEVENS_HOUSE_STATE                          0x40C6
#define VAR_OLDALE_RIVAL_STATE                           0x40C7
#define VAR_JAGGED_PASS_STATE                            0x40C8
#define VAR_SCOTT_PETALBURG_ENCOUNTER                    0x40C9
#define VAR_SKY_PILLAR_STATE                             0x40CA
#define VAR_MIRAGE_TOWER_STATE                           0x40CB
#define VAR_FOSSIL_MANIAC_STATE                          0x40CC
#define VAR_CABLE_CLUB_TUTORIAL_STATE                    0x40CD
#define VAR_FRONTIER_BATTLE_MODE                         0x40CE
#define VAR_FRONTIER_FACILITY                            0x40CF
#define VAR_HAS_ENTERED_BATTLE_FRONTIER                  0x40D0 // Var is used like a flag.
#define VAR_SCOTT_STATE                                  0x40D1
#define VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE               0x40D2
#define VAR_ASHEN_MURAL                                  0x40D2 // Ashen Requiem: THE COLOR WALL (painted 0-5, done 14, started 15; only vanilla Slateport / Mauville used it)
#define VAR_DEX_UPGRADE_JOHTO_STARTER_STATE              0x40D3
#define VAR_SS_TIDAL_SCOTT_STATE                         0x40D4 // Always equal to FLAG_MET_SCOTT_ON_SS_TIDAL
#define VAR_ROAMER_POKEMON                               0x40D5 // 0 = Latias, 1 = Latios
#define VAR_TRAINER_HILL_IS_ACTIVE                       0x40D6
#define VAR_SKY_PILLAR_RAYQUAZA_CRY_DONE                 0x40D7
#define VAR_SOOTOPOLIS_WALLACE_STATE                     0x40D8
#define VAR_HAS_TALKED_TO_SEAFLOOR_CAVERN_ENTRANCE_GRUNT 0x40D9
#define VAR_REGISTER_BIRCH_STATE                         0x40DA
#define VAR_ASHEN_PW_LEVEL_OFFSET                        0x40DB // Ashen Requiem: password leveloffset: opposing trainer levels +- (s16)
#define VAR_ASHEN_PW_LEVEL_PERCENT                       0x40DC // Ashen Requiem: password percentlevel: opposing trainer levels +- % (s16)
#define VAR_GIFT_PICHU_SLOT                              0x40DD
#define VAR_GIFT_UNUSED_1                                0x40DE // Var is written to, but never read
#define VAR_ASHEN_SKETCHES                               0x40DE // Ashen Requiem: FIELD SKETCHES (count 0-7, extras 8-10, met 15; VAR_GIFT_UNUSED_1 was never read)
#define VAR_GIFT_UNUSED_2                                0x40DF // Var is written to, but never read
#define VAR_GIFT_UNUSED_3                                0x40E0 // Var is written to, but never read
#define VAR_GIFT_UNUSED_4                                0x40E1 // Var is written to, but never read
#define VAR_GIFT_UNUSED_5                                0x40E2 // Var is written to, but never read
#define VAR_GIFT_UNUSED_6                                0x40E3 // Var is written to, but never read
#define VAR_GIFT_UNUSED_7                                0x40E4 // var is written to, but never read
#define VAR_ASHEN_PW_MONO                                0x40E5 // Ashen Requiem: password mono<type>: type + 1 (Wonder Trade gives only that type)
#define VAR_DAILY_SLOTS                                  0x40E6
#define VAR_DAILY_WILDS                                  0x40E7
#define VAR_DAILY_BLENDER                                0x40E8
#define VAR_DAILY_PLANTED_BERRIES                        0x40E9
#define VAR_DAILY_PICKED_BERRIES                         0x40EA
#define VAR_DAILY_ROULETTE                               0x40EB
#define VAR_SECRET_BASE_STEP_COUNTER                     0x40EC // Used by Secret Base TV programs
#define VAR_SECRET_BASE_LAST_ITEM_USED                   0x40ED // Used by Secret Base TV programs
#define VAR_SECRET_BASE_LOW_TV_FLAGS                     0x40EE // Used by Secret Base TV programs
#define VAR_SECRET_BASE_HIGH_TV_FLAGS                    0x40EF // Used by Secret Base TV programs
#define VAR_SECRET_BASE_IS_NOT_LOCAL                     0x40F0 // Set to TRUE while in another player's secret base.
#define VAR_DAILY_BP                                     0x40F1
#define VAR_WALLY_CALL_STEP_COUNTER                      0x40F2
#define VAR_SCOTT_FORTREE_CALL_STEP_COUNTER              0x40F3
#define VAR_ROXANNE_CALL_STEP_COUNTER                    0x40F4
#define VAR_SCOTT_BF_CALL_STEP_COUNTER                   0x40F5
#define VAR_RIVAL_RAYQUAZA_CALL_STEP_COUNTER             0x40F6
#define VAR_RELAY_STATE                                  0x40F7 // Ashen Requiem: 1 = the Static opened the Relay's inner door
#define VAR_CIRCUIT_BEST 0x40F8 // Ashen Requiem: best Ashen Circuit win streak
#define VAR_ASHEN_GAME_SPEED                             0x40F9 // Ashen Requiem: in-game speed-up (0 = 1x, 1 = 2x, 2 = 3x)
#define VAR_ASHEN_LETTERS                                0x40FA // Ashen Requiem: THE LAST POST (bits = letters delivered)
#define VAR_ASHEN_STRAYS                                 0x40FB // Ashen Requiem: THE STRAYS (found 0-5, paid 8-13, done 14, started 15)
#define VAR_ASHEN_INQUIRY                                0x40FC // Ashen Requiem: THE INQUIRY (witnesses 0-5, done 14, started 15)
#define VAR_ASHEN_PHOTOS                                 0x40FD // Ashen Requiem: BEFORE (prints 0-5, paid 8-13, done 14)
#define VAR_ASHEN_RETURN                                 0x40FE // Ashen Requiem: THE RETURN (paid 0-5, done 14, started 15)
#define VAR_ASHEN_TOYS                                   0x40FF // Ashen Requiem: THE TOY BOX (dolls 0-5, paid 8-13, done 14)

#define VARS_END                                         0x40FF
#define VARS_COUNT                                       (VARS_END - VARS_START + 1)

// FRLG vars
#define VAR_MASSAGE_COOLDOWN_STEP_COUNTER   0
#define VAR_ELEVATOR_FLOOR                  0
#define VAR_RESORT_GORGEOUS_REQUESTED_MON   0
#define VAR_RESORT_GORGEOUS_REWARD          0
#define VAR_RESORT_GOREGEOUS_STEP_COUNTER   0
#define VAR_TRAINER_CARD_MON_ICON_TINT_IDX  0
#define VAR_TRAINER_CARD_MON_ICON_1         0
#define VAR_TRAINER_CARD_MON_ICON_2         0
#define VAR_TRAINER_CARD_MON_ICON_3         0
#define VAR_TRAINER_CARD_MON_ICON_4         0
#define VAR_TRAINER_CARD_MON_ICON_5         0
#define VAR_TRAINER_CARD_MON_ICON_6         0
#define VAR_HERACROSS_SIZE_RECORD           0
#define VAR_MAGIKARP_SIZE_RECORD            0
#define VAR_HOF_BRAG_STATE                  0
#define VAR_EGG_BRAG_STATE                  0
#define VAR_LINK_WIN_BRAG_STATE             0
#define VAR_RENEWABLE_ITEM_STEP_COUNTER     0

#define VAR_MAP_SCENE_PALLET_TOWN_OAK                        0
#define VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB         0
#define VAR_MAP_SCENE_PALLET_TOWN_RIVALS_HOUSE               0
#define VAR_MAP_SCENE_VIRIDIAN_CITY_MART                     0
#define VAR_MAP_SCENE_VIRIDIAN_CITY_OLD_MAN                  0
#define VAR_MAP_SCENE_SAFFRON_CITY_POKEMON_TRAINER_FAN_CLUB  0
#define VAR_MAP_SCENE_ROUTE16                                0
#define VAR_MAP_SCENE_ROUTE22                                0
#define VAR_MAP_SCENE_INDIGO_PLATEAU_EXTERIOR                0
#define VAR_MAP_SCENE_POKEMON_LEAGUE                         0
#define VAR_MAP_SCENE_TRAINER_TOWER                          0
#define VAR_MAP_SCENE_POKEMON_CENTER_TEALA                   0

#endif

#define SPECIAL_VARS_START            0x8000
// special vars
// They are commonly used as parameters to commands, or return values from commands.
#define VAR_0x8000                    0x8000
#define VAR_0x8001                    0x8001
#define VAR_0x8002                    0x8002
#define VAR_0x8003                    0x8003
#define VAR_0x8004                    0x8004
#define VAR_0x8005                    0x8005
#define VAR_0x8006                    0x8006
#define VAR_0x8007                    0x8007
#define VAR_0x8008                    0x8008
#define VAR_0x8009                    0x8009
#define VAR_0x800A                    0x800A
#define VAR_0x800B                    0x800B
#define VAR_FACING                    0x800C
#define VAR_RESULT                    0x800D
#define VAR_ITEM_ID                   0x800E
#define VAR_LAST_TALKED               0x800F
#define VAR_CONTEST_RANK              0x8010
#define VAR_CONTEST_CATEGORY          0x8011
#define VAR_MON_BOX_ID                0x8012
#define VAR_MON_BOX_POS               0x8013
#define VAR_UNUSED_0x8014             0x8014
#define VAR_TRAINER_BATTLE_OPPONENT_A 0x8015 // Alias of TRAINER_BATTLE_PARAM.opponentA

#define SPECIAL_VARS_END              0x8015

// FRLG special vars (currently zeroed out)
#define VAR_TEXT_COLOR                0
#define VAR_PREV_TEXT_COLOR           0

// Text color ids for VAR_TEXT_COLOR / VAR_PREV_TEXT_COLOR
#define NPC_TEXT_COLOR_MALE      0 // Blue, for male NPCs
#define NPC_TEXT_COLOR_FEMALE    1 // Red, for female NPCs
#define NPC_TEXT_COLOR_MON       2 // Black, for Pokémon
#define NPC_TEXT_COLOR_NEUTRAL   3 // Black, for inanimate objects and messages from the game
#define NPC_TEXT_COLOR_DEFAULT 255 // If an NPC is selected, use the color specified by GetColorFromTextColorTable, otherwise use Neutral.

// If an overworld trigger uses this pseudo-variable as the trigger check,
// then the script will be run using RunScriptImmediately instead of in the
// global script context. This means it will run faster, but cannot do any
// cutscenes nor call a wait command. Used for weather effects in vanilla.
#define TRIGGER_RUN_IMMEDIATELY   0

// Temp var aliases
#define VAR_TEMP_CHALLENGE_STATUS  VAR_TEMP_0

#define VAR_TEMP_MIXED_RECORDS         VAR_TEMP_0
#define VAR_TEMP_RECORD_MIX_GIFT_ITEM  VAR_TEMP_1

#define VAR_TEMP_PLAYING_PYRAMID_MUSIC  VAR_TEMP_E

#define VAR_TEMP_FRONTIER_TUTOR_SELECTION  VAR_TEMP_D
#define VAR_TEMP_FRONTIER_TUTOR_ID         VAR_TEMP_E

#define VAR_TEMP_TRANSFERRED_SPECIES  VAR_TEMP_1

#if TESTING
#define TESTING_VARS_START                  0x9000
#define TESTING_VAR_DIFFICULTY              (TESTING_VARS_START + 0x0)
#define TESTING_VAR_TRAINER_SLIDES          (TESTING_VARS_START + 0x1)
#define TESTING_VAR_UNUSED_2                (TESTING_VARS_START + 0x2)
#define TESTING_VAR_UNUSED_3                (TESTING_VARS_START + 0x3)
#define TESTING_VAR_UNUSED_4                (TESTING_VARS_START + 0x4)
#define TESTING_VAR_UNUSED_5                (TESTING_VARS_START + 0x5)
#define TESTING_VAR_UNUSED_6                (TESTING_VARS_START + 0x6)
#define TESTING_VAR_UNUSED_7                (TESTING_VARS_START + 0x7)
#endif // TESTING

#endif // GUARD_CONSTANTS_VARS_H
