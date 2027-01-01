@ Ashen Requiem: Skye Arden's hangar (own layout, gen_houses.py). Story 28: you wake up here after the monorail
@ collapse; Skye tells you what she saw the night of the Core and opens her gym (story 29).

Skyway_Hangar_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_Hangar_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Skyway_Hangar_OnFrame
	.byte 0

Skyway_Hangar_OnTransition:
	call Skyway_Hangar_EventScript_ChoirTransition
	call_if_eq VAR_ASHEN_STORY, 28, Skyway_Hangar_EventScript_HideFollower
	end

Skyway_Hangar_EventScript_HideFollower::
	setflag FLAG_TEMP_HIDE_FOLLOWER
	return

Skyway_Hangar_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 28, Skyway_Hangar_EventScript_WakeUp
	.2byte 0

Skyway_Hangar_EventScript_WakeUp::
	lockall
	delay 30
	msgbox Skyway_Hangar_Text_Wings, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_CORVIKNIGHT, CRY_MODE_NORMAL
	waitmoncry
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox Skyway_Hangar_Text_SkyeIntro, MSGBOX_DEFAULT
	closemessage
	msgbox Skyway_Hangar_Text_YouTell, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_HANGAR_SKYE, Common_Movement_FaceUp
	waitmovement 0
	delay 30
	applymovement LOCALID_HANGAR_SKYE, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Skyway_Hangar_Text_SkyeStory, MSGBOX_DEFAULT
	closemessage
	special HealPlayerParty
	msgbox Skyway_Hangar_Text_Healed, MSGBOX_DEFAULT
	closemessage
	msgbox Skyway_Hangar_Text_SkyeGym, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_HIDE_SKYWAY_CORDON
	setvar VAR_ASHEN_STORY, 29
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_HANGAR_SKYE
	setflag FLAG_HIDE_HANGAR_SKYE
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Skyway_Hangar_EventScript_Skye::
	msgbox Skyway_Hangar_Text_SkyeGrounded, MSGBOX_NPC
	end

Skyway_Hangar_EventScript_Logbook::
	msgbox Skyway_Hangar_Text_Logbook, MSGBOX_SIGN
	end

Skyway_Hangar_EventScript_Radio::
	lockall
	goto_if_ge VAR_ASHEN_STORY, 28, Skyway_Hangar_EventScript_RadioAfter
	msgbox Skyway_Hangar_Text_Radio, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Hangar_EventScript_RadioAfter::
	msgbox Skyway_Hangar_Text_RadioAfter, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Hangar_Text_Wings:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The last thing you remember is\n"
	.string "wings. Huge, black ones.\p"
	.string "...You wake to the smell of\n"
	.string "engine oil.$"

Skyway_Hangar_Text_SkyeIntro:
	.string "???: Easy. Don't sit up too fast.\p"
	.string "I'm SKYE. SKYE ARDEN. That was my\n"
	.string "CORVIKNIGHT you heard.\p"
	.string "I saw the car come off the rail.\n"
	.string "Next thing I knew, I was on her\l"
	.string "back, and she was diving.\p"
	.string "We caught you through the window\n"
	.string "just before the car hit the ground.\p"
	.string "...First time I've flown in eight\n"
	.string "years.\p"
	.string "That was CALLOWAY's work, wasn't\n"
	.string "it? He came to my door once, too.\p"
	.string "Why does HALCYON want you dead\n"
	.string "this badly?$"

Skyway_Hangar_Text_YouTell:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell SKYE about the control log\n"
	.string "in the catacombs.\p"
	.string "03:12. SAFETY OVERRIDE.\n"
	.string "DIRECTOR'S KEY: A. THANE.$"

Skyway_Hangar_Text_SkyeStory:
	.string "SKYE: ...03:12.\p"
	.string "The night of the ASHFALL, I was\n"
	.string "the DIRECTOR's pilot. On call.\p"
	.string "At 03:00 my phone rang. Fly THANE\n"
	.string "off the CORE roof at 03:15.\l"
	.string "Sharp.\p"
	.string "When I landed, he was already on\n"
	.string "the pad. 03:13. Key in his fist.\p"
	.string "He didn't say a word the whole\n"
	.string "flight. Didn't look back once.\p"
	.string "At 03:17 the sky went white\n"
	.string "behind us.\p"
	.string "I told myself someone warned him.\p"
	.string "Then CALLOWAY showed up with a\n"
	.string "contract and a pension. I signed.\p"
	.string "I grounded myself instead of\n"
	.string "talking. For eight years.$"

Skyway_Hangar_Text_Healed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SKYE patched up your POKéMON while\n"
	.string "you were out.$"

Skyway_Hangar_Text_SkyeGym:
	.string "SKYE: HALCYON thinks you're at the\n"
	.string "bottom of the canyon. Their report\l"
	.string "is probably written already.\p"
	.string "Good. Let them think it.\p"
	.string "You're going to the SPIRE. I can\n"
	.string "see it in your face.\p"
	.string "Then you'll need my badge first.\n"
	.string "The SPIRE gate won't open for a\l"
	.string "trainer without eight.\p"
	.string "My gym is the old express, parked\n"
	.string "atop the line on the east side.\p"
	.string "CALLOWAY's guards ran when the car\n"
	.string "fell. The way's open now.\p"
	.string "Rest up. Then come knock me out\n"
	.string "of the sky.$"

Skyway_Hangar_Text_SkyeGrounded:
	.string "SKYE: Gym's closed. I don't fly,\n"
	.string "and I don't battle.\p"
	.string "Shut the door on your way out.$"

Skyway_Hangar_Text_Logbook:
	.string "A pilot's logbook. The last entry\n"
	.string "is eight years old.\p"
	.string "“03:15 CORE ROOF. 1 PAX. A.T.”$"

Skyway_Hangar_Text_Radio:
	.string "A radio, tuned to HALCYON NEWS.\p"
	.string "“...and the DIRECTOR reminds us:\n"
	.string "the city is healing.”$"

Skyway_Hangar_Text_RadioAfter:
	.string "A radio, tuned to HALCYON NEWS.\p"
	.string "“...a tragic maintenance fault on\n"
	.string "the old SKYWAY line. The car was\l"
	.string "empty. No one was hurt.”$"

@ >>> choir
Skyway_Hangar_EventScript_ChoirTransition::
	call Skyway_Hangar_EventScript_ChoirShow
	return

Skyway_Hangar_EventScript_ChoirShow::
	setvar VAR_0x8004, 1
	specialvar VAR_RESULT, AshenChoirSaboteurHere
	goto_if_eq VAR_RESULT, FALSE, Skyway_Hangar_EventScript_ChoirHide
	clearflag FLAG_TEMP_11
	cleartrainerflag TRAINER_CHOIR_HANGAR
	return
Skyway_Hangar_EventScript_ChoirHide::
	setflag FLAG_TEMP_11
	return

Skyway_Hangar_EventScript_Choir::
	trainerbattle_single TRAINER_CHOIR_HANGAR, Skyway_Hangar_Text_ChoirIntro, Skyway_Hangar_Text_ChoirDefeat, Skyway_Hangar_EventScript_ChoirWon
	msgbox Skyway_Hangar_Text_ChoirAfter, MSGBOX_AUTOCLOSE
	end

Skyway_Hangar_EventScript_ChoirWon::
	setvar VAR_0x8004, 1
	special AshenChoirSaboteurBeaten
	msgbox Skyway_Hangar_Text_ChoirAfter, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CHOIR_SKYWAY_HANGAR
	setflag FLAG_TEMP_11
	fadescreen FADE_FROM_BLACK
	msgbox AshenChoir_Text_Left, MSGBOX_DEFAULT
	releaseall
	end

Skyway_Hangar_Text_ChoirIntro:
	.string "TANSY: A pilot's logbook. Dates,\n"
	.string "times, who closed the sky. More\l"
	.string "proof for the SPIRE to bargain\l"
	.string "with.\p"
	.string "The sky was closed so the fever\n"
	.string "could burn. Let it stay closed in\l"
	.string "here too.$"

Skyway_Hangar_Text_ChoirDefeat:
	.string "The CANTOR said you hear the\n"
	.string "wrong song...$"

Skyway_Hangar_Text_ChoirAfter:
	.string "TANSY: Keep your logbook. The\n"
	.string "moss grows over paper faster than\l"
	.string "over wounds.$"

@ <<< choir
