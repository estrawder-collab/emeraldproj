@ Ashen Requiem postgame: CORE COOLING STACK 2 (tools/ashen/gen_postgame_stack.py; re-run it rather than editing).

CoolingStack_Base_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoolingStack_Base_OnTransition
	.byte 0

CoolingStack_Base_OnTransition:
	setflag FLAG_TEMP_11
	setflag FLAG_TEMP_12
	call_if_set FLAG_REQUIEM_BURN, CoolingStack_Base_EventScript_ShowBurn
	call_if_set FLAG_REQUIEM_SEAL, CoolingStack_Base_EventScript_ShowSeal
	end

CoolingStack_Base_EventScript_ShowBurn::
	clearflag FLAG_TEMP_11
	return

CoolingStack_Base_EventScript_ShowSeal::
	clearflag FLAG_TEMP_12
	return

CoolingStack_Base_EventScript_Medic::
	lock
	faceplayer
	msgbox CoolingStack_Base_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox CoolingStack_Base_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

CoolingStack_Base_EventScript_Board::
	msgbox CoolingStack_Base_Text_Board, MSGBOX_SIGN
	end

CoolingStack_Base_Text_Medic:
	.string "LANTERN PRESS medic. The PRESS\n"
	.string "sent me after the bodies stopped\l"
	.string "being news. Sit down, I'll patch\l"
	.string "you up.$"

CoolingStack_Base_Text_MedicDone:
	.string "Done. Mind the steam up top. It's\n"
	.string "still warm after eight years.$"

CoolingStack_Base_Text_Board:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}“STACK 2 CONDENSER: INSPECTION\n"
	.string "FAILED. INSPECTION FAILED.\l"
	.string "INSPECTION FAILED.” Each line is\l"
	.string "signed off underneath:\l"
	.string "“Acceptable risk. TARRANT, Chief\l"
	.string "Engineer.”$"

CoolingStack_Base_EventScript_Brisk::
	trainerbattle_single TRAINER_STACK_BRISK, CoolingStack_Base_Text_BriskIntro, CoolingStack_Base_Text_BriskDefeat
	msgbox CoolingStack_Base_Text_BriskAfter, MSGBOX_AUTOCLOSE
	end

CoolingStack_Base_Text_BriskIntro:
	.string "The stack breathed for the CORE\n"
	.string "once. MAGDA says it'll breathe\l"
	.string "for us now.$"

CoolingStack_Base_Text_BriskDefeat:
	.string "Damped down...$"

CoolingStack_Base_Text_BriskAfter:
	.string "Go on up. MAGDA's stoking the\n"
	.string "condenser.$"

CoolingStack_Base_EventScript_Ada::
	trainerbattle_single TRAINER_STACK_ADA, CoolingStack_Base_Text_AdaIntro, CoolingStack_Base_Text_AdaDefeat
	msgbox CoolingStack_Base_Text_AdaAfter, MSGBOX_AUTOCLOSE
	end

CoolingStack_Base_Text_AdaIntro:
	.string "I keep the bellows going. One\n"
	.string "good gust and the whole bay sees\l"
	.string "the flame.$"

CoolingStack_Base_Text_AdaDefeat:
	.string "Out of air...$"

CoolingStack_Base_Text_AdaAfter:
	.string "Fire needs air. That's all this\n"
	.string "place ever was: a throat.$"

CoolingStack_Base_EventScript_Cole::
	trainerbattle_single TRAINER_STACK_COLE, CoolingStack_Base_Text_ColeIntro, CoolingStack_Base_Text_ColeDefeat
	msgbox CoolingStack_Base_Text_ColeAfter, MSGBOX_AUTOCLOSE
	end

CoolingStack_Base_Text_ColeIntro:
	.string "Cement crew. HALCYON contract.\n"
	.string "You're not on the list.$"

CoolingStack_Base_Text_ColeDefeat:
	.string "Set too fast...$"

CoolingStack_Base_Text_ColeAfter:
	.string "The CHIEF's on the deck. We pour\n"
	.string "at dusk.$"

CoolingStack_Base_EventScript_Rena::
	trainerbattle_single TRAINER_STACK_RENA, CoolingStack_Base_Text_RenaIntro, CoolingStack_Base_Text_RenaDefeat
	msgbox CoolingStack_Base_Text_RenaAfter, MSGBOX_AUTOCLOSE
	end

CoolingStack_Base_Text_RenaIntro:
	.string "Site engineer. Nothing up there\n"
	.string "you need to see.$"

CoolingStack_Base_Text_RenaDefeat:
	.string "Out of spec...$"

CoolingStack_Base_Text_RenaAfter:
	.string "He signed those inspections. Now\n"
	.string "he wants them under ten feet of\l"
	.string "concrete.$"

