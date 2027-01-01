@ Ashen Requiem: Skyway clinic (Pokemon Center layout).

Skyway_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_Clinic_OnTransition
	.byte 0

Skyway_Clinic_OnTransition:
	call Skyway_Clinic_EventScript_ChallengerShow
	setrespawn HEAL_LOCATION_SKYWAY_CLINIC
	end

Skyway_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_SKYWAY_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Skyway_Clinic_EventScript_OldPilot::
	goto_if_set FLAG_REQUIEM_BURN, Skyway_Clinic_EventScript_OldPilot_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Skyway_Clinic_EventScript_OldPilot_Seal2  @ requiem2
	msgbox Skyway_Clinic_Text_OldPilot, MSGBOX_NPC
	end

Skyway_Clinic_EventScript_Girl::
	msgbox Skyway_Clinic_Text_Girl, MSGBOX_NPC
	end

Skyway_Clinic_Text_OldPilot:
	.string "I flew cargo for HALCYON, same as\n"
	.string "SKYE. She flew the Director.\p"
	.string "The night of the ASHFALL, she was\n"
	.string "in the air. She came back down\l"
	.string "and never went up again.\p"
	.string "Never said why.$"

Skyway_Clinic_Text_Girl:
	.string "The wind up here makes my lungs\n"
	.string "feel better. The doctor says\l"
	.string "that's just in my head.\p"
	.string "I'll take it anyway.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Skyway_Clinic_EventScript_OldPilot_Burn2::
	msgbox Skyway_Clinic_Text_OldPilotBurn2, MSGBOX_NPC
	end

Skyway_Clinic_EventScript_OldPilot_Seal2::
	msgbox Skyway_Clinic_Text_OldPilotSeal2, MSGBOX_NPC
	end

Skyway_Clinic_Text_OldPilotBurn2:
	.string "SKYE took her plane up the day\n"
	.string "the CORE burned. Flew right over\l"
	.string "it. Said she had to see it go.$"

Skyway_Clinic_Text_OldPilotSeal2:
	.string "SKYE's flying again. Mail runs,\n"
	.string "every morning. She says it's the\l"
	.string "first job she ever chose.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
Skyway_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 7
	goto EventScript_AshenChallenger

Skyway_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 7, Skyway_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
Skyway_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
