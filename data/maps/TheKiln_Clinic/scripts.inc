@ Ashen Requiem: The Kiln clinic (Pokemon Center layout). Bram's crew is laid up here; story 12 runs the Halcyon pledge scene.

TheKiln_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TheKiln_Clinic_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, TheKiln_Clinic_OnFrame
	.byte 0

TheKiln_Clinic_OnTransition:
	call TheKiln_Clinic_EventScript_ChallengerShow
	setrespawn HEAL_LOCATION_THE_KILN_CLINIC
	call_if_ne VAR_ASHEN_STORY, 12, TheKiln_Clinic_EventScript_HideOfficer
	end

TheKiln_Clinic_EventScript_HideOfficer::
	setflag FLAG_HIDE_KILN_CLINIC_OFFICER
	return

TheKiln_Clinic_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 12, TheKiln_Clinic_EventScript_PledgeScene
	.2byte 0

@ ---------------- pledge scene (story 12 -> 13, VAR_KILN_STATE 1 -> 2) ----------------
TheKiln_Clinic_EventScript_PledgeScene::
	lockall
	msgbox TheKiln_Clinic_Text_OfficerPitch, MSGBOX_DEFAULT
	closemessage
	msgbox TheKiln_Clinic_Text_PatientAsks, MSGBOX_DEFAULT
	closemessage
	msgbox TheKiln_Clinic_Text_OfficerTerms, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KILN_CLINIC_BRAM, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_KILN_CLINIC_BRAM, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox TheKiln_Clinic_Text_BramGetOut, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KILN_CLINIC_OFFICER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox TheKiln_Clinic_Text_OfficerLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_KILN_CLINIC_OFFICER
	setflag FLAG_HIDE_KILN_CLINIC_OFFICER
	playse SE_EXIT
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_KILN_CLINIC_BRAM, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox TheKiln_Clinic_Text_BramBriefing, MSGBOX_DEFAULT
	closemessage
	setvar VAR_KILN_STATE, 2
	setvar VAR_ASHEN_STORY, 13
	releaseall
	end

TheKiln_Clinic_EventScript_Bram::
	lock
	faceplayer
	msgbox TheKiln_Clinic_Text_BramReminder, MSGBOX_DEFAULT
	release
	end

TheKiln_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_KILN_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

TheKiln_Clinic_EventScript_Patient::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, TheKiln_Clinic_EventScript_PatientAfter
	msgbox TheKiln_Clinic_Text_Patient, MSGBOX_DEFAULT
	release
	end

TheKiln_Clinic_EventScript_PatientAfter::
	msgbox TheKiln_Clinic_Text_PatientAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_Clinic_EventScript_Worker::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_Clinic_EventScript_Worker_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_Clinic_EventScript_Worker_Seal2  @ requiem2
	msgbox TheKiln_Clinic_Text_Worker, MSGBOX_NPC
	end

@ ---------------- text ----------------
TheKiln_Clinic_Text_OfficerPitch:
	.string "HALCYON WELLNESS: I'll say it\n"
	.string "once more.\p"
	.string "Sign the loyalty pledge, and the\n"
	.string "clinic releases your KILNEX.\p"
	.string "No pain. No nosebleeds. Back on\n"
	.string "shift by Monday.$"

TheKiln_Clinic_Text_PatientAsks:
	.string "WORKER: ...And what's in the\n"
	.string "pledge, exactly?$"

TheKiln_Clinic_Text_OfficerTerms:
	.string "HALCYON WELLNESS: Standard terms.\p"
	.string "No talking to the press. No\n"
	.string "talking to unions. No talking\l"
	.string "about the deep furnace.\p"
	.string "Honestly, just... no talking.$"

TheKiln_Clinic_Text_BramGetOut:
	.string "BRAM: Get out of my clinic.$"

TheKiln_Clinic_Text_OfficerLeaves:
	.string "HALCYON WELLNESS: Your clinic?\p"
	.string "HALCYON paid for every bed in\n"
	.string "here, HOLLOWAY. Remember that.\p"
	.string "The offer stands. It always\n"
	.string "stands.$"

TheKiln_Clinic_Text_BramBriefing:
	.string "BRAM: ...You made it. Good.\p"
	.string "You saw that. Medicine for\n"
	.string "silence. Every week, another one\l"
	.string "of my people signs.\p"
	.string "The soil trucks from GARDENSHADE\n"
	.string "go down to the deep furnace,\l"
	.string "under my foundry.\p"
	.string "HALCYON runs that furnace with\n"
	.string "their own crew. My people just\l"
	.string "stoke it. And then they get sick.\p"
	.string "Their foreman keeps a burn\n"
	.string "manifest. Every load, logged.\p"
	.string "Bring me that manifest, and I'll\n"
	.string "put it in front of every worker\l"
	.string "in THE KILN.\p"
	.string "Then you'll get your badge fight.\p"
	.string "The way down is the east house,\n"
	.string "past the WELLNESS OFFICE. I'll\l"
	.string "tell my door guard you're coming.$"

TheKiln_Clinic_Text_BramReminder:
	.string "BRAM: The deep furnace door is\n"
	.string "the east house, past the\l"
	.string "WELLNESS OFFICE.\p"
	.string "Get me that manifest. I'll stay\n"
	.string "with my crew till you're back.$"

TheKiln_Clinic_Text_Patient:
	.string "I won't sign it. I won't.\p"
	.string "But my hands shake so bad I\n"
	.string "couldn't hold the pen anyway.$"

TheKiln_Clinic_Text_PatientAfter:
	.string "The nurse says some of us can\n"
	.string "heal, if we stay off the deep\l"
	.string "furnace.\p"
	.string "BRAM shut it down. Can you\n"
	.string "believe it? Shut it down!$"

TheKiln_Clinic_Text_Worker:
	.string "I'm a nurse from RUSTLINE. They\n"
	.string "asked for volunteers.\p"
	.string "These aren't heat burns. I've\n"
	.string "seen heat burns.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

TheKiln_Clinic_EventScript_Worker_Burn2::
	msgbox TheKiln_Clinic_Text_WorkerBurn2, MSGBOX_NPC
	end

TheKiln_Clinic_EventScript_Worker_Seal2::
	msgbox TheKiln_Clinic_Text_WorkerSeal2, MSGBOX_NPC
	end

TheKiln_Clinic_Text_WorkerBurn2:
	.string "I'm staying on. The burns are\n"
	.string "healing now that nobody feeds the\l"
	.string "furnace. Slowly.$"

TheKiln_Clinic_Text_WorkerSeal2:
	.string "My report went into the city's\n"
	.string "inquiry. Page forty. Somebody\l"
	.string "finally read it.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
TheKiln_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 3
	goto EventScript_AshenChallenger

TheKiln_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 3, TheKiln_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
TheKiln_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
