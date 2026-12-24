@ Ashen Requiem: the PIRATE RADIO (tools/ashen/gen_radio.py).
EventScript_AshenRadio::
	lockall
	playse SE_PC_LOGIN
	msgbox AshenRadio_Text_Tune, MSGBOX_DEFAULT
	goto_if_lt VAR_ASHEN_STORY, 39, AshenRadio_Skip12
	goto_if_unset FLAG_REQUIEM_SEAL, AshenRadio_Skip12
	msgbox AshenRadio_Text_B12, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip12:
	goto_if_lt VAR_ASHEN_STORY, 39, AshenRadio_Skip11
	goto_if_unset FLAG_REQUIEM_BURN, AshenRadio_Skip11
	msgbox AshenRadio_Text_B11, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip11:
	goto_if_lt VAR_ASHEN_STORY, 37, AshenRadio_Skip10
	msgbox AshenRadio_Text_B10, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip10:
	goto_if_lt VAR_ASHEN_STORY, 35, AshenRadio_Skip9
	msgbox AshenRadio_Text_B9, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip9:
	goto_if_lt VAR_ASHEN_STORY, 31, AshenRadio_Skip8
	msgbox AshenRadio_Text_B8, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip8:
	goto_if_lt VAR_ASHEN_STORY, 27, AshenRadio_Skip7
	msgbox AshenRadio_Text_B7, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip7:
	goto_if_lt VAR_ASHEN_STORY, 24, AshenRadio_Skip6
	msgbox AshenRadio_Text_B6, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip6:
	goto_if_lt VAR_ASHEN_STORY, 21, AshenRadio_Skip5
	msgbox AshenRadio_Text_B5, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip5:
	goto_if_lt VAR_ASHEN_STORY, 17, AshenRadio_Skip4
	msgbox AshenRadio_Text_B4, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip4:
	goto_if_lt VAR_ASHEN_STORY, 14, AshenRadio_Skip3
	msgbox AshenRadio_Text_B3, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip3:
	goto_if_lt VAR_ASHEN_STORY, 11, AshenRadio_Skip2
	msgbox AshenRadio_Text_B2, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip2:
	goto_if_lt VAR_ASHEN_STORY, 8, AshenRadio_Skip1
	msgbox AshenRadio_Text_B1, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip1:
	goto_if_lt VAR_ASHEN_STORY, 0, AshenRadio_Skip0
	msgbox AshenRadio_Text_B0, MSGBOX_DEFAULT
	goto AshenRadio_End
AshenRadio_Skip0:
AshenRadio_End:
	msgbox AshenRadio_Text_Off, MSGBOX_DEFAULT
	releaseall
	end

AshenRadio_Text_Tune:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You turn the dial through the\n"
	.string "static...$"

AshenRadio_Text_Off:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The broadcast dissolves back into\n"
	.string "static.$"

AshenRadio_Text_B0:
	.string "...this is LANTERN 88, the\n"
	.string "station HALCYON says doesn't\l"
	.string "exist.\p"
	.string "Tonight, RUSTLINE: eviction\n"
	.string "notices on every car by the\l"
	.string "depot. If they knock, you don't\l"
	.string "have to open.$"

AshenRadio_Text_B1:
	.string "LANTERN 88. Farmers on the\n"
	.string "WITHERED WALK say HALCYON crews\l"
	.string "are scraping the topsoil into\l"
	.string "sealed trucks.\p"
	.string "Ask yourself why anyone seals\n"
	.string "dirt.$"

AshenRadio_Text_B2:
	.string "LANTERN 88. Somebody in\n"
	.string "GARDENSHADE finally ran the soil.\l"
	.string "It isn't burnt.\p"
	.string "Look the word up yourselves:\n"
	.string "RADIATION.$"

AshenRadio_Text_B3:
	.string "LANTERN 88. THE KILN's furnaces\n"
	.string "burned all night again. A\l"
	.string "listener counted forty crates.\p"
	.string "HALCYON says old furniture.\n"
	.string "Furniture doesn't need a lead\l"
	.string "lining.$"

AshenRadio_Text_B4:
	.string "LANTERN 88. The PRESS has a\n"
	.string "manifest. Dates, crates,\l"
	.string "signatures. We're printing it.\p"
	.string "If this station goes quiet,\n"
	.string "you'll know why.$"

AshenRadio_Text_B5:
	.string "LANTERN 88. BRINEWORKS, the tower\n"
	.string "water tastes of metal again. Boil\l"
	.string "it. Then boil it again.\p"
	.string "And stay off the PURIFICATION\n"
	.string "TOWER's stairs. The COVENANT has\l"
	.string "been up there.$"

AshenRadio_Text_B6:
	.string "LANTERN 88. The OLD QUARTER bells\n"
	.string "rang 412 times last night. One\l"
	.string "for each name.\p"
	.string "Some of you counted along. We\n"
	.string "know. We did too.$"

AshenRadio_Text_B7:
	.string "LANTERN 88. The Director's car\n"
	.string "came off the SKYWAY line. HALCYON\l"
	.string "calls it a maintenance error.\p"
	.string "Funny. That's what they called\n"
	.string "the ASHFALL.$"

AshenRadio_Text_B8:
	.string "LANTERN 88. Somebody walked into\n"
	.string "the SPIRE today and walked out\l"
	.string "with papers.\p"
	.string "We don't say names on air. But\n"
	.string "thank you.$"

AshenRadio_Text_B9:
	.string "LANTERN 88. The CORE road is\n"
	.string "closed and the cement trucks are\l"
	.string "lined up to the rim.\p"
	.string "Whoever's up there tonight: we're\n"
	.string "listening.$"

AshenRadio_Text_B10:
	.string "LANTERN 88. No news tonight. The\n"
	.string "CHAMPION's room heard enough for\l"
	.string "one year.\p"
	.string "Just music. For the 412.$"

AshenRadio_Text_B11:
	.string "LANTERN 88. The fire's lit. Some\n"
	.string "of you are cheering and some of\l"
	.string "you are crying, and both are\l"
	.string "allowed.\p"
	.string "This station stays on air either\n"
	.string "way. That's the only promise we\l"
	.string "make.$"

AshenRadio_Text_B12:
	.string "LANTERN 88. The CORE is under the\n"
	.string "stone. For the first time in\l"
	.string "eight years, the counters in\l"
	.string "GARDENSHADE read low.\p"
	.string "Go outside tonight. The sky is\n"
	.string "just the sky.$"

