@ Ashen Requiem: SafariPreserve_Lakeside (tools/ashen/gen_preserve.py; re-run it rather than editing).
SafariPreserve_Lakeside_MapScripts::
	.byte 0

SafariPreserve_Lakeside_EventScript_Sign::
	msgbox SafariPreserve_Lakeside_Text_Sign, MSGBOX_SIGN
	end

SafariPreserve_Lakeside_EventScript_Hand::
	msgbox SafariPreserve_Lakeside_Text_Hand, MSGBOX_NPC
	end

SafariPreserve_Lakeside_Text_Sign:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BREEDERS' PRESERVE: THE\n"
	.string "LAKESIDE. The water's clean.\l"
	.string "GIDEON tested it twice.$"
SafariPreserve_Lakeside_Text_Hand:
	.string "I've fished this lake since I was\n"
	.string "a boy. Before the ASHFALL you\l"
	.string "couldn't hear yourself think for\l"
	.string "the frogs.\p"
	.string "There's a big gentle one grazing\n"
	.string "out by the island. Grows its own\l"
	.string "garden on its back.$"
