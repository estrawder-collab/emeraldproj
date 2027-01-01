@ Ashen Requiem: Spire Road (Route 120 layout). From the Skyway's east edge down through the woods to the Halcyon
@ Spire district (right edge, rows 52-61). Halcyon patrols think the player died on the Skyway.

SpireRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SpireRoad_OnTransitionStray
	.byte 0

SpireRoad_EventScript_Kira::
	trainerbattle_single TRAINER_SPIRE_ROAD_KIRA, SpireRoad_Text_KiraIntro, SpireRoad_Text_KiraDefeat
	msgbox SpireRoad_Text_KiraPost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Rook::
	trainerbattle_single TRAINER_SPIRE_ROAD_ROOK, SpireRoad_Text_RookIntro, SpireRoad_Text_RookDefeat
	msgbox SpireRoad_Text_RookPost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Hayate::
	trainerbattle_single TRAINER_SPIRE_ROAD_HAYATE, SpireRoad_Text_HayateIntro, SpireRoad_Text_HayateDefeat
	msgbox SpireRoad_Text_HayatePost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Elise::
	trainerbattle_single TRAINER_SPIRE_ROAD_ELISE, SpireRoad_Text_EliseIntro, SpireRoad_Text_EliseDefeat
	msgbox SpireRoad_Text_ElisePost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Brandt::
	trainerbattle_single TRAINER_SPIRE_ROAD_BRANDT, SpireRoad_Text_BrandtIntro, SpireRoad_Text_BrandtDefeat
	msgbox SpireRoad_Text_BrandtPost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Holm::
	trainerbattle_single TRAINER_SPIRE_ROAD_HOLM, SpireRoad_Text_HolmIntro, SpireRoad_Text_HolmDefeat
	msgbox SpireRoad_Text_HolmPost, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_Pilgrim::
	goto_if_set FLAG_REQUIEM_BURN, SpireRoad_EventScript_Pilgrim_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, SpireRoad_EventScript_Pilgrim_Seal  @ requiem
	msgbox SpireRoad_Text_Pilgrim, MSGBOX_NPC
	end

SpireRoad_EventScript_Surveyor::
	msgbox SpireRoad_Text_Surveyor, MSGBOX_NPC
	end

SpireRoad_EventScript_SealedTomb::
	msgbox SpireRoad_Text_SealedTomb, MSGBOX_SIGN
	end

SpireRoad_EventScript_WestSign::
	msgbox SpireRoad_Text_WestSign, MSGBOX_SIGN
	end

SpireRoad_Text_KiraIntro:
	.string "Halt! This road is HALCYON\n"
	.string "property. ...Wait. Your face.\p"
	.string "You're supposed to be dead!$"

SpireRoad_Text_KiraDefeat:
	.string "Very much not dead.$"

SpireRoad_Text_KiraPost:
	.string "I'm not reporting this. Nobody\n"
	.string "would believe me anyway.$"

SpireRoad_Text_RookIntro:
	.string "My birds saw a CORVIKNIGHT fly\n"
	.string "the length of the line yesterday.\p"
	.string "First one in years! Let's battle\n"
	.string "to celebrate!$"

SpireRoad_Text_RookDefeat:
	.string "Feathers everywhere!$"

SpireRoad_Text_RookPost:
	.string "If SKYE's flying again, maybe the\n"
	.string "sky's finally safe.$"

SpireRoad_Text_HayateIntro:
	.string "You walked right past me! I\n"
	.string "learned to hide in the trees\l"
	.string "while HALCYON's patrols went by!$"

SpireRoad_Text_HayateDefeat:
	.string "The tree has fallen...$"

SpireRoad_Text_HayatePost:
	.string "I've hidden here for weeks,\n"
	.string "counting HALCYON trucks.\p"
	.string "They all drive toward the CORE.\n"
	.string "Full of cement.$"

SpireRoad_Text_EliseIntro:
	.string "The air gets cleaner the closer\n"
	.string "you get to the SPIRE.\p"
	.string "Funny how that works. Battle me!$"

SpireRoad_Text_EliseDefeat:
	.string "Impressive.$"

SpireRoad_Text_ElisePost:
	.string "HALCYON filters the air around\n"
	.string "their own district. Only theirs.$"

SpireRoad_Text_BrandtIntro:
	.string "CALLOWAY said the engineer's brat\n"
	.string "went off the SKYWAY.\p"
	.string "So who are you supposed to be?$"

SpireRoad_Text_BrandtDefeat:
	.string "A ghost with a strong team.$"

SpireRoad_Text_BrandtPost:
	.string "If you're going into the SPIRE,\n"
	.string "the front door's guarded day and\l"
	.string "night. Good luck with that.$"

SpireRoad_Text_HolmIntro:
	.string "I guarded the CORE for twenty\n"
	.string "years. Then HALCYON retired me.\p"
	.string "Show an old soldier what you've\n"
	.string "got!$"

SpireRoad_Text_HolmDefeat:
	.string "Hah! Well fought!$"

SpireRoad_Text_HolmPost:
	.string "The DIRECTOR came through my gate\n"
	.string "at 02:40 that night. Alone.\p"
	.string "He never came back out through\n"
	.string "it. I always wondered how he left.$"

SpireRoad_Text_Pilgrim:
	.string "I walk to the SPIRE every week to\n"
	.string "ask about my son's pension.\p"
	.string "They always say next week.$"

SpireRoad_Text_Surveyor:
	.string "HALCYON pays me to measure the\n"
	.string "land out here. Every inch.\p"
	.string "They're going to build on all of\n"
	.string "it once the CORE is sealed.$"

SpireRoad_Text_WestSign:
	.string "SPIRE ROAD\n"
	.string "{LEFT_ARROW} SKYWAY  {DOWN_ARROW} HALCYON SPIRE$"

SpireRoad_Text_SealedTomb:
	.string "The cave mouth has been filled\n"
	.string "with fresh HALCYON concrete.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

SpireRoad_EventScript_Pilgrim_Burn::
	msgbox SpireRoad_Text_PilgrimBurn, MSGBOX_NPC
	end

SpireRoad_EventScript_Pilgrim_Seal::
	msgbox SpireRoad_Text_PilgrimSeal, MSGBOX_NPC
	end

SpireRoad_Text_PilgrimBurn:
	.string "PILGRIM: I walked south to see\n"
	.string "the CORE burn. Now I'm walking\l"
	.string "north to see what comes after.$"

SpireRoad_Text_PilgrimSeal:
	.string "PILGRIM: I went to the memorial\n"
	.string "to read my daughter's name.\p"
	.string "Now I'm going home. I have a home\n"
	.string "again.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
SpireRoad_EventScript_Static::
	msgbox SpireRoad_Text_Static, MSGBOX_NPC
	end

SpireRoad_Text_Static:
	.string "There's a code the STATIC still\n"
	.string "can't explain. The network\l"
	.string "answers to the city's own name.\p"
	.string "Type CINDERHALL at a PC. See what\n"
	.string "HALCYON wrote about us.$"

@ <<< static


@ >>> strays (tools/ashen/gen_strays.py)
SpireRoad_OnTransitionStray::
	call SpireRoad_OnTransitionExhibit4
	call SpireRoad_OnTransitionExhibit2
	call SpireRoad_OnTransitionRoamer
	call SpireRoad_OnTransitionGlass
	setvar VAR_0x8004, 5
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
SpireRoad_OnTransitionStrayEnd::
	return

SpireRoad_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_MEOWTH, CRY_MODE_NORMAL
	msgbox SpireRoad_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox SpireRoad_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_EventScript_StrayNoTags
	msgbox SpireRoad_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_SPIRE_ROAD
	msgbox SpireRoad_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

SpireRoad_EventScript_StrayNoTags::
	msgbox SpireRoad_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A MEOWTH with a jewelled collar,\n"
	.string "gone scruffy. It acts like the\l"
	.string "forest owes it rent.$"

SpireRoad_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“DUCHESS. Reward offered. Return\l"
	.string "to M. THANE, the HALCYON SPIRE.”$"

SpireRoad_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

SpireRoad_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DUCHESS sniffs the tag, looks at\n"
	.string "you, and sets off down the road\l"
	.string "toward SALTGATE.$"

SpireRoad_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

@ >>> stakes (tools/ashen/gen_strays.py)
SpireRoad_EventScript_Stake6::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, SpireRoad_EventScript_Stake6Idle
	goto_if_lt VAR_RESULT, 6, SpireRoad_EventScript_Stake6Early
	goto_if_gt VAR_RESULT, 6, SpireRoad_EventScript_Stake6Done
	playse SE_RG_CARD_FLIP
	msgbox SpireRoad_Text_Stake6Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 7
	special AshenStakeSet
	releaseall
	end

SpireRoad_EventScript_Stake6Idle::
	msgbox SpireRoad_Text_Stake6Idle, MSGBOX_DEFAULT
	releaseall
	end

SpireRoad_EventScript_Stake6Early::
	msgbox SpireRoad_Text_Stake6Early, MSGBOX_DEFAULT
	releaseall
	end

SpireRoad_EventScript_Stake6Done::
	msgbox SpireRoad_Text_Stake6Done, MSGBOX_DEFAULT
	releaseall
	end

SpireRoad_Text_Stake6Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 6. 1.4 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “That was\n"
	.string "the last. Take the tags back to\l"
	.string "RAINE in LANTERNROW.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

SpireRoad_Text_Stake6Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

SpireRoad_Text_Stake6Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

SpireRoad_Text_Stake6Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 6. 1.4 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> bounty
SpireRoad_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, SpireRoad_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, SpireRoad_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_QUILL, SpireRoad_Text_BountyIntro, SpireRoad_Text_BountyDefeat
	msgbox SpireRoad_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

SpireRoad_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_7, SpireRoad_EventScript_BountyTomorrow
	msgbox SpireRoad_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SpireRoad_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_QUILL
	trainerbattle_single TRAINER_BOUNTY_QUILL, SpireRoad_Text_BountyRehiredIntro, SpireRoad_Text_BountyRehiredDefeat, SpireRoad_EventScript_BountyRehiredWon
	release
	end

SpireRoad_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_7
	msgbox SpireRoad_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

SpireRoad_EventScript_BountyNotToday::
	msgbox SpireRoad_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

SpireRoad_EventScript_BountyTomorrow::
	msgbox SpireRoad_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

SpireRoad_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

SpireRoad_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

SpireRoad_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

SpireRoad_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

SpireRoad_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

SpireRoad_EventScript_BountyEarly::
	msgbox SpireRoad_Text_BountyEarly, MSGBOX_NPC
	end

SpireRoad_Text_BountyIntro:
	.string "I signed the first demolition\n"
	.string "order in CINDERHALL. Eight years\l"
	.string "ago, three days after.\p"
	.string "I'm the senior assessor. I don't\n"
	.string "lose to children with a PRESS\l"
	.string "pass.$"

SpireRoad_Text_BountyDefeat:
	.string "Senior assessor... retired.$"

SpireRoad_Text_BountyAfter:
	.string "Seven notices down. Go and\n"
	.string "collect. The PRESS pays better\l"
	.string "than Halcyon ever did.$"

SpireRoad_Text_BountyEarly:
	.string "Senior assessor. The road ahead\n"
	.string "is Halcyon property.$"

@ <<< bounty


@ >>> glass (tools/ashen/gen_strays.py)
SpireRoad_OnTransitionGlass::
	setvar VAR_0x8004, 5
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
SpireRoad_OnTransitionGlassEnd::
	return

SpireRoad_EventScript_Glass::
	lock
	msgbox SpireRoad_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox SpireRoad_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_SPIRE_ROAD
	msgbox SpireRoad_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

SpireRoad_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: the Spire as it\l"
	.string "was planned, a white tower on a\l"
	.string "hill, with no smoke anywhere.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "HEIGHTS. O.”$"

SpireRoad_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> roamer (tools/ashen/gen_strays.py)
SpireRoad_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
SpireRoad_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> exhibits (tools/ashen/gen_strays.py)
SpireRoad_OnTransitionExhibit2::
	setvar VAR_0x8004, 2
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_OnTransitionExhibit2End
	setflag FLAG_TEMP_1A
SpireRoad_OnTransitionExhibit2End::
	return

SpireRoad_EventScript_Exhibit2::
	lock
	msgbox SpireRoad_Text_Exhibit2Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox SpireRoad_Text_Exhibit2Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_2_SPIRE_ROAD
	msgbox SpireRoad_Text_Exhibit2Taken, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_Exhibit2Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "rolled parchment in a tin tube:\l"
	.string "the city charter, signed by forty\l"
	.string "founding families.$"

SpireRoad_Text_Exhibit2Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE CITY CHARTER”.\n"
	.string "Somebody wrote under it: “NOT FOR\l"
	.string "THE SKIP. T.”$"

SpireRoad_Text_Exhibit2Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

SpireRoad_OnTransitionExhibit4::
	setvar VAR_0x8004, 4
	special AshenExhibitTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_OnTransitionExhibit4End
	setflag FLAG_TEMP_1B
SpireRoad_OnTransitionExhibit4End::
	return

SpireRoad_EventScript_Exhibit4::
	lock
	msgbox SpireRoad_Text_Exhibit4Open, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox SpireRoad_Text_Exhibit4Shows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenExhibitSet
	removeobject LOCALID_EXHIBIT_4_SPIRE_ROAD
	msgbox SpireRoad_Text_Exhibit4Taken, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_Exhibit4Open:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A satchel tucked out of sight, a\n"
	.string "museum tag tied to the strap:\l"
	.string "PROPERTY OF THE CITY. Inside: a\l"
	.string "faded school flag with a flame\l"
	.string "stitched in the corner, signed by\l"
	.string "a whole class.$"

SpireRoad_Text_Exhibit4Shows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tag says “THE SCHOOL FLAG”.\n"
	.string "Somebody wrote under it: “NOT FOR\l"
	.string "THE SKIP. T.”$"

SpireRoad_Text_Exhibit4Taken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You pack it carefully away.$"

@ <<< exhibits

@ >>> treasure (tools/ashen/gen_strays.py)
SpireRoad_EventScript_Treasure::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_EventScript_TreasureNothing
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, SpireRoad_EventScript_TreasureDug
	msgbox SpireRoad_Text_TreasureDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 11
	special AshenBitSet
	msgbox SpireRoad_Text_TreasureFound, MSGBOX_DEFAULT
	giveitem ITEM_BIG_NUGGET
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	call EventScript_AshenTreasureCheckAll
	releaseall
	end

SpireRoad_EventScript_TreasureDug::
	msgbox SpireRoad_Text_TreasureFilled, MSGBOX_DEFAULT
	releaseall
	end

SpireRoad_EventScript_TreasureNothing::
	releaseall
	end

SpireRoad_Text_TreasureDig:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ground here matches the X on\n"
	.string "the map scrap. {PLAYER} digs into\l"
	.string "the ash...$"

SpireRoad_Text_TreasureFound:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A rusted tin box, sealed with\n"
	.string "wax. Inside, wrapped in\l"
	.string "oilcloth...$"

SpireRoad_Text_TreasureFilled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hole where the cache was,\n"
	.string "filled back in.$"

@ <<< treasure

@ >>> grotto (tools/ashen/gen_grottos.py)
SpireRoad_EventScript_GrottoGap::
	lockall
	msgbox SpireRoad_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox SpireRoad_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SpireRoad_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 10
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_SPIRE_ROAD, 7, 11
	waitstate
SpireRoad_EventScript_GrottoGapEnd::
	releaseall
	end

SpireRoad_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The roots of this tree arch up\n"
	.string "over a dark gap. It's warm in\l"
	.string "there, like a hearth.$"

SpireRoad_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> weather (tools/ashen/gen_strays.py)
SpireRoad_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, SpireRoad_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 5
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, SpireRoad_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox SpireRoad_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 5
	special AshenBitSet
	playse SE_SUCCESS
	msgbox SpireRoad_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

SpireRoad_EventScript_WeatherStationAgain::
	msgbox SpireRoad_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

SpireRoad_EventScript_WeatherStationAsleep::
	msgbox SpireRoad_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

SpireRoad_EventScript_WeatherStationIdle::
	msgbox SpireRoad_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

SpireRoad_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

SpireRoad_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

SpireRoad_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 6 - SPIRE ROAD. “04:10.\n"
	.string "SKY CAMERA: THE EAST ORANGE TO\l"
	.string "THE CLOUDS. GLOW SEEN 30 KM OFF.”$"

SpireRoad_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sky camera, lens shut. It only\n"
	.string "opens after dark.$"

@ <<< weather
