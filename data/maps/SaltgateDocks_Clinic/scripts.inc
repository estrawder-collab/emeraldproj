@ Ashen Requiem: Saltgate's clinic, standing in for a Pokemon Center.

SaltgateDocks_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SaltgateDocks_Clinic_OnTransition
	.byte 0

SaltgateDocks_Clinic_OnTransition:
	call SaltgateDocks_Clinic_EventScript_ChallengerShow
	setrespawn HEAL_LOCATION_SALTGATE_CLINIC
	end

SaltgateDocks_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_SALTGATE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

SaltgateDocks_Clinic_EventScript_Patient::
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_Clinic_EventScript_Patient_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_Clinic_EventScript_Patient_Seal2  @ requiem2
	msgbox SaltgateDocks_Clinic_Text_Patient, MSGBOX_NPC
	end

SaltgateDocks_Clinic_EventScript_Mother::
	goto_if_set FLAG_REQUIEM_BURN, SaltgateDocks_Clinic_EventScript_Mother_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, SaltgateDocks_Clinic_EventScript_Mother_Seal2  @ requiem2
	msgbox SaltgateDocks_Clinic_Text_Mother, MSGBOX_NPC
	end

SaltgateDocks_Clinic_Text_Patient:
	.string "The doctors here treat POKéMON\n"
	.string "for free. People, they charge.\p"
	.string "...Guess that tells you who keeps\n"
	.string "this city running.$"

SaltgateDocks_Clinic_Text_Mother:
	.string "HALCYON paid for this clinic.\n"
	.string "Their logo's on every bandage.\p"
	.string "I'm grateful. I think.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

SaltgateDocks_Clinic_EventScript_Patient_Burn2::
	msgbox SaltgateDocks_Clinic_Text_PatientBurn2, MSGBOX_NPC
	end

SaltgateDocks_Clinic_EventScript_Patient_Seal2::
	msgbox SaltgateDocks_Clinic_Text_PatientSeal2, MSGBOX_NPC
	end

SaltgateDocks_Clinic_Text_PatientBurn2:
	.string "They treat people for free now,\n"
	.string "same as POKéMON. The Covenant\l"
	.string "pays for it in ash-bricks,\l"
	.string "somehow.$"

SaltgateDocks_Clinic_Text_PatientSeal2:
	.string "The city runs this clinic now.\n"
	.string "People and POKéMON, same queue,\l"
	.string "no charge.\p"
	.string "Took eight years and a funeral.$"


SaltgateDocks_Clinic_EventScript_Mother_Burn2::
	msgbox SaltgateDocks_Clinic_Text_MotherBurn2, MSGBOX_NPC
	end

SaltgateDocks_Clinic_EventScript_Mother_Seal2::
	msgbox SaltgateDocks_Clinic_Text_MotherSeal2, MSGBOX_NPC
	end

SaltgateDocks_Clinic_Text_MotherBurn2:
	.string "The HALCYON logo's gone from the\n"
	.string "bandages. Somebody burned the\l"
	.string "whole stock in the street.$"

SaltgateDocks_Clinic_Text_MotherSeal2:
	.string "The new bandages are plain white.\n"
	.string "No logo.\p"
	.string "I didn't know I'd been flinching\n"
	.string "at it till it was gone.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
SaltgateDocks_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 0
	goto EventScript_AshenChallenger

SaltgateDocks_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 0, SaltgateDocks_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
SaltgateDocks_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
