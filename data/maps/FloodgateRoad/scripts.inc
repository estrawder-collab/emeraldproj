@ Ashen Requiem: Floodgate Road (Route 121 layout). Rainy canal road from Lanternrow west to the Brineworks.

FloodgateRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FloodgateRoad_OnTransitionStray
	.byte 0

@ ---------------- trainers ----------------
FloodgateRoad_EventScript_Vanessa::
	trainerbattle_single TRAINER_FLOOD_VANESSA, FloodgateRoad_Text_VanessaIntro, FloodgateRoad_Text_VanessaDefeat
	msgbox FloodgateRoad_Text_VanessaPost, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_Myles::
	trainerbattle_single TRAINER_FLOOD_MYLES, FloodgateRoad_Text_MylesIntro, FloodgateRoad_Text_MylesDefeat
	msgbox FloodgateRoad_Text_MylesPost, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_Pat::
	trainerbattle_single TRAINER_FLOOD_PAT, FloodgateRoad_Text_PatIntro, FloodgateRoad_Text_PatDefeat
	msgbox FloodgateRoad_Text_PatPost, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_Marcel::
	trainerbattle_single TRAINER_FLOOD_MARCEL, FloodgateRoad_Text_MarcelIntro, FloodgateRoad_Text_MarcelDefeat
	msgbox FloodgateRoad_Text_MarcelPost, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_Cale::
	trainerbattle_single TRAINER_FLOOD_CALE, FloodgateRoad_Text_CaleIntro, FloodgateRoad_Text_CaleDefeat
	msgbox FloodgateRoad_Text_CalePost, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_Tammy::
	trainerbattle_single TRAINER_FLOOD_TAMMY, FloodgateRoad_Text_TammyIntro, FloodgateRoad_Text_TammyDefeat
	msgbox FloodgateRoad_Text_TammyPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people / signs ----------------
FloodgateRoad_EventScript_Pipefitter::
	goto_if_set FLAG_REQUIEM_BURN, FloodgateRoad_EventScript_Pipefitter_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, FloodgateRoad_EventScript_Pipefitter_Seal  @ requiem
	msgbox FloodgateRoad_Text_Pipefitter, MSGBOX_NPC
	end

FloodgateRoad_EventScript_PierSign::
	msgbox FloodgateRoad_Text_PierSign, MSGBOX_SIGN
	end

FloodgateRoad_EventScript_SluiceSign::
	msgbox FloodgateRoad_Text_SluiceSign, MSGBOX_SIGN
	end

FloodgateRoad_EventScript_SluiceDoor::
	msgbox FloodgateRoad_Text_SluiceDoor, MSGBOX_SIGN
	end

@ ---------------- text ----------------
FloodgateRoad_Text_VanessaIntro:
	.string "Rain again! At least it washes\n"
	.string "the ash off. Battle?$"

FloodgateRoad_Text_VanessaDefeat:
	.string "Soaked AND beaten.$"

FloodgateRoad_Text_VanessaPost:
	.string "Don't drink the rain, though.\n"
	.string "It tastes like old coins.$"

FloodgateRoad_Text_MylesIntro:
	.string "I raise POKéMON that like the\n"
	.string "wet. You'll see why!$"

FloodgateRoad_Text_MylesDefeat:
	.string "Washed out.$"

FloodgateRoad_Text_MylesPost:
	.string "My POKéMON won't drink from the\n"
	.string "canal anymore. Smart animals.$"

FloodgateRoad_Text_PatIntro:
	.string "The street lamps on the levee\n"
	.string "burned out eight years ago. My\l"
	.string "LANTURN lights the road now!$"

FloodgateRoad_Text_PatDefeat:
	.string "Lights out...$"

FloodgateRoad_Text_PatPost:
	.string "The BRINEWORKS gangs fight over\n"
	.string "the clean-water pipe.\p"
	.string "HALCYON owns the pipe. Funny how\n"
	.string "nobody fights HALCYON.$"

FloodgateRoad_Text_MarcelIntro:
	.string "Rain on the canal, ash in the\n"
	.string "rain, lightning in the ash! My\l"
	.string "team loves it!$"

FloodgateRoad_Text_MarcelDefeat:
	.string "Grounded in the grey mud!$"

FloodgateRoad_Text_MarcelPost:
	.string "The twins in the BRINEWORKS run\n"
	.string "an ELECTRIC gym. Two at once.\p"
	.string "Bring something that hits both\n"
	.string "sides of the field.$"

FloodgateRoad_Text_CaleIntro:
	.string "Bugs come out after the rain\n"
	.string "washes the ash off the leaves! So\l"
	.string "do I!$"

FloodgateRoad_Text_CaleDefeat:
	.string "Squished in the mud.$"

FloodgateRoad_Text_CalePost:
	.string "Water bugs vanished from the\n"
	.string "canal last week. All at once.$"

FloodgateRoad_Text_TammyIntro:
	.string "Grey robes walked past me an\n"
	.string "hour ago. Heading west...\p"
	.string "Want to know what they said?\n"
	.string "Beat me first.$"

FloodgateRoad_Text_TammyDefeat:
	.string "Fine, fine...$"

FloodgateRoad_Text_TammyPost:
	.string "They said: “The water is the\n"
	.string "city's blood. Poison the blood.”\p"
	.string "Then they laughed. I didn't.$"

FloodgateRoad_Text_Pipefitter:
	.string "I maintain the floodgates. They\n"
	.string "hold the canal back from the\l"
	.string "BRINEWORKS plant.\p"
	.string "HALCYON pays me to check them.\n"
	.string "They don't pay me to fix them.$"

FloodgateRoad_Text_PierSign:
	.string "OLD PIER\n"
	.string "No boats since the CORE.$"

FloodgateRoad_Text_SluiceSign:
	.string "FLOODGATE ROAD\n"
	.string "{LEFT_ARROW} BRINEWORKS   {RIGHT_ARROW} LANTERNROW$"

FloodgateRoad_Text_SluiceDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A sluice control house. The door\n"
	.string "is chained shut with a HALCYON\l"
	.string "padlock.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

FloodgateRoad_EventScript_Pipefitter_Burn::
	msgbox FloodgateRoad_Text_PipefitterBurn, MSGBOX_NPC
	end

FloodgateRoad_EventScript_Pipefitter_Seal::
	msgbox FloodgateRoad_Text_PipefitterSeal, MSGBOX_NPC
	end

FloodgateRoad_Text_PipefitterBurn:
	.string "PIPEFITTER: With the CORE burned\n"
	.string "out, the water tests clean for\l"
	.string "the first time. Funny, that.$"

FloodgateRoad_Text_PipefitterSeal:
	.string "PIPEFITTER: Sealed CORE, clean\n"
	.string "pipes. My crew works days now,\l"
	.string "not nights.$"

@ <<< requiem towns

@ >>> balance
FloodgateRoad_EventScript_Angler::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, FloodgateRoad_EventScript_AnglerAfter
	msgbox FloodgateRoad_Text_AnglerGive, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_GOOD_ROD
	msgbox FloodgateRoad_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_AnglerAfter::
	msgbox FloodgateRoad_Text_AnglerAfter, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_AnglerGive:
	.string "Forty years I've fished this canal.\n"
	.string "HALCYON says the water's clean now.\p"
	.string "The fish disagree. They hide deep,\n"
	.string "where an old rod won't reach.\p"
	.string "Here, take my GOOD ROD. Hook what\n"
	.string "they missed.$"

FloodgateRoad_Text_AnglerAfter:
	.string "A GOOD ROD reaches the bigger ones.\n"
	.string "Every old water hole hides a few.$"
@ <<< balance

@ >>> static (tools/ashen/gen_static.py)
FloodgateRoad_EventScript_Static::
	msgbox FloodgateRoad_Text_Static, MSGBOX_NPC
	end

FloodgateRoad_Text_Static:
	.string "HALCYON ran tournaments for its\n"
	.string "sponsors. House rules: no items.\l"
	.string "Not even a POTION.\p"
	.string "NOITEMS shuts the BAG for both\n"
	.string "sides in trainer battles.\l"
	.string "STOPITEMS only stops your\l"
	.string "opponent.\p"
	.string "The STATIC thinks that's fairer.$"

@ <<< static


@ >>> strays (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionStray::
	call FloodgateRoad_OnTransitionMegaStone
	call FloodgateRoad_OnTransitionRecipe
	call FloodgateRoad_OnTransitionStorm
	call FloodgateRoad_OnTransitionRoamer
	call FloodgateRoad_OnTransitionGlass
	call FloodgateRoad_OnTransitionVigil
	call FloodgateRoad_OnTransitionToy
	setvar VAR_0x8004, 2
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
FloodgateRoad_OnTransitionStrayEnd::
	return

FloodgateRoad_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	msgbox FloodgateRoad_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox FloodgateRoad_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_EventScript_StrayNoTags
	msgbox FloodgateRoad_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_FLOODGATE_ROAD
	msgbox FloodgateRoad_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_StrayNoTags::
	msgbox FloodgateRoad_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PSYDUCK holding its head and\n"
	.string "staring at the canal. Its collar\l"
	.string "has a little bell.$"

FloodgateRoad_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“DUCKY. Gets headaches in storms.\l"
	.string "The ORTIZ family, Sluice\l"
	.string "Cottages.”$"

FloodgateRoad_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

FloodgateRoad_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DUCKY sniffs the tag, looks at\n"
	.string "you, and sets off down the road\l"
	.string "toward SALTGATE.$"

FloodgateRoad_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

@ >>> toys (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionToy::
	setvar VAR_0x8004, 3
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
FloodgateRoad_OnTransitionToyEnd::
	return

FloodgateRoad_EventScript_Toy::
	lock
	msgbox FloodgateRoad_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_FLOODGATE_ROAD
	msgbox FloodgateRoad_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A MARILL doll, half buried.\n"
	.string "Waterlogged and dried out again\l"
	.string "many times. It squeaks when you\l"
	.string "squeeze it, faintly.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“TEO. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

FloodgateRoad_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck TEO's MARILL doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> stakes (tools/ashen/gen_strays.py)
FloodgateRoad_EventScript_Stake2::
	lockall
	special AshenStakeGet
	goto_if_eq VAR_RESULT, 0, FloodgateRoad_EventScript_Stake2Idle
	goto_if_lt VAR_RESULT, 2, FloodgateRoad_EventScript_Stake2Early
	goto_if_gt VAR_RESULT, 2, FloodgateRoad_EventScript_Stake2Done
	playse SE_RG_CARD_FLIP
	msgbox FloodgateRoad_Text_Stake2Read, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenStakeSet
	releaseall
	end

FloodgateRoad_EventScript_Stake2Idle::
	msgbox FloodgateRoad_Text_Stake2Idle, MSGBOX_DEFAULT
	releaseall
	end

FloodgateRoad_EventScript_Stake2Early::
	msgbox FloodgateRoad_Text_Stake2Early, MSGBOX_DEFAULT
	releaseall
	end

FloodgateRoad_EventScript_Stake2Done::
	msgbox FloodgateRoad_Text_Stake2Done, MSGBOX_DEFAULT
	releaseall
	end

FloodgateRoad_Text_Stake2Read:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. The tag\n"
	.string "reads: SITE 2. 2.7 mSv/h. Someone\l"
	.string "has stamped SAFE over it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched underneath: “At the\n"
	.string "foot of the tower that was meant\l"
	.string "to clean the BRINEWORKS water.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You copy the tag down for RAINE.$"

FloodgateRoad_Text_Stake2Idle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake, half\n"
	.string "buried in ash. The tag is just\l"
	.string "numbers.$"

FloodgateRoad_Text_Stake2Early:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON survey stake. Without\n"
	.string "the earlier tags, this one makes\l"
	.string "no sense yet.$"

FloodgateRoad_Text_Stake2Done:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SITE 2. 2.7 mSv/h. You already\n"
	.string "copied it down.$"

@ <<< stakes

@ >>> bounty
FloodgateRoad_EventScript_Bounty::
	goto_if_lt VAR_ASHEN_STORY, 17, FloodgateRoad_EventScript_BountyEarly
	goto_if_set FLAG_ASHEN_BOUNTY_ALL, FloodgateRoad_EventScript_BountyRehired
	trainerbattle_single TRAINER_BOUNTY_LYSANDRA, FloodgateRoad_Text_BountyIntro, FloodgateRoad_Text_BountyDefeat
	msgbox FloodgateRoad_Text_BountyAfter, MSGBOX_AUTOCLOSE
	end

FloodgateRoad_EventScript_BountyRehired::
	lock
	faceplayer
	goto_if_set FLAG_DAILY_ASHEN_BOUNTY_4, FloodgateRoad_EventScript_BountyTomorrow
	msgbox FloodgateRoad_Text_BountyRehired, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FloodgateRoad_EventScript_BountyNotToday
	special AshenRematchArm
	cleartrainerflag TRAINER_BOUNTY_LYSANDRA
	trainerbattle_single TRAINER_BOUNTY_LYSANDRA, FloodgateRoad_Text_BountyRehiredIntro, FloodgateRoad_Text_BountyRehiredDefeat, FloodgateRoad_EventScript_BountyRehiredWon
	release
	end

FloodgateRoad_EventScript_BountyRehiredWon::
	setflag FLAG_DAILY_ASHEN_BOUNTY_4
	msgbox FloodgateRoad_Text_BountyRunner, MSGBOX_DEFAULT
	addmoney 3000
	playse SE_SHOP
	waitse
	giveitem ITEM_RARE_CANDY
	release
	end

FloodgateRoad_EventScript_BountyNotToday::
	msgbox FloodgateRoad_Text_BountyNotToday, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_BountyTomorrow::
	msgbox FloodgateRoad_Text_BountyTomorrow, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_BountyRehired:
	.string "Halcyon took me back. New\n"
	.string "contract, new team, same notices.\p"
	.string "The PRESS reposted me this\n"
	.string "morning, I hear. Want to collect?$"

FloodgateRoad_Text_BountyRehiredIntro:
	.string "Then let's see if you're still\n"
	.string "worth the bounty.$"

FloodgateRoad_Text_BountyRehiredDefeat:
	.string "Fired twice in one week...$"

FloodgateRoad_Text_BountyRunner:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A PRESS runner who was watching\n"
	.string "from the road hands over today's\l"
	.string "bounty: ¥3000.$"

FloodgateRoad_Text_BountyNotToday:
	.string "Suit yourself. I'll be marking\n"
	.string "doors.$"

FloodgateRoad_Text_BountyTomorrow:
	.string "Twice in a day? Come back\n"
	.string "tomorrow. Halcyon rehires us\l"
	.string "every morning.$"

FloodgateRoad_EventScript_BountyEarly::
	msgbox FloodgateRoad_Text_BountyEarly, MSGBOX_NPC
	end

FloodgateRoad_Text_BountyIntro:
	.string "When the gates open, this road\n"
	.string "floods. When it floods, the\l"
	.string "houses are “uninhabitable”. I\l"
	.string "just open the gates.\p"
	.string "Step aside, or get wet.$"

FloodgateRoad_Text_BountyDefeat:
	.string "Soaked. Wonderful.$"

FloodgateRoad_Text_BountyAfter:
	.string "The gates stay shut. You can tell\n"
	.string "the BRINEWORKS who shut them.$"

FloodgateRoad_Text_BountyEarly:
	.string "Floodgate maintenance. Nothing to\n"
	.string "see.$"

@ <<< bounty

@ >>> vigil (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionVigil::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 3
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
FloodgateRoad_OnTransitionVigilEnd::
	return

FloodgateRoad_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 3
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, FloodgateRoad_EventScript_VigilLit
	msgbox FloodgateRoad_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_EventScript_VigilNoCandle
	msgbox FloodgateRoad_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FloodgateRoad_EventScript_VigilEnd
	setvar VAR_0x8004, 3
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_FLOODGATE_ROAD
	addobject LOCALID_VIGIL_FLOODGATE_ROAD
	playse SE_M_EMBER
	waitse
	msgbox FloodgateRoad_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_VigilNoCandle::
	msgbox FloodgateRoad_Text_VigilNoCandle, MSGBOX_DEFAULT
FloodgateRoad_EventScript_VigilEnd::
	release
	end

FloodgateRoad_EventScript_VigilLit::
	msgbox FloodgateRoad_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the sluice\l"
	.string "steps. The candle in it was never\l"
	.string "lit.$"

FloodgateRoad_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

FloodgateRoad_Text_VigilAsk:
	.string "Light a vigil candle here?$"

FloodgateRoad_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The lock keeper opened every gate\n"
	.string "by hand to send water toward the\l"
	.string "fires. Nobody saw him leave.$"

FloodgateRoad_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the sluice steps.$"

@ <<< vigil


@ >>> glass (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionGlass::
	setvar VAR_0x8004, 3
	special AshenGlassTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionGlassEnd
	setflag FLAG_TEMP_1F
FloodgateRoad_OnTransitionGlassEnd::
	return

FloodgateRoad_EventScript_Glass::
	lock
	msgbox FloodgateRoad_Text_GlassOpen, MSGBOX_DEFAULT
	playse SE_M_ICY_WIND
	msgbox FloodgateRoad_Text_GlassShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenGlassSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_GLASS_FLOODGATE_ROAD
	msgbox FloodgateRoad_Text_GlassTaken, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_GlassOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A padded crate, nailed shut,\n"
	.string "stencilled CATHEDRAL - FRAGILE.\l"
	.string "You pry the lid up.$"

FloodgateRoad_Text_GlassShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside, wrapped in felt, a panel\n"
	.string "of stained glass: a canal lock\l"
	.string "with the gates open, blue glass\l"
	.string "water pouring through in a long\l"
	.string "silver curl.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched into the lead: “THE\n"
	.string "TIDE. O.”$"

FloodgateRoad_Text_GlassTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You wrap the panel up again and\n"
	.string "carry it with you.$"

@ <<< glass

@ >>> fishing (tools/ashen/gen_strays.py)
FloodgateRoad_EventScript_Weighmaster::
	lock
	faceplayer
	special AshenFishToday
	goto_if_set FLAG_DAILY_ASHEN_FISH, FloodgateRoad_EventScript_WeighmasterDone
	msgbox FloodgateRoad_Text_WeighmasterToday, MSGBOX_DEFAULT
	special AshenFishRecord
	call_if_ne VAR_RESULT, 0, FloodgateRoad_EventScript_WeighmasterShowRecord
	msgbox FloodgateRoad_Text_WeighmasterAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FloodgateRoad_EventScript_WeighmasterBye
	msgbox FloodgateRoad_Text_WeighmasterPick, MSGBOX_DEFAULT
	special ChoosePartyMon
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, FloodgateRoad_EventScript_WeighmasterBye
	special AshenFishToday
	special AshenFishWeigh
	goto_if_eq VAR_RESULT, 0, FloodgateRoad_EventScript_WeighmasterEgg
	goto_if_eq VAR_RESULT, 1, FloodgateRoad_EventScript_WeighmasterWrong
	playse SE_BALL_TRAY_EXIT
	waitse
	msgbox FloodgateRoad_Text_WeighmasterScale, MSGBOX_DEFAULT
	goto_if_eq VAR_RESULT, 2, FloodgateRoad_EventScript_WeighmasterLight
	playfanfare MUS_LEVEL_UP
	waitfanfare
	setflag FLAG_DAILY_ASHEN_FISH
	msgbox FloodgateRoad_Text_WeighmasterWin, MSGBOX_DEFAULT
	call_if_eq VAR_0x8005, TRUE, FloodgateRoad_EventScript_WeighmasterNewRecord
	special AshenFishPrize
	goto_if_eq VAR_RESULT, 0, FloodgateRoad_EventScript_WeighmasterPrize0
	goto_if_eq VAR_RESULT, 1, FloodgateRoad_EventScript_WeighmasterPrize1
	goto_if_eq VAR_RESULT, 2, FloodgateRoad_EventScript_WeighmasterPrize2
	goto_if_eq VAR_RESULT, 3, FloodgateRoad_EventScript_WeighmasterPrize3
	goto_if_eq VAR_RESULT, 4, FloodgateRoad_EventScript_WeighmasterPrize4
	goto_if_eq VAR_RESULT, 5, FloodgateRoad_EventScript_WeighmasterPrize5
	goto_if_eq VAR_RESULT, 6, FloodgateRoad_EventScript_WeighmasterPrize6
	goto_if_eq VAR_RESULT, 7, FloodgateRoad_EventScript_WeighmasterPrize7
	goto FloodgateRoad_EventScript_WeighmasterPrize0

FloodgateRoad_EventScript_WeighmasterPrize0::
	giveitem ITEM_NET_BALL, 3
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize1::
	giveitem ITEM_DIVE_BALL, 3
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize2::
	giveitem ITEM_LURE_BALL, 3
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize3::
	giveitem ITEM_BIG_PEARL
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize4::
	giveitem ITEM_MYSTIC_WATER
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize5::
	giveitem ITEM_PEARL_STRING
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize6::
	giveitem ITEM_RARE_CANDY
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterPrize7::
	giveitem ITEM_HEART_SCALE, 2
	goto FloodgateRoad_EventScript_WeighmasterBye

FloodgateRoad_EventScript_WeighmasterShowRecord::
	msgbox FloodgateRoad_Text_WeighmasterRecord, MSGBOX_DEFAULT
	return

FloodgateRoad_EventScript_WeighmasterNewRecord::
	msgbox FloodgateRoad_Text_WeighmasterNewRecord, MSGBOX_DEFAULT
	return

FloodgateRoad_EventScript_WeighmasterEgg::
	msgbox FloodgateRoad_Text_WeighmasterEgg, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeighmasterWrong::
	msgbox FloodgateRoad_Text_WeighmasterWrong, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeighmasterLight::
	msgbox FloodgateRoad_Text_WeighmasterLight, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeighmasterDone::
	msgbox FloodgateRoad_Text_WeighmasterDone, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeighmasterBye::
	msgbox FloodgateRoad_Text_WeighmasterBye, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_WeighmasterToday:
	.string "BRISBY: Weigh-in's open! The\n"
	.string "canal anglers have kept this\l"
	.string "scale since before the\l"
	.string "floodgates.\p"
	.string "Today's fish is {STR_VAR_1}. The\n"
	.string "one to beat weighs {STR_VAR_2}.$"

FloodgateRoad_Text_WeighmasterRecord:
	.string "BRISBY: Your best winner so far:\n"
	.string "{STR_VAR_3}.$"

FloodgateRoad_Text_WeighmasterAsk:
	.string "Got a {STR_VAR_1} for the scale?$"

FloodgateRoad_Text_WeighmasterPick:
	.string "BRISBY: Let's see it, then.$"

FloodgateRoad_Text_WeighmasterEgg:
	.string "BRISBY: I don't weigh eggs. They\n"
	.string "roll off.$"

FloodgateRoad_Text_WeighmasterWrong:
	.string "BRISBY: That's no {STR_VAR_1}.\n"
	.string "Rules are rules, even now.$"

FloodgateRoad_Text_WeighmasterScale:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The needle swings round and\n"
	.string "settles. {STR_VAR_2}.$"

FloodgateRoad_Text_WeighmasterLight:
	.string "BRISBY: {STR_VAR_2}. Close, but\n"
	.string "the canal's had bigger today. Try\l"
	.string "your rod again.$"

FloodgateRoad_Text_WeighmasterWin:
	.string "BRISBY: {STR_VAR_2}! That beats\n"
	.string "the day! Write it on the board!\p"
	.string "Here's the prize. The anglers\n"
	.string "chip in for it.$"

FloodgateRoad_Text_WeighmasterNewRecord:
	.string "BRISBY: That's your heaviest\n"
	.string "winner yet. I'll chalk it up.$"

FloodgateRoad_Text_WeighmasterDone:
	.string "BRISBY: You've won today already.\n"
	.string "Tomorrow's fish is a different\l"
	.string "one. Come back.$"

FloodgateRoad_Text_WeighmasterBye:
	.string "BRISBY: Tight lines.$"

@ <<< fishing

@ >>> roamer (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionRoamer::
	setflag FLAG_TEMP_1C
	special AshenRoamerHere
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionRoamerEnd
	clearflag FLAG_TEMP_1C
FloodgateRoad_OnTransitionRoamerEnd::
	return

@ <<< roamer

@ >>> storm (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionStorm::
	special AshenThunderNow
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_OnTransitionStormEnd
	setweather WEATHER_RAIN_THUNDERSTORM
FloodgateRoad_OnTransitionStormEnd::
	return

@ <<< storm

@ >>> grotto (tools/ashen/gen_grottos.py)
FloodgateRoad_EventScript_GrottoGap::
	lockall
	msgbox FloodgateRoad_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox FloodgateRoad_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FloodgateRoad_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 24
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_FLOODGATE_ROAD, 7, 11
	waitstate
FloodgateRoad_EventScript_GrottoGapEnd::
	releaseall
	end

FloodgateRoad_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Water trickles out from under the\n"
	.string "roots of this tree. There's a gap\l"
	.string "big enough to crawl through.$"

FloodgateRoad_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> recipes (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, FloodgateRoad_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
FloodgateRoad_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

FloodgateRoad_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 11
	special AshenBitSet
	removeobject LOCALID_RECIPE_FLOODGATE_ROAD
	setflag FLAG_TEMP_15
	msgbox FloodgateRoad_Text_Recipe, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “SALT PIE,” in a careful\l"
	.string "hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “Heavy enough to\n"
	.string "train on. The dockers ate three\l"
	.string "each.” It is signed “MUM - THE\l"
	.string "LANTERN.”$"

@ <<< recipes

@ >>> megastones (tools/ashen/gen_strays.py)
FloodgateRoad_OnTransitionMegaStone::
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, FloodgateRoad_OnTransitionMegaStoneHide
	clearflag FLAG_TEMP_14
	return
FloodgateRoad_OnTransitionMegaStoneHide::
	setflag FLAG_TEMP_14
	return

FloodgateRoad_EventScript_MegaStone::
	lock
	msgbox FloodgateRoad_Text_MegaStone, MSGBOX_DEFAULT
	giveitem ITEM_PHAROPODITE
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_EventScript_MegaStoneFull
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 8
	special AshenBitSet
	removeobject LOCALID_MEGASTONE_FLOODGATE_ROAD
	setflag FLAG_TEMP_14
	release
	end
FloodgateRoad_EventScript_MegaStoneFull::
	call Common_EventScript_BagIsFull
	release
	end

FloodgateRoad_Text_MegaStone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON specimen case, dented\n"
	.string "and full of ash. The tag reads:\l"
	.string "“MEGA STONE - PHAROPOD, canal\l"
	.string "snail. Keep away from storms.”$"

@ <<< megastones

@ >>> weather (tools/ashen/gen_strays.py)
FloodgateRoad_EventScript_WeatherStation::
	lock
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_EventScript_WeatherStationIdle
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, FloodgateRoad_EventScript_WeatherStationAgain
	setvar VAR_0x8004, 3
	special AshenWeatherLogCheck
	goto_if_eq VAR_RESULT, FALSE, FloodgateRoad_EventScript_WeatherStationAsleep
	playse SE_PIN
	msgbox FloodgateRoad_Text_WeatherStationWake, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_WEATHER
	setvar VAR_0x8004, 3
	special AshenBitSet
	playse SE_SUCCESS
	msgbox FloodgateRoad_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeatherStationAgain::
	msgbox FloodgateRoad_Text_WeatherStationCard, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeatherStationAsleep::
	msgbox FloodgateRoad_Text_WeatherStationAsleep, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_EventScript_WeatherStationIdle::
	msgbox FloodgateRoad_Text_WeatherStationIdle, MSGBOX_DEFAULT
	release
	end

FloodgateRoad_Text_WeatherStationIdle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON weather station. The\n"
	.string "cups turn in the wind. A plate on\l"
	.string "the logger reads: NO OPERATOR\l"
	.string "ASSIGNED.$"

FloodgateRoad_Text_WeatherStationWake:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The logger clicks awake. A card\n"
	.string "feeds out of the slot, printed\l"
	.string "the night of the ASHFALL.$"

FloodgateRoad_Text_WeatherStationCard:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}STATION 4 - FLOODGATE ROAD.\n"
	.string "“03:40. RAIN, GREY. ACID READING\l"
	.string "4.1. RUNOFF TO THE CANAL.”$"

FloodgateRoad_Text_WeatherStationAsleep:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The rain gauge is dry. It only\n"
	.string "logs while it rains.$"

@ <<< weather
