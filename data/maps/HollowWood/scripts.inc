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
	.string "raw. Says the ash is holy. I\n"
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
	.string "giant. The candle in it was never\n"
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
	.string "never on the school lists,\n"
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
