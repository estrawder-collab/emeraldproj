@ Ashen Requiem: SafariPreserve_Wildwood (tools/ashen/gen_preserve.py; re-run it rather than editing).
SafariPreserve_Wildwood_MapScripts::
	.byte 0

SafariPreserve_Wildwood_EventScript_Sign::
	msgbox SafariPreserve_Wildwood_Text_Sign, MSGBOX_SIGN
	end

SafariPreserve_Wildwood_EventScript_Hand::
	msgbox SafariPreserve_Wildwood_Text_Hand, MSGBOX_NPC
	end

SafariPreserve_Wildwood_Text_Sign:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BREEDERS' PRESERVE: THE\n"
	.string "WILDWOOD. Old wood, never cut.\l"
	.string "Quiet steps catch more.$"
SafariPreserve_Wildwood_Text_Hand:
	.string "Shh. There's something with\n"
	.string "leaves for ears that hunts in\l"
	.string "here. Stripes like bark.\p"
	.string "If you stand still long enough,\n"
	.string "the little humming ones come to\l"
	.string "the flowers in the glade.$"
