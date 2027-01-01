@ Ashen Requiem: Hollow Wood (Petalburg Woods layout). The dead forest in the middle of the Hollow Road.

HollowWood_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, HollowWood_OnTransitionStray
	.byte 0

HollowWood_EventScript_Lyle::
	trainerbattle_single TRAINER_HOLLOW_WOOD_LYLE, HollowWood_Text_LyleIntro, HollowWood_Text_LyleDefeat
	msgbox HollowWood_Text_LylePost, MSGBOX_AUTOCLOSE
	end

HollowWood_EventScript_Scout::
	trainerbattle_single TRAINER_HOLLOW_WOOD_SCOUT, HollowWood_Text_ScoutIntro, HollowWood_Text_ScoutDefeat
	msgbox HollowWood_Text_ScoutPost, MSGBOX_AUTOCLOSE
	end

HollowWood_EventScript_Hermit::
	goto_if_set FLAG_REQUIEM_BURN, HollowWood_EventScript_Hermit_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HollowWood_EventScript_Hermit_Seal2  @ requiem2
	msgbox HollowWood_Text_Hermit, MSGBOX_NPC
	end

HollowWood_EventScript_Boy::
	goto_if_set FLAG_REQUIEM_BURN, HollowWood_EventScript_Boy_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HollowWood_EventScript_Boy_Seal2  @ requiem2
	msgbox HollowWood_Text_Boy, MSGBOX_NPC
	end

HollowWood_EventScript_Sign1::
	msgbox HollowWood_Text_Sign1, MSGBOX_SIGN
	end

HollowWood_EventScript_Sign2::
	msgbox HollowWood_Text_Sign2, MSGBOX_SIGN
	end

HollowWood_Text_LyleIntro:
	.string "The only bugs left in here are\n"
	.string "the ones tough enough to live in\l"
	.string "ash. Like mine!$"

HollowWood_Text_LyleDefeat:
	.string "Not tough enough...$"

HollowWood_Text_LylePost:
	.string "Mushroom POKéMON love dead wood.\n"
	.string "There's a LOT of dead wood.$"

HollowWood_Text_ScoutIntro:
	.string "COVENANT: SISTER MAELIS said to\n"
	.string "let you pass.\p"
	.string "She didn't say I couldn't test\n"
	.string "you first.$"

HollowWood_Text_ScoutDefeat:
	.string "COVENANT: You'll do.$"

HollowWood_Text_ScoutPost:
	.string "COVENANT: The ossuary door, in\n"
	.string "the OLD QUARTER. She waits below.$"

HollowWood_Text_Hermit:
	.string "I've lived in this wood for fifty\n"
	.string "years. Watched it die in one\l"
	.string "night.\p"
	.string "The leaves fell like snow. Grey\n"
	.string "snow. And then they never grew\l"
	.string "back.$"

HollowWood_Text_Boy:
	.string "I got lost in here once. A\n"
	.string "COVENANT lady walked me out.\p"
	.string "She was nice. She said the whole\n"
	.string "city is lost.$"

HollowWood_Text_Sign1:
	.string "HOLLOW WOOD\n"
	.string "{DOWN_ARROW} HOLLOW ROAD SOUTH$"

HollowWood_Text_Sign2:
	.string "HOLLOW WOOD\n"
	.string "{UP_ARROW} HOLLOW ROAD NORTH$"

@ >>> strays (tools/ashen/gen_strays.py)
HollowWood_OnTransitionStray::
	call HollowWood_EventScript_ChoirTransition
	call HollowWood_OnTransitionMegaStone
	call HollowWood_OnTransitionRecipe
	call HollowWood_OnTransitionGhost
	call HollowWood_OnTransitionVigil
	call HollowWood_OnTransitionToy
	setvar VAR_0x8004, 3
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionStrayEnd
	setflag FLAG_TEMP_1E
HollowWood_OnTransitionStrayEnd::
	return

HollowWood_EventScript_Stray::
	lock
	faceplayer
	playmoncry SPECIES_EEVEE, CRY_MODE_NORMAL
	msgbox HollowWood_Text_StraySight, MSGBOX_DEFAULT
	waitmoncry
	msgbox HollowWood_Text_StrayTag, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenStrayTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_EventScript_StrayNoTags
	msgbox HollowWood_Text_StrayClip, MSGBOX_DEFAULT
	setvar VAR_0x8004, 3
	special AshenStraySet
	setflag FLAG_TEMP_1E
	removeobject LOCALID_STRAY_HOLLOW_WOOD
	msgbox HollowWood_Text_StrayGone, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_StrayNoTags::
	msgbox HollowWood_Text_StrayNoTags, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_StraySight:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}An EEVEE, thin, its tail matted\n"
	.string "with ash. It looks at you like it\l"
	.string "has been waiting for someone.$"

HollowWood_Text_StrayTag:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's a tag on its collar:\n"
	.string "“PIP. If found, the KESTREL\l"
	.string "family, house 4, OLD CINDERHALL.”$"

HollowWood_Text_StrayClip:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You clip one of BRIGID's shelter\n"
	.string "tags beside the old one. SALTGATE\l"
	.string "DOCKS, KENNEL YARD.$"

HollowWood_Text_StrayGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PIP sniffs the tag, looks at you,\n"
	.string "and sets off down the road toward\l"
	.string "SALTGATE.$"

HollowWood_Text_StrayNoTags:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It backs away when you reach for\n"
	.string "it. Whoever finds it a home will\l"
	.string "need a way to get it there.$"

@ <<< strays

@ >>> toys (tools/ashen/gen_strays.py)
HollowWood_OnTransitionToy::
	setvar VAR_0x8004, 4
	special AshenToyTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionToyEnd
	setflag FLAG_TEMP_1D
HollowWood_OnTransitionToyEnd::
	return

HollowWood_EventScript_Toy::
	lock
	msgbox HollowWood_Text_ToyLook, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenToySet
	setflag FLAG_TEMP_1D
	playse SE_CLICK
	removeobject LOCALID_TOY_HOLLOW_WOOD
	msgbox HollowWood_Text_ToyTaken, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_ToyLook:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A DUSKULL doll, half buried. Moss\n"
	.string "grows on it. Nothing seems to\l"
	.string "have dared touch it.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A name tag is sewn on its foot:\n"
	.string "“ODIN. INFANT CLASS. If found,\l"
	.string "please return to MISS HARTE.”$"

HollowWood_Text_ToyTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tuck ODIN's DUSKULL doll into\n"
	.string "your bag.$"

@ <<< toys

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
HollowWood_EventScript_Tf2Forager::
	goto_if_set FLAG_REQUIEM_BURN, HollowWood_EventScript_Tf2ForagerBurn
	goto_if_set FLAG_REQUIEM_SEAL, HollowWood_EventScript_Tf2ForagerSeal
	msgbox HollowWood_Text_Tf2Forager, MSGBOX_NPC
	end

HollowWood_EventScript_Tf2ForagerBurn::
	msgbox HollowWood_Text_Tf2ForagerBurn, MSGBOX_NPC
	end

HollowWood_EventScript_Tf2ForagerSeal::
	msgbox HollowWood_Text_Tf2ForagerSeal, MSGBOX_NPC
	end

HollowWood_Text_Tf2Forager:
	.string "FORAGER: Mushrooms grow fat in\n"
	.string "the burnt heart of the wood.\p"
	.string "I don't eat them. I sell them to\n"
	.string "people from the SPIRE who think\l"
	.string "they're rustic.$"

HollowWood_Text_Tf2ForagerBurn:
	.string "FORAGER: The SPIRE folk are gone.\n"
	.string "The COVENANT eats the mushrooms\l"
	.string "raw. Says the ash is holy. I\l"
	.string "don't argue.$"

HollowWood_Text_Tf2ForagerSeal:
	.string "FORAGER: FERN's people tested my\n"
	.string "mushrooms. Half are safe now! I\l"
	.string "ate one. It tasted like a forest.$"

HollowWood_EventScript_Tf2Birder::
	goto_if_set FLAG_REQUIEM_BURN, HollowWood_EventScript_Tf2BirderBurn
	goto_if_set FLAG_REQUIEM_SEAL, HollowWood_EventScript_Tf2BirderSeal
	msgbox HollowWood_Text_Tf2Birder, MSGBOX_NPC
	end

HollowWood_EventScript_Tf2BirderBurn::
	msgbox HollowWood_Text_Tf2BirderBurn, MSGBOX_NPC
	end

HollowWood_EventScript_Tf2BirderSeal::
	msgbox HollowWood_Text_Tf2BirderSeal, MSGBOX_NPC
	end

HollowWood_Text_Tf2Birder:
	.string "BIRDER: I count the birds every\n"
	.string "week. Used to be forty kinds in\l"
	.string "here.\p"
	.string "This week, eleven. Last week,\n"
	.string "twelve. I keep counting anyway.$"

HollowWood_Text_Tf2BirderBurn:
	.string "BIRDER: Nine kinds this week. The\n"
	.string "ash does it. I write them down so\l"
	.string "someone remembers.$"

HollowWood_Text_Tf2BirderSeal:
	.string "BIRDER: Fourteen kinds! FOURTEEN!\n"
	.string "A STARLY came back. I had to sit\l"
	.string "down.$"

@ <<< townsfolk2

@ >>> vigil (tools/ashen/gen_strays.py)
HollowWood_OnTransitionVigil::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE_UNLIT
	setvar VAR_0x8004, 5
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionVigilEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
HollowWood_OnTransitionVigilEnd::
	return

HollowWood_EventScript_Vigil::
	lock
	setvar VAR_0x8004, 5
	special AshenVigilTest
	goto_if_eq VAR_RESULT, TRUE, HollowWood_EventScript_VigilLit
	msgbox HollowWood_Text_VigilHolder, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenVigilTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_EventScript_VigilNoCandle
	msgbox HollowWood_Text_VigilAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowWood_EventScript_VigilEnd
	setvar VAR_0x8004, 5
	special AshenVigilSet
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ASHEN_CANDLE
	removeobject LOCALID_VIGIL_HOLLOW_WOOD
	addobject LOCALID_VIGIL_HOLLOW_WOOD
	playse SE_M_EMBER
	waitse
	msgbox HollowWood_Text_VigilLighting, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_VigilNoCandle::
	msgbox HollowWood_Text_VigilNoCandle, MSGBOX_DEFAULT
HollowWood_EventScript_VigilEnd::
	release
	end

HollowWood_EventScript_VigilLit::
	msgbox HollowWood_Text_VigilLit, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_VigilHolder:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A burnt candle holder, pushed\n"
	.string "into the ground at the dead\l"
	.string "giant. The candle in it was never\l"
	.string "lit.$"

HollowWood_Text_VigilNoCandle:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}There's nothing to light it with.$"

HollowWood_Text_VigilAsk:
	.string "Light a vigil candle here?$"

HollowWood_Text_VigilLighting:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The wick takes. The flame leans,\n"
	.string "then stands up straight.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Two children hid in the hollow of\n"
	.string "the great tree. Their names were\l"
	.string "never on the school lists,\l"
	.string "because they never went.$"

HollowWood_Text_VigilLit:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The vigil candle is still burning\n"
	.string "at the dead giant.$"

@ <<< vigil

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HollowWood_EventScript_Hermit_Burn2::
	msgbox HollowWood_Text_HermitBurn2, MSGBOX_NPC
	end

HollowWood_EventScript_Hermit_Seal2::
	msgbox HollowWood_Text_HermitSeal2, MSGBOX_NPC
	end

HollowWood_Text_HermitBurn2:
	.string "Fifty years in this wood. The\n"
	.string "fire came back for what it\l"
	.string "missed.\p"
	.string "There's a green shoot in the\n"
	.string "giant's ashes. I'm watching it\l"
	.string "every morning.$"

HollowWood_Text_HermitSeal2:
	.string "The leaves came back. Small ones.\n"
	.string "Pale. Fifty years, and I've never\l"
	.string "been so glad to rake.$"


HollowWood_EventScript_Boy_Burn2::
	msgbox HollowWood_Text_BoyBurn2, MSGBOX_NPC
	end

HollowWood_EventScript_Boy_Seal2::
	msgbox HollowWood_Text_BoySeal2, MSGBOX_NPC
	end

HollowWood_Text_BoyBurn2:
	.string "The COVENANT lady came back for\n"
	.string "me. She asked if I wanted to go\l"
	.string "north. I said ask my mom.$"

HollowWood_Text_BoySeal2:
	.string "I don't get lost in here anymore.\n"
	.string "Someone tied ribbons on the trees\l"
	.string "for every name. You just follow\l"
	.string "them.$"

@ <<< requiem towns 2


@ >>> bugcontest (tools/ashen/gen_strays.py)
HollowWood_EventScript_BugJudge::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 23, HollowWood_EventScript_BugJudgeEarly
	special AshenBugContestStepsLeft
	goto_if_ne VAR_RESULT, 0, HollowWood_EventScript_BugJudgeOn
	goto_if_ne VAR_ASHEN_BUG_SCORE, 0, HollowWood_EventScript_BugJudgeJudge
	goto_if_set FLAG_DAILY_ASHEN_BUG, HollowWood_EventScript_BugJudgeTomorrow
	msgbox HollowWood_Text_BugJudgeIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowWood_EventScript_BugJudgeNo
	setflag FLAG_DAILY_ASHEN_BUG
	special AshenBugContestStart
	playse SE_DING_DONG
	msgbox HollowWood_Text_BugJudgeGo, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeOn::
	msgbox HollowWood_Text_BugJudgeOn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowWood_EventScript_BugJudgeOnNo
	goto_if_eq VAR_ASHEN_BUG_SCORE, 0, HollowWood_EventScript_BugJudgeOnNothing
	goto HollowWood_EventScript_BugJudgeJudge

HollowWood_EventScript_BugJudgeOnNothing::
	setvar VAR_ASHEN_BUG, 0
	msgbox HollowWood_Text_BugJudgeNothing, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeOnNo::
	msgbox HollowWood_Text_BugJudgeOnNo, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeJudge::
	msgbox HollowWood_Text_BugJudgeJudging, MSGBOX_DEFAULT
	special AshenBugContestJudge
	goto_if_eq VAR_RESULT, 0, HollowWood_EventScript_BugJudgeNone
	copyvar VAR_0x8009, VAR_RESULT
	msgbox HollowWood_Text_BugJudgeEntry, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8009, 1, HollowWood_EventScript_BugJudgePlace1
	goto_if_eq VAR_0x8009, 2, HollowWood_EventScript_BugJudgePlace2
	goto_if_eq VAR_0x8009, 3, HollowWood_EventScript_BugJudgePlace3
	goto_if_eq VAR_0x8009, 4, HollowWood_EventScript_BugJudgePlace4
	release
	end

HollowWood_EventScript_BugJudgePlace1::
	playfanfare MUS_OBTAIN_TMHM
	msgbox HollowWood_Text_BugJudgePlace1, MSGBOX_DEFAULT
	waitfanfare
	giveitem VAR_0x8005, VAR_0x8006
	msgbox HollowWood_Text_BugJudgeAfter, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgePlace2::
	msgbox HollowWood_Text_BugJudgePlace2, MSGBOX_DEFAULT
	giveitem VAR_0x8005, VAR_0x8006
	msgbox HollowWood_Text_BugJudgeAfter, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgePlace3::
	msgbox HollowWood_Text_BugJudgePlace3, MSGBOX_DEFAULT
	giveitem VAR_0x8005, VAR_0x8006
	msgbox HollowWood_Text_BugJudgeAfter, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgePlace4::
	msgbox HollowWood_Text_BugJudgePlace4, MSGBOX_DEFAULT
	giveitem VAR_0x8005, VAR_0x8006
	msgbox HollowWood_Text_BugJudgeAfter, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeNone::
	msgbox HollowWood_Text_BugJudgeNone, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeTomorrow::
	msgbox HollowWood_Text_BugJudgeTomorrow, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeNo::
	msgbox HollowWood_Text_BugJudgeNo, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_BugJudgeEarly::
	msgbox HollowWood_Text_BugJudgeEarly, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_BugJudgeEarly:
	.string "BARNABY: The wood's still too\n"
	.string "quiet for a contest. Give it\l"
	.string "time.$"

HollowWood_Text_BugJudgeIntro:
	.string "BARNABY: Ah, a fresh face! I\n"
	.string "judge the HOLLOW WOOD BUG\l"
	.string "CONTEST. We held it every spring\l"
	.string "before the ASHFALL.\p"
	.string "The bugs came back first, you\n"
	.string "know. They always do. So I\l"
	.string "started it up again.\p"
	.string "Four hundred steps. Every wild\n"
	.string "POKeMON in the wood will be a bug\l"
	.string "while it runs. Catch your best\l"
	.string "one; I judge level, health,\l"
	.string "strength and how rare it is.\p"
	.string "One go a day. Shall I put your\n"
	.string "name down?$"

HollowWood_Text_BugJudgeGo:
	.string "BARNABY: Your name's down. Off\n"
	.string "you go! The whistle blows in four\l"
	.string "hundred steps. Bring your catch\l"
	.string "back here.$"

HollowWood_Text_BugJudgeOn:
	.string "BARNABY: You've {STR_VAR_1} steps\n"
	.string "left. Do you want to stop now and\l"
	.string "be judged?$"

HollowWood_Text_BugJudgeOnNo:
	.string "BARNABY: Then go on! The best\n"
	.string "ones hide in the long grass.$"

HollowWood_Text_BugJudgeNothing:
	.string "BARNABY: Not a single bug? Never\n"
	.string "mind. Come back tomorrow and try\l"
	.string "again.$"

HollowWood_Text_BugJudgeJudging:
	.string "BARNABY: Let's see what you\n"
	.string "caught...$"

HollowWood_Text_BugJudgeEntry:
	.string "BARNABY: Your entry: {STR_VAR_1}.\n"
	.string "It scores {STR_VAR_2} points.$"

HollowWood_Text_BugJudgePlace1:
	.string "BARNABY: That beats every regular\n"
	.string "today! FIRST PLACE goes to\l"
	.string "{PLAYER}!$"

HollowWood_Text_BugJudgePlace2:
	.string "BARNABY: The best regular scored\n"
	.string "{STR_VAR_3}, so you take SECOND\l"
	.string "PLACE. Very respectable!$"

HollowWood_Text_BugJudgePlace3:
	.string "BARNABY: The best regular scored\n"
	.string "{STR_VAR_3}. THIRD PLACE for you.\l"
	.string "Not bad at all.$"

HollowWood_Text_BugJudgePlace4:
	.string "BARNABY: The regulars beat you\n"
	.string "today, I'm afraid; the best\l"
	.string "scored {STR_VAR_3}. But everyone\l"
	.string "who enters gets something.$"

HollowWood_Text_BugJudgeAfter:
	.string "BARNABY: Keep the bug, of course.\n"
	.string "Come back tomorrow for another\l"
	.string "go!$"

HollowWood_Text_BugJudgeNone:
	.string "BARNABY: Not a single bug? Never\n"
	.string "mind. Come back tomorrow and try\l"
	.string "again.$"

HollowWood_Text_BugJudgeTomorrow:
	.string "BARNABY: One contest a day, I'm\n"
	.string "afraid. The bugs need their rest\l"
	.string "too.$"

HollowWood_Text_BugJudgeNo:
	.string "BARNABY: Suit yourself. I'll be\n"
	.string "here every day.$"

@ <<< bugcontest

@ >>> ghost (tools/ashen/gen_strays.py)
HollowWood_OnTransitionGhost::
	setflag FLAG_TEMP_17
	goto_if_lt VAR_ASHEN_STORY, 26, HollowWood_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowWood_OnTransitionGhostEnd
	special AshenIsNightNow
	goto_if_eq VAR_RESULT, FALSE, HollowWood_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
HollowWood_OnTransitionGhostEnd::
	return

HollowWood_EventScript_Ghost::
	lock
	delay 20
	applymovement LOCALID_GHOST_HOLLOW_WOOD, Common_Movement_FacePlayer
	waitmovement 0
	msgbox HollowWood_Text_Ghost, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_HOLLOW_WOOD, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_HOLLOW_WOOD
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 1
	special AshenBitSet
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox HollowWood_Text_GhostGone, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_Ghost:
	.string "GIRL: Mama brought me here for\n"
	.string "the bugs, before. She said the\l"
	.string "old tree was older than the CITY.\p"
	.string "I'm LIDA. Did you know that?\n"
	.string "Nobody wrote it down.$"

HollowWood_Text_GhostGone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}She was there, and then she\n"
	.string "wasn't. Only the smell of lamp\l"
	.string "oil stays. ({STR_VAR_1} of 5)$"

@ <<< ghost

@ >>> grotto (tools/ashen/gen_grottos.py)
HollowWood_EventScript_GrottoGap::
	lockall
	msgbox HollowWood_Text_GrottoGap, MSGBOX_DEFAULT
	msgbox HollowWood_Text_GrottoGapAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowWood_EventScript_GrottoGapEnd
	closemessage
	setvar VAR_0x8004, 9
	special AshenGrottoSet
	playse SE_M_CUT
	warp MAP_GROTTO_HOLLOW_WOOD, 7, 11
	waitstate
HollowWood_EventScript_GrottoGapEnd::
	releaseall
	end

HollowWood_Text_GrottoGap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Between two charred trunks\n"
	.string "there's a gap in the roots.\l"
	.string "Something rustles on the other\l"
	.string "side.$"

HollowWood_Text_GrottoGapAsk:
	.string "Squeeze through the roots?$"

@ <<< grotto

@ >>> recipes (tools/ashen/gen_strays.py)
HollowWood_OnTransitionRecipe::
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowWood_OnTransitionRecipeHide
	clearflag FLAG_TEMP_15
	return
HollowWood_OnTransitionRecipeHide::
	setflag FLAG_TEMP_15
	return

HollowWood_EventScript_Recipe::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_RECIPES
	setvar VAR_0x8004, 12
	special AshenBitSet
	removeobject LOCALID_RECIPE_HOLLOW_WOOD
	setflag FLAG_TEMP_15
	msgbox HollowWood_Text_Recipe, MSGBOX_DEFAULT
	release
	end

HollowWood_Text_Recipe:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel, between\n"
	.string "soot-black ledgers: a recipe\l"
	.string "card. “HEARTH STARTER,” in a\l"
	.string "careful hand.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Underneath: “Feed it every\n"
	.string "morning. It is older than MARGO.”\l"
	.string "It is signed “MUM - THE LANTERN.”$"

@ <<< recipes

@ >>> megastones (tools/ashen/gen_strays.py)
HollowWood_OnTransitionMegaStone::
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 6
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowWood_OnTransitionMegaStoneHide
	clearflag FLAG_TEMP_13
	return
HollowWood_OnTransitionMegaStoneHide::
	setflag FLAG_TEMP_13
	return

HollowWood_EventScript_MegaStone::
	lock
	msgbox HollowWood_Text_MegaStone, MSGBOX_DEFAULT
	giveitem ITEM_CHARBROCKITE
	goto_if_eq VAR_RESULT, FALSE, HollowWood_EventScript_MegaStoneFull
	setvar VAR_0x8005, VAR_ASHEN_TOGGLES
	setvar VAR_0x8004, 6
	special AshenBitSet
	removeobject LOCALID_MEGASTONE_HOLLOW_WOOD
	setflag FLAG_TEMP_13
	release
	end
HollowWood_EventScript_MegaStoneFull::
	call Common_EventScript_BagIsFull
	release
	end

HollowWood_Text_MegaStone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON specimen case, dented\n"
	.string "and full of ash. The tag reads:\l"
	.string "“MEGA STONE - CHARBROCK,\l"
	.string "burn-zone mustelid. Stone runs\l"
	.string "hot.”$"

@ <<< megastones

@ >>> choir
HollowWood_EventScript_ChoirTransition::
	call HollowWood_EventScript_ChoirShow
	return

HollowWood_EventScript_ChoirShow::
	goto_if_lt VAR_ASHEN_STORY, 23, HollowWood_EventScript_ChoirHide
	clearflag FLAG_TEMP_14
	cleartrainerflag TRAINER_CHOIR_CANTOR
	return
HollowWood_EventScript_ChoirHide::
	setflag FLAG_TEMP_14
	return

HollowWood_EventScript_ChoirCantor::
	lock
	faceplayer
	goto_if_set FLAG_REQUIEM_BURN, HollowWood_EventScript_ChoirCantorBurn
	goto_if_set FLAG_REQUIEM_SEAL, HollowWood_EventScript_ChoirCantorSeal
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, HollowWood_EventScript_ChoirCantorAfter
	goto_if_ge VAR_ASHEN_STORY, 30, HollowWood_EventScript_ChoirCantorDuel
	msgbox HollowWood_Text_ChoirCreed, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirCantorDuel::
	special AshenChoirBuffer
	msgbox HollowWood_Text_ChoirDuelAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HollowWood_EventScript_ChoirCantorNo
	trainerbattle_single TRAINER_CHOIR_CANTOR, HollowWood_Text_ChoirCantorIntro, HollowWood_Text_ChoirCantorDefeat, HollowWood_EventScript_ChoirCantorWon
	release
	end

HollowWood_EventScript_ChoirCantorNo::
	msgbox HollowWood_Text_ChoirCantorNo, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirCantorWon::
	setvar VAR_0x8005, VAR_ASHEN_FACTIONS
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox HollowWood_Text_ChoirCantorWon, MSGBOX_DEFAULT
	giveitem ITEM_COVERT_CLOAK
	msgbox HollowWood_Text_ChoirSiphon, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirCantorAfter::
	msgbox HollowWood_Text_ChoirCantorAfter, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirCantorBurn::
	msgbox HollowWood_Text_ChoirBurn, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirCantorSeal::
	msgbox HollowWood_Text_ChoirSeal, MSGBOX_DEFAULT
	release
	end

HollowWood_EventScript_ChoirTender::
	lock
	faceplayer
	msgbox HollowWood_Text_ChoirTender, MSGBOX_DEFAULT
	pokemart HollowWood_ChoirStock
	msgbox HollowWood_Text_ChoirTenderBye, MSGBOX_DEFAULT
	release
	end

	.align 2
HollowWood_ChoirStock:
	.2byte ITEM_ENERGY_POWDER
	.2byte ITEM_ENERGY_ROOT
	.2byte ITEM_HEAL_POWDER
	.2byte ITEM_REVIVAL_HERB
	.2byte ITEM_TINY_MUSHROOM
	.2byte ITEM_BIG_ROOT
	.2byte ITEM_MIRACLE_SEED
	.2byte ITEM_ABSORB_BULB
	.2byte ITEM_SPORE_FILTER
	.2byte ITEM_SAFETY_GOGGLES
	.2byte ITEM_LEAF_STONE
	pokemartlistend

HollowWood_Text_ChoirCreed:
	.string "HYSSOP: Hush, child of the city.\n"
	.string "Listen to the wood. Under the ash\l"
	.string "it is singing.\p"
	.string "We are the CHOIR. The ASHFALL was\n"
	.string "no accident and no crime. It was\l"
	.string "a fever. The world burned out\l"
	.string "what was killing it.\p"
	.string "Every log you dig up, every\n"
	.string "partition you crack, feeds the\l"
	.string "machine. Proof means blame, blame\l"
	.string "means money, and money means they\l"
	.string "light the CORE again.\p"
	.string "So we wipe what they wrote and\n"
	.string "let the moss write over it. And\l"
	.string "we keep the changed ones safe,\l"
	.string "the new kinds the wood made.$"

HollowWood_Text_ChoirDuelAsk:
	.string "HYSSOP: My choristers tell me you\n"
	.string "keep reaching the terminals\l"
	.string "before them. {STR_VAR_1} of 3 songs you have\l"
	.string "cut short.\p"
	.string "Then let the wood judge between\n"
	.string "us. Will you face the CHOIR?$"

HollowWood_Text_ChoirCantorIntro:
	.string "HYSSOP: Then hear us. Every spore\n"
	.string "in this hollow knows your name by\l"
	.string "now.$"

HollowWood_Text_ChoirCantorDefeat:
	.string "The song... carries on without\n"
	.string "me.$"

HollowWood_Text_ChoirCantorNo:
	.string "HYSSOP: The wood is patient. So\n"
	.string "am I.$"

HollowWood_Text_ChoirCantorWon:
	.string "HYSSOP: You fight like something\n"
	.string "that wants to live. Perhaps the\l"
	.string "wood can use that. Take this: a\l"
	.string "cloak our tenders weave from\l"
	.string "spore silk. Nothing clings to it.$"

HollowWood_Text_ChoirSiphon:
	.string "HYSSOP: A last thing, since you\n"
	.string "carry so much truth about. The\l"
	.string "SPIRE's lights never dim. Ask\l"
	.string "yourself what feeds them now the\l"
	.string "CORE is cold.\p"
	.string "When that light goes out, the\n"
	.string "woods will walk into the crater\l"
	.string "and take it back. When the day\l"
	.string "comes, you will have to choose\l"
	.string "who you stand with.$"

HollowWood_Text_ChoirCantorAfter:
	.string "HYSSOP: Keep digging, then. But\n"
	.string "when you find the root of it,\l"
	.string "remember the wood was here first.$"

HollowWood_Text_ChoirBurn:
	.string "HYSSOP: You let the fire finish\n"
	.string "its work. The ash is soil now. We\l"
	.string "will plant in it, and we will not\l"
	.string "forget who struck the match.$"

HollowWood_Text_ChoirSeal:
	.string "HYSSOP: You closed the wound.\n"
	.string "Good. A sealed wound heals. Go\l"
	.string "gently in the woods, and let the\l"
	.string "moss do the rest.$"

HollowWood_Text_ChoirTender:
	.string "MALLOW: Remedies from the hollow.\n"
	.string "Bitter, but honest. The CHOIR\l"
	.string "keeps no files, so no one counts\l"
	.string "what you buy.$"

HollowWood_Text_ChoirTenderBye:
	.string "MALLOW: Mind the spores on the\n"
	.string "way out. They like you.$"

@ <<< choir
