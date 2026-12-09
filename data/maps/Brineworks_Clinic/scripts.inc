@ Ashen Requiem: Brineworks clinic (Pokemon Center layout).

Brineworks_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Brineworks_Clinic_OnTransition
	.byte 0

Brineworks_Clinic_OnTransition:
	setrespawn HEAL_LOCATION_BRINEWORKS_CLINIC
	end

Brineworks_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_BRINE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Brineworks_Clinic_EventScript_Patient::
	msgbox Brineworks_Clinic_Text_Patient, MSGBOX_NPC
	end

Brineworks_Clinic_Text_Patient:
	.string "I got a tummy ache from the\n"
	.string "water. Now I only drink from the\l"
	.string "bottles the twins hand out.$"
