@ Ashen Requiem: the Old Rail Bridge (Route 110 layout). The elevated line is dead; the ground path
@ below it links Saltgate Docks to Rustline.

OldRailBridge_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldRailBridge_OnTransitionPhoto
	.byte 0

OldRailBridge_EventScript_Kaleb::
	trainerbattle_single TRAINER_RAILBRIDGE_KALEB, OldRailBridge_Text_KalebIntro, OldRailBridge_Text_KalebDefeat
	msgbox OldRailBridge_Text_KalebPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Timmy::
	trainerbattle_single TRAINER_RAILBRIDGE_TIMMY, OldRailBridge_Text_TimmyIntro, OldRailBridge_Text_TimmyDefeat
	msgbox OldRailBridge_Text_TimmyPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Joseph::
	trainerbattle_single TRAINER_RAILBRIDGE_JOSEPH, OldRailBridge_Text_JosephIntro, OldRailBridge_Text_JosephDefeat
	msgbox OldRailBridge_Text_JosephPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Edward::
	trainerbattle_single TRAINER_RAILBRIDGE_EDWARD, OldRailBridge_Text_EdwardIntro, OldRailBridge_Text_EdwardDefeat
	msgbox OldRailBridge_Text_EdwardPost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_Dale::
	trainerbattle_single TRAINER_RAILBRIDGE_DALE, OldRailBridge_Text_DaleIntro, OldRailBridge_Text_DaleDefeat
	msgbox OldRailBridge_Text_DalePost, MSGBOX_AUTOCLOSE
	end

OldRailBridge_EventScript_OldWorker::
	goto_if_set FLAG_REQUIEM_BURN, OldRailBridge_EventScript_OldWorker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, OldRailBridge_EventScript_OldWorker_Seal  @ requiem
	msgbox OldRailBridge_Text_OldWorker, MSGBOX_NPC
	end

OldRailBridge_EventScript_Scavenger::
	goto_if_set FLAG_REQUIEM_BURN, OldRailBridge_EventScript_Scavenger_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, OldRailBridge_EventScript_Scavenger_Seal2  @ requiem2
	msgbox OldRailBridge_Text_Scavenger, MSGBOX_NPC
	end

OldRailBridge_EventScript_SouthSign::
	msgbox OldRailBridge_Text_SouthSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_NorthSign::
	msgbox OldRailBridge_Text_NorthSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_GateClosed::
	msgbox OldRailBridge_Text_GateClosed, MSGBOX_SIGN
	end

OldRailBridge_EventScript_SignalBox::
	msgbox OldRailBridge_Text_SignalBox, MSGBOX_SIGN
	end

OldRailBridge_EventScript_CanalSign::
	msgbox OldRailBridge_Text_CanalSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_HalcyonNotice::
	msgbox OldRailBridge_Text_HalcyonNotice, MSGBOX_SIGN
	end

OldRailBridge_EventScript_TrainerTip::
	msgbox OldRailBridge_Text_TrainerTip, MSGBOX_SIGN
	end

OldRailBridge_EventScript_FadedSign::
	msgbox OldRailBridge_Text_FadedSign, MSGBOX_SIGN
	end

OldRailBridge_EventScript_VandalizedSign::
	msgbox OldRailBridge_Text_VandalizedSign, MSGBOX_SIGN
	end

OldRailBridge_Text_KalebIntro:
	.string "Copper wire, brake shoes, rivets...\n"
	.string "This bridge is a gold mine.\p"
	.string "And you're standing on my claim.$"

OldRailBridge_Text_KalebDefeat:
	.string "Fine! Take the scrap!$"

OldRailBridge_Text_KalebPost:
	.string "HALCYON pays by the kilo for the\n"
	.string "old line's steel. Funny, huh?\l"
	.string "They're buying back their own mess.$"

OldRailBridge_Text_TimmyIntro:
	.string "I know every train that ran on\n"
	.string "this line! The last one was the\l"
	.string "02:30 shuttle. It never came\l"
	.string "back.$"

OldRailBridge_Text_TimmyDefeat:
	.string "Off the rails... like everything\n"
	.string "else.$"

OldRailBridge_Text_TimmyPost:
	.string "The last train out was the\n"
	.string "CORE SHUTTLE. It never arrived.\p"
	.string "My dad says it's still in a\n"
	.string "depot somewhere in RUSTLINE.$"

OldRailBridge_Text_JosephIntro:
	.string "HALCYON SECURITY. This span is\n"
	.string "slated for demolition.\p"
	.string "Turn around, or get escorted.$"

OldRailBridge_Text_JosephDefeat:
	.string "...Report that I let you pass,\n"
	.string "and we'll both be fired.$"

OldRailBridge_Text_JosephPost:
	.string "The bridge isn't safe. That's all\n"
	.string "they told us. That's all I need.$"

OldRailBridge_Text_EdwardIntro:
	.string "Surveying for redevelopment.\n"
	.string "You're interfering with my\l"
	.string "measurements.$"

OldRailBridge_Text_EdwardDefeat:
	.string "Measurement error, clearly.$"

OldRailBridge_Text_EdwardPost:
	.string "My readings say the rust here\n"
	.string "isn't from rain.\p"
	.string "...You didn't hear that from a\n"
	.string "HALCYON employee.$"

OldRailBridge_Text_DaleIntro:
	.string "Nothing bites in this canal since\n"
	.string "the ash came down. My POKéMON\l"
	.string "bite, though!$"

OldRailBridge_Text_DaleDefeat:
	.string "Reeled in. By a kid from the\n"
	.string "ferry.$"

OldRailBridge_Text_DalePost:
	.string "The old timers say BARBOACH can\n"
	.string "feel tremors coming.\p"
	.string "They all went to the canal bed\n"
	.string "the week before the CORE blew.$"

OldRailBridge_Text_OldWorker:
	.string "Forty years I drove trains over\n"
	.string "that bridge.\p"
	.string "Now the only thing that moves up\n"
	.string "there is the wind.$"

OldRailBridge_Text_Scavenger:
	.string "Stay off the high line. Half the\n"
	.string "rivets are gone and the other\l"
	.string "half are thinking about it.$"

OldRailBridge_Text_SouthSign:
	.string "OLD RAIL BRIDGE\n"
	.string "{DOWN_ARROW} SALTGATE DOCKS$"

OldRailBridge_Text_NorthSign:
	.string "OLD RAIL BRIDGE\n"
	.string "{UP_ARROW} RUSTLINE RAIL YARDS$"

OldRailBridge_Text_GateClosed:
	.string "HIGH LINE ACCESS - CLOSED\n"
	.string "Structural failure. By order of\l"
	.string "HALCYON INDUSTRIES.$"

OldRailBridge_Text_SignalBox:
	.string "SIGNAL BOX 3\n"
	.string "The door is rusted shut.$"

OldRailBridge_Text_CanalSign:
	.string "WEST CANAL PATH\n"
	.string "Flooded since the blast.$"

OldRailBridge_Text_HalcyonNotice:
	.string "HALCYON INDUSTRIES - NOTICE\n"
	.string "This line will be demolished to\l"
	.string "make way for the CINDERHALL OF\l"
	.string "TOMORROW. Thank you for your\l"
	.string "patience.$"

OldRailBridge_Text_TrainerTip:
	.string "TRAINER TIPS\n"
	.string "STEEL POKéMON shrug off POISON\l"
	.string "completely. FIRE and GROUND moves\l"
	.string "are your best bet.$"

OldRailBridge_Text_FadedSign:
	.string "The sign is too scorched to read.$"

OldRailBridge_Text_VandalizedSign:
	.string "Someone painted over the sign:\n"
	.string "“THE CITY DIDN'T BURN.\l"
	.string "IT WAS BURNED.”$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

OldRailBridge_EventScript_OldWorker_Burn::
	msgbox OldRailBridge_Text_OldWorkerBurn, MSGBOX_NPC
	end

OldRailBridge_EventScript_OldWorker_Seal::
	msgbox OldRailBridge_Text_OldWorkerSeal, MSGBOX_NPC
	end

OldRailBridge_Text_OldWorkerBurn:
	.string "OLD WORKER: The rail crews quit\n"
	.string "when the CORE went up. Covenant\l"
	.string "folk walk the tracks now,\l"
	.string "carrying stones north.$"

OldRailBridge_Text_OldWorkerSeal:
	.string "OLD WORKER: They're relaying the\n"
	.string "line to the CORE district. A\l"
	.string "memorial train will run on the\l"
	.string "anniversary.$"

@ <<< requiem towns

@ >>> inquiry (tools/ashen/gen_inquiry.py)
OldRailBridge_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_WitnessPlain
	setvar VAR_0x8004, 0
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, OldRailBridge_EventScript_WitnessAgain
	msgbox OldRailBridge_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox OldRailBridge_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenInquirySet
	release
	end

OldRailBridge_EventScript_WitnessAgain::
	msgbox OldRailBridge_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_WitnessPlain::
	msgbox OldRailBridge_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

OldRailBridge_Text_WitnessStatement:
	.string "DORA: I worked the board in\n"
	.string "SIGNAL BOX 3. The CORE SHUTTLE\l"
	.string "ran its last trip out at 02:30.\p"
	.string "The board said ALL CLEAR the\n"
	.string "whole night. No stop order ever\l"
	.string "came down the line. Not one.$"

OldRailBridge_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write DORA's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

OldRailBridge_Text_WitnessPlain:
	.string "DORA: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\l"
	.string "notebook, I'd tell them.$"

OldRailBridge_EventScript_Advocate::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_AdvocateIntro
	setvar VAR_0x8004, 14
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, OldRailBridge_EventScript_AdvocateDone
	special AshenInquiryCount
	goto_if_eq VAR_RESULT, 6, OldRailBridge_EventScript_AdvocateQuiz
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox OldRailBridge_Text_AdvocateCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, OldRailBridge_EventScript_AdvocateHint0
	goto_if_eq VAR_0x8005, 1, OldRailBridge_EventScript_AdvocateHint1
	goto_if_eq VAR_0x8005, 2, OldRailBridge_EventScript_AdvocateHint2
	goto_if_eq VAR_0x8005, 3, OldRailBridge_EventScript_AdvocateHint3
	goto_if_eq VAR_0x8005, 4, OldRailBridge_EventScript_AdvocateHint4
	goto_if_eq VAR_0x8005, 5, OldRailBridge_EventScript_AdvocateHint5
	release
	end

OldRailBridge_EventScript_AdvocateHint0::
	msgbox OldRailBridge_Text_AdvocateHint0, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateHint1::
	msgbox OldRailBridge_Text_AdvocateHint1, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateHint2::
	msgbox OldRailBridge_Text_AdvocateHint2, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateHint3::
	msgbox OldRailBridge_Text_AdvocateHint3, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateHint4::
	msgbox OldRailBridge_Text_AdvocateHint4, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateHint5::
	msgbox OldRailBridge_Text_AdvocateHint5, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateIntro::
	msgbox OldRailBridge_Text_AdvocateIntro, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenInquirySet
	playfanfare MUS_OBTAIN_ITEM
	msgbox OldRailBridge_Text_AdvocateGotBook, MSGBOX_DEFAULT
	waitfanfare
	msgbox OldRailBridge_Text_AdvocateGo, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateQuiz::
	msgbox OldRailBridge_Text_AdvocateQuizIntro, MSGBOX_DEFAULT
	message OldRailBridge_Text_AdvocateQ0
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, OldRailBridge_Text_AdvocateQ0A0, OldRailBridge_Text_AdvocateQ0A1, OldRailBridge_Text_AdvocateQ0A2
	goto_if_ne VAR_RESULT, 1, OldRailBridge_EventScript_AdvocateWrong
	message OldRailBridge_Text_AdvocateQ1
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, OldRailBridge_Text_AdvocateQ1A0, OldRailBridge_Text_AdvocateQ1A1, OldRailBridge_Text_AdvocateQ1A2
	goto_if_ne VAR_RESULT, 2, OldRailBridge_EventScript_AdvocateWrong
	message OldRailBridge_Text_AdvocateQ2
	waitmessage
	dynmultichoice 0, 0, TRUE, 3, 0, DYN_MULTICHOICE_CB_NONE, OldRailBridge_Text_AdvocateQ2A0, OldRailBridge_Text_AdvocateQ2A1, OldRailBridge_Text_AdvocateQ2A2
	goto_if_ne VAR_RESULT, 1, OldRailBridge_EventScript_AdvocateWrong
	msgbox OldRailBridge_Text_AdvocateRight, MSGBOX_DEFAULT
	setvar VAR_0x8004, 14
	special AshenInquirySet
	giveitem ITEM_BIG_NUGGET
	giveitem ITEM_SHELL_BELL
	giveitem ITEM_RARE_CANDY, 5
	msgbox OldRailBridge_Text_AdvocateAfter, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateWrong::
	msgbox OldRailBridge_Text_AdvocateWrong, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_AdvocateDone::
	msgbox OldRailBridge_Text_AdvocateDone, MSGBOX_DEFAULT
	release
	end

OldRailBridge_Text_AdvocateIntro:
	.string "SOLANGE: LANTERN PRESS, legal\n"
	.string "desk. Such as it is.\p"
	.string "HALCYON's report calls the\n"
	.string "ASHFALL “the INCIDENT.” “An\l"
	.string "unforeseeable fire,” it says. I'm\l"
	.string "building the other report.\p"
	.string "The people who were there are\n"
	.string "still around, if you know where\l"
	.string "to look. They'll talk to someone\l"
	.string "with this.$"

OldRailBridge_Text_AdvocateGotBook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got SOLANGE's notebook.$"

OldRailBridge_Text_AdvocateGo:
	.string "SOLANGE: Six witnesses. Write\n"
	.string "down exactly what they say, then\l"
	.string "come back to me.\p"
	.string "I'll want to know you were\n"
	.string "listening.$"

OldRailBridge_Text_AdvocateCount:
	.string "SOLANGE: {STR_VAR_1} of six\n"
	.string "statements so far.$"

OldRailBridge_Text_AdvocateHint0:
	.string "SOLANGE: I still need SIGNALWOMAN\n"
	.string "DORA. Try on the OLD RAIL BRIDGE,\l"
	.string "by SIGNAL BOX 3.$"

OldRailBridge_Text_AdvocateHint1:
	.string "SOLANGE: I still need ENGINEER\n"
	.string "HUGH. Try in the PURIFICATION\l"
	.string "TOWER.$"

OldRailBridge_Text_AdvocateHint2:
	.string "SOLANGE: I still need FARMER\n"
	.string "NELL. Try on HOLLOW ROAD.$"

OldRailBridge_Text_AdvocateHint3:
	.string "SOLANGE: I still need SEXTON\n"
	.string "ABEL. Try down in the CATACOMBS.$"

OldRailBridge_Text_AdvocateHint4:
	.string "SOLANGE: I still need STOKER\n"
	.string "RHYS. Try in the FURNACE TUNNELS.$"

OldRailBridge_Text_AdvocateHint5:
	.string "SOLANGE: I still need KEYCLERK\n"
	.string "OONA. Try in the HALCYON SPIRE\l"
	.string "district.$"

OldRailBridge_Text_AdvocateQuizIntro:
	.string "SOLANGE: All six. Let me check\n"
	.string "you've got the details straight\l"
	.string "before this goes in the file.$"

OldRailBridge_Text_AdvocateQ0:
	.string "SOLANGE: When did the coolant\n"
	.string "pressure drop?$"

OldRailBridge_Text_AdvocateQ0A0:
	.string "02:30$"

OldRailBridge_Text_AdvocateQ0A1:
	.string "02:51$"

OldRailBridge_Text_AdvocateQ0A2:
	.string "03:12$"

OldRailBridge_Text_AdvocateQ1:
	.string "SOLANGE: What did the shuttle\n"
	.string "board say all night?$"

OldRailBridge_Text_AdvocateQ1A0:
	.string "STOP$"

OldRailBridge_Text_AdvocateQ1A1:
	.string "DELAYED$"

OldRailBridge_Text_AdvocateQ1A2:
	.string "ALL CLEAR$"

OldRailBridge_Text_AdvocateQ2:
	.string "SOLANGE: When did the DIRECTOR'S\n"
	.string "KEY come back?$"

OldRailBridge_Text_AdvocateQ2A0:
	.string "02:58$"

OldRailBridge_Text_AdvocateQ2A1:
	.string "03:20$"

OldRailBridge_Text_AdvocateQ2A2:
	.string "03:12$"

OldRailBridge_Text_AdvocateWrong:
	.string "SOLANGE: That's not what your\n"
	.string "notes say. Read them again and\l"
	.string "come back. Details are all we've\l"
	.string "got.$"

OldRailBridge_Text_AdvocateRight:
	.string "SOLANGE: Coolant at 02:51. A\n"
	.string "board that said all clear. And\l"
	.string "the Director's key back in his\l"
	.string "hand at 03:20, eight minutes\l"
	.string "after.\p"
	.string "He knew. He went down there, and\n"
	.string "he came back, and nobody stopped\l"
	.string "him.\p"
	.string "It goes in the file. Here, for\n"
	.string "your trouble.$"

OldRailBridge_Text_AdvocateAfter:
	.string "SOLANGE: Nobody may ever read\n"
	.string "this. But it's written down now.\l"
	.string "That counts for something.$"

OldRailBridge_Text_AdvocateDone:
	.string "SOLANGE: The file's with the\n"
	.string "PRESS. Six signatures and one\l"
	.string "notebook. Thank you.$"

@ <<< inquiry

@ >>> photos (tools/ashen/gen_strays.py)
OldRailBridge_OnTransitionPhoto::
	call OldRailBridge_OnTransitionRoamer
	setvar VAR_0x8004, 0
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
OldRailBridge_OnTransitionPhotoEnd::
	return

OldRailBridge_EventScript_Photo::
	lock
	msgbox OldRailBridge_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox OldRailBridge_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_OLD_RAIL_BRIDGE
	msgbox OldRailBridge_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

OldRailBridge_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

OldRailBridge_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The 06:10 commuter crossing the\n"
	.string "high line, every window lit,\l"
	.string "steam hanging over the canal.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “MORNING\n"
	.string "SHIFT, THE HIGH LINE. INES, for\l"
	.string "the PRESS.”$"

OldRailBridge_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
OldRailBridge_EventScript_Tf2Linesman::
	goto_if_set FLAG_REQUIEM_BURN, OldRailBridge_EventScript_Tf2LinesmanBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldRailBridge_EventScript_Tf2LinesmanSeal
	msgbox OldRailBridge_Text_Tf2Linesman, MSGBOX_NPC
	end

OldRailBridge_EventScript_Tf2LinesmanBurn::
	msgbox OldRailBridge_Text_Tf2LinesmanBurn, MSGBOX_NPC
	end

OldRailBridge_EventScript_Tf2LinesmanSeal::
	msgbox OldRailBridge_Text_Tf2LinesmanSeal, MSGBOX_NPC
	end

OldRailBridge_Text_Tf2Linesman:
	.string "LINESMAN: I walked this bridge\n"
	.string "twice a day for thirty years,\l"
	.string "checking bolts.\p"
	.string "Nobody pays me now. I still check\n"
	.string "them. Somebody ought to know if\l"
	.string "it's going to fall.$"

OldRailBridge_Text_Tf2LinesmanBurn:
	.string "LINESMAN: The COVENANT wants the\n"
	.string "high line for their pilgrims. I\l"
	.string "told them the bolts are fine.\l"
	.string "They are.$"

OldRailBridge_Text_Tf2LinesmanSeal:
	.string "LINESMAN: The city hired me back!\n"
	.string "Same bolts, same walk. They even\l"
	.string "gave me a hat.$"

OldRailBridge_EventScript_Tf2Angler::
	goto_if_set FLAG_REQUIEM_BURN, OldRailBridge_EventScript_Tf2AnglerBurn
	goto_if_set FLAG_REQUIEM_SEAL, OldRailBridge_EventScript_Tf2AnglerSeal
	msgbox OldRailBridge_Text_Tf2Angler, MSGBOX_NPC
	end

OldRailBridge_EventScript_Tf2AnglerBurn::
	msgbox OldRailBridge_Text_Tf2AnglerBurn, MSGBOX_NPC
	end

OldRailBridge_EventScript_Tf2AnglerSeal::
	msgbox OldRailBridge_Text_Tf2AnglerSeal, MSGBOX_NPC
	end

OldRailBridge_Text_Tf2Angler:
	.string "ANGLER: Fish in the canal glow a\n"
	.string "little at night. I throw those\l"
	.string "back.\p"
	.string "The ones that don't glow, I throw\n"
	.string "back too. Can't be too careful.$"

OldRailBridge_Text_Tf2AnglerBurn:
	.string "ANGLER: More of them glow now.\n"
	.string "Pretty, in a way. Still throwing\l"
	.string "them back.$"

OldRailBridge_Text_Tf2AnglerSeal:
	.string "ANGLER: Caught one today with\n"
	.string "nothing wrong with it at all. I\l"
	.string "nearly cried.$"

@ <<< townsfolk2

@ >>> radio (tools/ashen/gen_strays.py)
OldRailBridge_EventScript_RadioRoss::
	lock
	faceplayer
	setvar VAR_0x8004, 7
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, OldRailBridge_EventScript_RadioRossDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_RadioRossIdle
	msgbox OldRailBridge_Text_RadioRossPitch, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	msgbox OldRailBridge_Text_RadioRossGot, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_0x8004, 7
	special AshenReturnSet
	msgbox OldRailBridge_Text_RadioRossAfter, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_RadioRossDone::
	msgbox OldRailBridge_Text_RadioRossDone, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_RadioRossIdle::
	msgbox OldRailBridge_Text_RadioRossIdle, MSGBOX_DEFAULT
	release
	end

OldRailBridge_Text_RadioRossPitch:
	.string "ROSS: A radio valve? CROFT's set\n"
	.string "died again? Here, this came off\l"
	.string "SIGNAL BOX 3. The signals don't\l"
	.string "need it. Nothing runs on this\l"
	.string "line now.$"

OldRailBridge_Text_RadioRossGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got the VALVE for CROFT's\n"
	.string "radio!$"

OldRailBridge_Text_RadioRossAfter:
	.string "ROSS: Tell CROFT I want to hear\n"
	.string "LANTERN 88 again before I die. No\l"
	.string "pressure.$"

OldRailBridge_Text_RadioRossDone:
	.string "ROSS: CROFT's set working yet?\n"
	.string "The PRESS needs every ear it can\l"
	.string "get.$"

OldRailBridge_Text_RadioRossIdle:
	.string "ROSS: Radio parts? Nobody's asked\n"
	.string "me for those since the PRESS went\l"
	.string "quiet.$"

@ <<< radio

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

OldRailBridge_EventScript_Scavenger_Burn2::
	msgbox OldRailBridge_Text_ScavengerBurn2, MSGBOX_NPC
	end

OldRailBridge_EventScript_Scavenger_Seal2::
	msgbox OldRailBridge_Text_ScavengerSeal2, MSGBOX_NPC
	end

OldRailBridge_Text_ScavengerBurn2:
	.string "Covenant crews pulled the high\n"
	.string "line's rivets for their furnaces.\l"
	.string "It's coming down by the yard now.$"

OldRailBridge_Text_ScavengerSeal2:
	.string "They're bolting the high line\n"
	.string "back together. I gave them my\l"
	.string "spare rivets. I'd been keeping\l"
	.string "them, just in case.$"

@ <<< requiem towns 2

@ >>> roamer (tools/ashen/gen_strays.py)
OldRailBridge_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
OldRailBridge_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> treasure (tools/ashen/gen_strays.py)
OldRailBridge_EventScript_Treasure::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_TreasureNothing
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldRailBridge_EventScript_TreasureDug
	msgbox OldRailBridge_Text_TreasureDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 8
	special AshenBitSet
	msgbox OldRailBridge_Text_TreasureFound, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 5
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	call EventScript_AshenTreasureCheckAll
	releaseall
	end

OldRailBridge_EventScript_TreasureDug::
	msgbox OldRailBridge_Text_TreasureFilled, MSGBOX_DEFAULT
	releaseall
	end

OldRailBridge_EventScript_TreasureNothing::
	releaseall
	end

OldRailBridge_Text_TreasureDig:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ground here matches the X on\n"
	.string "the map scrap. {PLAYER} digs into\l"
	.string "the ash...$"

OldRailBridge_Text_TreasureFound:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A rusted tin box, sealed with\n"
	.string "wax. Inside, wrapped in\l"
	.string "oilcloth...$"

OldRailBridge_Text_TreasureFilled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hole where the cache was,\n"
	.string "filled back in.$"

@ <<< treasure

@ >>> grotto (tools/ashen/gen_grottos.py)
OldRailBridge_EventScript_GrottoGap::
	lockall
	msgbox OldRailBridge_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox OldRailBridge_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldRailBridge_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 40
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_OLD_RAIL_BRIDGE, 7, 11
	waitstate
OldRailBridge_EventScript_GrottoGapEnd::
	releaseall
	end

OldRailBridge_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The roots of this tree have grown\n"
	.string "over an old rail sleeper. Under\l"
	.string "it there's a gap, and pink\l"
	.string "petals.$"

OldRailBridge_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> weather (tools/ashen/gen_strays.py)
OldRailBridge_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, OldRailBridge_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 0
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, OldRailBridge_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox OldRailBridge_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 0
	special AshenBitSet
	playse SE_SUCCESS
	msgbox OldRailBridge_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_WeatherStationAgain::
	msgbox OldRailBridge_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_WeatherStationAsleep::
	msgbox OldRailBridge_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

OldRailBridge_EventScript_WeatherStationIdle::
	msgbox OldRailBridge_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

OldRailBridge_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

OldRailBridge_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

OldRailBridge_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 1 - OLD RAIL BRIDGE.\n"
	.string "“03:12. WIND EAST, 22 KM/H. ASH:\l"
	.string "HEAVY, FALLING ON THE CITY SIDE.”$"

OldRailBridge_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger is asleep.$"

OldRailBridge_EventScript_WeatherAudra::
	lock
	faceplayer
	goto EventScript_AshenWeatherAudra
	end

@ <<< weather
