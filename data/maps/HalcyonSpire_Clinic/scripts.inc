@ Ashen Requiem: Halcyon Spire clinic (Pokemon Center layout).

HalcyonSpire_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonSpire_Clinic_OnTransition
	.byte 0

HalcyonSpire_Clinic_OnTransition:
	setrespawn HEAL_LOCATION_HALCYON_SPIRE_CLINIC
	end

HalcyonSpire_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_SPIRE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

HalcyonSpire_Clinic_EventScript_Patient::
	msgbox HalcyonSpire_Clinic_Text_Patient, MSGBOX_NPC
	end

HalcyonSpire_Clinic_EventScript_Aide::
	msgbox HalcyonSpire_Clinic_Text_Aide, MSGBOX_NPC
	end

HalcyonSpire_Clinic_Text_Patient:
	.string "This clinic has every medicine in\n"
	.string "the city. The KILN clinic has\l"
	.string "bandages and prayers.\p"
	.string "I used to think that was fair.$"

HalcyonSpire_Clinic_Text_Aide:
	.string "We treat anyone with a HALCYON\n"
	.string "resident card. Oh, you don't have\l"
	.string "one? ...I'll pretend I didn't see.$"
