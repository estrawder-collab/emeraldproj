@ Ashen Requiem: the Champion's hall. Champion Aurel Thane (TRAINER_WALLACE re-cast, Steven sprite). After the
@ battle Ilse (rival object, Expert F) testifies over the Lantern Press radio and Mara (Birch object, Anabel) takes her
@ father out. Then the player walks on into the Hall of Fame.

EverGrandeCity_ChampionsRoom_MapScripts::
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_ChampionsRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_ChampionsRoom_OnFrame
	.byte 0

EverGrandeCity_ChampionsRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_ChampionsRoom_OnFrame:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_ChampionsRoom_EventScript_EnterRoom
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_EnterRoom::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp4
	waitmovement 0
	delay 40
	applymovement LOCALID_PLAYER, EverGrandeCity_ChampionsRoom_Movement_PlayerApproachWallace
	waitmovement 0
	setvar VAR_TEMP_1, 1
	goto EverGrandeCity_ChampionsRoom_EventScript_Wallace
	releaseall
	end

EverGrandeCity_ChampionsRoom_Movement_PlayerApproachWallace:
	walk_up
	walk_up
	step_end

EverGrandeCity_ChampionsRoom_EventScript_Wallace::
	playbgm MUS_ENCOUNTER_CHAMPION, FALSE
	msgbox EverGrandeCity_ChampionsRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CHAMPION_AUREL, EverGrandeCity_ChampionsRoom_Text_Defeat
	goto EverGrandeCity_ChampionsRoom_EventScript_Defeated
	end

EverGrandeCity_ChampionsRoom_EventScript_Defeated::
	playse SE_DOOR
	setmetatile 9, 1, METATILE_EliteFour_OpenDoorChampion_Frame, FALSE
	setmetatile 9, 2, METATILE_EliteFour_OpenDoorChampion_Opening, FALSE
	special DrawWholeMapView
	msgbox EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	closemessage
	playse SE_DOOR
	addobject LOCALID_CHAMPIONS_ROOM_RIVAL
	applymovement LOCALID_CHAMPIONS_ROOM_RIVAL, EverGrandeCity_ChampionsRoom_Movement_RivalApproachPlayer
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_IlseTestifies, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CHAMPIONS_ROOM_WALLACE, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_AurelToIlse, MSGBOX_DEFAULT
	closemessage
	playse SE_DOOR
	addobject LOCALID_CHAMPIONS_ROOM_BIRCH
	applymovement LOCALID_CHAMPIONS_ROOM_BIRCH, EverGrandeCity_ChampionsRoom_Movement_BirchArrives
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	applymovement LOCALID_CHAMPIONS_ROOM_WALLACE, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_MaraArrives, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CHAMPIONS_ROOM_WALLACE, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_AurelLast, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CHAMPIONS_ROOM_WALLACE
	removeobject LOCALID_CHAMPIONS_ROOM_BIRCH
	delay 30
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox EverGrandeCity_ChampionsRoom_Text_IlseHall, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, EverGrandeCity_ChampionsRoom_Movement_PlayerExit
	waitmovement 0
	warp MAP_EVER_GRANDE_CITY_HALL_OF_FAME, 7, 16
	waitstate
	releaseall
	end

EverGrandeCity_ChampionsRoom_Movement_PlayerExit:
	walk_up
	walk_up
	walk_up
	delay_8
	set_invisible
	step_end

EverGrandeCity_ChampionsRoom_Movement_RivalApproachPlayer:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_left
	walk_up
	walk_in_place_faster_right
	step_end

EverGrandeCity_ChampionsRoom_Movement_BirchArrives:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_up
	walk_in_place_faster_left
	step_end

EverGrandeCity_ChampionsRoom_Text_IntroSpeech:
	.string "AUREL: So. The engineer's child.\p"
	.string "You climbed my SKYWAY. You walked\n"
	.string "into my SPIRE. You turned my own\l"
	.string "daughter against me.\p"
	.string "You want me to say it? Fine.\n"
	.string "I turned the key.\p"
	.string "The CORE was failing. Fixing it\n"
	.string "would have cost billions, and\l"
	.string "years, and the city's patience.\p"
	.string "One controlled event, and\n"
	.string "Cinderhall could be rebuilt\l"
	.string "properly. By people who knew how.\p"
	.string "Your mother wasn't supposed to be\n"
	.string "in the vent shaft. Your father\l"
	.string "wasn't supposed to follow her.\p"
	.string "That is the one thing I regret.\p"
	.string "Now. I am the CHAMPION of this\n"
	.string "city. Let's see if the city agrees\l"
	.string "with you.$"

EverGrandeCity_ChampionsRoom_Text_Defeat:
	.string "AUREL: ...So it does.$"

EverGrandeCity_ChampionsRoom_Text_PostBattleSpeech:
	.string "AUREL: Tomorrow at noon I was going\n"
	.string "to sign the sealing order.\p"
	.string "Concrete, and silence. A clean\n"
	.string "city on top.\p"
	.string "...I suppose someone else signs it\n"
	.string "now. Or doesn't.$"

EverGrandeCity_ChampionsRoom_Text_IlseTestifies:
	.string "ILSE: AUREL THANE. I'm here as a\n"
	.string "witness.\p"
	.string "The LANTERN PRESS wired this room an\n"
	.string "hour ago. I let them in myself.\p"
	.string "Everything you just said went out\n"
	.string "on every radio in Cinderhall.\p"
	.string "Eight years ago I signed a report\n"
	.string "that blamed the night shift.\p"
	.string "This morning I signed a new one.\n"
	.string "With the truth in it.$"

EverGrandeCity_ChampionsRoom_Text_AurelToIlse:
	.string "AUREL: ...ILSE.\p"
	.string "You were the best CHAMPION this\n"
	.string "city ever had.$"

EverGrandeCity_ChampionsRoom_Text_MaraArrives:
	.string "MARA: Father.\p"
	.string "It's over. Come with me. Please.\n"
	.string "Not with guards. With me.$"

EverGrandeCity_ChampionsRoom_Text_AurelLast:
	.string "AUREL: ...MARA.\p"
	.string "The HALL OF FAME is through that\n"
	.string "door, CHAMPION.\p"
	.string "Don't keep it waiting. I never did.$"

EverGrandeCity_ChampionsRoom_Text_IlseHall:
	.string "ILSE: Go on. The HALL's through\n"
	.string "there. I'll meet you inside.\p"
	.string "Somebody honest should be on that\n"
	.string "wall for once.$"
