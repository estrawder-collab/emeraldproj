@ Ashen Requiem: Skyway clinic (Pokemon Center layout).

Skyway_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Skyway_Clinic_OnTransition
	.byte 0

Skyway_Clinic_OnTransition:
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
	msgbox Skyway_Clinic_Text_OldPilot, MSGBOX_NPC
	end

Skyway_Clinic_EventScript_Girl::
	msgbox Skyway_Clinic_Text_Girl, MSGBOX_NPC
	end

Skyway_Clinic_Text_OldPilot:
	.string "I flew cargo for HALCYON, same as\n"
	.string "SKYE. She flew the Director.\p"
	.string "The night of the CORE, she was\n"
	.string "in the air. She came back down\l"
	.string "and never went up again.\p"
	.string "Never said why.$"

Skyway_Clinic_Text_Girl:
	.string "The wind up here makes my lungs\n"
	.string "feel better. The doctor says\l"
	.string "that's just in my head.\p"
	.string "I'll take it anyway.$"
