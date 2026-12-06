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
	msgbox SaltgateDocks_Text_IlseFlat, MSGBOX_DEFAULT
	release
	end

SaltgateDocks_EventScript_Dockworker::
	msgbox SaltgateDocks_Text_Dockworker, MSGBOX_NPC
	end

SaltgateDocks_EventScript_Smuggler::
	msgbox SaltgateDocks_Text_Smuggler, MSGBOX_NPC
	end

SaltgateDocks_EventScript_WarehouseDoor::
	msgbox SaltgateDocks_Text_WarehouseDoor, MSGBOX_SIGN
	end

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
	.string "free by the warehouses. Door with\l"
	.string "the red frame, west side.\p"
	.string "Rest. The city will still be\n"
	.string "broken in the morning.$"

SaltgateDocks_Text_Dockworker:
	.string "HALCYON pays us to unload crates\n"
	.string "at night.\p"
	.string "Don't ask what's in them.\n"
	.string "I don't.$"

SaltgateDocks_Text_Smuggler:
	.string "Clean water, three hundred a jug.\n"
	.string "Price goes up every time the\l"
	.string "GREY ROBES blow something up.$"

SaltgateDocks_Text_WarehouseDoor:
	.string "HALCYON INDUSTRIES - SHIPPING\n"
	.string "Authorized personnel only.$"
