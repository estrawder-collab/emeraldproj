@ Ashen Requiem: Gardenshade clinic (Pokemon Center layout). Union Room check is disabled globally.

Gardenshade_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_Clinic_OnTransition
	.byte 0

Gardenshade_Clinic_OnTransition:
	call Gardenshade_Clinic_EventScript_ChallengerShow
	setrespawn HEAL_LOCATION_GARDENSHADE_CLINIC
	end

Gardenshade_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_GARDENSHADE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Gardenshade_Clinic_EventScript_Patient::
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_Clinic_EventScript_Patient_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_Clinic_EventScript_Patient_Seal2  @ requiem2
	msgbox Gardenshade_Clinic_Text_Patient, MSGBOX_NPC
	end

Gardenshade_Clinic_Text_Patient:
	.string "I worked one shift on the soil\n"
	.string "trucks. Just one.\p"
	.string "My hair's been coming out in\n"
	.string "clumps ever since.\p"
	.string "HALCYON's doctor says it's\n"
	.string "stress.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Gardenshade_Clinic_EventScript_Patient_Burn2::
	msgbox Gardenshade_Clinic_Text_PatientBurn2, MSGBOX_NPC
	end

Gardenshade_Clinic_EventScript_Patient_Seal2::
	msgbox Gardenshade_Clinic_Text_PatientSeal2, MSGBOX_NPC
	end

Gardenshade_Clinic_Text_PatientBurn2:
	.string "The HALCYON doctor's gone. The\n"
	.string "Covenant medic says it was never\l"
	.string "stress.\p"
	.string "At least somebody said it.$"

Gardenshade_Clinic_Text_PatientSeal2:
	.string "They found my shift on the\n"
	.string "soil-truck logs. The city's\l"
	.string "paying for my treatment.\p"
	.string "My hair's coming back grey. I'll\n"
	.string "take grey.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
Gardenshade_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 2
	goto EventScript_AshenChallenger

Gardenshade_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 2, Gardenshade_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
Gardenshade_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
