@ Ashen Requiem: Glassfields (Route 111 layout). Ash road north of Rustline; the blast fused the dunes to glass.
@ The vanilla desert-sandstorm triggers are not copied, so the dunes are open.

Glassfields_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Glassfields_OnTransitionStray
	.byte 0

@ ---------------- trainers ----------------
Glassfields_EventScript_Celina::
	trainerbattle_single TRAINER_GLASS_CELINA, Glassfields_Text_CelinaIntro, Glassfields_Text_CelinaDefeat
	msgbox Glassfields_Text_CelinaPost, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_Beau::
	trainerbattle_single TRAINER_GLASS_BEAU, Glassfields_Text_BeauIntro, Glassfields_Text_BeauDefeat
	msgbox Glassfields_Text_BeauPost, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_Heidi::
	trainerbattle_single TRAINER_GLASS_HEIDI, Glassfields_Text_HeidiIntro, Glassfields_Text_HeidiDefeat
	msgbox Glassfields_Text_HeidiPost, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_Becky::
	trainerbattle_single TRAINER_GLASS_BECKY, Glassfields_Text_BeckyIntro, Glassfields_Text_BeckyDefeat
	msgbox Glassfields_Text_BeckyPost, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_Bryan::
	trainerbattle_single TRAINER_GLASS_BRYAN, Glassfields_Text_BryanIntro, Glassfields_Text_BryanDefeat
	msgbox Glassfields_Text_BryanPost, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_Branden::
	trainerbattle_single TRAINER_GLASS_BRANDEN, Glassfields_Text_BrandenIntro, Glassfields_Text_BrandenDefeat
	msgbox Glassfields_Text_BrandenPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people ----------------
Glassfields_EventScript_Scavenger::
	goto_if_set FLAG_REQUIEM_BURN, Glassfields_EventScript_Scavenger_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Glassfields_EventScript_Scavenger_Seal2  @ requiem2
	msgbox Glassfields_Text_Scavenger, MSGBOX_NPC
	end

Glassfields_EventScript_Trucker::
	goto_if_set FLAG_REQUIEM_BURN, Glassfields_EventScript_Trucker_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Glassfields_EventScript_Trucker_Seal  @ requiem
	msgbox Glassfields_Text_Trucker, MSGBOX_NPC
	end

Glassfields_EventScript_Hiker::
	msgbox Glassfields_Text_Hiker, MSGBOX_NPC
	end

Glassfields_EventScript_Girl::
	goto_if_set FLAG_REQUIEM_BURN, Glassfields_EventScript_Girl_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Glassfields_EventScript_Girl_Seal2  @ requiem2
	msgbox Glassfields_Text_Girl, MSGBOX_NPC
	end

@ ---------------- signs ----------------
Glassfields_EventScript_SouthSign::
	msgbox Glassfields_Text_SouthSign, MSGBOX_SIGN
	end

Glassfields_EventScript_KilnSign::
	msgbox Glassfields_Text_KilnSign, MSGBOX_SIGN
	end

Glassfields_EventScript_NorthSign::
	msgbox Glassfields_Text_NorthSign, MSGBOX_SIGN
	end

Glassfields_EventScript_BoardedHouseSign::
	msgbox Glassfields_Text_BoardedHouseSign, MSGBOX_SIGN
	end

Glassfields_EventScript_BoardedDoor::
	msgbox Glassfields_Text_BoardedDoor, MSGBOX_SIGN
	end

Glassfields_EventScript_SurveyStation::
	msgbox Glassfields_Text_SurveyStation, MSGBOX_SIGN
	end

Glassfields_EventScript_SurveyStationSign::
	msgbox Glassfields_Text_SurveyStationSign, MSGBOX_SIGN
	end

Glassfields_EventScript_SealedRuins::
	msgbox Glassfields_Text_SealedRuins, MSGBOX_SIGN
	end

Glassfields_EventScript_CoolingStack::
	lockall
	msgbox Glassfields_Text_CoolingStack, MSGBOX_DEFAULT
	goto_if_lt VAR_ASHEN_STORY, 39, Glassfields_EventScript_CoolingStackEnd
	msgbox Glassfields_Text_CoolingStackHatch, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_CoolingStackEnd
	closemessage
	playse SE_EXIT
	setescapewarp MAP_GLASSFIELDS, 5, 55
	warp MAP_COOLING_STACK_BASE, 0
	waitstate
Glassfields_EventScript_CoolingStackEnd::
	releaseall
	end

Glassfields_EventScript_RestStopSign::
	msgbox Glassfields_Text_RestStopSign, MSGBOX_SIGN
	end

Glassfields_EventScript_GlassTip::
	msgbox Glassfields_Text_GlassTip, MSGBOX_SIGN
	end

@ ---------------- text ----------------
Glassfields_Text_CelinaIntro:
	.string "I dig up old CORE parts and sell\n"
	.string "them for scrap. This is MY patch!$"

Glassfields_Text_CelinaDefeat:
	.string "Fine, fine. Dig somewhere else.$"

Glassfields_Text_CelinaPost:
	.string "Bits of the CORE landed all over\n"
	.string "these dunes.\p"
	.string "HALCYON pays double for anything\n"
	.string "with a serial number. Odd, right?$"

Glassfields_Text_BeauIntro:
	.string "Camping in the GLASSFIELDS!\n"
	.string "It's like sleeping on a mirror!$"

Glassfields_Text_BeauDefeat:
	.string "Shattered!$"

Glassfields_Text_BeauPost:
	.string "At night the glass glows a\n"
	.string "little. Pretty, huh?\p"
	.string "...It's not supposed to do that,\n"
	.string "is it.$"

Glassfields_Text_HeidiIntro:
	.string "Only cactus POKéMON grow out here\n"
	.string "since the ASHFALL turned the sand\l"
	.string "to glass!$"

Glassfields_Text_HeidiDefeat:
	.string "Ouch, a prickly loss.$"

Glassfields_Text_HeidiPost:
	.string "Cactus don't need much water.\n"
	.string "Good thing. There isn't any.$"

Glassfields_Text_BeckyIntro:
	.string "Watch your step! The glass crust\n"
	.string "breaks and the hot sand under it\l"
	.string "swallows you!$"

Glassfields_Text_BeckyDefeat:
	.string "I sank... right through the\n"
	.string "crust.$"

Glassfields_Text_BeckyPost:
	.string "My TRAPINCH dug up a HALCYON\n"
	.string "helmet yesterday.\p"
	.string "There was a dosimeter clipped to\n"
	.string "it. The needle was stuck at max.$"

Glassfields_Text_BryanIntro:
	.string "Climbed every slag heap between\n"
	.string "here and THE KILN. Let's rumble!$"

Glassfields_Text_BryanDefeat:
	.string "Rolled right over me, like a\n"
	.string "loose cinder.$"

Glassfields_Text_BryanPost:
	.string "Soil trucks run this road day\n"
	.string "and night now. Heading west, to\l"
	.string "THE KILN.\p"
	.string "Drivers wear masks. They never\n"
	.string "stop for anybody.$"

Glassfields_Text_BrandenIntro:
	.string "HALCYON survey team. This sector\n"
	.string "is under measurement. Leave.$"

Glassfields_Text_BrandenDefeat:
	.string "That reading's going in my\n"
	.string "report.$"

Glassfields_Text_BrandenPost:
	.string "We measure the glass every week.\n"
	.string "The numbers go down, slowly.\p"
	.string "Officially, we measure nothing.$"

Glassfields_Text_Scavenger:
	.string "Eight years ago the sky went\n"
	.string "white. Next morning the sand\l"
	.string "out here was glass.\p"
	.string "Fire doesn't do that, kid. Not\n"
	.string "ordinary fire.$"

Glassfields_Text_Trucker:
	.string "I used to drive soil trucks for\n"
	.string "HALCYON. Good money.\p"
	.string "Then my gums started bleeding.\n"
	.string "I quit. Now I just walk.$"

Glassfields_Text_Hiker:
	.string "That tower in the dunes is an\n"
	.string "old CORE cooling stack.\p"
	.string "The blast threw it all the way\n"
	.string "out here. Think about that.$"

Glassfields_Text_Girl:
	.string "There used to be a rest stop up\n"
	.string "here. Now it's just us and the\l"
	.string "berries.$"

Glassfields_Text_SouthSign:
	.string "GLASSFIELDS\n"
	.string "{DOWN_ARROW} RUSTLINE$"

Glassfields_Text_KilnSign:
	.string "GLASSFIELDS\n"
	.string "{LEFT_ARROW} THE KILN$"

Glassfields_Text_NorthSign:
	.string "GLASSFIELDS\n"
	.string "{LEFT_ARROW} OLD HIGHWAY to LANTERNROW$"

Glassfields_Text_BoardedHouseSign:
	.string "A family name used to be painted\n"
	.string "here. HALCYON paint covers it.$"

Glassfields_Text_BoardedDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is boarded shut. Ash\n"
	.string "has drifted against it.$"

Glassfields_Text_SurveyStation:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The doors are locked. Through\n"
	.string "the glass you can see racks of\l"
	.string "humming equipment.$"

Glassfields_Text_SurveyStationSign:
	.string "HALCYON INDUSTRIES\n"
	.string "FIELD SURVEY STATION 3\l"
	.string "AUTHORIZED STAFF ONLY$"

Glassfields_Text_SealedRuins:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An old stone doorway, sealed\n"
	.string "with fresh concrete.$"

Glassfields_Text_CoolingStack:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A huge cracked chimney stands in\n"
	.string "the dunes, half buried in glass.\p"
	.string "Stamped on its side:\n"
	.string "CORE COOLING STACK 2.$"

Glassfields_Text_RestStopSign:
	.string "OLD REST STOP\n"
	.string "Closed until further notice.$"

Glassfields_Text_GlassTip:
	.string "WARNING: FUSED SAND IS SHARP.\n"
	.string "Do not walk barefoot.\l"
	.string "Do not take glass home.$"

@ ---------------- old highway roadblock (VAR_HIGHWAY_STATE 0 until badge 4) ----------------
Glassfields_EventScript_Roadblock::
	lockall
	goto_if_set FLAG_BADGE04_GET, Glassfields_EventScript_RoadblockCleared
	msgbox Glassfields_Text_Roadblock, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Glassfields_Movement_StepBackRight
	waitmovement 0
	releaseall
	end

Glassfields_EventScript_RoadblockCleared::
	setvar VAR_HIGHWAY_STATE, 1
	releaseall
	end

Glassfields_EventScript_RoadblockWorker::
	msgbox Glassfields_Text_Roadblock, MSGBOX_NPC
	end

Glassfields_Movement_StepBackRight:
	walk_right
	step_end

Glassfields_Text_Roadblock:
	.string "FOUNDRY WORKER: Slag slide! The\n"
	.string "old highway's buried past here.\p"
	.string "We're digging it out for BRAM,\n"
	.string "but it'll take a while.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

Glassfields_EventScript_Trucker_Burn::
	msgbox Glassfields_Text_TruckerBurn, MSGBOX_NPC
	end

Glassfields_EventScript_Trucker_Seal::
	msgbox Glassfields_Text_TruckerSeal, MSGBOX_NPC
	end

Glassfields_Text_TruckerBurn:
	.string "TRUCKER: Covenant convoys every\n"
	.string "day, hauling glass north for\l"
	.string "their furnaces.$"

Glassfields_Text_TruckerSeal:
	.string "TRUCKER: Road crews are clearing\n"
	.string "the slag. By spring you'll drive\l"
	.string "this in an hour.$"

@ <<< requiem towns

@ >>> door lines (tools/ashen/gen_door_lines.py)
Glassfields_EventScript_DoorLine1::
	msgbox Glassfields_Text_DoorLine1, MSGBOX_SIGN
	end

Glassfields_EventScript_DoorLine2::
	msgbox Glassfields_Text_DoorLine2, MSGBOX_SIGN
	end

Glassfields_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Boarded shut. A survey stake is\n"
	.string "driven into the step, flagged in\l"
	.string "HALCYON orange.$"

Glassfields_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is boarded shut. Ash has\n"
	.string "drifted against it.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
Glassfields_EventScript_Static::
	msgbox Glassfields_Text_Static, MSGBOX_NPC
	end

Glassfields_Text_Static:
	.string "HALCYON tested its battle sims\n"
	.string "out here, where nobody would\l"
	.string "watch.\p"
	.string "One setting took the luck out of\n"
	.string "every hit. NODAMAGEROLL. Every\l"
	.string "attack does the same damage,\l"
	.string "every time.\p"
	.string "The STATIC likes things\n"
	.string "predictable.$"

@ <<< static


@ >>> strays (tools/ashen/gen_strays.py)
Glassfields_OnTransitionStray::
	call Glassfields_EventScript_FactionsTransition
	call Glassfields_OnTransitionRecipe
	call Glassfields_OnTransitionDust
	call Glassfields_OnTransitionWanted
	call Glassfields_OnTransitionRoamer
	call Glassfields_OnTransitionGlass
	call Glassfields_OnTransitionVigil
	call Glassfields_OnTransitionToy
	setvar VAR_0x8004, 1
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
Glassfields_OnTransitionStrayEnd::
	return

Glassfields_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_SKITTY, CRY_MODE_NORMAL
	msgbox Glassfields_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox Glassfields_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_StrayNoTags
	msgbox Glassfields_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_GLASSFIELDS
	msgbox Glassfields_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_StrayNoTags::
	msgbox Glassfields_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A SKITTY, grey with dust, licking\n"
	.string "glass grit out of its paws.$"

Glassfields_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“MOTH. Indoor cat! If found, the\l"
	.string "VANCE family, Kiln Row 3.”$"

Glassfields_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

Glassfields_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MOTH sniffs the tag, looks at\n"
	.string "you, and sets off down the road\l"
	.string "toward SALTGATE.$"

Glassfields_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

Glassfields_Text_CoolingStackHatch:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Its maintenance hatch has been\n"
	.string "forced open. Warm air breathes\l"
	.string "out of it. Climb inside?$"

@ >>> toys (tools/ashen/gen_strays.py)
Glassfields_OnTransitionToy::
	setvar VAR_0x8004, 1
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
Glassfields_OnTransitionToyEnd::
	return

Glassfields_EventScript_Toy::
	lock
	msgbox Glassfields_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_GLASSFIELDS
	msgbox Glassfields_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A SKITTY doll, half buried. Sand\n"
	.string "has got into the stitching. One\l"
	.string "button eye is melted to a bead of\l"
	.string "glass.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“BENJI. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

Glassfields_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck BENJI's SKITTY doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> bounty
Glassfields_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, Glassfields_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, Glassfields_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_ODA, Glassfields_Text_BountyIntro, Glassfields_Text_BountyDefeat
	msgbox Glassfields_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

Glassfields_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_2, Glassfields_EventScript_BountyTomorrow
	msgbox Glassfields_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_ODA
	trainerbattle_single TRAINER_BOUNTY_ODA, Glassfields_Text_BountyRehiredIntro, Glassfields_Text_BountyRehiredDefeat, Glassfields_EventScript_BountyRehiredWon
	release
	end

Glassfields_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_2
	msgbox Glassfields_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

Glassfields_EventScript_BountyNotToday::
	msgbox Glassfields_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_BountyTomorrow::
	msgbox Glassfields_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

Glassfields_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

Glassfields_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

Glassfields_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

Glassfields_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

Glassfields_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

Glassfields_EventScript_BountyEarly::
	msgbox Glassfields_Text_BountyEarly, MSGBOX_NPC
	end

Glassfields_Text_BountyIntro:
	.string "Every house in this valley is\n"
	.string "“unsound”. I write it down, the\l"
	.string "crews come, and the sand takes\l"
	.string "the rest.\p"
	.string "Your face is on the PRESS board,\n"
	.string "too, you know.$"

Glassfields_Text_BountyDefeat:
	.string "Unsound. Very unsound.$"

Glassfields_Text_BountyAfter:
	.string "Take my notice down if you want.\n"
	.string "The sand will still be here.$"

Glassfields_Text_BountyEarly:
	.string "Halcyon survey. The ground here\n"
	.string "is unsound. Keep walking.$"

@ <<< bounty

@ >>> vigil (tools/ashen/gen_strays.py)
Glassfields_OnTransitionVigil::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 1
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
Glassfields_OnTransitionVigilEnd::
	return

Glassfields_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 1
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_EventScript_VigilLit
	msgbox Glassfields_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_VigilNoCandle
	msgbox Glassfields_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_VigilEnd
	setvar VAR_0x8004, 1
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_GLASSFIELDS
	addobject LOCALID_VIGIL_GLASSFIELDS
	playse SE_M_EMBER
	waitse
	msgbox Glassfields_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_VigilNoCandle::
	msgbox Glassfields_Text_VigilNoCandle, MSGBOX_DEFAULT
Glassfields_EventScript_VigilEnd::
	release
	end

Glassfields_EventScript_VigilLit::
	msgbox Glassfields_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the bus\l"
	.string "shelter. The candle in it was\l"
	.string "never lit.$"

Glassfields_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

Glassfields_Text_VigilAsk:
	.string "Light a vigil candle here?$"

Glassfields_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Eleven people waited here for the\n"
	.string "03:30 evacuation bus. The shelter\l"
	.string "melted into the sand around them.$"

Glassfields_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the bus shelter.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Glassfields_EventScript_Scavenger_Burn2::
	msgbox Glassfields_Text_ScavengerBurn2, MSGBOX_NPC
	end

Glassfields_EventScript_Scavenger_Seal2::
	msgbox Glassfields_Text_ScavengerSeal2, MSGBOX_NPC
	end

Glassfields_Text_ScavengerBurn2:
	.string "The Covenant hauls the glass\n"
	.string "north and melts it into windows.\l"
	.string "Our sky, in their houses.$"

Glassfields_Text_ScavengerSeal2:
	.string "The PRESS printed what made the\n"
	.string "glass. Now people come out here\l"
	.string "and just stand.\p"
	.string "I sell them water. Seems wrong to\n"
	.string "charge.$"


Glassfields_EventScript_Girl_Burn2::
	msgbox Glassfields_Text_GirlBurn2, MSGBOX_NPC
	end

Glassfields_EventScript_Girl_Seal2::
	msgbox Glassfields_Text_GirlSeal2, MSGBOX_NPC
	end

Glassfields_Text_GirlBurn2:
	.string "The berries came up red this\n"
	.string "year, not purple. Grandma says\l"
	.string "that's the ash talking.$"

Glassfields_Text_GirlSeal2:
	.string "They're putting the rest stop\n"
	.string "back! With a roof and everything!$"

@ <<< requiem towns 2

@ >>> glass (tools/ashen/gen_strays.py)
Glassfields_OnTransitionGlass::
	setvar VAR_0x8004, 1
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
Glassfields_OnTransitionGlassEnd::
	return

Glassfields_EventScript_Glass::
	lock
	msgbox Glassfields_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox Glassfields_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_GLASSFIELDS
	msgbox Glassfields_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

Glassfields_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: a dune at noon,\l"
	.string "every grain a fleck of gold\l"
	.string "glass, a lizard sleeping in the\l"
	.string "sun.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "SAND. O.”$"

Glassfields_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> roamer (tools/ashen/gen_strays.py)
Glassfields_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
Glassfields_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> fossils (tools/ashen/gen_strays.py)
Glassfields_EventScript_Hetty::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_DIG, Glassfields_EventScript_HettyDug
	msgbox Glassfields_Text_HettyAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_HettyNo
	msgbox Glassfields_Text_HettyDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	playse SE_M_DIG
	waitse
	setflag FLAG_DAILY_ASHEN_DIG
	random 11
	goto_if_eq VAR_RESULT, 0, Glassfields_EventScript_HettyGot0
	goto_if_eq VAR_RESULT, 1, Glassfields_EventScript_HettyGot1
	goto_if_eq VAR_RESULT, 2, Glassfields_EventScript_HettyGot2
	goto_if_eq VAR_RESULT, 3, Glassfields_EventScript_HettyGot3
	goto_if_eq VAR_RESULT, 4, Glassfields_EventScript_HettyGot4
	goto_if_eq VAR_RESULT, 5, Glassfields_EventScript_HettyGot5
	goto_if_eq VAR_RESULT, 6, Glassfields_EventScript_HettyGot6
	goto_if_eq VAR_RESULT, 7, Glassfields_EventScript_HettyGot7
	goto_if_eq VAR_RESULT, 8, Glassfields_EventScript_HettyGot8
	goto_if_eq VAR_RESULT, 9, Glassfields_EventScript_HettyGot9
	goto_if_eq VAR_RESULT, 10, Glassfields_EventScript_HettyGot10
	end

Glassfields_EventScript_HettyGot0::
	msgbox Glassfields_Text_HettyGot0, MSGBOX_DEFAULT
	giveitem ITEM_HELIX_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot0:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "spiral shell, set in the old\l"
	.string "rock.$"

Glassfields_EventScript_HettyGot1::
	msgbox Glassfields_Text_HettyGot1, MSGBOX_DEFAULT
	giveitem ITEM_DOME_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "domed shell, set in the old rock.$"

Glassfields_EventScript_HettyGot2::
	msgbox Glassfields_Text_HettyGot2, MSGBOX_DEFAULT
	giveitem ITEM_OLD_AMBER
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "lump of amber, set in the old\l"
	.string "rock.$"

Glassfields_EventScript_HettyGot3::
	msgbox Glassfields_Text_HettyGot3, MSGBOX_DEFAULT
	giveitem ITEM_ROOT_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot3:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "stone root, set in the old rock.$"

Glassfields_EventScript_HettyGot4::
	msgbox Glassfields_Text_HettyGot4, MSGBOX_DEFAULT
	giveitem ITEM_CLAW_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot4:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "stone claw, set in the old rock.$"

Glassfields_EventScript_HettyGot5::
	msgbox Glassfields_Text_HettyGot5, MSGBOX_DEFAULT
	giveitem ITEM_SKULL_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot5:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "thick skull, set in the old rock.$"

Glassfields_EventScript_HettyGot6::
	msgbox Glassfields_Text_HettyGot6, MSGBOX_DEFAULT
	giveitem ITEM_ARMOR_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot6:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: an\l"
	.string "armoured plate, set in the old\l"
	.string "rock.$"

Glassfields_EventScript_HettyGot7::
	msgbox Glassfields_Text_HettyGot7, MSGBOX_DEFAULT
	giveitem ITEM_COVER_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot7:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "shell cover, set in the old rock.$"

Glassfields_EventScript_HettyGot8::
	msgbox Glassfields_Text_HettyGot8, MSGBOX_DEFAULT
	giveitem ITEM_PLUME_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot8:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "feathered imprint, set in the old\l"
	.string "rock.$"

Glassfields_EventScript_HettyGot9::
	msgbox Glassfields_Text_HettyGot9, MSGBOX_DEFAULT
	giveitem ITEM_JAW_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot9:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "great jaw, set in the old rock.$"

Glassfields_EventScript_HettyGot10::
	msgbox Glassfields_Text_HettyGot10, MSGBOX_DEFAULT
	giveitem ITEM_SAIL_FOSSIL
	goto Glassfields_EventScript_HettyAfter

Glassfields_Text_HettyGot10:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Under the glass crust, your\n"
	.string "trowel scrapes something hard: a\l"
	.string "fan of bone, set in the old rock.$"

Glassfields_EventScript_HettyAfter::
	msgbox Glassfields_Text_HettyAfter, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_HettyNo::
	msgbox Glassfields_Text_HettyNo, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_HettyDug::
	msgbox Glassfields_Text_HettyDug, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_HettyAsk:
	.string "HETTY: The heat that night\n"
	.string "cracked the bedrock wide open.\l"
	.string "Things in there nobody's seen for\l"
	.string "a million years.\p"
	.string "HETTY: I let one digger a day\n"
	.string "into my crack. Want a go?$"

Glassfields_Text_HettyDig:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}HETTY hands you a trowel. You\n"
	.string "climb down into the crack and\l"
	.string "dig.$"

Glassfields_Text_HettyAfter:
	.string "HETTY: Not bad! Take it to the\n"
	.string "GARDENSHADE LAB. FERN's got a\l"
	.string "fossil doctor working out of the\l"
	.string "back now.$"

Glassfields_Text_HettyNo:
	.string "HETTY: Suit yourself. The rock'll\n"
	.string "still be here tomorrow. It's good\l"
	.string "at that.$"

Glassfields_Text_HettyDug:
	.string "HETTY: One dig a day. The crack\n"
	.string "needs to settle. Come back\l"
	.string "tomorrow.$"

@ <<< fossils

@ >>> wanted
Glassfields_OnTransitionWanted::
	setflag FLAG_TEMP_19
	goto_if_lt VAR_ASHEN_STORY, 39, Glassfields_OnTransitionWantedEnd
	goto_if_unset FLAG_ASHEN_BOUNTY_ALL, Glassfields_OnTransitionWantedEnd
	clearflag FLAG_TEMP_19
Glassfields_OnTransitionWantedEnd::
	return

Glassfields_EventScript_Wanted::
	trainerbattle_single TRAINER_WANTED_PELLAM, Glassfields_Text_WantedIntro, Glassfields_Text_WantedDefeat
	msgbox Glassfields_Text_WantedAfter, MSGBOX_AUTOCLOSE
	end

Glassfields_Text_WantedIntro:
	.string "TREASURER PELLAM: I paid for all\n"
	.string "of it. The cement, the clinics,\l"
	.string "the camp, the plan. Every receipt\l"
	.string "in my own hand.\p"
	.string "Out here the sand fills in your\n"
	.string "footprints. I liked that. Until\l"
	.string "you.$"

Glassfields_Text_WantedDefeat:
	.string "The accounts... are closed.$"

Glassfields_Text_WantedAfter:
	.string "PELLAM: Seven signatures. Mine\n"
	.string "was the last. Go and collect. The\l"
	.string "PRESS can have the receipts.$"

@ <<< wanted

@ >>> dust (tools/ashen/gen_strays.py)
Glassfields_OnTransitionDust::
	special AshenDustStormNow
	goto_if_eq VAR_RESULT, FALSE, Glassfields_OnTransitionDustEnd
	setweather WEATHER_SANDSTORM
Glassfields_OnTransitionDustEnd::
	return

@ <<< dust

@ >>> treasure (tools/ashen/gen_strays.py)
Glassfields_EventScript_Treasure::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_TreasureNothing
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_EventScript_TreasureDug
	msgbox Glassfields_Text_TreasureDig, MSGBOX_DEFAULT
	playse SE_M_DIG
	waitse
	delay 20
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 9
	special AshenBitSet
	msgbox Glassfields_Text_TreasureFound, MSGBOX_DEFAULT
	giveitem ITEM_GOLD_BOTTLE_CAP
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	call EventScript_AshenTreasureCheckAll
	releaseall
	end

Glassfields_EventScript_TreasureDug::
	msgbox Glassfields_Text_TreasureFilled, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_EventScript_TreasureNothing::
	releaseall
	end

Glassfields_Text_TreasureDig:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The ground here matches the X on\n"
	.string "the map scrap. {PLAYER} digs into\l"
	.string "the ash...$"

Glassfields_Text_TreasureFound:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A rusted tin box, sealed with\n"
	.string "wax. Inside, wrapped in\l"
	.string "oilcloth...$"

Glassfields_Text_TreasureFilled:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hole where the cache was,\n"
	.string "filled back in.$"

@ <<< treasure

@ >>> grotto (tools/ashen/gen_grottos.py)
Glassfields_EventScript_GrottoGap::
	lockall
	msgbox Glassfields_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox Glassfields_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 41
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_GLASSFIELDS, 7, 11
	waitstate
Glassfields_EventScript_GrottoGapEnd::
	releaseall
	end

Glassfields_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}At the foot of the rock the sand\n"
	.string "has fallen into a hole. Light\l"
	.string "glints down there, like glass.$"

Glassfields_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> recipes (tools/ashen/gen_strays.py)
Glassfields_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
Glassfields_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

Glassfields_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 9
	special AshenBitSet
	removeobject LOCALID_RECIPE_GLASSFIELDS
	setflag FLAG_TEMP_15
	msgbox Glassfields_Text_Recipe, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “CINDER TEA,” in a careful\l"
	.string "hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “A spoon of honey for\n"
	.string "every trainer who comes in broke.\l"
	.string "They pay you back.” It is signed\l"
	.string "“MUM - THE LANTERN.”$"

@ <<< recipes

@ >>> seam (tools/ashen/gen_seam.py)
Glassfields_EventScript_Seam::
	lockall
	goto_if_lt VAR_ASHEN_STORY, 12, Glassfields_EventScript_SeamShut
	goto_if_set FLAG_DAILY_ASHEN_SEAM, Glassfields_EventScript_SeamDone
	msgbox Glassfields_Text_SeamAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_SeamNo
	setflag FLAG_DAILY_ASHEN_SEAM
	msgbox Glassfields_Text_SeamGo, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special StartMining
	releaseall
	end

Glassfields_EventScript_SeamShut::
	msgbox Glassfields_Text_SeamShut, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_EventScript_SeamDone::
	msgbox Glassfields_Text_SeamDone, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_EventScript_SeamNo::
	msgbox Glassfields_Text_SeamNo, MSGBOX_DEFAULT
	releaseall
	end

Glassfields_Text_SeamShut:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A seam of old rock shows through\n"
	.string "the glass crust.$"

Glassfields_Text_SeamAsk:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A seam of old rock shows through\n"
	.string "the glass crust. HETTY's hammer\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}and pick lean against it, and a\n"
	.string "chalk note: “ONE GO A DAY. MIND\l"
	.string "THE WALL, IT COMES DOWN.”\p"
	.string "Work the seam?$"

Glassfields_Text_SeamGo:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You take up the hammer.$"

Glassfields_Text_SeamDone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The seam is chipped raw. HETTY's\n"
	.string "note: “ONE GO A DAY.” Tomorrow.$"

Glassfields_Text_SeamNo:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You leave the tools where they\n"
	.string "are.$"

@ <<< seam

@ >>> weather (tools/ashen/gen_strays.py)
Glassfields_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 2
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox Glassfields_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 2
	special AshenBitSet
	playse SE_SUCCESS
	msgbox Glassfields_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_WeatherStationAgain::
	msgbox Glassfields_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_WeatherStationAsleep::
	msgbox Glassfields_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_WeatherStationIdle::
	msgbox Glassfields_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

Glassfields_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

Glassfields_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

Glassfields_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 3 - GLASSFIELDS. “03:31.\n"
	.string "DUST AND ASH TOGETHER. SEEN 20 M.\l"
	.string "WIND EAST, RISING.”$"

Glassfields_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger only wakes when its\n"
	.string "dust sensor trips. Storms blow up\l"
	.string "over the GLASSFIELDS by day,\l"
	.string "about one hour in three.$"

@ <<< weather

@ >>> factions
Glassfields_EventScript_FactionsTransition::
	call Glassfields_EventScript_RustTransition
	return

Glassfields_EventScript_RustTransition::
	setvar VAR_0x8004, 1
	special AshenCampStands
	goto_if_eq VAR_RESULT, FALSE, Glassfields_EventScript_RustHide
	clearflag FLAG_TEMP_11
	return
Glassfields_EventScript_RustHide::
	setflag FLAG_TEMP_11
	return

Glassfields_EventScript_RustDealer::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_EventScript_RustMenu
	setvar VAR_0x8004, 1
	special AshenCampFound
	msgbox Glassfields_Text_RustIntro, MSGBOX_DEFAULT
Glassfields_EventScript_RustMenu::
	message Glassfields_Text_RustWhat
	waitmessage
	dynmultichoice 0, 0, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, AshenRust_Text_Trade, AshenRust_Text_Drive, AshenRust_Text_Burner, gText_Cancel2
	switch VAR_RESULT
	case 0, Glassfields_EventScript_RustTrade
	case 1, Glassfields_EventScript_RustDrive
	case 2, Glassfields_EventScript_RustBurner
	msgbox AshenRust_Text_Bye, MSGBOX_DEFAULT
	release
	end

Glassfields_EventScript_RustTrade::
	message AshenRust_Text_Stock
	waitmessage
	special AshenBlackMarketOpen
	pokemart Glassfields_RustStock
	special AshenBlackMarketClose
	goto Glassfields_EventScript_RustMenu

Glassfields_EventScript_RustBurner::
	call AshenRust_EventScript_Burner
	goto Glassfields_EventScript_RustMenu

Glassfields_EventScript_RustDrive::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 7
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Glassfields_EventScript_RustDriveAgain
	specialvar VAR_RESULT, AshenCampSnitch
	goto_if_eq VAR_RESULT, TRUE, AshenRust_EventScript_Snitch
	msgbox Glassfields_Text_RustDrive, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Glassfields_EventScript_RustMenu
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_NoMoney
	removemoney 2000
	playse SE_SHOP
	waitse
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 7
	special AshenBitSet
Glassfields_EventScript_RustDriveRead::
	playse SE_PC_LOGIN
	msgbox AshenRust_Text_Plug, MSGBOX_DEFAULT
	msgbox Text_AshenTerminal_1, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_ARCHIVE
	setvar VAR_0x8004, 1
	special AshenBitSet
	goto Glassfields_EventScript_RustMenu

Glassfields_EventScript_RustDriveAgain::
	msgbox AshenRust_Text_DriveAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Glassfields_EventScript_RustDriveRead
	goto Glassfields_EventScript_RustMenu

Glassfields_EventScript_RustMedic::
	lock
	faceplayer
	msgbox Glassfields_Text_RustMedic, MSGBOX_DEFAULT
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox AshenRust_Text_Healed, MSGBOX_DEFAULT
	release
	end

	.align 2
Glassfields_RustStock:
	.2byte ITEM_TM_DIG
	.2byte ITEM_TM_ROCK_TOMB
	.2byte ITEM_TM_SANDSTORM
	.2byte ITEM_TM_SLUDGE_BOMB
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SAFETY_GOGGLES
	.2byte ITEM_GLOWING_RAD_TONIC
	.2byte ITEM_GLOWING_RAD_STIM
	.2byte ITEM_GLOWING_ASH_CANDY
	.2byte ITEM_DECON_SPRAY
	.2byte ITEM_FILTERED_RATIONS
	.2byte ITEM_OVERCLOCKED_CAPACITOR
	pokemartlistend

Glassfields_Text_RustIntro:
	.string "KESTREL: You walked past three\n"
	.string "HALCYON markers to get here.\l"
	.string "Good. Nobody else bothers.\p"
	.string "This camp is RUSTBREAKER ground.\n"
	.string "We sell what the glass gives up.\l"
	.string "Buying?$"

Glassfields_Text_RustWhat:
	.string "KESTREL: What'll it be?$"

Glassfields_Text_RustDrive:
	.string "KESTREL: A WELLNESS OFFICE\n"
	.string "courier dropped this in the sand.\l"
	.string "Soil figures. The real ones.\l"
	.string "¥2000 and it's yours. Deal?$"

Glassfields_Text_RustMedic:
	.string "SOLDER: Camp rules. Nobody bleeds\n"
	.string "here, file or no file. Let's see\l"
	.string "them.$"

@ <<< factions
