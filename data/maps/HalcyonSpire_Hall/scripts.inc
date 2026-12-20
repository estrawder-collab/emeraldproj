@ Ashen Requiem: STAFF CANTEEN, HalcyonSpire (tools/ashen/gen_halls.py; the people here are moved in from the street).

HalcyonSpire_Hall_MapScripts::
	.byte 0

HalcyonSpire_Hall_EventScript_Notice::
	msgbox HalcyonSpire_Hall_Text_Notice, MSGBOX_SIGN
	end

HalcyonSpire_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STAFF CANTEEN. HALCYON STAFF\n"
	.string "CANTEEN. Today: SOUP. Notice:\l"
	.string "staff will not discuss the CORE\l"
	.string "with the public.$"
