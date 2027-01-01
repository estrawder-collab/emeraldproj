@ Ashen Requiem: FIELD SKETCHES (tools/ashen/gen_sketch.py). NATURALIST WYNNE, the DOCKERS' HALL, Saltgate.
EventScript_AshenSketch::
	lock
	faceplayer
	goto_if_unset FLAG_DAILY_ASHEN_SKETCH, EventScript_AshenSketch_Ask
	msgbox EventScript_AshenSketch_Text_Tomorrow, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_Ask::
	call_if_set FLAG_REQUIEM_BURN, EventScript_AshenSketch_Burn
	call_if_set FLAG_REQUIEM_SEAL, EventScript_AshenSketch_Seal
	special AshenSketchToday
	goto_if_eq VAR_RESULT, 0xFF, EventScript_AshenSketch_None
	copyvar VAR_0x8004, VAR_RESULT
	msgbox EventScript_AshenSketch_Text_Today, MSGBOX_DEFAULT
	special AshenSketchPartyHas
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenSketch_NotHere
	msgbox EventScript_AshenSketch_Text_Drawing, MSGBOX_DEFAULT
	setflag FLAG_DAILY_ASHEN_SKETCH
	special AshenSketchAdd
	copyvar VAR_0x8009, VAR_RESULT
	buffernumberstring STR_VAR_2, VAR_0x8005
	msgbox EventScript_AshenSketch_Text_Done, MSGBOX_DEFAULT
	switch VAR_0x8006
	case 0, EventScript_AshenSketch_Prize0
	case 1, EventScript_AshenSketch_Prize1
	case 2, EventScript_AshenSketch_Prize2
	case 3, EventScript_AshenSketch_Prize3
	case 4, EventScript_AshenSketch_Prize4
	goto EventScript_AshenSketch_Prize5

EventScript_AshenSketch_Prize0::
	giveitem ITEM_RARE_CANDY
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize1::
	giveitem ITEM_PP_UP
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize2::
	giveitem ITEM_NUGGET
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize3::
	giveitem ITEM_RARE_CANDY, 2
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize4::
	giveitem ITEM_ABILITY_CAPSULE
	goto EventScript_AshenSketch_Extra
EventScript_AshenSketch_Prize5::
	giveitem ITEM_BOTTLE_CAP
	goto EventScript_AshenSketch_Extra

EventScript_AshenSketch_Extra::
	goto_if_eq VAR_0x8009, 0, EventScript_AshenSketch_End
	msgbox EventScript_AshenSketch_Text_Extra, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8009, 1, EventScript_AshenSketch_Extra1
	goto_if_eq VAR_0x8009, 2, EventScript_AshenSketch_Extra2
	giveitem ITEM_MASTER_BALL
	goto EventScript_AshenSketch_End
EventScript_AshenSketch_Extra1::
	giveitem ITEM_ABILITY_PATCH
	goto EventScript_AshenSketch_End
EventScript_AshenSketch_Extra2::
	giveitem ITEM_GOLD_BOTTLE_CAP
EventScript_AshenSketch_End::
	release
	end

EventScript_AshenSketch_NotHere::
	msgbox EventScript_AshenSketch_Text_NotHere, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_None::
	msgbox EventScript_AshenSketch_Text_None, MSGBOX_DEFAULT
	release
	end

EventScript_AshenSketch_Burn::
	msgbox EventScript_AshenSketch_Text_Burn, MSGBOX_DEFAULT
	return

EventScript_AshenSketch_Seal::
	msgbox EventScript_AshenSketch_Text_Seal, MSGBOX_DEFAULT
	return

EventScript_AshenSketch_Text_Today:
	.string "I'm WYNNE. I draw for the LANTERN\n"
	.string "PRESS: a field guide to the new\l"
	.string "kinds.\p"
	.string "Today's page wants a {STR_VAR_1},\n"
	.string "or anything in its line. Have you\l"
	.string "one with you?$"

EventScript_AshenSketch_Text_Drawing:
	.string "Oh, hold still... there. The\n"
	.string "ridge of the back, the way it\l"
	.string "stands.\p"
	.string "Nobody drew these before the\n"
	.string "ASHFALL. Nobody had the chance.\p"
	.string "My notes go in your POKéDEX as\n"
	.string "well. Press SELECT on its page\l"
	.string "for what HALCYON's entry leaves\l"
	.string "out.$"

EventScript_AshenSketch_Text_Done:
	.string "That's {STR_VAR_2} pages now.\n"
	.string "Take this for your trouble.$"

EventScript_AshenSketch_Text_Extra:
	.string "And the PRESS sent a little\n"
	.string "something for every few pages.\l"
	.string "Here.$"

EventScript_AshenSketch_Text_NotHere:
	.string "Not in your party? Bring one in\n"
	.string "your team and I'll draw it. I'm\l"
	.string "here all day.$"

EventScript_AshenSketch_Text_Tomorrow:
	.string "Today's page is drawn. Come back\n"
	.string "tomorrow: there's always another\l"
	.string "one to sketch.$"

EventScript_AshenSketch_Text_None:
	.string "I'm WYNNE. I draw the new kinds\n"
	.string "for the LANTERN PRESS's field\l"
	.string "guide.\p"
	.string "Catch one of them, the ones\n"
	.string "HAWSER on the quay talks about,\l"
	.string "and show me. I'll draw it.\p"
	.string "Whatever you catch, my notes on\n"
	.string "it are in your POKéDEX. Press\l"
	.string "SELECT on its page.$"

EventScript_AshenSketch_Text_Burn:
	.string "Since the burn the guide has a\n"
	.string "new chapter: what lives in the\l"
	.string "ash. I mean to finish it.$"

EventScript_AshenSketch_Text_Seal:
	.string "Since the seal the PRESS wants\n"
	.string "the guide for schools. Children\l"
	.string "should know these by name.$"

