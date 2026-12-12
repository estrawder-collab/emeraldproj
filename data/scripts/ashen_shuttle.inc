@ Ashen Requiem: THE CORE SHUTTLE (tools/ashen/gen_shuttle.py). VAR_0x8008 = the stop you are at (0-6).

EventScript_AshenShuttleStop::
	lockall
	goto_if_unset FLAG_ASHEN_SHUTTLE_QUEST, EventScript_AshenShuttleOld
	goto_if_eq VAR_0x8008, 0, EventScript_AshenShuttleAt0
	goto_if_eq VAR_0x8008, 1, EventScript_AshenShuttleAt1
	goto_if_eq VAR_0x8008, 2, EventScript_AshenShuttleAt2
	goto_if_eq VAR_0x8008, 3, EventScript_AshenShuttleAt3
	goto_if_eq VAR_0x8008, 4, EventScript_AshenShuttleAt4
	goto_if_eq VAR_0x8008, 5, EventScript_AshenShuttleAt5
	goto_if_eq VAR_0x8008, 6, EventScript_AshenShuttleAt6
	releaseall
	end

EventScript_AshenShuttleAt0:
	goto_if_unset FLAG_ASHEN_SHUTTLE_SALTGATE, EventScript_AshenShuttleFix0
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix0:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_SALTGATE
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt1:
	goto_if_unset FLAG_ASHEN_SHUTTLE_RUSTLINE, EventScript_AshenShuttleFix1
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix1:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_RUSTLINE
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt2:
	goto_if_unset FLAG_ASHEN_SHUTTLE_LANTERNROW, EventScript_AshenShuttleFix2
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix2:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_LANTERNROW
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt3:
	goto_if_unset FLAG_ASHEN_SHUTTLE_BRINEWORKS, EventScript_AshenShuttleFix3
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix3:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_BRINEWORKS
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt4:
	goto_if_unset FLAG_ASHEN_SHUTTLE_OLD_QUARTER, EventScript_AshenShuttleFix4
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix4:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_OLD_QUARTER
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt5:
	goto_if_unset FLAG_ASHEN_SHUTTLE_SKYWAY, EventScript_AshenShuttleFix5
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix5:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_SKYWAY
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleAt6:
	goto_if_unset FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE, EventScript_AshenShuttleFix6
	goto EventScript_AshenShuttleMenu

EventScript_AshenShuttleFix6:
	msgbox AshenShuttle_Text_Fix, MSGBOX_DEFAULT
	playse SE_PC_ON
	setflag FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE
	goto EventScript_AshenShuttleCount

EventScript_AshenShuttleCount::
	call EventScript_AshenShuttleCountStops
	goto_if_eq VAR_0x8004, 7, EventScript_AshenShuttleCountAll
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox AshenShuttle_Text_Count, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenShuttleCountAll:
	msgbox AshenShuttle_Text_All, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenShuttleCountStops::
	setvar VAR_0x8004, 0
	goto_if_unset FLAG_ASHEN_SHUTTLE_SALTGATE, EventScript_AshenShuttleCountStops0
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops0:
	goto_if_unset FLAG_ASHEN_SHUTTLE_RUSTLINE, EventScript_AshenShuttleCountStops1
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops1:
	goto_if_unset FLAG_ASHEN_SHUTTLE_LANTERNROW, EventScript_AshenShuttleCountStops2
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops2:
	goto_if_unset FLAG_ASHEN_SHUTTLE_BRINEWORKS, EventScript_AshenShuttleCountStops3
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops3:
	goto_if_unset FLAG_ASHEN_SHUTTLE_OLD_QUARTER, EventScript_AshenShuttleCountStops4
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops4:
	goto_if_unset FLAG_ASHEN_SHUTTLE_SKYWAY, EventScript_AshenShuttleCountStops5
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops5:
	goto_if_unset FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE, EventScript_AshenShuttleCountStops6
	addvar VAR_0x8004, 1
EventScript_AshenShuttleCountStops6:
	return

EventScript_AshenShuttleOld:
	msgbox AshenShuttle_Text_Old, MSGBOX_DEFAULT
	releaseall
	end

EventScript_AshenShuttleMenu::
	message AshenShuttle_Text_Where
	waitmessage
	call_if_set FLAG_ASHEN_SHUTTLE_SALTGATE, EventScript_AshenShuttlePush0
	call_if_set FLAG_ASHEN_SHUTTLE_RUSTLINE, EventScript_AshenShuttlePush1
	call_if_set FLAG_ASHEN_SHUTTLE_LANTERNROW, EventScript_AshenShuttlePush2
	call_if_set FLAG_ASHEN_SHUTTLE_BRINEWORKS, EventScript_AshenShuttlePush3
	call_if_set FLAG_ASHEN_SHUTTLE_OLD_QUARTER, EventScript_AshenShuttlePush4
	call_if_set FLAG_ASHEN_SHUTTLE_SKYWAY, EventScript_AshenShuttlePush5
	call_if_set FLAG_ASHEN_SHUTTLE_HALCYON_SPIRE, EventScript_AshenShuttlePush6
	call_if_set FLAG_ASHEN_SHUTTLE_DONE, EventScript_AshenShuttlePushLoop
	dynmultipush AshenShuttle_Text_Cancel, 0x1100
	dynmultistack 0, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	call EventScript_AshenShuttleClear
	goto_if_eq VAR_RESULT, 0x1000, EventScript_AshenShuttleGo0
	goto_if_eq VAR_RESULT, 0x1001, EventScript_AshenShuttleGo1
	goto_if_eq VAR_RESULT, 0x1002, EventScript_AshenShuttleGo2
	goto_if_eq VAR_RESULT, 0x1003, EventScript_AshenShuttleGo3
	goto_if_eq VAR_RESULT, 0x1004, EventScript_AshenShuttleGo4
	goto_if_eq VAR_RESULT, 0x1005, EventScript_AshenShuttleGo5
	goto_if_eq VAR_RESULT, 0x1006, EventScript_AshenShuttleGo6
	goto_if_eq VAR_RESULT, 0x1010, EventScript_AshenShuttleLoop
	releaseall
	end

EventScript_AshenShuttleClear:
	closemessage
	return

EventScript_AshenShuttlePush0:
	goto_if_eq VAR_0x8008, 0, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop0, 0x1000
	return

EventScript_AshenShuttlePush1:
	goto_if_eq VAR_0x8008, 1, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop1, 0x1001
	return

EventScript_AshenShuttlePush2:
	goto_if_eq VAR_0x8008, 2, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop2, 0x1002
	return

EventScript_AshenShuttlePush3:
	goto_if_eq VAR_0x8008, 3, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop3, 0x1003
	return

EventScript_AshenShuttlePush4:
	goto_if_eq VAR_0x8008, 4, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop4, 0x1004
	return

EventScript_AshenShuttlePush5:
	goto_if_eq VAR_0x8008, 5, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop5, 0x1005
	return

EventScript_AshenShuttlePush6:
	goto_if_eq VAR_0x8008, 6, EventScript_AshenShuttleNoPush
	dynmultipush AshenShuttle_Text_Stop6, 0x1006
	return

EventScript_AshenShuttleNoPush:
	return

EventScript_AshenShuttlePushLoop:
	dynmultipush AshenShuttle_Text_LoopName, 0x1010
	return

EventScript_AshenShuttleGo0:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_SALTGATE_DOCKS, 30, 13
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo1:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_RUSTLINE, 7, 18
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo2:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_LANTERNROW, 34, 13
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo3:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_BRINEWORKS, 29, 12
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo4:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_OLD_QUARTER, 32, 20
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo5:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_SKYWAY, 7, 15
	waitstate
	releaseall
	end

EventScript_AshenShuttleGo6:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	delay 30
	warp MAP_HALCYON_SPIRE, 45, 20
	waitstate
	releaseall
	end

EventScript_AshenShuttleLoop:
	msgbox AshenShuttle_Text_Ride, MSGBOX_DEFAULT
	playse SE_TRUCK_MOVE
	fadescreen FADE_TO_BLACK
	goto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenShuttleLoopSeal
	msgbox AshenShuttle_Text_LoopBurn, MSGBOX_DEFAULT
	fadescreen FADE_FROM_BLACK
	releaseall
	end

EventScript_AshenShuttleLoopSeal:
	msgbox AshenShuttle_Text_LoopSeal, MSGBOX_DEFAULT
	fadescreen FADE_FROM_BLACK
	releaseall
	end

EventScript_AshenShuttleUncle::
	lock
	faceplayer
	goto_if_set FLAG_ASHEN_SHUTTLE_DONE, EventScript_AshenShuttleUncleAfter
	goto_if_set FLAG_ASHEN_SHUTTLE_QUEST, EventScript_AshenShuttleUncleCount
	msgbox AshenShuttle_Text_UncleOffer, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_SHUTTLE_QUEST
	setflag FLAG_ASHEN_SHUTTLE_RUSTLINE
	release
	end

EventScript_AshenShuttleUncleCount:
	call EventScript_AshenShuttleCountStops
	goto_if_eq VAR_0x8004, 7, EventScript_AshenShuttleUncleDone
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox AshenShuttle_Text_UncleCount, MSGBOX_DEFAULT
	release
	end

EventScript_AshenShuttleUncleDone:
	msgbox AshenShuttle_Text_UncleDone, MSGBOX_DEFAULT
	giveitem ITEM_LUCKY_EGG
	setflag FLAG_ASHEN_SHUTTLE_DONE
	release
	end

EventScript_AshenShuttleUncleAfter:
	msgbox AshenShuttle_Text_UncleAfter, MSGBOX_DEFAULT
	release
	end

AshenShuttle_Text_Old:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An old CORE SHUTTLE stop. The\n"
	.string "timetable is burnt down to its\l"
	.string "last line:\p"
	.string "03:10 CORE LOOP.$"


AshenShuttle_Text_Fix:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The junction box under the sign\n"
	.string "is dead. You reset the breakers\l"
	.string "and splice the cut cable, the way\l"
	.string "WREN's uncle showed you.\p"
	.string "The signal lamp blinks, then\n"
	.string "holds: green.$"


AshenShuttle_Text_Count:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{STR_VAR_1} of 7 stops on the line are\n"
	.string "working.$"


AshenShuttle_Text_All:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}That's all seven stops on the\n"
	.string "line. WREN's uncle will want to\l"
	.string "hear.$"


AshenShuttle_Text_Where:
	.string "SHUTTLE STOP. Where to?$"


AshenShuttle_Text_Ride:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pump the handcar out along\n"
	.string "the old line...$"


AshenShuttle_Text_LoopBurn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The CORE LOOP runs along the rim.\n"
	.string "Below, the Covenant's fires make\l"
	.string "a ring of light round the black\l"
	.string "cooling tower.\p"
	.string "Ash comes down like snow on the\n"
	.string "rails. Somebody has hung lanterns\l"
	.string "on the old signal posts, one for\l"
	.string "every stop.\p"
	.string "The line brings you back where\n"
	.string "you started.$"


AshenShuttle_Text_LoopSeal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The CORE LOOP runs along the rim.\n"
	.string "Below, the seal stone sits in the\l"
	.string "cement, and grass is coming up\l"
	.string "through the cracks.\p"
	.string "A Lantern Press crew waves from\n"
	.string "the old platform. Somebody has\l"
	.string "painted the timetable back on:\l"
	.string "every stop, every hour.\p"
	.string "The line brings you back where\n"
	.string "you started.$"


AshenShuttle_Text_UncleOffer:
	.string "UNCLE: You know what this yard\n"
	.string "was? The CORE SHUTTLE's depot.\l"
	.string "Every town, then the Core, every\l"
	.string "hour.\p"
	.string "The cars are scrap. But a handcar\n"
	.string "runs on any rail, if the signals\l"
	.string "work.\p"
	.string "Every old stop has a junction box\n"
	.string "under its sign. Reset them and\l"
	.string "I'll have the line running. I've\l"
	.string "fixed RUSTLINE's already.$"


AshenShuttle_Text_UncleCount:
	.string "UNCLE: {STR_VAR_1} of 7 stops working.\n"
	.string "SALTGATE, LANTERNROW, BRINEWORKS,\l"
	.string "the OLD QUARTER, the SKYWAY and\l"
	.string "the SPIRE all had one.$"


AshenShuttle_Text_UncleDone:
	.string "UNCLE: Seven of seven! The line's\n"
	.string "alive. Your parent built half\l"
	.string "these junction boxes, you know.\p"
	.string "Here. A shuttle driver's lucky\n"
	.string "charm. And the CORE LOOP's open:\l"
	.string "ride it from any stop.$"


AshenShuttle_Text_UncleAfter:
	.string "UNCLE: Listen to that. Handcars\n"
	.string "on every line. Sounds like the\l"
	.string "old days.$"


AshenShuttle_Text_Stop0:
	.string "SALTGATE$"

AshenShuttle_Text_Stop1:
	.string "RUSTLINE$"

AshenShuttle_Text_Stop2:
	.string "LANTERNROW$"

AshenShuttle_Text_Stop3:
	.string "BRINEWORKS$"

AshenShuttle_Text_Stop4:
	.string "OLD QUARTER$"

AshenShuttle_Text_Stop5:
	.string "SKYWAY$"

AshenShuttle_Text_Stop6:
	.string "HALCYON SPIRE$"

AshenShuttle_Text_LoopName:
	.string "CORE LOOP$"

AshenShuttle_Text_Cancel:
	.string "CANCEL$"

