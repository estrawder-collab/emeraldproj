@ Ashen Requiem: Rustline clinic (Pokemon Center layout). Union Room check is disabled globally.

Rustline_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rustline_Clinic_OnTransition
	.byte 0

Rustline_Clinic_OnTransition:
	setrespawn HEAL_LOCATION_RUSTLINE_CLINIC
	end

Rustline_Clinic_EventScript_Nurse::
	setvar VAR_0x800B, LOCALID_RUSTLINE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Rustline_Clinic_EventScript_Mechanic::
	msgbox Rustline_Clinic_Text_Mechanic, MSGBOX_NPC
	end

Rustline_Clinic_Text_Mechanic:
	.string "The healing machine here is older\n"
	.string "than me. NADIA rebuilt it twice.\p"
	.string "She says it hums in E flat.\n"
	.string "I believe her.$"
