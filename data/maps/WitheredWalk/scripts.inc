@ Ashen Requiem: Withered Walk (Route 117 layout). The flower road between Rustline and Gardenshade.

WitheredWalk_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, WitheredWalk_OnTransitionStray
	.byte 0

@ ---------------- trainers ----------------
WitheredWalk_EventScript_Derek::
	trainerbattle_single TRAINER_WITHERED_DEREK, WitheredWalk_Text_DerekIntro, WitheredWalk_Text_DerekDefeat
	msgbox WitheredWalk_Text_DerekPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Brandi::
	trainerbattle_single TRAINER_WITHERED_BRANDI, WitheredWalk_Text_BrandiIntro, WitheredWalk_Text_BrandiDefeat
	msgbox WitheredWalk_Text_BrandiPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Melina::
	trainerbattle_single TRAINER_WITHERED_MELINA, WitheredWalk_Text_MelinaIntro, WitheredWalk_Text_MelinaDefeat
	msgbox WitheredWalk_Text_MelinaPost, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_Aisha::
	trainerbattle_single TRAINER_WITHERED_AISHA, WitheredWalk_Text_AishaIntro, WitheredWalk_Text_AishaDefeat
	msgbox WitheredWalk_Text_AishaPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people ----------------
WitheredWalk_EventScript_Gardener::
	goto_if_set FLAG_REQUIEM_BURN, WitheredWalk_EventScript_Gardener_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, WitheredWalk_EventScript_Gardener_Seal  @ requiem
	msgbox WitheredWalk_Text_Gardener, MSGBOX_NPC
	end

WitheredWalk_EventScript_OldMan::
	goto_if_set FLAG_REQUIEM_BURN, WitheredWalk_EventScript_OldMan_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, WitheredWalk_EventScript_OldMan_Seal2  @ requiem2
	msgbox WitheredWalk_Text_OldMan, MSGBOX_NPC
	end

WitheredWalk_EventScript_Girl::
	goto_if_set FLAG_REQUIEM_BURN, WitheredWalk_EventScript_Girl_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, WitheredWalk_EventScript_Girl_Seal2  @ requiem2
	msgbox WitheredWalk_Text_Girl, MSGBOX_NPC
	end

@ ---------------- signs ----------------
WitheredWalk_EventScript_WestSign::
	msgbox WitheredWalk_Text_WestSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_EastSign::
	msgbox WitheredWalk_Text_EastSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_DayCareSign::
	msgbox WitheredWalk_Text_DayCareSign, MSGBOX_SIGN
	end

WitheredWalk_EventScript_DayCareDoor::
	msgbox WitheredWalk_Text_DayCareDoor, MSGBOX_SIGN
	end

@ ---------------- text ----------------
WitheredWalk_Text_DerekIntro:
	.string "HALCYON field team. I'm spraying\n"
	.string "the verges. You're in the way.$"

WitheredWalk_Text_DerekDefeat:
	.string "That's coming out of my\n"
	.string "overtime.$"

WitheredWalk_Text_DerekPost:
	.string "The spray? It's a fixative.\n"
	.string "Keeps the dust where it is.\p"
	.string "Why does dust need to stay put?\n"
	.string "Not my department.$"

WitheredWalk_Text_BrandiIntro:
	.string "I picnic where the flower fields\n"
	.string "used to be. Mum says they'll come\l"
	.string "back. Battle?$"

WitheredWalk_Text_BrandiDefeat:
	.string "My lunch went flying into the\n"
	.string "dust...$"

WitheredWalk_Text_BrandiPost:
	.string "My grandma said this road was\n"
	.string "pink from end to end in spring.\p"
	.string "Now even the weeds come up\n"
	.string "brown.$"

WitheredWalk_Text_MelinaIntro:
	.string "I run this road every morning,\n"
	.string "ash or no ash. Try to keep up!$"

WitheredWalk_Text_MelinaDefeat:
	.string "Out of breath... the dust gets in\n"
	.string "your lungs out here.$"

WitheredWalk_Text_MelinaPost:
	.string "I quit running the north loop.\n"
	.string "Past THE KILN, the air tastes\l"
	.string "like pennies.$"

WitheredWalk_Text_AishaIntro:
	.string "My grandfather farmed this whole\n"
	.string "walk. Now I train on it. Show me\l"
	.string "what you've got!$"

WitheredWalk_Text_AishaDefeat:
	.string "Hah! Good form! Grandpa would've\n"
	.string "liked you.$"

WitheredWalk_Text_AishaPost:
	.string "HALCYON pays well to stand at\n"
	.string "checkpoints.\p"
	.string "I took the job for a week.\n"
	.string "I couldn't look anyone in the\l"
	.string "eye, so I quit.$"

WitheredWalk_Text_Gardener:
	.string "These beds were my life's work.\p"
	.string "Everything went brown in one\n"
	.string "night, after the CORE.\p"
	.string "HALCYON says it was smoke from\n"
	.string "the fire. But I never saw smoke\l"
	.string "come this way.$"

WitheredWalk_Text_OldMan:
	.string "I raised POKéMON eggs in that\n"
	.string "house for forty years.\p"
	.string "After the CORE, the eggs stopped\n"
	.string "hatching. I closed the doors.\p"
	.string "Some things you don't want to\n"
	.string "be right about.$"

WitheredWalk_Text_Girl:
	.string "The pond still has POKéMON in\n"
	.string "it! Water keeps things safe,\l"
	.string "maybe?$"

WitheredWalk_Text_WestSign:
	.string "WITHERED WALK\n"
	.string "{LEFT_ARROW} GARDENSHADE$"

WitheredWalk_Text_EastSign:
	.string "WITHERED WALK\n"
	.string "{RIGHT_ARROW} RUSTLINE$"

WitheredWalk_Text_DayCareSign:
	.string "POKéMON DAY CARE\p"
	.string "Someone has painted CLOSED\n"
	.string "across the sign.$"

WitheredWalk_Text_DayCareDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is locked. A note in\n"
	.string "shaky handwriting is pinned to it:\p"
	.string "NO DROP-OFFS. NO EGGS.\n"
	.string "NOT SINCE THE CORE.\p"
	.string "If it's about your POKéMON,\n"
	.string "I'm out front.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

WitheredWalk_EventScript_Gardener_Burn::
	msgbox WitheredWalk_Text_GardenerBurn, MSGBOX_NPC
	end

WitheredWalk_EventScript_Gardener_Seal::
	msgbox WitheredWalk_Text_GardenerSeal, MSGBOX_NPC
	end

WitheredWalk_Text_GardenerBurn:
	.string "GARDENER: Ash is good for soil,\n"
	.string "given time. That's what I tell\l"
	.string "myself.$"

WitheredWalk_Text_GardenerSeal:
	.string "GARDENER: The GEIGER COUNTER\n"
	.string "stopped clicking in my rows last\l"
	.string "week.\p"
	.string "I cried a little, if I'm honest.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
WitheredWalk_EventScript_Static::
	msgbox WitheredWalk_Text_Static, MSGBOX_NPC
	end

WitheredWalk_Text_Static:
	.string "HALCYON's fitness program sent EV\n"
	.string "gear to every office in the city.\l"
	.string "The code still works: POWERPACK.\p"
	.string "Type it at a PC and the MACHO\n"
	.string "BRACE and all six POWER items are\l"
	.string "yours.\p"
	.string "Compliments of the STATIC.$"

@ <<< static


@ >>> strays (tools/ashen/gen_strays.py)
WitheredWalk_OnTransitionStray::
	call WitheredWalk_OnTransitionRoamer
	call WitheredWalk_OnTransitionVigil
	setvar VAR_0x8004, 0
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
WitheredWalk_OnTransitionStrayEnd::
	return

WitheredWalk_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_LILLIPUP, CRY_MODE_NORMAL
	msgbox WitheredWalk_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox WitheredWalk_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_StrayNoTags
	msgbox WitheredWalk_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_WITHERED_WALK
	msgbox WitheredWalk_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_StrayNoTags::
	msgbox WitheredWalk_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A LILLIPUP with a frayed red\n"
	.string "collar. It wags once, then\l"
	.string "remembers to be wary.$"

WitheredWalk_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“BISCUIT. If found, the HALE\l"
	.string "family, 12 Orchard Lane,\n"
	.string "GARDENSHADE.”$"

WitheredWalk_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

WitheredWalk_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BISCUIT sniffs the tag, looks at\n"
	.string "you, and sets off down the road\l"
	.string "toward SALTGATE.$"

WitheredWalk_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

@ >>> bounty
WitheredWalk_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, WitheredWalk_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, WitheredWalk_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_KELL, WitheredWalk_Text_BountyIntro, WitheredWalk_Text_BountyDefeat
	msgbox WitheredWalk_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_1, WitheredWalk_EventScript_BountyTomorrow
	msgbox WitheredWalk_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_KELL
	trainerbattle_single TRAINER_BOUNTY_KELL, WitheredWalk_Text_BountyRehiredIntro, WitheredWalk_Text_BountyRehiredDefeat, WitheredWalk_EventScript_BountyRehiredWon
	release
	end

WitheredWalk_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_1
	msgbox WitheredWalk_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

WitheredWalk_EventScript_BountyNotToday::
	msgbox WitheredWalk_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_BountyTomorrow::
	msgbox WitheredWalk_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

WitheredWalk_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

WitheredWalk_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

WitheredWalk_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

WitheredWalk_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

WitheredWalk_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

WitheredWalk_EventScript_BountyEarly::
	msgbox WitheredWalk_Text_BountyEarly, MSGBOX_NPC
	end

WitheredWalk_Text_BountyIntro:
	.string "Halcyon Renewal survey. This\n"
	.string "orchard is condemned, and so is\l"
	.string "the farmhouse.\p"
	.string "Who sent you? The PRESS? Then the\n"
	.string "PRESS can pay for your POKéMON\l"
	.string "CENTER bill.$"

WitheredWalk_Text_BountyDefeat:
	.string "The survey... can wait.$"

WitheredWalk_Text_BountyAfter:
	.string "Fine. Tell the PRESS this lot\n"
	.string "stays on the map. For now.$"

WitheredWalk_Text_BountyEarly:
	.string "Halcyon Renewal survey. Stay\n"
	.string "behind the line, please.$"

@ <<< bounty

@ >>> vigil (tools/ashen/gen_strays.py)
WitheredWalk_OnTransitionVigil::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 0
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
WitheredWalk_OnTransitionVigilEnd::
	return

WitheredWalk_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 0
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, WitheredWalk_EventScript_VigilLit
	msgbox WitheredWalk_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_VigilNoCandle
	msgbox WitheredWalk_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_EventScript_VigilEnd
	setvar VAR_0x8004, 0
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_WITHERED_WALK
	addobject LOCALID_VIGIL_WITHERED_WALK
	playse SE_M_EMBER
	waitse
	msgbox WitheredWalk_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_VigilNoCandle::
	msgbox WitheredWalk_Text_VigilNoCandle, MSGBOX_DEFAULT
WitheredWalk_EventScript_VigilEnd::
	release
	end

WitheredWalk_EventScript_VigilLit::
	msgbox WitheredWalk_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the farm well.\l"
	.string "The candle in it was never lit.$"

WitheredWalk_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

WitheredWalk_Text_VigilAsk:
	.string "Light a vigil candle here?$"

WitheredWalk_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A farmhand went down the well for\n"
	.string "water when the sirens didn't\l"
	.string "sound. The ash came down before\n"
	.string "he came up.$"

WitheredWalk_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the farm well.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

WitheredWalk_EventScript_OldMan_Burn2::
	msgbox WitheredWalk_Text_OldManBurn2, MSGBOX_NPC
	end

WitheredWalk_EventScript_OldMan_Seal2::
	msgbox WitheredWalk_Text_OldManSeal2, MSGBOX_NPC
	end

WitheredWalk_Text_OldManBurn2:
	.string "After the burn I opened the doors\n"
	.string "again. Ash, and an egg on the\l"
	.string "hearth. Warm.\p"
	.string "I haven't decided what to make of\n"
	.string "it.$"

WitheredWalk_Text_OldManSeal2:
	.string "An egg hatched in the old house\n"
	.string "this spring. First one in eight\l"
	.string "years.\p"
	.string "I sat on the step and laughed\n"
	.string "like a fool.$"


WitheredWalk_EventScript_Girl_Burn2::
	msgbox WitheredWalk_Text_GirlBurn2, MSGBOX_NPC
	end

WitheredWalk_EventScript_Girl_Seal2::
	msgbox WitheredWalk_Text_GirlSeal2, MSGBOX_NPC
	end

WitheredWalk_Text_GirlBurn2:
	.string "The pond's grey on top now, like\n"
	.string "a lid. The POKéMON still come up\l"
	.string "for air.$"

WitheredWalk_Text_GirlSeal2:
	.string "There are frogs in the pond! Real\n"
	.string "ones! FERN says that means the\l"
	.string "water's well.$"

@ <<< requiem towns 2

@ >>> grotto (tools/ashen/gen_grottos.py)
WitheredWalk_EventScript_GrottoGap::
	lockall
	msgbox WitheredWalk_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox WitheredWalk_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 8
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_WITHERED_WALK, 7, 11
	waitstate
WitheredWalk_EventScript_GrottoGapEnd::
	releaseall
	end

WitheredWalk_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Behind the dead hedge the roots\n"
	.string "of an old tree have split apart.\l"
	.string "Green light shows through the\l"
	.string "gap.$"

WitheredWalk_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> roamer (tools/ashen/gen_strays.py)
WitheredWalk_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
WitheredWalk_OnTransitionRoamerEnd::
	return

@ <<< roamer
