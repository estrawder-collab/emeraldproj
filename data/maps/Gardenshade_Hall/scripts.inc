@ Ashen Requiem: GROWERS' HALL, Gardenshade (tools/ashen/gen_halls.py; the people here are moved in from the street).

Gardenshade_Hall_MapScripts::
	.byte 0

Gardenshade_Hall_EventScript_Notice::
	msgbox Gardenshade_Hall_Text_Notice, MSGBOX_SIGN
	end

Gardenshade_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}GROWERS' HALL. GARDENSHADE\n"
	.string "GROWERS. HALCYON's PROPERTY\l"
	.string "ACQUIRED notice is pinned upside\l"
	.string "down. Seed swap every Sunday.$"
