@ Ashen Requiem: Hollow Road (Route 104 layout). Mourners' road from the Brineworks down to the Old Quarter;
@ the middle runs through Hollow Wood (Petalburg Woods).

HollowRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HollowRoad_OnTransitionVigil
	.byte 0

HollowRoad_EventScript_Ivan::
	trainerbattle_single TRAINER_HOLLOW_IVAN, HollowRoad_Text_IvanIntro, HollowRoad_Text_IvanDefeat
	msgbox HollowRoad_Text_IvanPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Darian::
	trainerbattle_single TRAINER_HOLLOW_DARIAN, HollowRoad_Text_DarianIntro, HollowRoad_Text_DarianDefeat
	msgbox HollowRoad_Text_DarianPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Billy::
	trainerbattle_single TRAINER_HOLLOW_BILLY, HollowRoad_Text_BillyIntro, HollowRoad_Text_BillyDefeat
	msgbox HollowRoad_Text_BillyPost, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_Mourner::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, HollowRoad_EventScript_MournerAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, HollowRoad_EventScript_Mourner_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, HollowRoad_EventScript_Mourner_Seal  @ requiem
	msgbox HollowRoad_Text_Mourner, MSGBOX_NPC
	end

HollowRoad_EventScript_Gravedigger::
	goto_if_set FLAG_REQUIEM_BURN, HollowRoad_EventScript_Gravedigger_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, HollowRoad_EventScript_Gravedigger_Seal  @ requiem
	msgbox HollowRoad_Text_Gravedigger, MSGBOX_NPC
	end

HollowRoad_EventScript_Girl::
	goto_if_set FLAG_REQUIEM_BURN, HollowRoad_EventScript_Girl_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HollowRoad_EventScript_Girl_Seal2  @ requiem2
	msgbox HollowRoad_Text_Girl, MSGBOX_NPC
	end

HollowRoad_EventScript_Pilgrim::
	goto_if_set FLAG_REQUIEM_BURN, HollowRoad_EventScript_Pilgrim_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HollowRoad_EventScript_Pilgrim_Seal2  @ requiem2
	msgbox HollowRoad_Text_Pilgrim, MSGBOX_NPC
	end

HollowRoad_EventScript_ShutShop::
	msgbox HollowRoad_Text_ShutShop, MSGBOX_SIGN
	end

HollowRoad_EventScript_BoardedHouse::
	msgbox HollowRoad_Text_BoardedHouse, MSGBOX_SIGN
	end

HollowRoad_EventScript_WoodSign::
	msgbox HollowRoad_Text_WoodSign, MSGBOX_SIGN
	end

HollowRoad_EventScript_NorthSign::
	msgbox HollowRoad_Text_NorthSign, MSGBOX_SIGN
	end

HollowRoad_EventScript_SouthSign::
	msgbox HollowRoad_Text_SouthSign, MSGBOX_SIGN
	end

HollowRoad_Text_IvanIntro:
	.string "Nothing lives in the dead lake\n"
	.string "anymore. Except my POKéMON!$"

HollowRoad_Text_IvanDefeat:
	.string "Line snapped.$"

HollowRoad_Text_IvanPost:
	.string "I fish for the quiet. The fish\n"
	.string "left years ago.$"

HollowRoad_Text_DarianIntro:
	.string "The dead walk this road at night.\n"
	.string "So do I. Hehehe...$"

HollowRoad_Text_DarianDefeat:
	.string "Spooked...$"

HollowRoad_Text_DarianPost:
	.string "Every grave in the OLD QUARTER\n"
	.string "has a date on it. Half of them\l"
	.string "have the same date.$"

HollowRoad_Text_BillyIntro:
	.string "I'm not scared of HOLLOW WOOD!\n"
	.string "Even if it burned from the inside\l"
	.string "out! Battle me to prove it!$"

HollowRoad_Text_BillyDefeat:
	.string "Okay, maybe I'm a little scared.$"

HollowRoad_Text_BillyPost:
	.string "The wood used to be green. My\n"
	.string "grandpa says so. I don't believe\l"
	.string "him.$"

HollowRoad_Text_Mourner:
	.string "I'm walking to the OLD QUARTER to\n"
	.string "light a candle. Every year, on\l"
	.string "the night of the ASHFALL.\p"
	.string "FATHER OSRIC keeps the candles\n"
	.string "lit the rest of the year.$"

HollowRoad_Text_Gravedigger:
	.string "I dig graves in the OLD QUARTER.\n"
	.string "Steady work since the CORE.\p"
	.string "Lately the COVENANT's been digging\n"
	.string "too. Down, under the ossuary.$"

HollowRoad_Text_Girl:
	.string "The sea used to be blue here.\n"
	.string "Now it's the color of tea.$"

HollowRoad_Text_Pilgrim:
	.string "Pilgrims walk from all over the\n"
	.string "city to the cathedral.\p"
	.string "Some never walk back. They join\n"
	.string "the COVENANT instead.$"

HollowRoad_Text_ShutShop:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A flower shop. The window is full\n"
	.string "of dry, grey stems.$"

HollowRoad_Text_BoardedHouse:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sailor's cottage, boarded up.\n"
	.string "A note says: GONE TO SEA. NO SEA.$"

HollowRoad_Text_WoodSign:
	.string "HOLLOW WOOD\n"
	.string "Stay on the path.$"

HollowRoad_Text_NorthSign:
	.string "HOLLOW ROAD\n"
	.string "{UP_ARROW} BRINEWORKS$"

HollowRoad_Text_SouthSign:
	.string "HOLLOW ROAD\n"
	.string "{RIGHT_ARROW} OLD QUARTER$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

HollowRoad_EventScript_Mourner_Burn::
	msgbox HollowRoad_Text_MournerBurn, MSGBOX_NPC
	end

HollowRoad_EventScript_Mourner_Seal::
	msgbox HollowRoad_Text_MournerSeal, MSGBOX_NPC
	end

HollowRoad_Text_MournerBurn:
	.string "MOURNER: There's nothing left at\n"
	.string "the CORE to visit. So I come here\l"
	.string "instead.$"

HollowRoad_Text_MournerSeal:
	.string "MOURNER: I've been to the\n"
	.string "memorial. They spelled his name\l"
	.string "right.\p"
	.string "That matters more than you'd\n"
	.string "think.$"


HollowRoad_EventScript_Gravedigger_Burn::
	msgbox HollowRoad_Text_GravediggerBurn, MSGBOX_NPC
	end

HollowRoad_EventScript_Gravedigger_Seal::
	msgbox HollowRoad_Text_GravediggerSeal, MSGBOX_NPC
	end

HollowRoad_Text_GravediggerBurn:
	.string "GRAVEDIGGER: No new graves this\n"
	.string "month. First time in eight years.$"

HollowRoad_Text_GravediggerSeal:
	.string "GRAVEDIGGER: We're moving the\n"
	.string "unmarked ones to the CORE\l"
	.string "memorial. Gentle work.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
HollowRoad_EventScript_Static::
	msgbox HollowRoad_Text_Static, MSGBOX_NPC
	end

HollowRoad_Text_Static:
	.string "HALCYON gave its executives an\n"
	.string "EXP. SHARE they could switch off\l"
	.string "and on.\p"
	.string "The code is FREEEXPALL. One of\n"
	.string "the few nice things they ever\l"
	.string "made. The STATIC set it free.$"

@ <<< static


@ >>> inquiry (tools/ashen/gen_inquiry.py)
HollowRoad_EventScript_Witness::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_EventScript_WitnessPlain
	setvar VAR_0x8004, 2
	special AshenInquiryTest
	goto_if_eq VAR_RESULT, TRUE, HollowRoad_EventScript_WitnessAgain
	msgbox HollowRoad_Text_WitnessStatement, MSGBOX_DEFAULT
	msgbox HollowRoad_Text_WitnessNoted, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenInquirySet
	release
	end

HollowRoad_EventScript_WitnessAgain::
	msgbox HollowRoad_Text_WitnessStatement, MSGBOX_DEFAULT
	release
	end

HollowRoad_EventScript_WitnessPlain::
	msgbox HollowRoad_Text_WitnessPlain, MSGBOX_DEFAULT
	release
	end

HollowRoad_Text_WitnessStatement:
	.string "NELL: People ask about the\n"
	.string "sirens. There weren't any. Not\l"
	.string "before, not after.\p"
	.string "Just a bang at 03:12, and the\n"
	.string "whole sky went white over the\l"
	.string "hill.$"

HollowRoad_Text_WitnessNoted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You write NELL's statement into\n"
	.string "SOLANGE's notebook, word for\l"
	.string "word.$"

HollowRoad_Text_WitnessPlain:
	.string "NELL: Nobody's ever asked me\n"
	.string "about that night. If somebody\l"
	.string "came asking properly, with a\l"
	.string "notebook, I'd tell them.$"

@ <<< inquiry

@ >>> stakes (tools/ashen/gen_strays.py)
HollowRoad_EventScript_Stake4::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, HollowRoad_EventScript_Stake4Idle
	goto_if_lt VAR_RESULT, 4, HollowRoad_EventScript_Stake4Early
	goto_if_gt VAR_RESULT, 4, HollowRoad_EventScript_Stake4Done
	playse SE_RG_CARD_FLIP
	msgbox HollowRoad_Text_Stake4Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenStakeSet
	releaseall
	end

HollowRoad_EventScript_Stake4Idle::
	msgbox HollowRoad_Text_Stake4Idle, MSGBOX_DEFAULT
	releaseall
	end

HollowRoad_EventScript_Stake4Early::
	msgbox HollowRoad_Text_Stake4Early, MSGBOX_DEFAULT
	releaseall
	end

HollowRoad_EventScript_Stake4Done::
	msgbox HollowRoad_Text_Stake4Done, MSGBOX_DEFAULT
	releaseall
	end

HollowRoad_Text_Stake4Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 4. 1.9 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “Under the\n"
	.string "first pylon on PYLON WALK, where\l"
	.string "the power line starts.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

HollowRoad_Text_Stake4Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

HollowRoad_Text_Stake4Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

HollowRoad_Text_Stake4Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 4. 1.9 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> bounty
HollowRoad_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, HollowRoad_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, HollowRoad_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_BRANNOCK, HollowRoad_Text_BountyIntro, HollowRoad_Text_BountyDefeat
	msgbox HollowRoad_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

HollowRoad_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_5, HollowRoad_EventScript_BountyTomorrow
	msgbox HollowRoad_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowRoad_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_BRANNOCK
	trainerbattle_single TRAINER_BOUNTY_BRANNOCK, HollowRoad_Text_BountyRehiredIntro, HollowRoad_Text_BountyRehiredDefeat, HollowRoad_EventScript_BountyRehiredWon
	release
	end

HollowRoad_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_5
	msgbox HollowRoad_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

HollowRoad_EventScript_BountyNotToday::
	msgbox HollowRoad_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

HollowRoad_EventScript_BountyTomorrow::
	msgbox HollowRoad_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

HollowRoad_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

HollowRoad_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

HollowRoad_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

HollowRoad_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

HollowRoad_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

HollowRoad_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

HollowRoad_EventScript_BountyEarly::
	msgbox HollowRoad_Text_BountyEarly, MSGBOX_NPC
	end

HollowRoad_Text_BountyIntro:
	.string "The village up the road buried\n"
	.string "its dead in the burn zone.\l"
	.string "Halcyon wants the graves\l"
	.string "“relocated”. Quietly.\p"
	.string "You are not quiet.$"

HollowRoad_Text_BountyDefeat:
	.string "Loud AND strong. Unfair.$"

HollowRoad_Text_BountyAfter:
	.string "Nobody moves a grave. I'll file\n"
	.string "it as “soil too hard”.$"

HollowRoad_Text_BountyEarly:
	.string "Survey work. The village is\n"
	.string "closed.$"

@ <<< bounty

@ >>> vigil (tools/ashen/gen_strays.py)
HollowRoad_OnTransitionVigil::
	call HollowRoad_OnTransitionMegaStone
	call HollowRoad_OnTransitionRoamer
	call HollowRoad_OnTransitionGlass
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 4
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
HollowRoad_OnTransitionVigilEnd::
	return

HollowRoad_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 4
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, HollowRoad_EventScript_VigilLit
	msgbox HollowRoad_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_EventScript_VigilNoCandle
	msgbox HollowRoad_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowRoad_EventScript_VigilEnd
	setvar VAR_0x8004, 4
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_HOLLOW_ROAD
	addobject LOCALID_VIGIL_HOLLOW_ROAD
	playse SE_M_EMBER
	waitse
	msgbox HollowRoad_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

HollowRoad_EventScript_VigilNoCandle::
	msgbox HollowRoad_Text_VigilNoCandle, MSGBOX_DEFAULT
HollowRoad_EventScript_VigilEnd::
	release
	end

HollowRoad_EventScript_VigilLit::
	msgbox HollowRoad_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

HollowRoad_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the chapel\l"
	.string "step. The candle in it was never\l"
	.string "lit.$"

HollowRoad_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

HollowRoad_Text_VigilAsk:
	.string "Light a vigil candle here?$"

HollowRoad_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The village sheltered in the\n"
	.string "chapel. It was the only stone\l"
	.string "building. It was not enough.$"

HollowRoad_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the chapel step.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HollowRoad_EventScript_Girl_Burn2::
	msgbox HollowRoad_Text_GirlBurn2, MSGBOX_NPC
	end

HollowRoad_EventScript_Girl_Seal2::
	msgbox HollowRoad_Text_GirlSeal2, MSGBOX_NPC
	end

HollowRoad_Text_GirlBurn2:
	.string "The sea's grey now, not\n"
	.string "tea-coloured. Grandpa says grey\l"
	.string "is better than tea.$"

HollowRoad_Text_GirlSeal2:
	.string "The sea's going blue at the\n"
	.string "edges! Grandpa says by summer\l"
	.string "you'll be able to see your feet.$"


HollowRoad_EventScript_Pilgrim_Burn2::
	msgbox HollowRoad_Text_PilgrimBurn2, MSGBOX_NPC
	end

HollowRoad_EventScript_Pilgrim_Seal2::
	msgbox HollowRoad_Text_PilgrimSeal2, MSGBOX_NPC
	end

HollowRoad_Text_PilgrimBurn2:
	.string "The pilgrims walk north now, not\n"
	.string "to the cathedral. They say the\l"
	.string "new city's waiting.$"

HollowRoad_Text_PilgrimSeal2:
	.string "Pilgrims still come. But they\n"
	.string "walk back home after, now. That's\l"
	.string "new.$"

@ <<< requiem towns 2


@ >>> glass (tools/ashen/gen_strays.py)
HollowRoad_OnTransitionGlass::
	setvar VAR_0x8004, 4
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
HollowRoad_OnTransitionGlassEnd::
	return

HollowRoad_EventScript_Glass::
	lock
	msgbox HollowRoad_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox HollowRoad_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_HOLLOW_ROAD
	msgbox HollowRoad_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

HollowRoad_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

HollowRoad_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: a ring of green\l"
	.string "trees around a well, a white bird\l"
	.string "drinking at the rim.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "WOOD. O.”$"

HollowRoad_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> roamer (tools/ashen/gen_strays.py)
HollowRoad_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
HollowRoad_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> treasure (tools/ashen/gen_strays.py)
HollowRoad_EventScript_Treasure::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_EventScript_TreasureNothing
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowRoad_EventScript_TreasureDug
	msgbox HollowRoad_Text_TreasureDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 10
	special AshenBitSet
	msgbox HollowRoad_Text_TreasureFound, MSGBOX_DEFAULT
	giveitem ITEM_PP_MAX, 3
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	call EventScript_AshenTreasureCheckAll
	releaseall
	end

HollowRoad_EventScript_TreasureDug::
	msgbox HollowRoad_Text_TreasureFilled, MSGBOX_DEFAULT
	releaseall
	end

HollowRoad_EventScript_TreasureNothing::
	releaseall
	end

HollowRoad_Text_TreasureDig:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ground here matches the X on\n"
	.string "the map scrap. {PLAYER} digs into\l"
	.string "the ash...$"

HollowRoad_Text_TreasureFound:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A rusted tin box, sealed with\n"
	.string "wax. Inside, wrapped in\l"
	.string "oilcloth...$"

HollowRoad_Text_TreasureFilled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hole where the cache was,\n"
	.string "filled back in.$"

@ <<< treasure

@ >>> grotto (tools/ashen/gen_grottos.py)
HollowRoad_EventScript_GrottoGap::
	lockall
	msgbox HollowRoad_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox HollowRoad_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowRoad_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 25
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_HOLLOW_ROAD, 7, 11
	waitstate
HollowRoad_EventScript_GrottoGapEnd::
	releaseall
	end

HollowRoad_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Someone has left a chipped teacup\n"
	.string "on the roots of this tree. Behind\l"
	.string "it, a gap.$"

HollowRoad_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> megastones (tools/ashen/gen_strays.py)
HollowRoad_OnTransitionMegaStone::
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowRoad_OnTransitionMegaStoneHide
	clearflag FLAG_TEMP_13
	return
HollowRoad_OnTransitionMegaStoneHide::
	setflag FLAG_TEMP_13
	return

HollowRoad_EventScript_MegaStone::
	lock
	msgbox HollowRoad_Text_MegaStone, MSGBOX_DEFAULT
	giveitem ITEM_LAMENTALONITE
	goto_if_eq VAR_RESULT, FALSE, HollowRoad_EventScript_MegaStoneFull
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 5
	special AshenBitSet
	removeobject LOCALID_MEGASTONE_HOLLOW_ROAD
	setflag FLAG_TEMP_13
	release
	end
HollowRoad_EventScript_MegaStoneFull::
	call Common_EventScript_BagIsFull
	release
	end

HollowRoad_Text_MegaStone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON specimen case, dented\n"
	.string "and full of ash. The tag reads:\l"
	.string "“MEGA STONE - LAMENTALON, OLD\l"
	.string "QUARTER corvid. Reacts at\l"
	.string "funerals.”$"

@ <<< megastones

@ >>> ashfall (tools/ashen/gen_strays.py)
HollowRoad_EventScript_MournerAshfall::
	msgbox HollowRoad_Text_MournerAshfall, MSGBOX_NPC
	end

HollowRoad_Text_MournerAshfall:
	.string "MOURNER: It's today. The night of\n"
	.string "the ASHFALL. I'll walk on to the\l"
	.string "OLD QUARTER and light my candle.$"

@ <<< ashfall
