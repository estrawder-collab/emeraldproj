@ Ashen Requiem: DOCKERS' HALL, SaltgateDocks (tools/ashen/gen_halls.py; the people here are moved in from the street).

SaltgateDocks_Hall_MapScripts::
	.byte 0

SaltgateDocks_Hall_EventScript_Notice::
	msgbox SaltgateDocks_Hall_Text_Notice, MSGBOX_SIGN
	end

SaltgateDocks_Hall_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DOCKERS' HALL. SALTGATE DOCKERS'\n"
	.string "UNION, LOCAL 4. Shift board: NO\l"
	.string "SHIFTS. Under it, in chalk: we\l"
	.string "meet anyway.$"
