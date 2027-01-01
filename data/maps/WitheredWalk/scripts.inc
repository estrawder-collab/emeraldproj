@ Ashen Requiem: Withered Walk (Route 117 layout). The flower road between Rustline and Gardenshade.

WitheredWalk_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, WitheredWalk_OnLoad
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
	goto_if_ge VAR_ASHEN_STORY, 39, WitheredWalk_EventScript_PreserveDoor  @ preserve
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
	call WitheredWalk_EventScript_FactionsTransition
	call WitheredWalk_OnTransitionRecipe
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
	.string "family, 12 Orchard Lane,\l"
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
	.string "sound. The ash came down before\l"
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


@ >>> roamer (tools/ashen/gen_strays.py)
WitheredWalk_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
WitheredWalk_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> nursery (tools/ashen/gen_strays.py)
WitheredWalk_EventScript_NurseryGideon::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 10, WitheredWalk_EventScript_NurseryGideonEarly
	goto_if_eq VAR_ASHEN_NURSERY, 0, WitheredWalk_EventScript_NurserySurprise
	goto_if_lt VAR_ASHEN_STORY, 18, WitheredWalk_EventScript_NurseryGideonWait
	special GetDaycareMonNicknames
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, WitheredWalk_EventScript_NurseryEgg
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, WitheredWalk_EventScript_NurseryOne
	goto_if_eq VAR_RESULT, DAYCARE_TWO_MONS, WitheredWalk_EventScript_NurseryTwo
	msgbox WitheredWalk_Text_NurserySeeFay, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryEgg::
	msgbox WitheredWalk_Text_NurseryWantEgg, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryTakeEgg
	msgbox WitheredWalk_Text_NurseryKeepEgg, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryTakeEgg
	msgbox WitheredWalk_Text_NurseryIllKeepIt, MSGBOX_DEFAULT
	special RejectEggFromDayCare
	release
	end

WitheredWalk_EventScript_NurseryTakeEgg::
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_ne VAR_RESULT, PARTY_SIZE, WitheredWalk_EventScript_NurseryGiveEgg
	msgbox WitheredWalk_Text_NurseryNoRoomEgg, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryGiveEgg::
	message WitheredWalk_Text_NurseryGotEgg
	playfanfare MUS_LEVEL_UP
	waitfanfare
	waitbuttonpress
	msgbox WitheredWalk_Text_NurseryCareForIt, MSGBOX_DEFAULT
	special GiveEggFromDaycare
	release
	end

WitheredWalk_EventScript_NurseryOne::
	msgbox WitheredWalk_Text_NurseryOneFine, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryTwo::
	msgbox WitheredWalk_Text_NurseryTwoFine, MSGBOX_DEFAULT
	special SetDaycareCompatibilityString
	special ShowFieldMessageStringVar4
	waitmessage
	waitbuttonpress
	release
	end

WitheredWalk_EventScript_NurseryGideonEarly::
	msgbox WitheredWalk_Text_NurseryGideonEarly, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryGideonWait::
	msgbox WitheredWalk_Text_NurseryGideonWait, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurserySurprise::
	msgbox WitheredWalk_Text_NurserySurprise, MSGBOX_DEFAULT
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, WitheredWalk_EventScript_NurserySurpriseFull
	giveegg SPECIES_MAREEP
	setvar VAR_ASHEN_NURSERY, 1
	message WitheredWalk_Text_NurseryGotEgg
	playfanfare MUS_LEVEL_UP
	waitfanfare
	waitbuttonpress
	msgbox WitheredWalk_Text_NurserySurpriseAfter, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurserySurpriseFull::
	msgbox WitheredWalk_Text_NurserySurpriseFull, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryFayEarly::
	msgbox WitheredWalk_Text_NurseryFayEarly, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryFayMid::
	goto_if_eq VAR_ASHEN_NURSERY, 0, WitheredWalk_EventScript_NurseryFayEggHint
	msgbox WitheredWalk_Text_NurseryFayMid, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryFayEggHint::
	msgbox WitheredWalk_Text_NurseryFayEggHint, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryFay::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 10, WitheredWalk_EventScript_NurseryFayEarly
	goto_if_lt VAR_ASHEN_STORY, 18, WitheredWalk_EventScript_NurseryFayMid
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_EGG_WAITING, WitheredWalk_EventScript_NurseryFayEgg
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, WitheredWalk_EventScript_NurseryFayOne
	goto_if_eq VAR_RESULT, DAYCARE_TWO_MONS, WitheredWalk_EventScript_NurseryFayTwo
	msgbox WitheredWalk_Text_NurseryWelcome, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryGive
	msgbox WitheredWalk_Text_NurseryComeAgain, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryGive::
	specialvar VAR_RESULT, CountPartyNonEggMons
	goto_if_eq VAR_RESULT, 1, WitheredWalk_EventScript_NurseryOnlyOne
	specialvar VAR_RESULT, CountPartyAliveNonEggMons
	goto_if_eq VAR_RESULT, 2, WitheredWalk_EventScript_NurseryOnlyTwoAlive
	msgbox WitheredWalk_Text_NurseryWhich, MSGBOX_DEFAULT
	chooseboxmon SELECT_PC_MON_DAYCARE
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, WitheredWalk_EventScript_NurseryBye
	specialvar VAR_RESULT, CountPartyAliveNonEggMons_IgnoreVar0x8004Slot
	goto_if_eq VAR_RESULT, 0, WitheredWalk_EventScript_NurseryNoneAlive
	specialvar VAR_0x8005, GetSelectedMonNicknameAndSpecies
	waitse
	playmoncry VAR_0x8005, CRY_MODE_NORMAL
	msgbox WitheredWalk_Text_NurseryWellRaise, MSGBOX_DEFAULT
	waitmoncry
	special StoreSelectedPokemonInDaycare
	callnative UpdateFollowingPokemon
	incrementgamestat GAME_STAT_USED_DAYCARE
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, WitheredWalk_EventScript_NurseryOneMore
	release
	end

WitheredWalk_EventScript_NurseryBye::
	msgbox WitheredWalk_Text_NurseryComeAgain, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryOneMore::
	msgbox WitheredWalk_Text_NurseryOneMore, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryGive
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryOnlyOne::
	msgbox WitheredWalk_Text_NurseryOnlyOne, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryNoneAlive::
	msgbox WitheredWalk_Text_NurseryNoneAlive, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryOnlyTwoAlive::
	msgbox WitheredWalk_Text_NurseryOnlyTwoAlive, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryFayEgg::
	msgbox WitheredWalk_Text_NurseryGideonLooking, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryLevels::
	specialvar VAR_RESULT, GetNumLevelsGainedFromDaycare
	call_if_ne VAR_RESULT, 0, WitheredWalk_EventScript_NurseryGrown
	return

WitheredWalk_EventScript_NurseryGrown::
	msgbox WitheredWalk_Text_NurseryGrown, MSGBOX_DEFAULT
	return

WitheredWalk_EventScript_NurseryFayOne::
	msgbox WitheredWalk_Text_NurseryGoodToSee, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	call WitheredWalk_EventScript_NurseryLevels
	msgbox WitheredWalk_Text_NurseryOneMore, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryGive
	msgbox WitheredWalk_Text_NurseryTakeBack, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryRetrieve
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryFayTwo::
	msgbox WitheredWalk_Text_NurseryGoodToSee, MSGBOX_DEFAULT
	setvar VAR_0x8004, 0
	call WitheredWalk_EventScript_NurseryLevels
	setvar VAR_0x8004, 1
	call WitheredWalk_EventScript_NurseryLevels
	msgbox WitheredWalk_Text_NurseryTakeBack, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryRetrieve
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryRetrieve::
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, WitheredWalk_EventScript_NurseryFull
	specialvar VAR_RESULT, GetDaycareState
	setvar VAR_0x8004, 0
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, WitheredWalk_EventScript_NurseryCost
	special ShowDaycareLevelMenu
	copyvar VAR_0x8004, VAR_RESULT
	goto_if_eq VAR_RESULT, DAYCARE_EXITED_LEVEL_MENU, WitheredWalk_EventScript_NurseryBye
	goto WitheredWalk_EventScript_NurseryCost
	end

WitheredWalk_EventScript_NurseryCost::
	special GetDaycareCostAndPrepareString
	msgbox WitheredWalk_Text_NurseryCost, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryPay
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryPay::
	specialvar VAR_RESULT, IsEnoughForCostInVar0x8005
	goto_if_eq VAR_RESULT, 1, WitheredWalk_EventScript_NurseryHandOver
	msgbox WitheredWalk_Text_NurseryNoMoney, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryHandOver::
	applymovement LOCALID_NURSERY_FAY, WitheredWalk_Movement_NurseryFetch
	waitmovement 0
	specialvar VAR_RESULT, TakePokemonFromDaycare
	special SubtractMoneyFromVar0x8005
	playse SE_SHOP
	msgbox WitheredWalk_Text_NurseryHeresYourMon, MSGBOX_DEFAULT
	waitse
	playmoncry VAR_RESULT, CRY_MODE_NORMAL
	msgbox WitheredWalk_Text_NurseryTookBack, MSGBOX_DEFAULT
	waitmoncry
	specialvar VAR_RESULT, GetDaycareState
	goto_if_eq VAR_RESULT, DAYCARE_ONE_MON, WitheredWalk_EventScript_NurseryOther
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryOther::
	msgbox WitheredWalk_Text_NurseryOther, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryRetrieve
	goto WitheredWalk_EventScript_NurseryBye
	end

WitheredWalk_EventScript_NurseryFull::
	msgbox WitheredWalk_Text_NurseryFull, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Movement_NurseryFetch:
	delay_16
	face_left
	delay_16
	delay_16
	face_right
	delay_16
	delay_16
	face_down
	step_end

WitheredWalk_Text_NurseryFayEarly:
	.string "FAY: This was the old nursery.\n"
	.string "Twenty years we minded POKéMON\l"
	.string "here, and there was always an EGG\l"
	.string "in the straw.\p"
	.string "Then the ash came, and they\n"
	.string "just... stopped. Not one EGG\l"
	.string "since. Not on the whole farm.$"

WitheredWalk_Text_NurseryGideonEarly:
	.string "GIDEON: I still turn the straw\n"
	.string "every morning. Habit. The POKéMON\l"
	.string "stopped breeding the year the ash\l"
	.string "fell.\p"
	.string "Nothing grows, nothing nests.\n"
	.string "They know something we don't.$"

WitheredWalk_Text_NurserySurprise:
	.string "GIDEON: You! Come and look at\n"
	.string "this. I was turning the straw\l"
	.string "this morning and... there.\p"
	.string "An EGG. The first one on this\n"
	.string "farm in eight years. FERN says\l"
	.string "the soil's on the mend. Maybe\l"
	.string "they knew before we did.\p"
	.string "FAY says it should go with\n"
	.string "someone who's out there making\l"
	.string "things better. That's you.$"

WitheredWalk_Text_NurserySurpriseAfter:
	.string "GIDEON: It's off the old flock's\n"
	.string "line, I'd wager. Keep it warm and\l"
	.string "keep walking.\p"
	.string "Give us a little longer to mend\n"
	.string "the pens, and we'll open the\l"
	.string "nursery proper.$"

WitheredWalk_Text_NurserySurpriseFull:
	.string "GIDEON: Your arms are full! Make\n"
	.string "some room in your party and come\l"
	.string "back for it. It'll keep.$"

WitheredWalk_Text_NurseryGideonWait:
	.string "GIDEON: Did it hatch? Ha! I'm\n"
	.string "still mending the pens. Another\l"
	.string "few weeks and we'll take POKéMON\l"
	.string "in again.$"

WitheredWalk_Text_NurseryFayEggHint:
	.string "FAY: GIDEON's been hollering for\n"
	.string "you all morning. Something in the\l"
	.string "straw! Go on, he's by the meadow\l"
	.string "gate.$"

WitheredWalk_Text_NurseryFayMid:
	.string "FAY: That EGG was the best news\n"
	.string "this farm's had in eight years.\l"
	.string "We're fixing up the old pens.\p"
	.string "Come back when things are a\n"
	.string "little further along, and we'll\l"
	.string "mind your POKéMON again.$"

WitheredWalk_Text_NurserySeeFay:
	.string "GIDEON: Our nursery's open again.\n"
	.string "The yard's half ash, but the\l"
	.string "POKéMON don't mind.\p"
	.string "Talk to FAY by the farmhouse if\n"
	.string "you want us to mind one or two.$"

WitheredWalk_Text_NurseryWantEgg:
	.string "GIDEON: Well, now. Look what\n"
	.string "turned up in the straw this\l"
	.string "morning. An EGG!\p"
	.string "Your two were together the whole\n"
	.string "time. Do you want it?$"

WitheredWalk_Text_NurseryKeepEgg:
	.string "GIDEON: You're sure? FAY's\n"
	.string "knitting it a little blanket\l"
	.string "already. Take it?$"

WitheredWalk_Text_NurseryIllKeepIt:
	.string "GIDEON: Then FAY keeps it. She'll\n"
	.string "be pleased, mind.$"

WitheredWalk_Text_NurseryNoRoomEgg:
	.string "GIDEON: Your arms are full. Make\n"
	.string "room in your party and come back\l"
	.string "for it.$"

WitheredWalk_Text_NurseryGotEgg:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} received the EGG from\n"
	.string "OLD GIDEON.$"

WitheredWalk_Text_NurseryCareForIt:
	.string "GIDEON: Keep it warm and keep\n"
	.string "walking. The first thing born on\l"
	.string "this farm in eight years.$"

WitheredWalk_Text_NurseryOneFine:
	.string "GIDEON: Your {STR_VAR_1}'s out in\n"
	.string "the meadow. Eating our last good\l"
	.string "grass, the rascal.$"

WitheredWalk_Text_NurseryTwoFine:
	.string "GIDEON: Your {STR_VAR_1} and\n"
	.string "{STR_VAR_2} are out in the\l"
	.string "meadow.$"

WitheredWalk_Text_NurseryWelcome:
	.string "FAY: This was the old nursery.\n"
	.string "When the ash came I didn't have\l"
	.string "the heart to shut the gate.\p"
	.string "GIDEON and I mind POKéMON again.\n"
	.string "Shall we raise one of yours?$"

WitheredWalk_Text_NurseryComeAgain:
	.string "FAY: Come back any time, dear.\n"
	.string "The kettle's always on.$"

WitheredWalk_Text_NurseryWhich:
	.string "FAY: Which one shall we look\n"
	.string "after?$"

WitheredWalk_Text_NurseryWellRaise:
	.string "FAY: Hello, {STR_VAR_1}. We'll\n"
	.string "take good care of you.\p"
	.string "Come back for it later, dear.$"

WitheredWalk_Text_NurseryOneMore:
	.string "FAY: We've room for one more. Two\n"
	.string "of them keep each other company.\l"
	.string "Leave another?$"

WitheredWalk_Text_NurseryOnlyOne:
	.string "FAY: You've only the one with\n"
	.string "you. You'd have nobody on the\l"
	.string "road!$"

WitheredWalk_Text_NurseryNoneAlive:
	.string "FAY: And what would you battle\n"
	.string "with, dear? Visit a clinic first.$"

WitheredWalk_Text_NurseryOnlyTwoAlive:
	.string "FAY: You'd be left with just one\n"
	.string "that can fight. Heal your team\l"
	.string "first.$"

WitheredWalk_Text_NurseryGideonLooking:
	.string "FAY: GIDEON's been looking for\n"
	.string "you! Something turned up in the\l"
	.string "straw. Go on, he's by the meadow.$"

WitheredWalk_Text_NurseryGrown:
	.string "FAY: By level, your {STR_VAR_1}\n"
	.string "has grown by {STR_VAR_2}.$"

WitheredWalk_Text_NurseryGoodToSee:
	.string "FAY: There you are! Good to see\n"
	.string "you, dear.$"

WitheredWalk_Text_NurseryTakeBack:
	.string "FAY: Would you like yours back?$"

WitheredWalk_Text_NurseryCost:
	.string "FAY: If you want your {STR_VAR_1}\n"
	.string "back, it's ¥{STR_VAR_2}. For the\l"
	.string "feed.$"

WitheredWalk_Text_NurseryNoMoney:
	.string "FAY: Oh dear. That's not quite\n"
	.string "enough for the feed.$"

WitheredWalk_Text_NurseryHeresYourMon:
	.string "FAY: Here you are. Brushed and\n"
	.string "fed.$"

WitheredWalk_Text_NurseryTookBack:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} took back {STR_VAR_1}\n"
	.string "from GRANNY FAY.$"

WitheredWalk_Text_NurseryOther:
	.string "FAY: And the other one too?$"

WitheredWalk_Text_NurseryFull:
	.string "FAY: Your party's full, dear.\n"
	.string "Make some room first.$"

WitheredWalk_EventScript_NurseryJem::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 18, WitheredWalk_EventScript_NurseryJemEarly
	msgbox WitheredWalk_Text_NurseryJemAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_EventScript_NurseryJemBye
WitheredWalk_EventScript_NurseryJemChoose::
	setmoverelearnerstate MOVE_RELEARNER_EGG_MOVES
	msgbox WitheredWalk_Text_NurseryJemWhich, MSGBOX_DEFAULT
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, WitheredWalk_EventScript_NurseryJemBye
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, WitheredWalk_EventScript_NurseryJemEgg
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_NurseryJemNone
	msgbox WitheredWalk_Text_NurseryJemTeach, MSGBOX_DEFAULT
	special TeachMoveRelearnerMove
	msgbox WitheredWalk_Text_NurseryJemAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, WitheredWalk_EventScript_NurseryJemChoose
WitheredWalk_EventScript_NurseryJemBye::
	msgbox WitheredWalk_Text_NurseryJemBye, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_NurseryJemEgg::
	msgbox WitheredWalk_Text_NurseryJemEgg, MSGBOX_DEFAULT
	goto WitheredWalk_EventScript_NurseryJemChoose
	end

WitheredWalk_EventScript_NurseryJemNone::
	msgbox WitheredWalk_Text_NurseryJemNone, MSGBOX_DEFAULT
	goto WitheredWalk_EventScript_NurseryJemChoose
	end

WitheredWalk_EventScript_NurseryJemEarly::
	msgbox WitheredWalk_Text_NurseryJemEarly, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_NurseryJemEarly:
	.string "JEM: Grandpa says I can help out\n"
	.string "once the pens are fixed. I know\l"
	.string "all the old breeding moves, every\l"
	.string "one!$"

WitheredWalk_Text_NurseryJemAsk:
	.string "JEM: POKéMON born on a farm know\n"
	.string "tricks the wild ones never learn.\l"
	.string "EGG MOVES, Grandpa calls them.\p"
	.string "I can teach them to yours. For\n"
	.string "free! Grandpa says it's good for\l"
	.string "business. Want to?$"

WitheredWalk_Text_NurseryJemWhich:
	.string "JEM: Which one?$"

WitheredWalk_Text_NurseryJemTeach:
	.string "JEM: Okay! Which move?$"

WitheredWalk_Text_NurseryJemAgain:
	.string "JEM: Another one?$"

WitheredWalk_Text_NurseryJemBye:
	.string "JEM: Come back any time! I'm\n"
	.string "always here. Grandpa won't let me\l"
	.string "go past the gate.$"

WitheredWalk_Text_NurseryJemEgg:
	.string "JEM: That's an EGG! It can't\n"
	.string "learn anything yet, silly.$"

WitheredWalk_Text_NurseryJemNone:
	.string "JEM: Hmm... that one doesn't have\n"
	.string "any EGG MOVES I can teach.$"

@ <<< nursery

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

@ >>> recipes (tools/ashen/gen_strays.py)
WitheredWalk_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, WitheredWalk_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
WitheredWalk_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

WitheredWalk_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 8
	special AshenBitSet
	removeobject LOCALID_RECIPE_WITHERED_WALK
	setflag FLAG_TEMP_15
	msgbox WitheredWalk_Text_Recipe, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “SMOKED TEA LEAVES,” in a\l"
	.string "careful hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “Dry them over the\n"
	.string "kiln door, never on it. Burnt is\l"
	.string "not smoked.” It is signed “MUM -\l"
	.string "THE LANTERN.”$"

@ <<< recipes

@ >>> preserve (tools/ashen/gen_preserve.py)
WitheredWalk_OnLoad:
	goto_if_lt VAR_ASHEN_STORY, 39, WitheredWalk_OnLoadEnd
	setmetatile 38, 5, 0x260, TRUE
WitheredWalk_OnLoadEnd:
	end

WitheredWalk_EventScript_PreserveDoor::
	msgbox WitheredWalk_Text_PreserveDoor, MSGBOX_SIGN
	end

WitheredWalk_Text_PreserveDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The boards are off the farmhouse\n"
	.string "door. A new sign: THE BREEDERS'\l"
	.string "PRESERVE. ASK FOR MAGGIE.$"
@ <<< preserve

@ >>> weather (tools/ashen/gen_strays.py)
WitheredWalk_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, WitheredWalk_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 1
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox WitheredWalk_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 1
	special AshenBitSet
	playse SE_SUCCESS
	msgbox WitheredWalk_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_WeatherStationAgain::
	msgbox WitheredWalk_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_WeatherStationAsleep::
	msgbox WitheredWalk_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

WitheredWalk_EventScript_WeatherStationIdle::
	msgbox WitheredWalk_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

WitheredWalk_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

WitheredWalk_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

WitheredWalk_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 2 - WITHERED WALK.\n"
	.string "“03:20. WIND EAST. SOOT ON THE\l"
	.string "COLLECTOR, 4 MM. CROPS COVERED.”$"

WitheredWalk_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger is asleep.$"

@ <<< weather

@ >>> factions
WitheredWalk_EventScript_FactionsTransition::
	call WitheredWalk_EventScript_PatrolTransition
	return

WitheredWalk_EventScript_PatrolTransition::
	setvar VAR_0x8004, 0
	special AshenPatrolOut
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_EventScript_PatrolHide
	clearflag FLAG_TEMP_12
	cleartrainerflag TRAINER_PATROL_WITHERED
	return
WitheredWalk_EventScript_PatrolHide::
	setflag FLAG_TEMP_12
	return

WitheredWalk_EventScript_Patrol::
	trainerbattle_single TRAINER_PATROL_WITHERED, WitheredWalk_Text_PatrolIntro, WitheredWalk_Text_PatrolDefeat, WitheredWalk_EventScript_PatrolWon
	msgbox WitheredWalk_Text_PatrolAfter, MSGBOX_AUTOCLOSE
	end

WitheredWalk_EventScript_PatrolWon::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 9
	special AshenBitTest
	call_if_eq VAR_RESULT, FALSE, AshenRust_EventScript_PatrolDrop
	setvar VAR_0x8004, 0
	special AshenPatrolBeaten
	msgbox WitheredWalk_Text_PatrolAfter, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_PATROL_WITHERED_WALK
	setflag FLAG_TEMP_12
	fadescreen FADE_FROM_BLACK
	releaseall
	end

WitheredWalk_Text_PatrolIntro:
	.string "HALCYON QUARANTINE PATROL. Your\n"
	.string "name is on our list. Step over\l"
	.string "here.\p"
	.string "Your POKéMON are contraband until\n"
	.string "HALCYON says otherwise.$"

WitheredWalk_Text_PatrolDefeat:
	.string "You... that's obstruction.$"

WitheredWalk_Text_PatrolAfter:
	.string "Fine. I didn't see you. I'll lose\n"
	.string "the page. Don't make me find it\l"
	.string "again.$"

@ <<< factions
