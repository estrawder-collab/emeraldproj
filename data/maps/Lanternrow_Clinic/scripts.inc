@ Ashen Requiem: Lanternrow clinic (Pokemon Center layout).

Lanternrow_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lanternrow_Clinic_OnTransition
	.byte 0

Lanternrow_Clinic_OnTransition:
	call Lanternrow_Clinic_EventScript_ChallengerShow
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
	goto_if_set FLAG_REQUIEM_BURN, Lanternrow_Clinic_EventScript_Patron_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Lanternrow_Clinic_EventScript_Patron_Seal2  @ requiem2
	msgbox Lanternrow_Clinic_Text_Patron, MSGBOX_NPC
	end

Lanternrow_Clinic_Text_Patron:
	.string "I sing at the lantern hall every\n"
	.string "night. Smoke's hard on the voice.\p"
	.string "The nurse here doesn't ask who\n"
	.string "you work for. That's rare.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Lanternrow_Clinic_EventScript_Patron_Burn2::
	msgbox Lanternrow_Clinic_Text_PatronBurn2, MSGBOX_NPC
	end

Lanternrow_Clinic_EventScript_Patron_Seal2::
	msgbox Lanternrow_Clinic_Text_PatronSeal2, MSGBOX_NPC
	end

Lanternrow_Clinic_Text_PatronBurn2:
	.string "The lantern hall sings fire songs\n"
	.string "now. Hard on the voice. Good for\l"
	.string "the heart.$"

Lanternrow_Clinic_Text_PatronSeal2:
	.string "We sang the four hundred and\n"
	.string "twelve names at the lantern hall.\l"
	.string "It took all night. Nobody left.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
Lanternrow_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 4
	goto EventScript_AshenChallenger

Lanternrow_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 4, Lanternrow_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
Lanternrow_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
