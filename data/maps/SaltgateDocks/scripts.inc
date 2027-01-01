@ Ashen Requiem: Saltgate Docks, the drowned harbor where the player washes up.

SaltgateDocks_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SaltgateDocks_OnTransitionStrays
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SaltgateDocks_OnFrame
	.byte 0

SaltgateDocks_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 1, SaltgateDocks_EventScript_PierScene
	.2byte 0

SaltgateDocks_EventScript_PierScene::
	lockall
	playse SE_M_SURF
	delay 60
	msgbox SaltgateDocks_Text_Waking, MSGBOX_DEFAULT
	closemessage
	delay 30
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	delay 20
	applymovement LOCALID_DOCKS_ILSE, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	msgbox SaltgateDocks_Text_IlseStillBreathing, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_IlseName, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_IlsePickOne, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_SYS_POKEMON_GET
	special ChooseStarterNoBattle
	clearflag FLAG_HIDE_DOCKS_CORIN
	addobject LOCALID_DOCKS_CORIN
	applymovement LOCALID_DOCKS_CORIN, SaltgateDocks_Movement_CorinApproach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox SaltgateDocks_Text_CorinGenerous, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_IlsePutItBack, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_CorinDeserveIt, MSGBOX_DEFAULT
	closemessage
	switch VAR_STARTER_MON
	case 0, SaltgateDocks_EventScript_BattleCorinLitwick
	case 1, SaltgateDocks_EventScript_BattleCorinShroodle
	case 2, SaltgateDocks_EventScript_BattleCorinTinkatink
	end

SaltgateDocks_EventScript_BattleCorinLitwick::
	trainerbattle_earlyrival TRAINER_CORIN_PIER_LITWICK, RIVAL_BATTLE_HEAL_AFTER, SaltgateDocks_Text_CorinDefeat, SaltgateDocks_Text_CorinVictory
	goto SaltgateDocks_EventScript_AfterCorinBattle
	end

SaltgateDocks_EventScript_BattleCorinShroodle::
	trainerbattle_earlyrival TRAINER_CORIN_PIER_SHROODLE, RIVAL_BATTLE_HEAL_AFTER, SaltgateDocks_Text_CorinDefeat, SaltgateDocks_Text_CorinVictory
	goto SaltgateDocks_EventScript_AfterCorinBattle
	end

SaltgateDocks_EventScript_BattleCorinTinkatink::
	trainerbattle_earlyrival TRAINER_CORIN_PIER_TINKATINK, RIVAL_BATTLE_HEAL_AFTER, SaltgateDocks_Text_CorinDefeat, SaltgateDocks_Text_CorinVictory
	goto SaltgateDocks_EventScript_AfterCorinBattle
	end

SaltgateDocks_EventScript_AfterCorinBattle::
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_CorinWon
	msgbox SaltgateDocks_Text_CorinLucky, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_CorinLeaves
	end

SaltgateDocks_EventScript_CorinWon::
	msgbox SaltgateDocks_Text_CorinShouldveBeenMine, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_CorinLeaves
	end

SaltgateDocks_EventScript_CorinLeaves::
	closemessage
	applymovement LOCALID_DOCKS_CORIN, SaltgateDocks_Movement_CorinLeave
	waitmovement 0
	removeobject LOCALID_DOCKS_CORIN
	setflag FLAG_HIDE_DOCKS_CORIN
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox SaltgateDocks_Text_IlseLetHimGo, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox SaltgateDocks_Text_IlseWhatAreYouDoing, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_IlseFlat, MSGBOX_DEFAULT
	special HealPlayerParty
	setrespawn HEAL_LOCATION_SALTGATE_DOCKS
	setvar VAR_ASHEN_STORY, 2
	releaseall
	end

SaltgateDocks_EventScript_Ilse::
	lock
	faceplayer
	goto_if_set FLAG_BADGE01_GET, SaltgateDocks_EventScript_IlseAfterBadge
	goto_if_ge VAR_ASHEN_STORY, 3, SaltgateDocks_EventScript_IlseDexHint
	msgbox SaltgateDocks_Text_IlseFlat, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_IlseDexHint::
	msgbox SaltgateDocks_Text_IlseDexHint, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_IlseAfterBadge::
	msgbox SaltgateDocks_Text_IlseAfterBadge, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_Dockworker::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_DockworkerAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_Dockworker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_Dockworker_Seal  @ requiem
	msgbox SaltgateDocks_Text_Dockworker, MSGBOX_NPC
	end

SaltgateDocks_EventScript_WaterSeller::
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_WaterSeller_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_WaterSeller_Seal  @ requiem
	msgbox SaltgateDocks_Text_WaterSeller, MSGBOX_NPC
	end

@ ---------------- Dex Harrow at the gym door ----------------
SaltgateDocks_EventScript_DexOutside::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEDEX_GET, SaltgateDocks_EventScript_DexNotYet
	call SaltgateDocks_EventScript_CountSmugglers
	goto_if_lt VAR_RESULT, 3, SaltgateDocks_EventScript_DexClearPiers
	msgbox SaltgateDocks_Text_DexPiersClear, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_DOCKS_DEX, SaltgateDocks_Movement_DexEntersGym
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_DOCKS_DEX
	setflag FLAG_HIDE_DEX_OUTSIDE
	clearflag FLAG_HIDE_DEX_IN_GYM
	release
	end

SaltgateDocks_EventScript_DexNotYet::
	msgbox SaltgateDocks_Text_DexNotYet, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_DexClearPiers::
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox SaltgateDocks_Text_DexClearPiers, MSGBOX_DEFAULT
	release
	end

@ Returns how many of the three smugglers are beaten in VAR_RESULT.
SaltgateDocks_EventScript_CountSmugglers::
	setvar VAR_RESULT, 0
	call_if_defeated TRAINER_SMUGGLER_BOONE, SaltgateDocks_EventScript_AddOne
	call_if_defeated TRAINER_SMUGGLER_RIKA, SaltgateDocks_EventScript_AddOne
	call_if_defeated TRAINER_SMUGGLER_TACK, SaltgateDocks_EventScript_AddOne
	return

SaltgateDocks_EventScript_AddOne::
	addvar VAR_RESULT, 1
	return

@ ---------------- smugglers ----------------
SaltgateDocks_EventScript_Boone::
	trainerbattle_single TRAINER_SMUGGLER_BOONE, SaltgateDocks_Text_BooneIntro, SaltgateDocks_Text_BooneDefeat
	msgbox SaltgateDocks_Text_BoonePost, MSGBOX_AUTOCLOSE
	end

SaltgateDocks_EventScript_Rika::
	trainerbattle_single TRAINER_SMUGGLER_RIKA, SaltgateDocks_Text_RikaIntro, SaltgateDocks_Text_RikaDefeat
	msgbox SaltgateDocks_Text_RikaPost, MSGBOX_AUTOCLOSE
	end

SaltgateDocks_EventScript_Tack::
	trainerbattle_single TRAINER_SMUGGLER_TACK, SaltgateDocks_Text_TackIntro, SaltgateDocks_Text_TackDefeat
	msgbox SaltgateDocks_Text_TackPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- market and pier NPCs ----------------
SaltgateDocks_EventScript_OldFisher::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_OLD_ROD_SALTGATE, SaltgateDocks_EventScript_OldFisherAfter
	msgbox SaltgateDocks_Text_OldFisherGive, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_OLD_ROD_SALTGATE
	msgbox SaltgateDocks_Text_OldFisherAfter, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_OldFisherAfter::
	msgbox SaltgateDocks_Text_OldFisherAfter, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BlackMarket::
	lock
	faceplayer
	msgbox SaltgateDocks_Text_BlackMarketHello, MSGBOX_DEFAULT
	pokemart SaltgateDocks_BlackMarketItems
	msgbox SaltgateDocks_Text_BlackMarketBye, MSGBOX_DEFAULT
	release
	end

	.align 2
SaltgateDocks_BlackMarketItems:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	pokemartlistend

@ ---------------- north gate to Rustline ----------------
SaltgateDocks_EventScript_GateGuard::
	lock
	faceplayer
	goto_if_set FLAG_BADGE01_GET, SaltgateDocks_EventScript_GateGuardOpen
	msgbox SaltgateDocks_Text_GateClosed, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_GateGuardOpen::
	msgbox SaltgateDocks_Text_GateOpen, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_GateBlocked::
	lockall
	applymovement LOCALID_DOCKS_GUARD_1, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox SaltgateDocks_Text_GateClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, SaltgateDocks_Movement_PushBack
	waitmovement 0
	releaseall
	end

@ ---------------- locked doors ----------------
SaltgateDocks_EventScript_FightClubDoor::
	msgbox SaltgateDocks_Text_FightClubDoor, MSGBOX_SIGN
	end

SaltgateDocks_EventScript_ArchiveDoor::
	msgbox SaltgateDocks_Text_ArchiveDoor, MSGBOX_SIGN
	end

SaltgateDocks_EventScript_BoardedDoor::
	msgbox SaltgateDocks_Text_BoardedDoor, MSGBOX_SIGN
	end

SaltgateDocks_EventScript_HarborMasterDoor::
	msgbox SaltgateDocks_Text_HarborMasterDoor, MSGBOX_SIGN
	end

SaltgateDocks_Movement_DexEntersGym:
	walk_up
	step_end

SaltgateDocks_Movement_PushBack:
	walk_down
	step_end

SaltgateDocks_Movement_CorinApproach:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

SaltgateDocks_Movement_CorinLeave:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

@ Action/narration lines are shown in blue to set them apart from dialogue.
SaltgateDocks_Text_Waking:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}...\p"
	.string "Cold. Salt. Ash in your mouth.\p"
	.string "Someone dragged you up onto\n"
	.string "the stone.$"

SaltgateDocks_Text_IlseStillBreathing:
	.string "???: Still breathing? Good.\p"
	.string "The water here would kill a\n"
	.string "MAGIKARP.$"

SaltgateDocks_Text_IlseName:
	.string "Name's ILSE.\p"
	.string "Don't thank me. Just don't drown\n"
	.string "on my pier again.$"

SaltgateDocks_Text_IlsePickOne:
	.string "ILSE: You'll need a partner to\n"
	.string "survive a week here.\p"
	.string "Pick one.$"

SaltgateDocks_Text_CorinGenerous:
	.string "???: Generous of you, old woman.\n"
	.string "I'll take the other one.$"

SaltgateDocks_Text_IlsePutItBack:
	.string "ILSE: CORIN. Put it back.$"

SaltgateDocks_Text_CorinDeserveIt:
	.string "CORIN: You gave the newcomer one.\n"
	.string "Out of everyone in this rotting\l"
	.string "city.\p"
	.string "Let's see if they deserve it.$"

SaltgateDocks_Text_CorinDefeat:
	.string "Tch. Lucky.$"

SaltgateDocks_Text_CorinVictory:
	.string "See? Should've been mine.$"

SaltgateDocks_Text_CorinLucky:
	.string "CORIN: Tch. Lucky.\n"
	.string "This city eats lucky people.$"

SaltgateDocks_Text_CorinShouldveBeenMine:
	.string "CORIN: See? Should've been mine.\n"
	.string "Remember that.$"

SaltgateDocks_Text_IlseLetHimGo:
	.string "ILSE: Let him go.\n"
	.string "He'll come back.\p"
	.string "They always come back.$"

SaltgateDocks_Text_IlseWhatAreYouDoing:
	.string "Now. What's someone like you doing\n"
	.string "in a place like this?\p"
	.string "...\p"
	.string "{PLAYER} {STR_VAR_1}?\p"
	.string "...Your folks both worked at the\n"
	.string "CORE.\p"
	.string "...Huh. Didn't think I'd see that\n"
	.string "name again.$"

SaltgateDocks_Text_IlseFlat:
	.string "ILSE: The landlady keeps a room\n"
	.string "free up by the old shipyard.\l"
	.string "Red door, you can't miss it.\p"
	.string "Rest. The city will still be\n"
	.string "broken in the morning.$"

SaltgateDocks_Text_IlseDexHint:
	.string "ILSE: DEX HARROW runs these docks.\n"
	.string "His gym's the flooded shipyard.\p"
	.string "He won't fight a newcomer while\n"
	.string "smugglers bleed his piers dry.\p"
	.string "Three of them work the harbor.\n"
	.string "Deal with them, then knock.$"

SaltgateDocks_Text_IlseAfterBadge:
	.string "ILSE: Dex gave you his badge?\n"
	.string "He doesn't do that lightly.\p"
	.string "The north gate should open for\n"
	.string "you now. RUSTLINE is past it.\p"
	.string "Mind HALCYON's people there.\n"
	.string "They smile a lot.$"

SaltgateDocks_Text_Dockworker:
	.string "HALCYON pays us to unload crates\n"
	.string "at night.\p"
	.string "Don't ask what's in them.\n"
	.string "I don't.$"

SaltgateDocks_Text_WaterSeller:
	.string "Clean water, three hundred a jug.\n"
	.string "Price goes up every time the\l"
	.string "GREY ROBES blow something up.$"

SaltgateDocks_Text_DexNotYet:
	.string "DEX: You're Ilse's stray.\p"
	.string "Go get some sleep, kid. You look\n"
	.string "like the harbor spat you out.$"

SaltgateDocks_Text_DexClearPiers:
	.string "DEX: I don't battle tourists.\p"
	.string "Smugglers are bleeding my docks.\n"
	.string "Three of them, working the piers\l"
	.string "and the market.\p"
	.string "You've dealt with {STR_VAR_1}.\n"
	.string "Come back when it's all three.$"

SaltgateDocks_Text_DexPiersClear:
	.string "DEX: All three? Huh.\n"
	.string "Word travels fast on the water.\p"
	.string "Fine. Inside. Mind the leaks,\n"
	.string "the roof's been gone eight years.$"

SaltgateDocks_Text_BooneIntro:
	.string "Crates don't move themselves,\n"
	.string "and neither do witnesses.$"

SaltgateDocks_Text_BooneDefeat:
	.string "Alright, alright!$"

SaltgateDocks_Text_BoonePost:
	.string "Tell Dex I'm off his docks.\n"
	.string "...For this week.$"

SaltgateDocks_Text_RikaIntro:
	.string "Shopping? Everything's for sale.\n"
	.string "Especially your money.$"

SaltgateDocks_Text_RikaDefeat:
	.string "Ugh. Bad for business.$"

SaltgateDocks_Text_RikaPost:
	.string "The real black market's in\n"
	.string "LANTERNROW. This is just a stall.$"

SaltgateDocks_Text_TackIntro:
	.string "These are HALCYON waters now.\n"
	.string "Fishing fee's everything you own.$"

SaltgateDocks_Text_TackDefeat:
	.string "Snapped my line...$"

SaltgateDocks_Text_TackPost:
	.string "Halcyon doesn't own the water.\n"
	.string "They just act like it.$"

SaltgateDocks_Text_OldFisherGive:
	.string "Fifty years I fished this harbor.\n"
	.string "Now the fish fish for me.\p"
	.string "Here. Take my old rod.\n"
	.string "My hands shake too much now.$"

SaltgateDocks_Text_OldFisherAfter:
	.string "Cast it anywhere there's water.\n"
	.string "Something always bites here.\l"
	.string "Something always does.$"

SaltgateDocks_Text_BlackMarketHello:
	.string "Psst. Things the mart won't sell.\n"
	.string "No questions, no receipts.$"

SaltgateDocks_Text_BlackMarketBye:
	.string "You didn't see me.$"

SaltgateDocks_Text_GateClosed:
	.string "HALCYON SECURITY: The road to\n"
	.string "RUSTLINE is closed to civilians.\p"
	.string "Dockmaster's orders. Get his\n"
	.string "badge and we'll talk.$"

SaltgateDocks_Text_GateOpen:
	.string "HALCYON SECURITY: You carry\n"
	.string "Harrow's badge. Go on through.\p"
	.string "RUSTLINE's past the old rail\n"
	.string "bridge. Not that there's much\l"
	.string "left of it.$"

SaltgateDocks_Text_FightClubDoor:
	.string "SALTGATE FIGHT CLUB\n"
	.string "Closed by order of HALCYON.$"

SaltgateDocks_Text_ArchiveDoor:
	.string "HALCYON MARITIME ARCHIVE\n"
	.string "Closed for restoration.$"

SaltgateDocks_Text_BoardedDoor:
	.string "The door is boarded shut.\n"
	.string "Ash has piled against it.$"

SaltgateDocks_Text_HarborMasterDoor:
	.string "HARBOR MASTER\n"
	.string "No ferries. Not anymore.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

SaltgateDocks_EventScript_Dockworker_Burn::
	msgbox SaltgateDocks_Text_DockworkerBurn, MSGBOX_NPC
	end

SaltgateDocks_EventScript_Dockworker_Seal::
	msgbox SaltgateDocks_Text_DockworkerSeal, MSGBOX_NPC
	end

SaltgateDocks_Text_DockworkerBurn:
	.string "DOCKWORKER: Covenant folk keep\n"
	.string "coming down the line with carts\l"
	.string "of ash. They say it's for bricks.\p"
	.string "Strange times. The ships still\n"
	.string "run, though.$"

SaltgateDocks_Text_DockworkerSeal:
	.string "DOCKWORKER: The ferry's back on\n"
	.string "the morning run. First full deck\l"
	.string "I've seen in eight years.\p"
	.string "Half of them are coming home.$"


SaltgateDocks_EventScript_WaterSeller_Burn::
	msgbox SaltgateDocks_Text_WaterSellerBurn, MSGBOX_NPC
	end

SaltgateDocks_EventScript_WaterSeller_Seal::
	msgbox SaltgateDocks_Text_WaterSellerSeal, MSGBOX_NPC
	end

SaltgateDocks_Text_WaterSellerBurn:
	.string "WATER SELLER: Business is\n"
	.string "terrible. The Covenant hands out\l"
	.string "water from the new wells for\l"
	.string "free.\p"
	.string "...Can't say I mind, really.$"

SaltgateDocks_Text_WaterSellerSeal:
	.string "WATER SELLER: The pipes from\n"
	.string "BRINEWORKS run clean now. Nobody\l"
	.string "needs my barrels.\p"
	.string "I'm thinking of selling flowers.$"

@ <<< requiem towns


@ >>> door lines (tools/ashen/gen_door_lines.py)
SaltgateDocks_EventScript_DoorLine1::
	msgbox SaltgateDocks_Text_DoorLine1, MSGBOX_SIGN
	end

SaltgateDocks_EventScript_DoorLine2::
	msgbox SaltgateDocks_Text_DoorLine2, MSGBOX_SIGN
	end

SaltgateDocks_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is boarded shut. Ash has\n"
	.string "piled against it.$"

SaltgateDocks_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Boarded shut. Faded paint over\n"
	.string "the lintel: NET MENDING, ASK\l"
	.string "INSIDE.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
SaltgateDocks_EventScript_Static::
	msgbox SaltgateDocks_Text_Static, MSGBOX_NPC
	end

SaltgateDocks_Text_Static:
	.string "Psst. You're new here. Then you\n"
	.string "haven't heard of the STATIC.\p"
	.string "Every PC in CINDERHALL runs on\n"
	.string "HALCYON's network. Their\l"
	.string "engineers left back doors in it.\l"
	.string "Maintenance codes.\p"
	.string "We collect them. People call them\n"
	.string "passwords. Pick PASSWORDS on any\l"
	.string "PC and type one in.\p"
	.string "Here's an easy one: MONEYBAGS.\n"
	.string "HALCYON's payroll test. Trainers\l"
	.string "pay you double.\p"
	.string "Or NOPENNY, if you like being\n"
	.string "broke. Pass it on.$"

@ <<< static

@ >>> shuttle (tools/ashen/gen_shuttle.py)
SaltgateDocks_EventScript_ShuttleStop::
	setvar VAR_0x8008, 0
	goto EventScript_AshenShuttleStop
@ <<< shuttle

@ >>> strays (tools/ashen/gen_strays.py)
SaltgateDocks_OnTransitionStrays::
	call SaltgateDocks_OnTransitionAshfall
	call SaltgateDocks_OnTransitionMarket
	call SaltgateDocks_OnTransitionBand
	setvar VAR_0x8004, 0
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide0
	goto SaltgateDocks_OnTransitionStrayNext0
SaltgateDocks_OnTransitionStrayHide0:
	setflag FLAG_TEMP_18
SaltgateDocks_OnTransitionStrayNext0:
	setvar VAR_0x8004, 1
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide1
	goto SaltgateDocks_OnTransitionStrayNext1
SaltgateDocks_OnTransitionStrayHide1:
	setflag FLAG_TEMP_19
SaltgateDocks_OnTransitionStrayNext1:
	setvar VAR_0x8004, 2
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide2
	goto SaltgateDocks_OnTransitionStrayNext2
SaltgateDocks_OnTransitionStrayHide2:
	setflag FLAG_TEMP_1A
SaltgateDocks_OnTransitionStrayNext2:
	setvar VAR_0x8004, 3
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide3
	setvar VAR_0x8004, 14
	special AshenStrayTest
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_OnTransitionStrayHide3
	goto SaltgateDocks_OnTransitionStrayNext3
SaltgateDocks_OnTransitionStrayHide3:
	setflag FLAG_TEMP_1B
SaltgateDocks_OnTransitionStrayNext3:
	setvar VAR_0x8004, 4
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide4
	goto SaltgateDocks_OnTransitionStrayNext4
SaltgateDocks_OnTransitionStrayHide4:
	setflag FLAG_TEMP_1C
SaltgateDocks_OnTransitionStrayNext4:
	setvar VAR_0x8004, 5
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionStrayHide5
	goto SaltgateDocks_OnTransitionStrayNext5
SaltgateDocks_OnTransitionStrayHide5:
	setflag FLAG_TEMP_1D
SaltgateDocks_OnTransitionStrayNext5:
	return

SaltgateDocks_EventScript_StrayHome0::
	lock
	playmoncry SPECIES_LILLIPUP, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome0:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BISCUIT is asleep on BRIGID's\n"
	.string "boot.$"

SaltgateDocks_EventScript_StrayHome1::
	lock
	playmoncry SPECIES_SKITTY, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome1, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MOTH has claimed the warmest\n"
	.string "stone in the yard and will not\l"
	.string "discuss it.$"

SaltgateDocks_EventScript_StrayHome2::
	lock
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome2, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DUCKY is staring at the sea now\n"
	.string "instead of the canal. It seems\l"
	.string "happier.$"

SaltgateDocks_EventScript_StrayHome3::
	lock
	playmoncry SPECIES_EEVEE, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome3, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PIP watches the gate. Every time\n"
	.string "it opens, PIP stands up.$"

SaltgateDocks_EventScript_StrayHome4::
	lock
	playmoncry SPECIES_PIKACHU, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome4, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}VOLT has found the yard's one\n"
	.string "light bulb. BRIGID has given up.$"

SaltgateDocks_EventScript_StrayHome5::
	lock
	playmoncry SPECIES_MEOWTH, CRY_MODE_NORMAL
	msgbox SaltgateDocks_Text_StrayHome5, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SaltgateDocks_Text_StrayHome5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DUCHESS sits apart from the\n"
	.string "others. She was somebody's, once,\l"
	.string "up in the Spire.$"

SaltgateDocks_EventScript_Brigid::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_BrigidIntro
	setvar VAR_0x8004, 14
	special AshenStrayTest
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_BrigidDone
SaltgateDocks_EventScript_BrigidLoop::
	special AshenStrayNextReward
	goto_if_eq VAR_RESULT, 6, SaltgateDocks_EventScript_BrigidCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, SaltgateDocks_EventScript_BrigidThank0
	goto_if_eq VAR_RESULT, 1, SaltgateDocks_EventScript_BrigidThank1
	goto_if_eq VAR_RESULT, 2, SaltgateDocks_EventScript_BrigidThank2
	goto_if_eq VAR_RESULT, 3, SaltgateDocks_EventScript_BrigidThank3
	goto_if_eq VAR_RESULT, 4, SaltgateDocks_EventScript_BrigidThank4
	goto_if_eq VAR_RESULT, 5, SaltgateDocks_EventScript_BrigidThank5
	end

SaltgateDocks_EventScript_BrigidThank0::
	msgbox SaltgateDocks_Text_BrigidThank0, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidThank1::
	msgbox SaltgateDocks_Text_BrigidThank1, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidThank2::
	msgbox SaltgateDocks_Text_BrigidThank2, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidThank3::
	msgbox SaltgateDocks_Text_BrigidThank3, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidThank4::
	msgbox SaltgateDocks_Text_BrigidThank4, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidThank5::
	msgbox SaltgateDocks_Text_BrigidThank5, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_BrigidPay

SaltgateDocks_EventScript_BrigidPay::
	goto_if_eq VAR_0x8009, 1, SaltgateDocks_EventScript_BrigidPay1
	goto_if_eq VAR_0x8009, 2, SaltgateDocks_EventScript_BrigidPay2
	goto_if_eq VAR_0x8009, 3, SaltgateDocks_EventScript_BrigidPay3
	goto_if_eq VAR_0x8009, 4, SaltgateDocks_EventScript_BrigidPay4
	goto_if_eq VAR_0x8009, 5, SaltgateDocks_EventScript_BrigidPay5
	goto_if_eq VAR_0x8009, 6, SaltgateDocks_EventScript_BrigidPay6
	end

SaltgateDocks_EventScript_BrigidPay1::
	giveitem ITEM_RARE_CANDY, 2
	goto SaltgateDocks_EventScript_BrigidLoop

SaltgateDocks_EventScript_BrigidPay2::
	giveitem ITEM_ABILITY_CAPSULE
	goto SaltgateDocks_EventScript_BrigidLoop

SaltgateDocks_EventScript_BrigidPay3::
	giveitem ITEM_PP_UP, 2
	goto SaltgateDocks_EventScript_BrigidLoop

SaltgateDocks_EventScript_BrigidPay4::
	giveitem ITEM_BOTTLE_CAP
	goto SaltgateDocks_EventScript_BrigidLoop

SaltgateDocks_EventScript_BrigidPay5::
	giveitem ITEM_EXP_CHARM
	goto SaltgateDocks_EventScript_BrigidLoop

SaltgateDocks_EventScript_BrigidPay6::
	giveitem ITEM_GOLD_BOTTLE_CAP
	goto SaltgateDocks_EventScript_BrigidFinal

SaltgateDocks_EventScript_BrigidFinal::
	msgbox SaltgateDocks_Text_BrigidFinal, MSGBOX_DEFAULT
	givemon SPECIES_EEVEE, 30, ITEM_SOOTHE_BELL
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, SaltgateDocks_EventScript_BrigidNoRoom
	setvar VAR_0x8004, 14
	special AshenStraySet
	playfanfare MUS_OBTAIN_ITEM
	message SaltgateDocks_Text_BrigidGotPip
	waitmessage
	waitfanfare
	removeobject LOCALID_STRAY_HOME_3
	setflag FLAG_TEMP_1B
	msgbox SaltgateDocks_Text_BrigidPipBye, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidNoRoom::
	msgbox SaltgateDocks_Text_BrigidNoRoom, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidIntro::
	msgbox SaltgateDocks_Text_BrigidIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStraySet
	playfanfare MUS_OBTAIN_ITEM
	msgbox SaltgateDocks_Text_BrigidGotTags, MSGBOX_DEFAULT
	waitfanfare
	msgbox SaltgateDocks_Text_BrigidGo, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidCount::
	goto_if_eq VAR_0x8005, 6, SaltgateDocks_EventScript_BrigidFinal
	special AshenStrayFound
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox SaltgateDocks_Text_BrigidCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, SaltgateDocks_EventScript_BrigidHint0
	goto_if_eq VAR_0x8005, 1, SaltgateDocks_EventScript_BrigidHint1
	goto_if_eq VAR_0x8005, 2, SaltgateDocks_EventScript_BrigidHint2
	goto_if_eq VAR_0x8005, 3, SaltgateDocks_EventScript_BrigidHint3
	goto_if_eq VAR_0x8005, 4, SaltgateDocks_EventScript_BrigidHint4
	goto_if_eq VAR_0x8005, 5, SaltgateDocks_EventScript_BrigidHint5
	release
	end

SaltgateDocks_EventScript_BrigidHint0::
	msgbox SaltgateDocks_Text_BrigidHint0, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidHint1::
	msgbox SaltgateDocks_Text_BrigidHint1, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidHint2::
	msgbox SaltgateDocks_Text_BrigidHint2, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidHint3::
	msgbox SaltgateDocks_Text_BrigidHint3, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidHint4::
	msgbox SaltgateDocks_Text_BrigidHint4, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidHint5::
	msgbox SaltgateDocks_Text_BrigidHint5, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BrigidDone::
	msgbox SaltgateDocks_Text_BrigidDone, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_BrigidIntro:
	.string "BRIGID: The night of the ASHFALL\n"
	.string "the buses came for the people.\l"
	.string "Not the animals. “No room,” they\l"
	.string "said.\p"
	.string "Families tied their POKéMON to\n"
	.string "the fences with notes. Address,\l"
	.string "name, “back soon.”\p"
	.string "Nobody came back soon. Eight\n"
	.string "years I've been taking in whoever\l"
	.string "walks into SALTGATE.\p"
	.string "Six of them are still out there.\n"
	.string "I know their names from the\l"
	.string "posters. My legs won't do the\l"
	.string "roads any more.\p"
	.string "You're heading into the burn zone\n"
	.string "anyway. Take some of my tags.$"

SaltgateDocks_Text_BrigidGotTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got a roll of shelter tags.$"

SaltgateDocks_Text_BrigidGo:
	.string "BRIGID: Clip a tag on, and\n"
	.string "they'll find their way here.\l"
	.string "Animals know the sea smell.\p"
	.string "Come and see me when one turns\n"
	.string "up. I've got things put by to say\l"
	.string "thank you.$"

SaltgateDocks_Text_BrigidThank0:
	.string "BRIGID: BISCUIT! The HALE girl\n"
	.string "drew pictures of him on every\l"
	.string "poster. He walked in this\l"
	.string "morning, bold as brass.$"

SaltgateDocks_Text_BrigidThank1:
	.string "BRIGID: MOTH came in with glass\n"
	.string "in her paws. Indoor cat, the tag\l"
	.string "says. Not any more, love.$"

SaltgateDocks_Text_BrigidThank2:
	.string "BRIGID: DUCKY! Hasn't stopped\n"
	.string "holding his head since he got\l"
	.string "here, but he ate two bowls.$"

SaltgateDocks_Text_BrigidThank3:
	.string "BRIGID: PIP came in. KESTREL...\n"
	.string "OLD CINDERHALL. I checked the\l"
	.string "lists. There's nobody left at\l"
	.string "that address.$"

SaltgateDocks_Text_BrigidThank4:
	.string "BRIGID: VOLT walked in sparking\n"
	.string "and chewed through my kettle\l"
	.string "lead. He's perfect.$"

SaltgateDocks_Text_BrigidThank5:
	.string "BRIGID: DUCHESS. M. THANE, the\n"
	.string "Spire. THE Thane. Well. A cat's a\l"
	.string "cat, whoever fed it.$"

SaltgateDocks_Text_BrigidCount:
	.string "BRIGID: {STR_VAR_1} of the six\n"
	.string "are home in the yard.$"

SaltgateDocks_Text_BrigidHint0:
	.string "BRIGID: Still missing: BISCUIT,\n"
	.string "the LILLIPUP, last seen on the\l"
	.string "WITHERED WALK.$"

SaltgateDocks_Text_BrigidHint1:
	.string "BRIGID: Still missing: MOTH, the\n"
	.string "SKITTY, last seen out in the\l"
	.string "GLASSFIELDS.$"

SaltgateDocks_Text_BrigidHint2:
	.string "BRIGID: Still missing: DUCKY, the\n"
	.string "PSYDUCK, last seen along\l"
	.string "FLOODGATE ROAD.$"

SaltgateDocks_Text_BrigidHint3:
	.string "BRIGID: Still missing: PIP, the\n"
	.string "EEVEE, last seen in HOLLOW WOOD.$"

SaltgateDocks_Text_BrigidHint4:
	.string "BRIGID: Still missing: VOLT, the\n"
	.string "PIKACHU, last seen on PYLON WALK.$"

SaltgateDocks_Text_BrigidHint5:
	.string "BRIGID: Still missing: DUCHESS,\n"
	.string "the MEOWTH, last seen on SPIRE\l"
	.string "ROAD.$"

SaltgateDocks_Text_BrigidFinal:
	.string "BRIGID: That's all six. All of\n"
	.string "them home, or as near home as\l"
	.string "there is.\p"
	.string "PIP won't settle. Sits by the\n"
	.string "gate and waits. There's nobody\l"
	.string "coming for that one.\p"
	.string "But PIP keeps looking at you. I\n"
	.string "think PIP has decided.$"

SaltgateDocks_Text_BrigidGotPip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PIP the EEVEE joined you!$"

SaltgateDocks_Text_BrigidPipBye:
	.string "BRIGID: Look after each other.\n"
	.string "That's all any of us can do now.$"

SaltgateDocks_Text_BrigidNoRoom:
	.string "BRIGID: You haven't got room for\n"
	.string "PIP. Make some, and come back.\l"
	.string "PIP will wait. PIP's good at\l"
	.string "waiting.$"

SaltgateDocks_Text_BrigidDone:
	.string "BRIGID: Five in the yard and one\n"
	.string "on the road with you. Not bad for\l"
	.string "an old woman and a roll of tags.$"

@ <<< strays

@ >>> barter (tools/ashen/gen_strays.py)
SaltgateDocks_EventScript_BarterCull::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 0, SaltgateDocks_EventScript_BarterCullDone
	goto_if_lt VAR_ASHEN_BARTER, 0, SaltgateDocks_EventScript_BarterCullWaiting
	msgbox SaltgateDocks_Text_BarterCullPitch, MSGBOX_DEFAULT
	giveitem ITEM_PEARL
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_BarterCullFull
	setvar VAR_ASHEN_BARTER, 1
	release
	end

SaltgateDocks_EventScript_BarterCullDone::
	msgbox SaltgateDocks_Text_BarterCullDone, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BarterCullWaiting::
	msgbox SaltgateDocks_Text_BarterCullWaiting, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_BarterCullFull::
	setvar VAR_ASHEN_BARTER, 0
	msgbox SaltgateDocks_Text_BarterCullFull, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_BarterCullPitch:
	.string "CULL: One oyster bed survived the\n"
	.string "ash, out past the breakwater.\l"
	.string "One.\p"
	.string "This PEARL came out of it this\n"
	.string "morning. I can't eat a pearl. You\l"
	.string "take it. Somebody up the line\l"
	.string "will want it.$"

SaltgateDocks_Text_BarterCullDone:
	.string "CULL: Still one bed. Still one\n"
	.string "pearl a week. It's enough to keep\l"
	.string "going out.$"

SaltgateDocks_Text_BarterCullWaiting:
	.string "CULL: Trade? I don't need much.\n"
	.string "But what I need, nobody in\l"
	.string "SALTGATE has had since the\l"
	.string "ASHFALL.$"

SaltgateDocks_Text_BarterCullFull:
	.string "CULL: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> band (tools/ashen/gen_strays.py)
SaltgateDocks_OnTransitionBand::
	setvar VAR_0x8004, 0
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
SaltgateDocks_OnTransitionBandEnd::
	return

SaltgateDocks_EventScript_Band0::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_Band0Ask
	msgbox SaltgateDocks_Text_Band0Before, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_Band0Ask::
	msgbox SaltgateDocks_Text_Band0Ask, MSGBOX_DEFAULT
	msgbox SaltgateDocks_Text_Band0Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenBandSet
	playse SE_PIN
	msgbox SaltgateDocks_Text_Band0Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_SALTGATE_DOCKS
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

SaltgateDocks_Text_Band0Before:
	.string "OLA: I had a tuba once. Sold it\n"
	.string "for a month's rent the winter\l"
	.string "after the ASHFALL. Didn't miss\l"
	.string "it. Much.$"

SaltgateDocks_Text_Band0Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell OLA that MAESTRO PIM in\n"
	.string "LANTERNROW is getting the CIVIC\l"
	.string "BAND back together.$"

SaltgateDocks_Text_Band0Join:
	.string "OLA: PIM wants the band back?\n"
	.string "...The pawnshop still has my\l"
	.string "tuba. I check every week. I'll\l"
	.string "get it out.$"

SaltgateDocks_Text_Band0Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}OLA went to dig out the TUBA.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
SaltgateDocks_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_ClockStopped
	msgbox SaltgateDocks_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 0
	special AshenBitSet
	special AshenBufferClockTime
	msgbox SaltgateDocks_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

SaltgateDocks_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox SaltgateDocks_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

SaltgateDocks_EventScript_ClockStopped::
	msgbox SaltgateDocks_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

SaltgateDocks_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the harbour\n"
	.string "clock. Its hands are stopped at\l"
	.string "3:12, rusted where they stand.$"

SaltgateDocks_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

SaltgateDocks_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The harbour\n"
	.string "clock of SALTGATE is going again.\l"
	.string "It reads {STR_VAR_1}.$"

SaltgateDocks_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The harbour clock of SALTGATE\n"
	.string "ticks away. It reads {STR_VAR_1}.$"

@ <<< clocks

@ >>> market (tools/ashen/gen_strays.py)
SaltgateDocks_OnTransitionMarket::
	setflag FLAG_TEMP_11
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	goto_if_lt VAR_ASHEN_STORY, 10, SaltgateDocks_OnTransitionMarketEnd
	clearflag FLAG_TEMP_11
	goto_if_lt VAR_ASHEN_STORY, 23, SaltgateDocks_OnTransitionMarketEnd
	clearflag FLAG_TEMP_12
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_OnTransitionMarketEnd
	clearflag FLAG_TEMP_13
SaltgateDocks_OnTransitionMarketEnd::
	return

SaltgateDocks_EventScript_MarketBryony::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketBryonyBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketBryonySeal
	msgbox SaltgateDocks_Text_MarketBryonyBefore, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketBryonyBurn::
	msgbox SaltgateDocks_Text_MarketBryonyBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketBryonySeal::
	msgbox SaltgateDocks_Text_MarketBryonySeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketBryonyBefore:
	.string "BRYONY: First catch I've sold\n"
	.string "here in eight years. Mackerel.\l"
	.string "Nothing glows. I checked them\l"
	.string "twice with a borrowed counter.$"

SaltgateDocks_Text_MarketBryonyBurn:
	.string "BRYONY: The Covenant buys my fish\n"
	.string "now and burns the bones at the\l"
	.string "hearth. Odd, but they pay in\l"
	.string "coin.$"

SaltgateDocks_Text_MarketBryonySeal:
	.string "BRYONY: The harbour master says\n"
	.string "the bay's clean down to the\l"
	.string "seabed. My nets came up full this\l"
	.string "morning!$"

SaltgateDocks_EventScript_MarketOtto::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketOttoBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketOttoSeal
	msgbox SaltgateDocks_Text_MarketOttoBefore, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketOttoBurn::
	msgbox SaltgateDocks_Text_MarketOttoBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketOttoSeal::
	msgbox SaltgateDocks_Text_MarketOttoSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketOttoBefore:
	.string "OTTO: Oranges off the morning\n"
	.string "ferry! Don't ask what they cost\l"
	.string "me. Ask how good they smell.$"

SaltgateDocks_Text_MarketOttoBurn:
	.string "OTTO: Fruit still comes in on the\n"
	.string "ferry. People say it tastes of\l"
	.string "smoke now. Maybe it's the air.$"

SaltgateDocks_Text_MarketOttoSeal:
	.string "OTTO: I've planted an orange tree\n"
	.string "in Gardenshade. FERN says the\l"
	.string "soil will take it. Ten years and\l"
	.string "it's Saltgate fruit.$"

SaltgateDocks_EventScript_MarketWen::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketWenBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketWenSeal
	msgbox SaltgateDocks_Text_MarketWenBefore, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketWenBurn::
	msgbox SaltgateDocks_Text_MarketWenBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketWenSeal::
	msgbox SaltgateDocks_Text_MarketWenSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketWenBefore:
	.string "WEN: Pots from the Kiln's clay.\n"
	.string "BRAM fires them for me in the\l"
	.string "gym's furnace when no one's\l"
	.string "battling.$"

SaltgateDocks_Text_MarketWenBurn:
	.string "WEN: I make urns now, mostly. For\n"
	.string "the hearth up north. It's honest\l"
	.string "work.$"

SaltgateDocks_Text_MarketWenSeal:
	.string "WEN: Planters! Everyone wants\n"
	.string "planters. The whole city wants\l"
	.string "something green on the\l"
	.string "windowsill.$"

SaltgateDocks_EventScript_MarketSalim::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketSalimBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketSalimSeal
	msgbox SaltgateDocks_Text_MarketSalimBefore, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketSalimBurn::
	msgbox SaltgateDocks_Text_MarketSalimBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketSalimSeal::
	msgbox SaltgateDocks_Text_MarketSalimSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketSalimBefore:
	.string "SALIM: Rugs from the Brineworks\n"
	.string "looms. The twins' grandmother\l"
	.string "still weaves. Feel that. Not a\l"
	.string "single scorch mark.$"

SaltgateDocks_Text_MarketSalimBurn:
	.string "SALIM: Ash-grey wool is the\n"
	.string "fashion now. I dye nothing. I\l"
	.string "simply leave it out overnight.$"

SaltgateDocks_Text_MarketSalimSeal:
	.string "SALIM: I'm weaving a rug of the\n"
	.string "old city map. Every street, every\l"
	.string "name. For the Lantern Press.$"

SaltgateDocks_EventScript_MarketShopper1::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketShopper1Burn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketShopper1Seal
	msgbox SaltgateDocks_Text_MarketShopper1Before, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper1Burn::
	msgbox SaltgateDocks_Text_MarketShopper1Burn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper1Seal::
	msgbox SaltgateDocks_Text_MarketShopper1Seal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketShopper1Before:
	.string "SHOPPER: I came down from\n"
	.string "Rustline just to walk round a\l"
	.string "market again. I didn't even bring\l"
	.string "money.$"

SaltgateDocks_Text_MarketShopper1Burn:
	.string "SHOPPER: The square's busy on\n"
	.string "hearth days. People come to talk\l"
	.string "more than to buy.$"

SaltgateDocks_Text_MarketShopper1Seal:
	.string "SHOPPER: I bought a planter, a\n"
	.string "rug AND a fish. I've no idea how\l"
	.string "I'll carry them home.$"

SaltgateDocks_EventScript_MarketLiesl::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketLieslBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketLieslSeal
	msgbox SaltgateDocks_Text_MarketLieslSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketLieslBurn::
	msgbox SaltgateDocks_Text_MarketLieslBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketLieslSeal::
	msgbox SaltgateDocks_Text_MarketLieslSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketLieslBurn:
	.string "LIESL: Ash lilies! They only grow\n"
	.string "where something burned. Mum says\l"
	.string "that makes them lucky.$"

SaltgateDocks_Text_MarketLieslSeal:
	.string "LIESL: Flowers from Gardenshade!\n"
	.string "Real ones! FERN let me pick them\l"
	.string "myself.$"

SaltgateDocks_EventScript_MarketGram::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketGramBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketGramSeal
	msgbox SaltgateDocks_Text_MarketGramSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketGramBurn::
	msgbox SaltgateDocks_Text_MarketGramBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketGramSeal::
	msgbox SaltgateDocks_Text_MarketGramSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketGramBurn:
	.string "GRAM: Hammers and chisels. The\n"
	.string "Covenant builds with stone now.\l"
	.string "Good customers. Strange songs.$"

SaltgateDocks_Text_MarketGramSeal:
	.string "GRAM: Hammers and chisels. Half\n"
	.string "the Spire district is being\l"
	.string "rebuilt by hand. I can't make\l"
	.string "them fast enough.$"

SaltgateDocks_EventScript_MarketShopper2::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketShopper2Burn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketShopper2Seal
	msgbox SaltgateDocks_Text_MarketShopper2Seal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper2Burn::
	msgbox SaltgateDocks_Text_MarketShopper2Burn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper2Seal::
	msgbox SaltgateDocks_Text_MarketShopper2Seal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketShopper2Burn:
	.string "SHOPPER: Eight years nobody came\n"
	.string "here. Now look at it. Fire or no\l"
	.string "fire.$"

SaltgateDocks_Text_MarketShopper2Seal:
	.string "SHOPPER: Eight years nobody came\n"
	.string "here. Now look at it.$"

SaltgateDocks_EventScript_MarketShopper3::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_MarketShopper3Burn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_MarketShopper3Seal
	msgbox SaltgateDocks_Text_MarketShopper3Seal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper3Burn::
	msgbox SaltgateDocks_Text_MarketShopper3Burn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_MarketShopper3Seal::
	msgbox SaltgateDocks_Text_MarketShopper3Seal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_MarketShopper3Burn:
	.string "BOY: Mum said I could have one\n"
	.string "thing. I want ALL the things.$"

SaltgateDocks_Text_MarketShopper3Seal:
	.string "BOY: Mum said I could have one\n"
	.string "thing. I want ALL the things.$"

@ <<< market

@ >>> hallsign (tools/ashen/gen_strays.py)
SaltgateDocks_EventScript_HallSign_SaltgateDocks_Hall::
	msgbox SaltgateDocks_Text_HallSign_SaltgateDocks_Hall, MSGBOX_SIGN
	end

SaltgateDocks_Text_HallSign_SaltgateDocks_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DOCKERS' HALL - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Dock hands, the KENNEL KEEPER's\n"
	.string "friends and a black-market trader\l"
	.string "keep the stove going.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
SaltgateDocks_OnTransitionAshfall::
	setflag FLAG_TEMP_14
	special AshenAshfallDay
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_OnTransitionAshfallEnd
	clearflag FLAG_TEMP_14
SaltgateDocks_OnTransitionAshfallEnd::
	return

SaltgateDocks_EventScript_AshfallWarden::
	lock
	faceplayer
	special AshenAshfallGiftDue
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_AshfallWardenGiven
	msgbox SaltgateDocks_Text_AshfallWarden, MSGBOX_DEFAULT
	giveitem ITEM_SACRED_ASH
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_AshfallWardenFull
	special AshenAshfallGiftMark
	msgbox SaltgateDocks_Text_AshfallWardenAfter, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_AshfallWardenGiven::
	msgbox SaltgateDocks_Text_AshfallWardenGiven, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_AshfallWardenFull::
	msgbox SaltgateDocks_Text_AshfallWardenFull, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_Text_AshfallWarden:
	.string "CANDLE-WARDEN MARTA: You came\n"
	.string "down to the fountain. Good.\l"
	.string "Nobody should keep this night\l"
	.string "alone.\p"
	.string "I light the candles every year:\n"
	.string "here, at the OLD QUARTER, by the\l"
	.string "crater in LANTERNROW, and up in\l"
	.string "OLD CINDERHALL once they let us\l"
	.string "back in.\p"
	.string "Four hundred and twelve names. I\n"
	.string "knew nine of them. Take this, for\l"
	.string "the POKeMON who walked out of the\l"
	.string "ash with us.$"

SaltgateDocks_Text_AshfallWardenAfter:
	.string "MARTA: SACRED ASH. They say it\n"
	.string "came from a bird that flies over\l"
	.string "burned places and brings them\l"
	.string "back.\p"
	.string "Come again next year, if you're\n"
	.string "passing. I'll be here.$"

SaltgateDocks_Text_AshfallWardenGiven:
	.string "MARTA: The candles burn till\n"
	.string "morning. Go and see the others,\l"
	.string "if you can. Stand a minute at\l"
	.string "each.$"

SaltgateDocks_Text_AshfallWardenFull:
	.string "MARTA: Your bag's too full to\n"
	.string "carry it. Make a little room and\l"
	.string "come back tonight.$"

SaltgateDocks_EventScript_DockworkerAshfall::
	msgbox SaltgateDocks_Text_DockworkerAshfall, MSGBOX_NPC
	end

SaltgateDocks_Text_DockworkerAshfall:
	.string "DOCKWORKER: Every ship in the\n"
	.string "harbour sounds its horn at 03:12\l"
	.string "tonight. One long blast. You can\l"
	.string "hear it all the way up the rail\l"
	.string "bridge.$"

@ <<< ashfall

@ >>> newcomers (tools/ashen/gen_newcomers.py)
SaltgateDocks_EventScript_Hawser::
	lock
	faceplayer
	setvar VAR_0x8008, 0            @ kinds caught
	setvar VAR_0x800A, 255          @ the first kind not caught whose home the story has opened
	getcaughtmon SPECIES_BOLLERMIT
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown0_0      @ or a form it grows into
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown0_1      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss0
	getcaughtmon SPECIES_SHUTTABBY
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown1_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss1
	getcaughtmon SPECIES_VOLEMBER
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown2_0      @ or a form it grows into
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown2_1      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss2
	getcaughtmon SPECIES_RIVETPUP
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown3_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss3
	getcaughtmon SPECIES_STRAWISP
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown4_0      @ or a form it grows into
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown4_1      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss4
	getcaughtmon SPECIES_TOPIARCHIN
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown5_0      @ or a form it grows into
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown5_1      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss5
	getcaughtmon SPECIES_VITRELK
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown6_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss6
	getcaughtmon SPECIES_SLAGAPACE
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown7_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss7
	getcaughtmon SPECIES_STOKROAK
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown8_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss8
	getcaughtmon SPECIES_PAPYRE
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown9_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss9
	getcaughtmon SPECIES_TREADILLO
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown10_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss10
	getcaughtmon SPECIES_BEACONCH
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown11_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss11
	getcaughtmon SPECIES_FUSELING
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown12_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss12
	getcaughtmon SPECIES_MOURNAVEN
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown13_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss13
	getcaughtmon SPECIES_EMBADGER
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown14_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss14
	getcaughtmon SPECIES_JARVA
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown15_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss15
	getcaughtmon SPECIES_GASKEEL
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown16_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss16
	getcaughtmon SPECIES_NOCTALLY
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserGrown17_0      @ or a form it grows into
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss17
	getcaughtmon SPECIES_NETTLEBUOY
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss18
	getcaughtmon SPECIES_WEIRGEON
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss19
	getcaughtmon SPECIES_NEWTRON
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss20
	getcaughtmon SPECIES_KLAXOWL
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss21
	getcaughtmon SPECIES_HEARTHULK
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss22
	getcaughtmon SPECIES_REDACRANE
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss23
	getcaughtmon SPECIES_SONANGLER
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss24
	getcaughtmon SPECIES_BLOSSALOPE
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss25
	getcaughtmon SPECIES_LOAMOLE
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss26
	getcaughtmon SPECIES_SAPLYNX
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss27
	getcaughtmon SPECIES_NECTRILL
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss28
	getcaughtmon SPECIES_BEVELDAM
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss29
	getcaughtmon SPECIES_MANAGROVE
	call_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCaught
	call_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserMiss30
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserIntro
	goto_if_eq VAR_0x8008, 31, SaltgateDocks_EventScript_HawserAll
	goto_if_eq VAR_0x8008, 0, SaltgateDocks_EventScript_HawserNoneCaught
	buffernumberstring STR_VAR_1, VAR_0x8008
	msgbox SaltgateDocks_Text_HawserCount, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserRumour

SaltgateDocks_EventScript_HawserIntro::
	msgbox SaltgateDocks_Text_HawserIntro, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 2
	special AshenBitSet
	goto_if_eq VAR_0x8008, 0, SaltgateDocks_EventScript_HawserRumour
	buffernumberstring STR_VAR_1, VAR_0x8008
	msgbox SaltgateDocks_Text_HawserAlready, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8008, 31, SaltgateDocks_EventScript_HawserAll
	goto SaltgateDocks_EventScript_HawserRumour

SaltgateDocks_EventScript_HawserNoneCaught::
	msgbox SaltgateDocks_Text_HawserNoneCaught, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserRumour

SaltgateDocks_EventScript_HawserRumour::
	goto_if_eq VAR_0x800A, 0, SaltgateDocks_EventScript_HawserRumour0
	goto_if_eq VAR_0x800A, 1, SaltgateDocks_EventScript_HawserRumour1
	goto_if_eq VAR_0x800A, 2, SaltgateDocks_EventScript_HawserRumour2
	goto_if_eq VAR_0x800A, 3, SaltgateDocks_EventScript_HawserRumour3
	goto_if_eq VAR_0x800A, 4, SaltgateDocks_EventScript_HawserRumour4
	goto_if_eq VAR_0x800A, 5, SaltgateDocks_EventScript_HawserRumour5
	goto_if_eq VAR_0x800A, 6, SaltgateDocks_EventScript_HawserRumour6
	goto_if_eq VAR_0x800A, 7, SaltgateDocks_EventScript_HawserRumour7
	goto_if_eq VAR_0x800A, 8, SaltgateDocks_EventScript_HawserRumour8
	goto_if_eq VAR_0x800A, 9, SaltgateDocks_EventScript_HawserRumour9
	goto_if_eq VAR_0x800A, 10, SaltgateDocks_EventScript_HawserRumour10
	goto_if_eq VAR_0x800A, 11, SaltgateDocks_EventScript_HawserRumour11
	goto_if_eq VAR_0x800A, 12, SaltgateDocks_EventScript_HawserRumour12
	goto_if_eq VAR_0x800A, 13, SaltgateDocks_EventScript_HawserRumour13
	goto_if_eq VAR_0x800A, 14, SaltgateDocks_EventScript_HawserRumour14
	goto_if_eq VAR_0x800A, 15, SaltgateDocks_EventScript_HawserRumour15
	goto_if_eq VAR_0x800A, 16, SaltgateDocks_EventScript_HawserRumour16
	goto_if_eq VAR_0x800A, 17, SaltgateDocks_EventScript_HawserRumour17
	goto_if_eq VAR_0x800A, 18, SaltgateDocks_EventScript_HawserRumour18
	goto_if_eq VAR_0x800A, 19, SaltgateDocks_EventScript_HawserRumour19
	goto_if_eq VAR_0x800A, 20, SaltgateDocks_EventScript_HawserRumour20
	goto_if_eq VAR_0x800A, 21, SaltgateDocks_EventScript_HawserRumour21
	goto_if_eq VAR_0x800A, 22, SaltgateDocks_EventScript_HawserRumour22
	goto_if_eq VAR_0x800A, 23, SaltgateDocks_EventScript_HawserRumour23
	goto_if_eq VAR_0x800A, 24, SaltgateDocks_EventScript_HawserRumour24
	goto_if_eq VAR_0x800A, 25, SaltgateDocks_EventScript_HawserRumour25
	goto_if_eq VAR_0x800A, 26, SaltgateDocks_EventScript_HawserRumour26
	goto_if_eq VAR_0x800A, 27, SaltgateDocks_EventScript_HawserRumour27
	goto_if_eq VAR_0x800A, 28, SaltgateDocks_EventScript_HawserRumour28
	goto_if_eq VAR_0x800A, 29, SaltgateDocks_EventScript_HawserRumour29
	goto_if_eq VAR_0x800A, 30, SaltgateDocks_EventScript_HawserRumour30
	msgbox SaltgateDocks_Text_HawserNoneYet, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour0::
	msgbox SaltgateDocks_Text_HawserRumour0, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour1::
	msgbox SaltgateDocks_Text_HawserRumour1, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour2::
	msgbox SaltgateDocks_Text_HawserRumour2, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour3::
	msgbox SaltgateDocks_Text_HawserRumour3, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour4::
	msgbox SaltgateDocks_Text_HawserRumour4, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour5::
	msgbox SaltgateDocks_Text_HawserRumour5, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour6::
	msgbox SaltgateDocks_Text_HawserRumour6, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour7::
	msgbox SaltgateDocks_Text_HawserRumour7, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour8::
	msgbox SaltgateDocks_Text_HawserRumour8, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour9::
	msgbox SaltgateDocks_Text_HawserRumour9, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour10::
	msgbox SaltgateDocks_Text_HawserRumour10, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour11::
	msgbox SaltgateDocks_Text_HawserRumour11, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour12::
	msgbox SaltgateDocks_Text_HawserRumour12, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour13::
	msgbox SaltgateDocks_Text_HawserRumour13, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour14::
	msgbox SaltgateDocks_Text_HawserRumour14, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour15::
	msgbox SaltgateDocks_Text_HawserRumour15, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour16::
	msgbox SaltgateDocks_Text_HawserRumour16, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour17::
	msgbox SaltgateDocks_Text_HawserRumour17, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour18::
	msgbox SaltgateDocks_Text_HawserRumour18, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour19::
	msgbox SaltgateDocks_Text_HawserRumour19, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour20::
	msgbox SaltgateDocks_Text_HawserRumour20, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour21::
	msgbox SaltgateDocks_Text_HawserRumour21, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour22::
	msgbox SaltgateDocks_Text_HawserRumour22, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour23::
	msgbox SaltgateDocks_Text_HawserRumour23, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour24::
	msgbox SaltgateDocks_Text_HawserRumour24, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour25::
	msgbox SaltgateDocks_Text_HawserRumour25, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour26::
	msgbox SaltgateDocks_Text_HawserRumour26, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour27::
	msgbox SaltgateDocks_Text_HawserRumour27, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour28::
	msgbox SaltgateDocks_Text_HawserRumour28, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour29::
	msgbox SaltgateDocks_Text_HawserRumour29, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserRumour30::
	msgbox SaltgateDocks_Text_HawserRumour30, MSGBOX_DEFAULT
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserAll::
	msgbox SaltgateDocks_Text_HawserAll, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, SaltgateDocks_EventScript_HawserCoda
	msgbox SaltgateDocks_Text_HawserThanks, MSGBOX_DEFAULT
	giveitem ITEM_OVAL_CHARM
	goto_if_eq VAR_RESULT, FALSE, SaltgateDocks_EventScript_HawserBagFull
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 3
	special AshenBitSet
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserBagFull::
	call Common_EventScript_ShowBagIsFull
	goto SaltgateDocks_EventScript_HawserCoda

SaltgateDocks_EventScript_HawserCoda::
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_EventScript_HawserBurn
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_EventScript_HawserSeal
	release
	end

SaltgateDocks_EventScript_HawserBurn::
	msgbox SaltgateDocks_Text_HawserBurn, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_HawserSeal::
	msgbox SaltgateDocks_Text_HawserSeal, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_HawserCaught::
	addvar VAR_0x8008, 1
	return

SaltgateDocks_EventScript_HawserMiss0::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 0
	return

SaltgateDocks_EventScript_HawserMiss1::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 1
	return

SaltgateDocks_EventScript_HawserMiss2::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 4, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 2
	return

SaltgateDocks_EventScript_HawserMiss3::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 4, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 3
	return

SaltgateDocks_EventScript_HawserMiss4::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 7, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 4
	return

SaltgateDocks_EventScript_HawserMiss5::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 7, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 5
	return

SaltgateDocks_EventScript_HawserMiss6::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 11, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 6
	return

SaltgateDocks_EventScript_HawserMiss7::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 11, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 7
	return

SaltgateDocks_EventScript_HawserMiss8::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 13, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 8
	return

SaltgateDocks_EventScript_HawserMiss9::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 15, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 9
	return

SaltgateDocks_EventScript_HawserMiss10::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 15, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 10
	return

SaltgateDocks_EventScript_HawserMiss11::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 20, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 11
	return

SaltgateDocks_EventScript_HawserMiss12::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 20, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 12
	return

SaltgateDocks_EventScript_HawserMiss13::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 23, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 13
	return

SaltgateDocks_EventScript_HawserMiss14::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 23, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 14
	return

SaltgateDocks_EventScript_HawserMiss15::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 23, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 15
	return

SaltgateDocks_EventScript_HawserMiss16::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 23, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 16
	return

SaltgateDocks_EventScript_HawserMiss17::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 24, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 17
	return

SaltgateDocks_EventScript_HawserMiss18::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 31, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 18
	return

SaltgateDocks_EventScript_HawserMiss19::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 31, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 19
	return

SaltgateDocks_EventScript_HawserMiss20::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 20
	return

SaltgateDocks_EventScript_HawserMiss21::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 21
	return

SaltgateDocks_EventScript_HawserMiss22::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 22
	return

SaltgateDocks_EventScript_HawserMiss23::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 23
	return

SaltgateDocks_EventScript_HawserMiss24::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 24
	return

SaltgateDocks_EventScript_HawserMiss25::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 25
	return

SaltgateDocks_EventScript_HawserMiss26::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 26
	return

SaltgateDocks_EventScript_HawserMiss27::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 27
	return

SaltgateDocks_EventScript_HawserMiss28::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 28
	return

SaltgateDocks_EventScript_HawserMiss29::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 29
	return

SaltgateDocks_EventScript_HawserMiss30::
	goto_if_ne VAR_0x800A, 255, SaltgateDocks_EventScript_HawserReturn
	goto_if_lt VAR_ASHEN_STORY, 39, SaltgateDocks_EventScript_HawserReturn
	setvar VAR_0x800A, 30
	return

SaltgateDocks_EventScript_HawserReturn::
	return

SaltgateDocks_EventScript_HawserGrown0_0::
	getcaughtmon SPECIES_CAPSTANCER
	return

SaltgateDocks_EventScript_HawserGrown0_1::
	getcaughtmon SPECIES_DERRICLAW
	return

SaltgateDocks_EventScript_HawserGrown1_0::
	getcaughtmon SPECIES_PURRVEIL
	return

SaltgateDocks_EventScript_HawserGrown2_0::
	getcaughtmon SPECIES_MARMOLDER
	return

SaltgateDocks_EventScript_HawserGrown2_1::
	getcaughtmon SPECIES_KILNCHUCK
	return

SaltgateDocks_EventScript_HawserGrown3_0::
	getcaughtmon SPECIES_FERROCUR
	return

SaltgateDocks_EventScript_HawserGrown4_0::
	getcaughtmon SPECIES_STUBBLAZE
	return

SaltgateDocks_EventScript_HawserGrown4_1::
	getcaughtmon SPECIES_WICKERVIX
	return

SaltgateDocks_EventScript_HawserGrown5_0::
	getcaughtmon SPECIES_MAZEQUILL
	return

SaltgateDocks_EventScript_HawserGrown5_1::
	getcaughtmon SPECIES_LABYRINTHORN
	return

SaltgateDocks_EventScript_HawserGrown6_0::
	getcaughtmon SPECIES_VITRIARCH
	return

SaltgateDocks_EventScript_HawserGrown7_0::
	getcaughtmon SPECIES_FURNAPACE
	return

SaltgateDocks_EventScript_HawserGrown8_0::
	getcaughtmon SPECIES_SMELTOAD
	return

SaltgateDocks_EventScript_HawserGrown9_0::
	getcaughtmon SPECIES_PYRIGAMI
	return

SaltgateDocks_EventScript_HawserGrown10_0::
	getcaughtmon SPECIES_TREADNOUGHT
	return

SaltgateDocks_EventScript_HawserGrown11_0::
	getcaughtmon SPECIES_PHAROPOD
	return

SaltgateDocks_EventScript_HawserGrown12_0::
	getcaughtmon SPECIES_OHMERON
	return

SaltgateDocks_EventScript_HawserGrown13_0::
	getcaughtmon SPECIES_LAMENTALON
	return

SaltgateDocks_EventScript_HawserGrown14_0::
	getcaughtmon SPECIES_CHARBROCK
	return

SaltgateDocks_EventScript_HawserGrown15_0::
	getcaughtmon SPECIES_SCARABLOOM
	return

SaltgateDocks_EventScript_HawserGrown16_0::
	getcaughtmon SPECIES_MORAYDUCT
	return

SaltgateDocks_EventScript_HawserGrown17_0::
	getcaughtmon SPECIES_CHALKULA
	return

SaltgateDocks_Text_HawserIntro:
	.string "Forty years I've made boats fast\n"
	.string "to this bollard. Now I count them\l"
	.string "every morning.\p"
	.string "Two walked off into that grass\n"
	.string "last spring. Crabs had moved in.\l"
	.string "Rope and all.\p"
	.string "Nobody saw the like before the\n"
	.string "ASHFALL. Now there's a new kind\l"
	.string "for every ruin, they say.\p"
	.string "HAWSER's the name. The new ones\n"
	.string "go in my mooring book. Catch one\l"
	.string "and your name goes in beside it.$"

SaltgateDocks_Text_HawserAlready:
	.string "HAWSER: Hold on. {STR_VAR_1} of them\n"
	.string "caught already? Then your name\l"
	.string "goes in the book today.$"

SaltgateDocks_Text_HawserNoneCaught:
	.string "HAWSER: None of the new ones\n"
	.string "caught yet? They're scarce. One\l"
	.string "in a dozen, if that.$"

SaltgateDocks_Text_HawserCount:
	.string "HAWSER: {STR_VAR_1} of the new kinds\n"
	.string "caught, and your name beside each\l"
	.string "in my book.$"

SaltgateDocks_Text_HawserNoneYet:
	.string "HAWSER: That's every one the\n"
	.string "boats have brought word of.\p"
	.string "Go further up the line and come\n"
	.string "back. There's always another.$"

SaltgateDocks_Text_HawserAll:
	.string "HAWSER: That's the lot. Every new\n"
	.string "kind in my book, and your name\l"
	.string "beside each.\p"
	.string "Forty years I logged boats. Never\n"
	.string "thought the best page would be\l"
	.string "about crabs.$"

SaltgateDocks_Text_HawserThanks:
	.string "HAWSER: A full book wants paying\n"
	.string "for. Here. OLD GIDEON at the\l"
	.string "farmhouse nursery carved it the\l"
	.string "day his first egg hatched after\l"
	.string "the ASHFALL.\p"
	.string "Keep it about you and his pens\n"
	.string "fill faster. There ought to be\l"
	.string "more of the new ones, not fewer.$"

SaltgateDocks_Text_HawserBurn:
	.string "HAWSER: They burned the CORE and\n"
	.string "the new ones never flinched. Born\l"
	.string "out of worse, I suppose.$"

SaltgateDocks_Text_HawserSeal:
	.string "HAWSER: The CORE's sealed and\n"
	.string "folk are coming home. The new\l"
	.string "ones aren't leaving, mind.\p"
	.string "Good. They were here when nobody\n"
	.string "else was.$"

SaltgateDocks_Text_HawserRumour0:
	.string "HAWSER: Start right here. The\n"
	.string "bollard crabs keep to that long\l"
	.string "grass by the quay.\p"
	.string "They'll come at you, slow and\n"
	.string "cross. Mind the claw.$"

SaltgateDocks_Text_HawserRumour1:
	.string "HAWSER: A kitten's taken up with\n"
	.string "the quay as well. Its eyes click\l"
	.string "like a camera when it stares.\p"
	.string "Grows into one of them HALCYON\n"
	.string "lens cats, I'm told. For now it\l"
	.string "only potters about.$"

SaltgateDocks_Text_HawserRumour2:
	.string "HAWSER: North of the gate, a vole\n"
	.string "black with soot nests under the\l"
	.string "OLD RAIL BRIDGE.\p"
	.string "Keeps a coal alive on its tail.\n"
	.string "Comes right up to anything warm.$"

SaltgateDocks_Text_HawserRumour3:
	.string "HAWSER: The OLD RAIL BRIDGE has a\n"
	.string "pup that chews the rivets off the\l"
	.string "rails. Scarcer than the vole.\p"
	.string "Iron plates growing on its back.\n"
	.string "Walk the line and it trots right\l"
	.string "up to you.$"

SaltgateDocks_Text_HawserRumour4:
	.string "HAWSER: A WITHERED WALK farmer\n"
	.string "swore to me the last straw of his\l"
	.string "harvest got up and walked off.\p"
	.string "A fox of chaff, tail still\n"
	.string "smouldering. It watches you from\l"
	.string "the stubble.$"

SaltgateDocks_Text_HawserRumour5:
	.string "HAWSER: WITHERED WALK hides a\n"
	.string "scarcer one. A hedgehog under a\l"
	.string "square of burnt hedge.\p"
	.string "Green shoots on top already. It\n"
	.string "trundles off the moment you come\l"
	.string "close.$"

SaltgateDocks_Text_HawserRumour6:
	.string "HAWSER: The GLASSFIELDS ring in\n"
	.string "an ash storm. Stags, they say,\l"
	.string "with antlers of glass.\p"
	.string "They bolt if you come close.\n"
	.string "Tread soft.$"

SaltgateDocks_Text_HawserRumour7:
	.string "HAWSER: The GLASSFIELDS hide a\n"
	.string "scarcer thing too. A tortoise\l"
	.string "under a crust of KILN slag.\p"
	.string "The cracks in its shell still\n"
	.string "glow. It plods on, whoever is\l"
	.string "about. Hands off the shell.$"

SaltgateDocks_Text_HawserRumour8:
	.string "HAWSER: The KILN's furnace crews\n"
	.string "kept a toad by every hearth.\l"
	.string "Belly like a bellows.\p"
	.string "Some still sit in the FURNACE\n"
	.string "TUNNELS, minding the fires. They\l"
	.string "won't even look at you.$"

SaltgateDocks_Text_HawserRumour9:
	.string "HAWSER: On the OLD HIGHWAY\n"
	.string "there's a moth with wings like\l"
	.string "newsprint and a belly that glows.\p"
	.string "It drifts toward any light.\n"
	.string "LANTERNROW's night shift reads by\l"
	.string "its glow.$"

SaltgateDocks_Text_HawserRumour10:
	.string "HAWSER: A truck shed a tyre on\n"
	.string "the OLD HIGHWAY once. It grew\l"
	.string "ears. Scarcer than the moth.\p"
	.string "It rolls off the moment you come\n"
	.string "near. Watch for its tail lamp.$"

SaltgateDocks_Text_HawserRumour11:
	.string "HAWSER: Bargemen on the FLOODGATE\n"
	.string "canal steer by a snail. Lamp in\l"
	.string "its shell, turning all night.\p"
	.string "Look along the banks of FLOODGATE\n"
	.string "ROAD. It goes its own slow way.$"

SaltgateDocks_Text_HawserRumour12:
	.string "HAWSER: FLOODGATE ROAD has a\n"
	.string "scarcer one. Little grey chicks\l"
	.string "in broken insulator caps.\p"
	.string "They perch on the dead lines\n"
	.string "waiting for the power. Hop off,\l"
	.string "crackling, if you come near.$"

SaltgateDocks_Text_HawserRumour13:
	.string "HAWSER: Down HOLLOW ROAD a crow\n"
	.string "sits on the chalked lists of the\l"
	.string "dead and won't be moved.\p"
	.string "An ember in its chest. It'll\n"
	.string "watch you the whole way past.$"

SaltgateDocks_Text_HawserRumour14:
	.string "HAWSER: In HOLLOW WOOD a badger\n"
	.string "wears a burnt log and waters the\l"
	.string "sprout on top every morning.\p"
	.string "Step too near that sprout and it\n"
	.string "comes for you. Slowly, mind.$"

SaltgateDocks_Text_HawserRumour15:
	.string "HAWSER: HOLLOW WOOD's got a grub\n"
	.string "carrying a shard of broken jar.\l"
	.string "One seedling under the glass.\p"
	.string "Scarcer than the badger. It only\n"
	.string "inches along the leaf litter.$"

SaltgateDocks_Text_HawserRumour16:
	.string "HAWSER: With a raft you'd find an\n"
	.string "eel in the old pipes under the\l"
	.string "FLOODGATE canal.\p"
	.string "Red gasket round its neck. Paddle\n"
	.string "past and it comes out for a look.$"

SaltgateDocks_Text_HawserRumour17:
	.string "HAWSER: In the CATACOMBS under\n"
	.string "the OLD QUARTER a bat counts the\l"
	.string "dead in chalk. One stroke each.\p"
	.string "It flits off the moment it's\n"
	.string "seen. Bring a light.$"

SaltgateDocks_Text_HawserRumour18:
	.string "HAWSER: Out in HALCYON BAY a\n"
	.string "glass float slipped its net and\l"
	.string "took to swimming. Jelly now.\p"
	.string "Crews call it luck. It only\n"
	.string "drifts. Take a raft out past the\l"
	.string "SPIRE.$"

SaltgateDocks_Text_HawserRumour19:
	.string "HAWSER: East of HALCYON BAY the\n"
	.string "SPILLWAY comes down. An old fish\l"
	.string "climbs it, plated grey as roof\l"
	.string "lead.\p"
	.string "Older than the CORE, the pilots\n"
	.string "say. It pays a raft no mind at\l"
	.string "all.$"

SaltgateDocks_Text_HawserRumour20:
	.string "HAWSER: Word from GARDENSHADE.\n"
	.string "Pale newts sit in the CORE's old\l"
	.string "coolant, out in MIREWOOD.\p"
	.string "The water round them never warms.\n"
	.string "Sad-eyed things. They only watch.$"

SaltgateDocks_Text_HawserRumour21:
	.string "HAWSER: An owl up in NORTH REACH\n"
	.string "has sirens for ears. Sounds them\l"
	.string "before trouble, never after.\p"
	.string "It keeps you in sight the whole\n"
	.string "time. Let it. It's only on watch.$"

SaltgateDocks_Text_HawserRumour22:
	.string "HAWSER: The CORE had wardens.\n"
	.string "Stone, a furnace ring in the\l"
	.string "chest. One walks the UNDERTOW.\p"
	.string "Nobody relieved it, see. It'll\n"
	.string "march you off its post. Slowly.$"

SaltgateDocks_Text_HawserRumour23:
	.string "HAWSER: In the RELAY under the\n"
	.string "SPIRE, HALCYON's shredded files\l"
	.string "fold themselves into cranes.\p"
	.string "Red stamp on the wing. Gone the\n"
	.string "moment they see you. Go soft.$"

SaltgateDocks_Text_HawserRumour24:
	.string "HAWSER: Deep under HALCYON BAY\n"
	.string "something pings. A fish in a\l"
	.string "recorder case, lamp on a stalk.\p"
	.string "It comes for any light. You'll\n"
	.string "want the REBREATHER to meet it.$"

SaltgateDocks_Text_HawserRumour25:
	.string "HAWSER: GRANNY FAY's\n"
	.string "granddaughter keeps a PRESERVE\l"
	.string "behind the farmhouse now. Fee at\l"
	.string "the gate.\p"
	.string "In its meadow a hare wears\n"
	.string "antlers in flower. Thumps once\l"
	.string "and it's gone. Come at it\l"
	.string "sideways.$"

SaltgateDocks_Text_HawserRumour26:
	.string "HAWSER: The same meadow has a\n"
	.string "mole that tills as it digs.\l"
	.string "Sprout on its head like a flag.\p"
	.string "Scarcer than the hare. It never\n"
	.string "looks up from the dirt.$"

SaltgateDocks_Text_HawserRumour27:
	.string "HAWSER: Up in the PRESERVE's\n"
	.string "wildwood a lynx stands so still\l"
	.string "you'd take it for bark.\p"
	.string "Moss for a ruff. Move and it\n"
	.string "comes after you. Slowly, at\l"
	.string "first.$"

SaltgateDocks_Text_HawserRumour28:
	.string "HAWSER: Same wood, scarcer: a\n"
	.string "bird no bigger than a thumb,\l"
	.string "petals on its head.\p"
	.string "Faster than you can follow. It\n"
	.string "flits off from anything bigger\l"
	.string "than a flower.$"

SaltgateDocks_Text_HawserRumour29:
	.string "HAWSER: The PRESERVE's pond is\n"
	.string "held back by a dam. A beaver\l"
	.string "built it, they say, in a week.\p"
	.string "Bark strapped round its fists\n"
	.string "like a boxer. It walks right up\l"
	.string "to see what you're about.$"

SaltgateDocks_Text_HawserRumour30:
	.string "HAWSER: Take a raft on that pond\n"
	.string "and you'll meet a sea-cow with a\l"
	.string "grove on its back.\p"
	.string "Birds nest in the branches. It\n"
	.string "drifts on, garden and all, and\l"
	.string "never minds you.$"

@ <<< newcomers
