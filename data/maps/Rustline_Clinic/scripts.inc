@ Ashen Requiem: Rustline clinic (Pokemon Center layout). Union Room check is disabled globally.

Rustline_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rustline_Clinic_OnTransition
	.byte 0

Rustline_Clinic_OnTransition:
	call Rustline_Clinic_EventScript_ChallengerShow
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
	goto_if_set FLAG_REQUIEM_BURN, Rustline_Clinic_EventScript_Mechanic_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Rustline_Clinic_EventScript_Mechanic_Seal2  @ requiem2
	msgbox Rustline_Clinic_Text_Mechanic, MSGBOX_NPC
	end

Rustline_Clinic_Text_Mechanic:
	.string "The healing machine here is older\n"
	.string "than me. NADIA rebuilt it twice.\p"
	.string "She says it hums in E flat.\n"
	.string "I believe her.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Rustline_Clinic_EventScript_Mechanic_Burn2::
	msgbox Rustline_Clinic_Text_MechanicBurn2, MSGBOX_NPC
	end

Rustline_Clinic_EventScript_Mechanic_Seal2::
	msgbox Rustline_Clinic_Text_MechanicSeal2, MSGBOX_NPC
	end

Rustline_Clinic_Text_MechanicBurn2:
	.string "NADIA rebuilt the healing machine\n"
	.string "again. Third time. Now it hums in\l"
	.string "F sharp. She says that's the\l"
	.string "fire's key.$"

Rustline_Clinic_Text_MechanicSeal2:
	.string "The city sent a new healing\n"
	.string "machine. NADIA took it apart,\l"
	.string "then put the old one back\l"
	.string "together with its parts.\p"
	.string "Still E flat.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
Rustline_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 1
	goto EventScript_AshenChallenger

Rustline_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 1, Rustline_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
Rustline_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
