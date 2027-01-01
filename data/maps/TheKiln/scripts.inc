@ Ashen Requiem: The Kiln (own layout, gen_kiln.py). Foundry town; Halcyon trades medicine for silence.

TheKiln_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TheKiln_OnTransitionPhoto
	.byte 0

@ ---------------- furnace door (VAR_KILN_STATE 1: crew only until Bram vouches in the clinic) ----------------
TheKiln_EventScript_FurnaceDoorGuard::
	lockall
	msgbox TheKiln_Text_FurnaceDoorShut, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, TheKiln_Movement_StepBack
	waitmovement 0
	releaseall
	end

TheKiln_Movement_StepBack:
	walk_down
	step_end

@ ---------------- people ----------------
TheKiln_EventScript_Wren::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 15, TheKiln_EventScript_WrenAfterBadge
	goto_if_ge VAR_ASHEN_STORY, 14, TheKiln_EventScript_WrenManifest
	msgbox TheKiln_Text_Wren, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_WrenManifest::
	msgbox TheKiln_Text_WrenManifest, MSGBOX_DEFAULT
	call EventScript_AshenGiveBand   @ Dec 2026: Voss's bag
	release
	end

TheKiln_EventScript_WrenAfterBadge::
	call EventScript_AshenGiveBand   @ Dec 2026: Voss's bag
	msgbox TheKiln_Text_WrenAfterBadge, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_Soaker1::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Soaker1_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Soaker1_Seal2  @ requiem2
	msgbox TheKiln_Text_Soaker1, MSGBOX_NPC
	end

TheKiln_EventScript_Soaker2::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Soaker2_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Soaker2_Seal2  @ requiem2
	msgbox TheKiln_Text_Soaker2, MSGBOX_NPC
	end

TheKiln_EventScript_Worker::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, TheKiln_EventScript_WorkerAfter
	msgbox TheKiln_Text_Worker, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_WorkerAfter::
	msgbox TheKiln_Text_WorkerAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_OldMan::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_OldManAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_OldMan_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_OldMan_Seal  @ requiem
	msgbox TheKiln_Text_OldMan, MSGBOX_NPC
	end

TheKiln_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Kid_Seal2  @ requiem2
	msgbox TheKiln_Text_Kid, MSGBOX_NPC
	end

TheKiln_EventScript_Officer::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Officer_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Officer_Seal  @ requiem
	msgbox TheKiln_Text_Officer, MSGBOX_NPC
	end

@ ---------------- signs ----------------
TheKiln_EventScript_TownSign::
	msgbox TheKiln_Text_TownSign, MSGBOX_SIGN
	end

TheKiln_EventScript_GymSign::
	msgbox TheKiln_Text_GymSign, MSGBOX_SIGN
	end

TheKiln_EventScript_OfficeSign::
	msgbox TheKiln_Text_OfficeSign, MSGBOX_SIGN
	end

TheKiln_EventScript_FurnaceSign::
	msgbox TheKiln_Text_FurnaceSign, MSGBOX_SIGN
	end

@ ---------------- text ----------------
TheKiln_Text_FurnaceDoorShut:
	.string "FOUNDRY WORKER: Whoa, whoa.\n"
	.string "That's the way down to the deep\l"
	.string "furnace.\p"
	.string "Crew only. BRAM's orders. Go\n"
	.string "talk to him at the clinic.$"

TheKiln_Text_Wren:
	.string "WREN: Took you long enough!\p"
	.string "I rode up here in the back of a\n"
	.string "soil truck. Under a tarp. With\l"
	.string "the soil.\p"
	.string "...Yeah, I'm going to need a\n"
	.string "really long bath.\p"
	.string "Everybody here is sick, {PLAYER}.\n"
	.string "Go find BRAM at the clinic.$"

TheKiln_Text_WrenManifest:
	.string "WREN: CORE RESIDUE. In writing.\n"
	.string "With a HALCYON stamp on it.\p"
	.string "They can't call that fire.\n"
	.string "Go show BRAM, quick!$"

TheKiln_Text_WrenAfterBadge:
	.string "WREN: BRAM's sending the manifest\n"
	.string "to LANTERNROW? The newspaper\l"
	.string "people there?\p"
	.string "Then that's where we go next.\n"
	.string "HALCYON can't bury a headline.$"

TheKiln_Text_Soaker1:
	.string "Forty years at the furnace. The\n"
	.string "hot pool's the only thing that\l"
	.string "helps the burns now.$"

TheKiln_Text_Soaker2:
	.string "My husband signed the HALCYON\n"
	.string "pledge for the medicine.\p"
	.string "Now he won't even tell ME what\n"
	.string "they burn down there.$"

TheKiln_Text_Worker:
	.string "My whole shift's in the clinic.\n"
	.string "Rashes, nosebleeds, hair loss.\p"
	.string "HALCYON says it's the heat.\n"
	.string "We've worked the heat for twenty\l"
	.string "years. This is something else.$"

TheKiln_Text_WorkerAfter:
	.string "BRAM read the manifest to the\n"
	.string "whole crew this morning.\p"
	.string "Half of them tore up their\n"
	.string "pledges right there.$"

TheKiln_Text_OldMan:
	.string "THE KILN made the steel that\n"
	.string "built the CORE.\p"
	.string "Now HALCYON brings the CORE back\n"
	.string "here, truck by truck, to burn.$"

TheKiln_Text_Kid:
	.string "Papa says I can't play by the\n"
	.string "furnace door anymore.\p"
	.string "He used to take me there every\n"
	.string "day!$"

TheKiln_Text_Officer:
	.string "HALCYON WELLNESS: Feeling unwell?\n"
	.string "Stop by the WELLNESS OFFICE.\p"
	.string "One signature, and your KILNEX\n"
	.string "dose is free. HALCYON cares.$"

TheKiln_Text_TownSign:
	.string "THE KILN\n"
	.string "“The fire that built CINDERHALL.”$"

TheKiln_Text_GymSign:
	.string "THE KILN POKéMON GYM\n"
	.string "LEADER: BRAM HOLLOWAY\l"
	.string "“Forged, not born.”$"

TheKiln_Text_OfficeSign:
	.string "HALCYON WELLNESS OFFICE\n"
	.string "Free care for loyal workers.$"

TheKiln_Text_FurnaceSign:
	.string "HOLLOWAY FOUNDRY\n"
	.string "DEEP FURNACE ACCESS\l"
	.string "CREW ONLY$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

TheKiln_EventScript_OldMan_Burn::
	msgbox TheKiln_Text_OldManBurn, MSGBOX_NPC
	end

TheKiln_EventScript_OldMan_Seal::
	msgbox TheKiln_Text_OldManSeal, MSGBOX_NPC
	end

TheKiln_Text_OldManBurn:
	.string "OLD MAN: The springs run hotter\n"
	.string "since the burn. Good for the\l"
	.string "joints, bad for the nerves.$"

TheKiln_Text_OldManSeal:
	.string "OLD MAN: The WELLNESS OFFICE hung\n"
	.string "a sign: CLOSED FOR GOOD.\p"
	.string "Best news this town ever had.$"


TheKiln_EventScript_Officer_Burn::
	msgbox TheKiln_Text_OfficerBurn, MSGBOX_NPC
	end

TheKiln_EventScript_Officer_Seal::
	msgbox TheKiln_Text_OfficerSeal, MSGBOX_NPC
	end

TheKiln_Text_OfficerBurn:
	.string "TECHNICIAN: HALCYON's gone. I'm\n"
	.string "still here, testing the springs.\l"
	.string "Old habits.$"

TheKiln_Text_OfficerSeal:
	.string "TECHNICIAN: I test the springs\n"
	.string "for the city now, not HALCYON.\l"
	.string "Same readings. Honest report.$"

@ <<< requiem towns

@ >>> static (tools/ashen/gen_static.py)
TheKiln_EventScript_Static::
	msgbox TheKiln_Text_Static, MSGBOX_NPC
	end

TheKiln_Text_Static:
	.string "The foundry sims kept the sun up\n"
	.string "forever. Weather from an Ability\l"
	.string "never wore off.\p"
	.string "HALCYON's code for it is\n"
	.string "GEN5WEATHER. Don't ask me what\l"
	.string "the 5 means. Ask the STATIC.$"

@ <<< static

@ >>> last post (tools/ashen/gen_letters.py)
TheKiln_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, TheKiln_EventScript_LetterPlain
	setvar VAR_0x8004, 4
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_LetterAfter
	msgbox TheKiln_Text_LetterHand, MSGBOX_DEFAULT
	msgbox TheKiln_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 4
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_BOTTLE_CAP
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

TheKiln_EventScript_LetterPlain::
	msgbox TheKiln_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_LetterAfter::
	msgbox TheKiln_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To\n"
	.string "TOVE, the KILN foundry. From your\l"
	.string "apprentice BRIN.$"

TheKiln_Text_LetterRead:
	.string "TOVE: Brin's drawing of a new\n"
	.string "bellows. “Can we build it Monday,\l"
	.string "boss?”\p"
	.string "We'll build it this Monday, kid.\n"
	.string "Your design.$"

TheKiln_Text_LetterAfter:
	.string "TOVE: The bellows go in next\n"
	.string "week. Brin's name goes on the\l"
	.string "side.$"

TheKiln_Text_LetterPlain:
	.string "SMITH TOVE: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
TheKiln_OnTransitionPhoto::
	call TheKiln_OnTransitionTreasure
	call TheKiln_OnTransitionBand
	call TheKiln_OnTransitionSiren
	setvar VAR_0x8004, 2
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
TheKiln_OnTransitionPhotoEnd::
	return

TheKiln_EventScript_Photo::
	lock
	msgbox TheKiln_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox TheKiln_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_THE_KILN
	msgbox TheKiln_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

TheKiln_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Foundry crews sitting on a roof\n"
	.string "at sunset, sharing one flask,\l"
	.string "faces black with soot and\l"
	.string "grinning.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “KILN\n"
	.string "ROW, END OF SHIFT. INES, for the\l"
	.string "PRESS.”$"

TheKiln_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
TheKiln_EventScript_Tf2Glassblower::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Tf2GlassblowerBurn
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Tf2GlassblowerSeal
	msgbox TheKiln_Text_Tf2Glassblower, MSGBOX_NPC
	end

TheKiln_EventScript_Tf2GlassblowerBurn::
	msgbox TheKiln_Text_Tf2GlassblowerBurn, MSGBOX_NPC
	end

TheKiln_EventScript_Tf2GlassblowerSeal::
	msgbox TheKiln_Text_Tf2GlassblowerSeal, MSGBOX_NPC
	end

TheKiln_Text_Tf2Glassblower:
	.string "GLASSBLOWER: Sand from the\n"
	.string "GLASSFIELDS melts at half the\l"
	.string "heat it used to.\p"
	.string "Something cooked it first. The\n"
	.string "glass comes out faintly green.\l"
	.string "Sells like mad at the SPIRE.$"

TheKiln_Text_Tf2GlassblowerBurn:
	.string "GLASSBLOWER: The COVENANT wants\n"
	.string "green glass for their lanterns. I\l"
	.string "make them by the crate.$"

TheKiln_Text_Tf2GlassblowerSeal:
	.string "GLASSBLOWER: FERN tested my\n"
	.string "glass. Too hot to sell! I'm\l"
	.string "making clear glass from shipped\l"
	.string "sand now. It's dull. I love it.$"

TheKiln_EventScript_Tf2FoundryKid::
	goto_if_set FLAG_REQUIEM_BURN, TheKiln_EventScript_Tf2FoundryKidBurn
	goto_if_set FLAG_REQUIEM_SEAL, TheKiln_EventScript_Tf2FoundryKidSeal
	msgbox TheKiln_Text_Tf2FoundryKid, MSGBOX_NPC
	end

TheKiln_EventScript_Tf2FoundryKidBurn::
	msgbox TheKiln_Text_Tf2FoundryKidBurn, MSGBOX_NPC
	end

TheKiln_EventScript_Tf2FoundryKidSeal::
	msgbox TheKiln_Text_Tf2FoundryKidSeal, MSGBOX_NPC
	end

TheKiln_Text_Tf2FoundryKid:
	.string "BOY: My dad works the night\n"
	.string "furnace. He comes home smelling\l"
	.string "like burnt pennies.\p"
	.string "BRAM says I can be a smith when\n"
	.string "I'm big. I'm practising on\l"
	.string "spoons.$"

TheKiln_Text_Tf2FoundryKidBurn:
	.string "BOY: Dad works days now, at the\n"
	.string "COVENANT forge. He still smells\l"
	.string "like pennies.$"

TheKiln_Text_Tf2FoundryKidSeal:
	.string "BOY: The night furnace is shut\n"
	.string "for good! Dad's home for dinner\l"
	.string "every day. It's weird. Good\l"
	.string "weird.$"

@ <<< townsfolk2

@ >>> barter (tools/ashen/gen_strays.py)
TheKiln_EventScript_BarterTeg::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 2, TheKiln_EventScript_BarterTegDone
	goto_if_lt VAR_ASHEN_BARTER, 2, TheKiln_EventScript_BarterTegWaiting
	checkitem ITEM_METAL_COAT
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_BarterTegWant
	msgbox TheKiln_Text_BarterTegPitch, MSGBOX_DEFAULT
	removeitem ITEM_METAL_COAT
	giveitem ITEM_CHARCOAL
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_BarterTegFull
	setvar VAR_ASHEN_BARTER, 3
	msgbox TheKiln_Text_BarterTegThanks, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_BarterTegDone::
	msgbox TheKiln_Text_BarterTegDone, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_BarterTegWaiting::
	msgbox TheKiln_Text_BarterTegWaiting, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_BarterTegWant::
	msgbox TheKiln_Text_BarterTegWant, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_BarterTegFull::
	setvar VAR_ASHEN_BARTER, 2
	msgbox TheKiln_Text_BarterTegFull, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_BarterTegPitch:
	.string "TEG: BRAM won't let me work the\n"
	.string "anvil till I make my own tongs. I\l"
	.string "need good plate. There's none.\p"
	.string "A METAL COAT! That'll make three\n"
	.string "pairs. Here, CHARCOAL from the\l"
	.string "night furnace. Burns hotter than\l"
	.string "anything.$"

TheKiln_Text_BarterTegThanks:
	.string "TEG: BRAM's going to pretend he's\n"
	.string "not impressed. I can tell\l"
	.string "already.$"

TheKiln_Text_BarterTegDone:
	.string "TEG: First tongs: bent. Second:\n"
	.string "bent. Third: BRAM used them\l"
	.string "himself. That counts.$"

TheKiln_Text_BarterTegWaiting:
	.string "TEG: Trade? I don't need much.\n"
	.string "But what I need, nobody in THE\l"
	.string "KILN has had since the ASHFALL.$"

TheKiln_Text_BarterTegWant:
	.string "TEG: What I need is a METAL COAT.\n"
	.string "Bring me one and I'll make it\l"
	.string "worth your while.$"

TheKiln_Text_BarterTegFull:
	.string "TEG: Your bag's full. Make room\n"
	.string "and come back.$"

@ <<< barter

@ >>> radio (tools/ashen/gen_strays.py)
TheKiln_EventScript_RadioEsme::
	lock
	faceplayer
	setvar VAR_0x8004, 8
	special AshenReturnTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_RadioEsmeDone
	setvar VAR_0x8004, 6
	special AshenReturnTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_RadioEsmeIdle
	msgbox TheKiln_Text_RadioEsmePitch, MSGBOX_DEFAULT
	checkmoney 1500
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_RadioEsmeWant
	msgbox TheKiln_Text_RadioEsmeAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheKiln_EventScript_RadioEsmeNo
	removemoney 1500
	playfanfare MUS_OBTAIN_ITEM
	msgbox TheKiln_Text_RadioEsmeGot, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_0x8004, 8
	special AshenReturnSet
	msgbox TheKiln_Text_RadioEsmeAfter, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_RadioEsmeDone::
	msgbox TheKiln_Text_RadioEsmeDone, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_RadioEsmeIdle::
	msgbox TheKiln_Text_RadioEsmeIdle, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_RadioEsmeWant::
	msgbox TheKiln_Text_RadioEsmeWant, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_RadioEsmeNo::
	msgbox TheKiln_Text_RadioEsmeNo, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_RadioEsmePitch:
	.string "ESME: A tuning coil, wound by\n"
	.string "hand. Copper's dear since HALCYON\l"
	.string "took the yards. ¥1500 and it's\l"
	.string "yours.$"

TheKiln_Text_RadioEsmeGot:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You got the COIL for CROFT's\n"
	.string "radio!$"

TheKiln_Text_RadioEsmeAfter:
	.string "ESME: Tell CROFT I want to hear\n"
	.string "LANTERN 88 again before I die. No\l"
	.string "pressure.$"

TheKiln_Text_RadioEsmeDone:
	.string "ESME: CROFT's set working yet?\n"
	.string "The PRESS needs every ear it can\l"
	.string "get.$"

TheKiln_Text_RadioEsmeIdle:
	.string "ESME: Copper wire, hand wound.\n"
	.string "Nobody buys it now. Nobody's\l"
	.string "building anything.$"

TheKiln_Text_RadioEsmeAsk:
	.string "Pay ¥1500 for the COIL?$"

TheKiln_Text_RadioEsmeWant:
	.string "ESME: ¥1500. Not a coin less.\n"
	.string "Come back when you have it.$"

TheKiln_Text_RadioEsmeNo:
	.string "ESME: Suit yourself. It's not\n"
	.string "going anywhere. Neither am I.$"

@ <<< radio

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

TheKiln_EventScript_Soaker1_Burn2::
	msgbox TheKiln_Text_Soaker1Burn2, MSGBOX_NPC
	end

TheKiln_EventScript_Soaker1_Seal2::
	msgbox TheKiln_Text_Soaker1Seal2, MSGBOX_NPC
	end

TheKiln_Text_Soaker1Burn2:
	.string "Forty years at the furnace, and\n"
	.string "now the whole crater's one. The\l"
	.string "pool's still the only thing that\l"
	.string "helps.$"

TheKiln_Text_Soaker1Seal2:
	.string "The city doctor came to the\n"
	.string "springs and LOOKED at my burns.\l"
	.string "Wrote it down, too.\p"
	.string "First time anyone did.$"


TheKiln_EventScript_Soaker2_Burn2::
	msgbox TheKiln_Text_Soaker2Burn2, MSGBOX_NPC
	end

TheKiln_EventScript_Soaker2_Seal2::
	msgbox TheKiln_Text_Soaker2Seal2, MSGBOX_NPC
	end

TheKiln_Text_Soaker2Burn2:
	.string "My husband tore up the pledge and\n"
	.string "fed it to the furnace. Best fire\l"
	.string "I ever saw.$"

TheKiln_Text_Soaker2Seal2:
	.string "He finally told me what they\n"
	.string "burned down there. Then he told\l"
	.string "the PRESS.\p"
	.string "I've never been prouder of that\n"
	.string "stubborn man.$"


TheKiln_EventScript_Kid_Burn2::
	msgbox TheKiln_Text_KidBurn2, MSGBOX_NPC
	end

TheKiln_EventScript_Kid_Seal2::
	msgbox TheKiln_Text_KidSeal2, MSGBOX_NPC
	end

TheKiln_Text_KidBurn2:
	.string "Papa took me to the furnace door\n"
	.string "again! It's just a door now. The\l"
	.string "fire went somewhere else.$"

TheKiln_Text_KidSeal2:
	.string "The furnace is shut for good.\n"
	.string "Papa's going to teach me to cast\l"
	.string "bells instead!$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
TheKiln_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 2
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
TheKiln_OnTransitionSirenEnd::
	return

TheKiln_EventScript_Siren::
	lock
	setvar VAR_0x8004, 2
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_SirenOn
	msgbox TheKiln_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_SirenNoCable
	msgbox TheKiln_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TheKiln_EventScript_SirenEnd
	setvar VAR_0x8004, 2
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_THE_KILN
	addobject LOCALID_SIREN_THE_KILN
	playse SE_PIN
	waitse
	msgbox TheKiln_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_SirenNoCable::
	msgbox TheKiln_Text_SirenNoCable, MSGBOX_DEFAULT
TheKiln_EventScript_SirenEnd::
	release
	end

TheKiln_EventScript_SirenOn::
	msgbox TheKiln_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

TheKiln_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

TheKiln_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

TheKiln_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

TheKiln_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the foundry road. It's\l"
	.string "waiting.$"

@ <<< sirens

@ >>> band (tools/ashen/gen_strays.py)
TheKiln_OnTransitionBand::
	setvar VAR_0x8004, 2
	special AshenBandTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_OnTransitionBandEnd
	setflag FLAG_TEMP_1E
TheKiln_OnTransitionBandEnd::
	return

TheKiln_EventScript_Band2::
	lock
	faceplayer
	setvar VAR_0x8004, 15
	special AshenBandTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_Band2Ask
	msgbox TheKiln_Text_Band2Before, MSGBOX_DEFAULT
	release
	end

TheKiln_EventScript_Band2Ask::
	msgbox TheKiln_Text_Band2Ask, MSGBOX_DEFAULT
	msgbox TheKiln_Text_Band2Join, MSGBOX_DEFAULT
	setvar VAR_0x8004, 2
	special AshenBandSet
	playse SE_PIN
	msgbox TheKiln_Text_Band2Gone, MSGBOX_DEFAULT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAND_THE_KILN
	setflag FLAG_TEMP_1E
	fadescreen FADE_FROM_BLACK
	release
	end

TheKiln_Text_Band2Before:
	.string "KIT: I was the drummer. Fourteen,\n"
	.string "the youngest they ever had. I\l"
	.string "keep time on the furnace pipes\l"
	.string "now.$"

TheKiln_Text_Band2Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You tell KIT that MAESTRO PIM in\n"
	.string "LANTERNROW is getting the CIVIC\l"
	.string "BAND back together.$"

TheKiln_Text_Band2Join:
	.string "KIT: A real snare again? I've\n"
	.string "been practising on the pipes for\l"
	.string "eight years. I'm READY.$"

TheKiln_Text_Band2Gone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}KIT went to dig out the SNARE\n"
	.string "DRUM.$"

@ <<< band

@ >>> clocks (tools/ashen/gen_strays.py)
TheKiln_EventScript_Clock::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_EventScript_ClockGoing
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, TheKiln_EventScript_ClockStopped
	msgbox TheKiln_Text_ClockWind, MSGBOX_DEFAULT
	playse SE_BIKE_HOP
	waitse
	delay 20
	playse SE_BALL_TRAY_BALL
	waitse
	setvar VAR_0x8005, VAR_ASHEN_CLOCKS
	setvar VAR_0x8004, 2
	special AshenBitSet
	special AshenBufferClockTime
	msgbox TheKiln_Text_ClockStarted, MSGBOX_DEFAULT
	releaseall
	end

TheKiln_EventScript_ClockGoing::
	special AshenBufferClockTime
	msgbox TheKiln_Text_ClockGoing, MSGBOX_DEFAULT
	releaseall
	end

TheKiln_EventScript_ClockStopped::
	msgbox TheKiln_Text_ClockStopped, MSGBOX_DEFAULT
	releaseall
	end

TheKiln_Text_ClockStopped:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the wall hangs the foundry\n"
	.string "clock. Its hands are stopped at\l"
	.string "3:12, rusted where they stand.$"

TheKiln_Text_ClockWind:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The hands are stopped at 3:12.\n"
	.string "{PLAYER} fits IVO's winding key\l"
	.string "and turns it, slowly, until the\l"
	.string "spring takes.$"

TheKiln_Text_ClockStarted:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Tick. Tick. Tick. The foundry\n"
	.string "clock of THE KILN is going again.\l"
	.string "It reads {STR_VAR_1}.$"

TheKiln_Text_ClockGoing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The foundry clock of THE KILN\n"
	.string "ticks away. It reads {STR_VAR_1}.$"

@ <<< clocks

@ >>> treasure (tools/ashen/gen_strays.py)
TheKiln_OnTransitionTreasure::
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, TheKiln_OnTransitionTreasureHide
	clearflag FLAG_TEMP_16
	return
TheKiln_OnTransitionTreasureHide::
	setflag FLAG_TEMP_16
	return

TheKiln_EventScript_TreasureScrap::
	lock
	playse SE_SELECT
	setvar VAR_0x8005, VAR_ASHEN_TREASURE
	setvar VAR_0x8004, 1
	special AshenBitSet
	removeobject LOCALID_TREASURE_THE_KILN
	setflag FLAG_TEMP_16
	msgbox TheKiln_Text_TreasureScrap, MSGBOX_DEFAULT
	release
	end

TheKiln_Text_TreasureScrap:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Inside the satchel: a torn scrap\n"
	.string "of a hand-drawn map, smudged with\l"
	.string "soot.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It shows the GLASSFIELDS and an\n"
	.string "X: the GLASSFIELDS, 6 paces west\l"
	.string "of the oasis pool.$"

@ <<< treasure

@ >>> hallsign (tools/ashen/gen_strays.py)
TheKiln_EventScript_HallSign_TheKiln_Hall::
	msgbox TheKiln_Text_HallSign_TheKiln_Hall, MSGBOX_SIGN
	end

TheKiln_Text_HallSign_TheKiln_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE BATHHOUSE - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Foundry hands soaking off the\n"
	.string "shift, and anyone with soot to\l"
	.string "lose.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
TheKiln_EventScript_OldManAshfall::
	msgbox TheKiln_Text_OldManAshfall, MSGBOX_NPC
	end

TheKiln_Text_OldManAshfall:
	.string "OLD MAN: The foundry's dark\n"
	.string "tonight. Nobody works the night\l"
	.string "shift on ASHFALL night. Not\l"
	.string "since.$"

@ <<< ashfall
