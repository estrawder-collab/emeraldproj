@ Ashen Requiem: THE ASHFALL VIGIL (tools/ashen/gen_ashfall_day.py)

EventScript_AshenAshfallCandle::
	msgbox AshenAshfall_Text_Candle, MSGBOX_SIGN
	end

AshenAshfall_Text_Candle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A candle in a jar, burning\n"
	.string "steadily. A card under it reads:\l"
	.string "FOR THE FOUR HUNDRED AND TWELVE.$"

AshenNews_Ashfall::
	msgbox AshenNews_Text_Ashfall, MSGBOX_DEFAULT
	goto AshenNews_Code

AshenNews_Text_Ashfall:
	.string "MEMORIAL EDITION! The LANTERN\n"
	.string "PRESS prints every name today,\l"
	.string "all four hundred and twelve,\l"
	.string "front to back!\p"
	.string "No price on it. Just take one and\n"
	.string "read it. That's all the PRESS\l"
	.string "asks.$"

