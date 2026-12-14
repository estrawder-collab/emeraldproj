@ Ashen Requiem: the ROAMING LEGEND (tools/ashen/gen_roamer.py; re-run it rather than editing)
EventScript_AshenRoamer::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_SEAL, EventScript_AshenRoamerSeal
	playmoncry SPECIES_SPECTRIER, CRY_MODE_ENCOUNTER
	msgbox EventScript_AshenRoamer_Text_Burn, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_SPECTRIER, 70
	goto EventScript_AshenRoamerFight
EventScript_AshenRoamerSeal::
	playmoncry SPECIES_GLASTRIER, CRY_MODE_ENCOUNTER
	msgbox EventScript_AshenRoamer_Text_Seal, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_GLASTRIER, 70
EventScript_AshenRoamerFight::
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_AshenRoamerCaught
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	special AshenRoamerFled
	fadescreen FADE_FROM_BLACK
	msgbox EventScript_AshenRoamer_Text_Fled, MSGBOX_DEFAULT
	release
	end

EventScript_AshenRoamerCaught::
	special AshenRoamerCaught
	removeobject VAR_LAST_TALKED
	setflag FLAG_TEMP_1C
	release
	end

EventScript_AshenRoamer_Text_Burn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A grey horse made of smoke and\n"
	.string "cinders turns to look at you. Its\l"
	.string "eyes burn.$"

EventScript_AshenRoamer_Text_Seal:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A white horse stands in a ring of\n"
	.string "frost. The ash around its hooves\l"
	.string "has frozen solid.$"

EventScript_AshenRoamer_Text_Fled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It bolted off and was gone. The\n"
	.string "DEXNAV will pick up its trail\l"
	.string "again.$"

