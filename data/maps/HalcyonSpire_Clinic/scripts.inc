@ Ashen Requiem: Halcyon Spire clinic (Pokemon Center layout).

HalcyonSpire_Clinic_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonSpire_Clinic_OnTransition
	.byte 0

HalcyonSpire_Clinic_OnTransition:
	call HalcyonSpire_Clinic_EventScript_ChallengerShow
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
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Clinic_EventScript_Patient_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Clinic_EventScript_Patient_Seal2  @ requiem2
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

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HalcyonSpire_Clinic_EventScript_Patient_Burn2::
	msgbox HalcyonSpire_Clinic_Text_PatientBurn2, MSGBOX_NPC
	end

HalcyonSpire_Clinic_EventScript_Patient_Seal2::
	msgbox HalcyonSpire_Clinic_Text_PatientSeal2, MSGBOX_NPC
	end

HalcyonSpire_Clinic_Text_PatientBurn2:
	.string "They sent half the medicine to\n"
	.string "the KILN. Took the shelves with\l"
	.string "it. I'm not complaining.$"

HalcyonSpire_Clinic_Text_PatientSeal2:
	.string "Every clinic gets the same\n"
	.string "medicine now. The KILN got\l"
	.string "bandages AND prayers, plus\l"
	.string "everything we have.$"

@ <<< requiem towns 2

@ >>> champion (tools/ashen/gen_strays.py)
HalcyonSpire_Clinic_EventScript_Challenger::
	setvar VAR_0x8008, 8
	goto EventScript_AshenChallenger

HalcyonSpire_Clinic_EventScript_ChallengerShow::
	setflag FLAG_TEMP_11
	specialvar VAR_RESULT, AshenChallengerToday
	goto_if_ne VAR_RESULT, 8, HalcyonSpire_Clinic_EventScript_ChallengerShowEnd
	clearflag FLAG_TEMP_11
HalcyonSpire_Clinic_EventScript_ChallengerShowEnd::
	return
@ <<< champion
