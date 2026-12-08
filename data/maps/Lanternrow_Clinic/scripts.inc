@ Ashen Requiem: Lanternrow clinic (Pokemon Center layout).

Lanternrow_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_Clinic_OnTransition
	.byte 0

Lanternrow_Clinic_OnTransition:
	setrespawn HEAL_LOCATION_LANTERNROW_CLINIC
	end

Lanternrow_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_LANTERN_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Lanternrow_Clinic_EventScript_Patron::
	msgbox Lanternrow_Clinic_Text_Patron, MSGBOX_NPC
	end

Lanternrow_Clinic_Text_Patron:
	.string "I sing at the lantern hall every\n"
	.string "night. Smoke's hard on the voice.\p"
	.string "The nurse here doesn't ask who\n"
	.string "you work for. That's rare.$"
