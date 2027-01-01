@ Ashen Requiem: THE WEATHER LOG (tools/ashen/gen_weather_log.py). VAR_ASHEN_WEATHER: read 0-5, paid 8-13, done 14, started 15.

EventScript_AshenWeatherAudra::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraDone
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraPay
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox AshenWeather_TextIntro, MSGBOX_DEFAULT
	release
	end

EventScript_AshenWeatherAudraPay::
	setvar VAR_0x8009, 0
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip0
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip0
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 8
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot0, MSGBOX_DEFAULT
	giveitem ITEM_HEAT_ROCK
EventScript_AshenWeatherAudraSkip0::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip1
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip1
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 9
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot1, MSGBOX_DEFAULT
	giveitem ITEM_SMOOTH_ROCK
EventScript_AshenWeatherAudraSkip1::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip2
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip2
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 10
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot2, MSGBOX_DEFAULT
	giveitem ITEM_DAMP_ROCK
EventScript_AshenWeatherAudraSkip2::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip3
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip3
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 11
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot3, MSGBOX_DEFAULT
	giveitem ITEM_ICY_ROCK
EventScript_AshenWeatherAudraSkip3::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip4
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip4
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 12
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot4, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
EventScript_AshenWeatherAudraSkip4::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenWeatherAudraSkip5
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenWeatherAudraSkip5
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 13
	special AshenBitSet
	setvar VAR_0x8009, 1
	msgbox AshenWeather_TextGot5, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
EventScript_AshenWeatherAudraSkip5::
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 6, EventScript_AshenWeatherAudraAll
	goto_if_eq VAR_0x8009, 1, EventScript_AshenWeatherAudraPaidSome
	msgbox AshenWeather_TextHint, MSGBOX_DEFAULT
	release
	end

EventScript_AshenWeatherAudraPaidSome::
	msgbox AshenWeather_TextMore, MSGBOX_DEFAULT
	release
	end

EventScript_AshenWeatherAudraAll::
	msgbox AshenWeather_TextAll, MSGBOX_DEFAULT
	givemon SPECIES_CASTFORM_NORMAL, 30, ITEM_MYSTIC_WATER
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_AshenWeatherAudraNoRoom
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 14
	special AshenBitSet
	playfanfare MUS_OBTAIN_ITEM
	message AshenWeather_TextGotCastform
	waitmessage
	waitfanfare
	msgbox AshenWeather_TextAfterAll, MSGBOX_DEFAULT
	release
	end

EventScript_AshenWeatherAudraNoRoom::
	msgbox AshenWeather_TextNoRoom, MSGBOX_DEFAULT
	release
	end

EventScript_AshenWeatherAudraDone::
	msgbox AshenWeather_TextDone, MSGBOX_DEFAULT
	release
	end

AshenWeather_TextIntro:
	.string "AUDRA: You look like someone who\n"
	.string "gets about. I read the wind for\l"
	.string "HALCYON, once. SIGNAL BOX 3 was\l"
	.string "my office.\p"
	.string "AUDRA: The night of the ASHFALL\n"
	.string "the wind blew east, over the\l"
	.string "city. HALCYON's log says west,\l"
	.string "out to sea. They signed off the\l"
	.string "evacuation on that one line.\p"
	.string "AUDRA: My six weather stations\n"
	.string "still stand around the road, and\l"
	.string "every logger kept its card from\l"
	.string "that night. But they're stubborn\l"
	.string "old things. Each one only wakes\l"
	.string "in its own weather.\p"
	.string "AUDRA: The one up this bridge and\n"
	.string "the one on WITHERED WALK wake for\l"
	.string "anyone. The rest... you'll see.\l"
	.string "Bring me the cards.$"

AshenWeather_TextGot0:
	.string "AUDRA: Station 1, the OLD RAIL\n"
	.string "BRIDGE. “03:12.” That's my card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextGot1:
	.string "AUDRA: Station 2, WITHERED WALK.\n"
	.string "“03:20.” That's my card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextGot2:
	.string "AUDRA: Station 3, the\n"
	.string "GLASSFIELDS. “03:31.” That's my\l"
	.string "card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextGot3:
	.string "AUDRA: Station 4, FLOODGATE ROAD.\n"
	.string "“03:40.” That's my card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextGot4:
	.string "AUDRA: Station 5, the BRINEWORKS.\n"
	.string "“03:52.” That's my card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextGot5:
	.string "AUDRA: Station 6, SPIRE ROAD.\n"
	.string "“04:10.” That's my card.“\p"
	.string "AUDRA: Here. It's the least I can\n"
	.string "give you for standing out in it.$"

AshenWeather_TextHint:
	.string "AUDRA: No new cards? The\n"
	.string "GLASSFIELDS logger wants a dust\l"
	.string "storm, FLOODGATE ROAD wants rain,\l"
	.string "the BRINEWORKS wants thunder and\l"
	.string "the SPIRE ROAD camera only opens\l"
	.string "after dark.$"

AshenWeather_TextMore:
	.string "AUDRA: Keep going. Every card\n"
	.string "says the same thing so far. East.$"

AshenWeather_TextAll:
	.string "AUDRA: All six. Every one of them\n"
	.string "says east. The ash came down on\l"
	.string "the city, and HALCYON wrote west\l"
	.string "so nobody had to knock on doors.\p"
	.string "AUDRA: The PRESS will have these\n"
	.string "by tonight. And you should have\l"
	.string "her. She lived in the station up\l"
	.string "the bridge. She knows the sky\l"
	.string "better than I do.$"

AshenWeather_TextGotCastform:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}AUDRA's CASTFORM joined you!$"

AshenWeather_TextAfterAll:
	.string "AUDRA: She changes with the\n"
	.string "weather. Keep her out of the ash\l"
	.string "if you can.$"

AshenWeather_TextNoRoom:
	.string "AUDRA: Your team is full. Make\n"
	.string "room and come back for her.$"

AshenWeather_TextDone:
	.string "AUDRA: The PRESS ran the cards on\n"
	.string "the front page: WIND EAST. First\l"
	.string "honest forecast in eight years.$"

