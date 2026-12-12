@ Ashen Requiem postgame: the Spillway (own layout, gen_spillway.py), where the CORE's cooling outflow falls into Halcyon
@ Bay. Climb the falls with the GRAPPLE WINCH; Suicune drinks at the spillway head in front of the old tunnel mouth.
@ The tunnel (12,0) and the clinic door (28,6) have no warps: the mouth is made solid on load, the medic stands
@ in the doorway.
Spillway_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Spillway_OnLoad
	.byte 0

Spillway_OnLoad:
	setmetatile 12, 0, 167, TRUE
	end

Spillway_EventScript_Suicune::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SUICUNE, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_SUICUNE, 70
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Spillway_EventScript_SuicuneCaught
	msgbox Spillway_Text_SuicuneStays, MSGBOX_DEFAULT
	release
	end

Spillway_EventScript_SuicuneCaught::
	setflag FLAG_ASHEN_SUICUNE_CAUGHT
	goto Common_EventScript_RemoveStaticPokemon
	end

Spillway_EventScript_Medic::
	lock
	faceplayer
	msgbox Spillway_Text_Medic, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox Spillway_Text_MedicDone, MSGBOX_DEFAULT
	release
	end

Spillway_EventScript_HeadSign::
	msgbox Spillway_Text_HeadSign, MSGBOX_SIGN
	end

Spillway_EventScript_OutflowSign::
	msgbox Spillway_Text_OutflowSign, MSGBOX_SIGN
	end

Spillway_Text_SuicuneStays:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SUICUNE shook the water from its\n"
	.string "mane and went back to drinking.$"

Spillway_Text_Medic:
	.string "LANTERN PRESS MEDIC: The clinic's\n"
	.string "been shut since the CORE.\p"
	.string "I still keep a kit, though.\n"
	.string "Let me see your POKéMON.$"

Spillway_Text_MedicDone:
	.string "There. Good as new.\p"
	.string "Careful near the top. Whatever\n"
	.string "drinks up there doesn't like\l"
	.string "company.$"

Spillway_Text_HeadSign:
	.string "SPILLWAY HEAD\n"
	.string "CORE COOLING OUTFLOW 3\p"
	.string "Tunnel closed by order of\n"
	.string "HALCYON SECURITY.$"

Spillway_Text_OutflowSign:
	.string "THE SPILLWAY\p"
	.string "The water that cooled the CORE\n"
	.string "runs out to HALCYON BAY here.$"
