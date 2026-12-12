@ Ashen Requiem: Saltgate Docks, the drowned harbor where the player washes up.

SaltgateDocks_MapScripts::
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
	.string "...Your parent worked at the\n"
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
