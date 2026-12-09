@ Ashen Requiem: Old Quarter clinic (Pokemon Center layout).

OldQuarter_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldQuarter_Clinic_OnTransition
	.byte 0

OldQuarter_Clinic_OnTransition:
	setrespawn HEAL_LOCATION_OLD_QUARTER_CLINIC
	end

OldQuarter_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_OLDQ_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

OldQuarter_Clinic_EventScript_Widow::
	msgbox OldQuarter_Clinic_Text_Widow, MSGBOX_NPC
	end

OldQuarter_Clinic_Text_Widow:
	.string "My husband was a CORE engineer.\n"
	.string "HALCYON sent a letter. It said\l"
	.string "“human error.”\p"
	.string "He never made an error in his\n"
	.string "life. Not one.$"
