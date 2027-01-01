@ Ashen Requiem: THE COLOR WALL (tools/ashen/gen_mural.py). VAR_ASHEN_MURAL: painted 0-5, done 14, started 15.

EventScript_AshenMuralLuce::
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenMuralLuceDone
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenMuralLuceLook
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox AshenMural_TextIntro, MSGBOX_DEFAULT
EventScript_AshenMuralLuceLook::
	setvar VAR_0x8009, 0
EventScript_AshenMuralLuceNext::
	special AshenMuralFind
	goto_if_eq VAR_RESULT, 0, EventScript_AshenMuralLucePaint0
	goto_if_eq VAR_RESULT, 1, EventScript_AshenMuralLucePaint1
	goto_if_eq VAR_RESULT, 2, EventScript_AshenMuralLucePaint2
	goto_if_eq VAR_RESULT, 3, EventScript_AshenMuralLucePaint3
	goto_if_eq VAR_RESULT, 4, EventScript_AshenMuralLucePaint4
	goto_if_eq VAR_RESULT, 5, EventScript_AshenMuralLucePaint5
	goto EventScript_AshenMuralLuceNone
	end

EventScript_AshenMuralLucePaint0::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 0
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint0, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_FIRE_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLucePaint1::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 1
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint1, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_THUNDER_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLucePaint2::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 2
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint2, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_LEAF_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLucePaint3::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 3
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint3, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_WATER_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLucePaint4::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 4
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint4, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_MOON_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLucePaint5::
	msgbox AshenMural_TextSaw, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 5
	special AshenBitSet
	playse SE_SUCCESS
	msgbox AshenMural_TextPaint5, MSGBOX_DEFAULT
	setvar VAR_0x8009, 1
	giveitem ITEM_DUSK_STONE
	goto EventScript_AshenMuralLuceNext
	end

EventScript_AshenMuralLuceNone::
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 6, EventScript_AshenMuralLuceAll
	goto_if_eq VAR_0x8009, 1, EventScript_AshenMuralLuceMore
	special AshenMuralMissing
	msgbox AshenMural_TextNeed, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint0
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint1
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint2
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint3
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint4
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenMuralLuceHint5
	release
	end

EventScript_AshenMuralLuceHint0::
	msgbox AshenMural_TextHint0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceHint1::
	msgbox AshenMural_TextHint1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceHint2::
	msgbox AshenMural_TextHint2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceHint3::
	msgbox AshenMural_TextHint3, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceHint4::
	msgbox AshenMural_TextHint4, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceHint5::
	msgbox AshenMural_TextHint5, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceMore::
	special AshenMuralMissing
	msgbox AshenMural_TextMore, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceAll::
	msgbox AshenMural_TextAll, MSGBOX_DEFAULT
	givemon SPECIES_KECLEON, 30, ITEM_SILK_SCARF
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_AshenMuralLuceNoRoom
	setvar VAR_0x8005, VAR_ASHEN_MURAL
	setvar VAR_0x8004, 14
	special AshenBitSet
	playfanfare MUS_OBTAIN_ITEM
	message AshenMural_TextGotKecleon
	waitmessage
	waitfanfare
	msgbox AshenMural_TextAfterAll, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceNoRoom::
	msgbox AshenMural_TextNoRoom, MSGBOX_DEFAULT
	release
	end

EventScript_AshenMuralLuceDone::
	msgbox AshenMural_TextDone, MSGBOX_DEFAULT
	release
	end

AshenMural_TextIntro:
	.string "LUCE: Mind the wet primer. I\n"
	.string "painted shop signs, before the\l"
	.string "ASHFALL. Half the awnings in\l"
	.string "CINDERHALL were mine.\p"
	.string "LUCE: I'm putting the city back\n"
	.string "on this car the way it looked the\l"
	.string "night before. Grey, brown, black\l"
	.string "and white I can have for free.\l"
	.string "The ash gives me those.\p"
	.string "LUCE: The other colors I've lost.\n"
	.string "I can't mix them from memory any\l"
	.string "more. I need to see them. RED,\l"
	.string "YELLOW, GREEN, BLUE, PINK and\l"
	.string "PURPLE.\p"
	.string "LUCE: Bring me a POKéMON in a\n"
	.string "color I'm missing. Keep it in\l"
	.string "your party and let me look at it.\l"
	.string "I'll pay in stones. I've got a\l"
	.string "whole box of them nobody wants.$"

AshenMural_TextSaw:
	.string "LUCE: Hold still... Look at that\n"
	.string "{STR_VAR_1}. That's {STR_VAR_2}.\l"
	.string "That's exactly it.$"

AshenMural_TextPaint0:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of RED and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextPaint1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of YELLOW and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextPaint2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of GREEN and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextPaint3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of BLUE and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextPaint4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of PINK and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextPaint5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE mixes a pot of PURPLE and\n"
	.string "paints it onto the boxcar.\p"
	.string "LUCE: There. Take this for your\n"
	.string "trouble.$"

AshenMural_TextNeed:
	.string "LUCE: Nobody in your party I\n"
	.string "haven't painted already. I still\l"
	.string "need {STR_VAR_2}.$"

AshenMural_TextHint0:
	.string "LUCE: RED: every MAGIKARP in the\n"
	.string "canal is red, and the FURNACE\l"
	.string "TUNNELS under the KILN run hot\l"
	.string "with red ones.$"

AshenMural_TextHint1:
	.string "LUCE: YELLOW: little yellow\n"
	.string "sparks crawl the girders of the\l"
	.string "OLD RAIL BRIDGE.$"

AshenMural_TextHint2:
	.string "LUCE: GREEN: the lily pads on\n"
	.string "WITHERED WALK's pond aren't all\l"
	.string "lily pads.$"

AshenMural_TextHint3:
	.string "LUCE: BLUE: the bollards on the\n"
	.string "SALTGATE quay walk off when\l"
	.string "nobody's looking. Blue ones.$"

AshenMural_TextHint4:
	.string "LUCE: PINK: there's a pink\n"
	.string "dreamer out on the OLD HIGHWAY,\l"
	.string "past the GLASSFIELDS. Pink is the\l"
	.string "rare one.$"

AshenMural_TextHint5:
	.string "LUCE: PURPLE: the SALTGATE\n"
	.string "gutters grow purple sludge that\l"
	.string "moves. Go and look, if you can\l"
	.string "stand the smell.$"

AshenMural_TextMore:
	.string "LUCE: That's all you've brought\n"
	.string "me today. Still missing:\l"
	.string "{STR_VAR_2}.$"

AshenMural_TextAll:
	.string "LUCE: Six colors. Stand back,\n"
	.string "look at it. That's the street I\l"
	.string "grew up on. The tram ran on time,\l"
	.string "and the fountain had blossom in\l"
	.string "it every spring.\p"
	.string "LUCE: I've got one more thing for\n"
	.string "you. It lived in my shop and\l"
	.string "changed color to match whatever\l"
	.string "sign I was painting. It's been\l"
	.string "grey for eight years. Maybe you\l"
	.string "can change that.$"

AshenMural_TextGotKecleon:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUCE's KECLEON joined you!$"

AshenMural_TextAfterAll:
	.string "LUCE: Now go and find the real\n"
	.string "colors. They're out there, under\l"
	.string "the ash.$"

AshenMural_TextNoRoom:
	.string "LUCE: Your party is full. Make\n"
	.string "room and come back. It'll wait.\l"
	.string "It's good at blending in.$"

AshenMural_TextDone:
	.string "LUCE: People from the yard come\n"
	.string "and stand in front of it. Some of\l"
	.string "them cry. That's a good review,\l"
	.string "in my trade.$"

