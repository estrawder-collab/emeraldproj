@ Ashen Requiem: Saltgate's clinic, standing in for a Pokemon Center.

SaltgateDocks_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SaltgateDocks_Clinic_OnTransition
	.byte 0

SaltgateDocks_Clinic_OnTransition:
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
	msgbox SaltgateDocks_Clinic_Text_Patient, MSGBOX_NPC
	end

SaltgateDocks_Clinic_EventScript_Mother::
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
