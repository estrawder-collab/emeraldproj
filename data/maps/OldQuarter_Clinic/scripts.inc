@ Ashen Requiem: Old Quarter clinic (Pokemon Center layout).

OldQuarter_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldQuarter_Clinic_OnTransition
	.byte 0

OldQuarter_Clinic_OnTransition:
	call OldQuarter_Clinic_EventScript_ChallengerShow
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
	goto_if_set FLAG_REQUIEM_BURN, OldQuarter_Clinic_EventScript_Widow_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, OldQuarter_Clinic_EventScript_Widow_Seal2  @ requiem2
	msgbox OldQuarter_Clinic_Text_Widow, MSGBOX_NPC
	end

OldQuarter_Clinic_Text_Widow:
	.string "My husband was a CORE engineer.\n"
	.string "HALCYON sent a letter. It said\l"
	.string "“human error.”\p"
	.string "He never made an error in his\n"
	.string "life. Not one.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

OldQuarter_Clinic_EventScript_Widow_Burn2::
	msgbox OldQuarter_Clinic_Text_WidowBurn2, MSGBOX_NPC
	end

OldQuarter_Clinic_EventScript_Widow_Seal2::
	msgbox OldQuarter_Clinic_Text_WidowSeal2, MSGBOX_NPC
	end

OldQuarter_Clinic_Text_WidowBurn2:
	.string "Human error, they wrote. The fire\n"
	.string "took the letter. I didn't try to\l"
	.string "save it.$"

OldQuarter_Clinic_Text_WidowSeal2:
	.string "The PRESS printed the control\n"
	.string "log. It wasn't human error. It\l"
	.string "was one human.\p"
	.string "I framed the page.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
OldQuarter_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 6
	goto EventScript_AshenChallenger

OldQuarter_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 6, OldQuarter_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
OldQuarter_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
