@ Ashen Requiem: Gardenshade clinic (Pokemon Center layout). Union Room check is disabled globally.

Gardenshade_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_Clinic_OnTransition
	.byte 0

Gardenshade_Clinic_OnTransition:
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
	msgbox Gardenshade_Clinic_Text_Patient, MSGBOX_NPC
	end

Gardenshade_Clinic_Text_Patient:
	.string "I worked one shift on the soil\n"
	.string "trucks. Just one.\p"
	.string "My hair's been coming out in\n"
	.string "clumps ever since.\p"
	.string "HALCYON's doctor says it's\n"
	.string "stress.$"
