@ Ashen Requiem: Gardenshade (Verdanturf layout). Badge 3 town: the dead garden district.

Gardenshade_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_OnTransitionPhoto
	map_script MAP_SCRIPT_ON_LOAD, Gardenshade_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Gardenshade_OnFrame
	.byte 0

@ postgame: Fern's crew has broken the concrete off the tunnel (8,1); its warp leads to MIREWOOD (gen_postgame_mire.py)
Gardenshade_OnLoad:
	call Gardenshade_OnLoadGreenhouse
	goto_if_lt VAR_ASHEN_STORY, 39, Gardenshade_OnLoadEnd
	setmetatile 8, 1, METATILE_General_CaveEntrance_Bottom, FALSE
Gardenshade_OnLoadEnd:
	end

Gardenshade_OnFrame:
	map_script_2 VAR_ASHEN_STORY, 8, Gardenshade_EventScript_ArrivalScene
	.2byte 0

@ ---------------- arrival: Wren catches up (story 8 -> 9) ----------------
@ Wren calls out from off screen, then runs in from the west along the player's half of the street.
Gardenshade_EventScript_ArrivalScene::
	lockall
	msgbox Gardenshade_Text_WrenCallsOut, MSGBOX_DEFAULT
	closemessage
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ge VAR_0x8005, 11, Gardenshade_EventScript_WrenRunsInSouth
	setobjectxyperm LOCALID_GARDENSHADE_WREN, 21, 10
	goto Gardenshade_EventScript_WrenRunsIn

Gardenshade_EventScript_WrenRunsInSouth::
	setobjectxyperm LOCALID_GARDENSHADE_WREN, 21, 12
Gardenshade_EventScript_WrenRunsIn::
	clearflag FLAG_HIDE_GARDEN_WREN
	addobject LOCALID_GARDENSHADE_WREN
	applymovement LOCALID_GARDENSHADE_WREN, Gardenshade_Movement_WrenRunIn
	waitmovement 0
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox Gardenshade_Text_WrenArrives, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ASHEN_STORY, 9
	releaseall
	end

Gardenshade_EventScript_Wren::
	lock
	faceplayer
	goto_if_ge VAR_ASHEN_STORY, 11, Gardenshade_EventScript_WrenKiln
	goto_if_ge VAR_ASHEN_STORY, 10, Gardenshade_EventScript_WrenGoToLab
	msgbox Gardenshade_Text_WrenGym, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_WrenGoToLab::
	msgbox Gardenshade_Text_WrenGoToLab, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_WrenKiln::
	msgbox Gardenshade_Text_WrenKiln, MSGBOX_DEFAULT
	release
	end

@ ---------------- decon crew ----------------
Gardenshade_EventScript_Clark::
	trainerbattle_single TRAINER_GARDENSHADE_CLARK, Gardenshade_Text_ClarkIntro, Gardenshade_Text_ClarkDefeat
	msgbox Gardenshade_Text_ClarkPost, MSGBOX_AUTOCLOSE
	end

Gardenshade_EventScript_Dawson::
	trainerbattle_single TRAINER_GARDENSHADE_DAWSON, Gardenshade_Text_DawsonIntro, Gardenshade_Text_DawsonDefeat
	msgbox Gardenshade_Text_DawsonPost, MSGBOX_AUTOCLOSE
	end

@ ---------------- people ----------------
Gardenshade_EventScript_Gardener::
	special AshenAshfallDay @ ashfall
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_EventScript_GardenerAshfall @ ashfall
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_EventScript_Gardener_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_EventScript_Gardener_Seal  @ requiem
	msgbox Gardenshade_Text_Gardener, MSGBOX_NPC
	end

Gardenshade_EventScript_Twin::
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_EventScript_Twin_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_EventScript_Twin_Seal2  @ requiem2
	msgbox Gardenshade_Text_Twin, MSGBOX_NPC
	end

Gardenshade_EventScript_OldWoman::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, Gardenshade_EventScript_OldWomanAfter
	msgbox Gardenshade_Text_OldWoman, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_OldWomanAfter::
	msgbox Gardenshade_Text_OldWomanAfter, MSGBOX_DEFAULT
	release
	end

@ ---------------- signs ----------------
Gardenshade_EventScript_TownSign::
	msgbox Gardenshade_Text_TownSign, MSGBOX_SIGN
	end

Gardenshade_EventScript_LabSign::
	msgbox Gardenshade_Text_LabSign, MSGBOX_SIGN
	end

Gardenshade_EventScript_GymSign::
	msgbox Gardenshade_Text_GymSign, MSGBOX_SIGN
	end

Gardenshade_EventScript_TunnelSign::
	goto_if_ge VAR_ASHEN_STORY, 39, Gardenshade_EventScript_TunnelSignOpen
	msgbox Gardenshade_Text_TunnelSign, MSGBOX_SIGN
	end

Gardenshade_EventScript_TunnelSignOpen::
	msgbox Gardenshade_Text_TunnelSignOpen, MSGBOX_SIGN
	end

Gardenshade_EventScript_TunnelBlocked::
	goto_if_ge VAR_ASHEN_STORY, 39, Gardenshade_EventScript_TunnelOpen
	msgbox Gardenshade_Text_TunnelBlocked, MSGBOX_SIGN
	end

Gardenshade_EventScript_TunnelOpen::
	msgbox Gardenshade_Text_TunnelOpen, MSGBOX_SIGN
	end

Gardenshade_EventScript_BoardedDoor::
	msgbox Gardenshade_Text_BoardedDoor, MSGBOX_SIGN
	end

Gardenshade_Movement_WrenRunIn:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	face_right
	step_end

@ ---------------- text ----------------
Gardenshade_Text_WrenCallsOut:
	.string "{PLAYER}! Hey, {PLAYER}!\n"
	.string "Over here!$"

Gardenshade_Text_WrenArrives:
	.string "WREN: Phew... Told you I'd catch\n"
	.string "up. I cut through the old\l"
	.string "greenhouses.\p"
	.string "...Look at this place.\p"
	.string "GARDENSHADE used to be all\n"
	.string "flowers. People came from all\l"
	.string "over just to walk around it.\p"
	.string "Now it's HALCYON crews in masks,\n"
	.string "scrubbing dirt.\p"
	.string "The botanist NADIA meant is FERN\n"
	.string "OKONKWO. She runs the GYM too.\p"
	.string "She won't talk to just anyone.\n"
	.string "Beat her, and she'll have to\l"
	.string "listen to us.$"

Gardenshade_Text_WrenGym:
	.string "WREN: FERN's GYM is the big dome\n"
	.string "on the west side.\p"
	.string "I'll keep watch out here. Those\n"
	.string "masks are making me nervous.$"

Gardenshade_Text_WrenGoToLab:
	.string "WREN: She asked to see you at\n"
	.string "her lab? That's the house south\l"
	.string "of here. Go, go!$"

Gardenshade_Text_WrenKiln:
	.string "WREN: Not fire. Radiation.\p"
	.string "If that's true, then the CORE\n"
	.string "didn't just burn. Something\l"
	.string "leaked, and HALCYON hid it.\p"
	.string "And the people at THE KILN are\n"
	.string "the ones getting sick...\p"
	.string "FERN's foundry friend is meeting\n"
	.string "you at RUSTLINE's north gate?\p"
	.string "Then I'm finding my own way in.\n"
	.string "Don't ask how.$"

Gardenshade_Text_ClarkIntro:
	.string "Decontamination zone! Civilians\n"
	.string "keep back!$"

Gardenshade_Text_ClarkDefeat:
	.string "Ugh, I'm sweating in this suit.$"

Gardenshade_Text_ClarkPost:
	.string "Decon from a fire, sure.\p"
	.string "Funny how the suits have dosage\n"
	.string "badges on them, though.$"

Gardenshade_Text_DawsonIntro:
	.string "You've been tracking dirt through\n"
	.string "a sealed area. Hold still.$"

Gardenshade_Text_DawsonDefeat:
	.string "Fine, fine. Just wipe your\n"
	.string "shoes.$"

Gardenshade_Text_DawsonPost:
	.string "We bag the topsoil and truck it\n"
	.string "north to THE KILN.\p"
	.string "They say the furnaces there burn\n"
	.string "anything clean.$"

Gardenshade_Text_Gardener:
	.string "I've turned this soil three\n"
	.string "times. Compost, lime, everything.\p"
	.string "Seeds sprout, then rot from the\n"
	.string "inside before they open.$"

Gardenshade_Text_Twin:
	.string "Mama says the flowers are just\n"
	.string "sleeping.\p"
	.string "They've been sleeping a really\n"
	.string "long time.$"

Gardenshade_Text_OldWoman:
	.string "FERN grew up in that lab. Her\n"
	.string "mother kept the town's seed bank.\p"
	.string "When the flowers died, she stopped\n"
	.string "smiling and started measuring.$"

Gardenshade_Text_OldWomanAfter:
	.string "FERN was out walking last night.\n"
	.string "First time in years.\p"
	.string "Whatever you said to her, thank\n"
	.string "you.$"

Gardenshade_Text_TownSign:
	.string "GARDENSHADE\n"
	.string "“Where the flowers never close.”\p"
	.string "A HALCYON plaque is bolted over\n"
	.string "the bottom half:\p"
	.string "“FLORA LOSSES IN THIS DISTRICT\n"
	.string "WERE CAUSED BY SMOKE AND HEAT\l"
	.string "FROM THE CORE FIRE.\p"
	.string "DECONTAMINATION IN PROGRESS.\n"
	.string "THANK YOU FOR YOUR PATIENCE.”$"

Gardenshade_Text_LabSign:
	.string "OKONKWO BOTANICAL LAB\n"
	.string "Seed bank and soil studies$"

Gardenshade_Text_GymSign:
	.string "GARDENSHADE POKéMON GYM\n"
	.string "LEADER: FERN OKONKWO\l"
	.string "“The root of the matter.”$"

Gardenshade_Text_TunnelSign:
	.string "RUSTWAY TUNNEL\n"
	.string "CLOSED BY ORDER OF HALCYON$"

Gardenshade_Text_TunnelSignOpen:
	.string "RUSTWAY TUNNEL\n"
	.string "CLOSED BY ORDER OF HALCYON\p"
	.string "Someone has chalked over it:\n"
	.string "MIREWOOD - FERN'S CREW$"

Gardenshade_Text_TunnelOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The concrete has been broken up\n"
	.string "with picks. Cold, wet air blows\l"
	.string "out of the tunnel.$"

Gardenshade_Text_TunnelBlocked:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The tunnel has caved in. Fresh\n"
	.string "concrete has been poured over\l"
	.string "the rubble.$"

Gardenshade_Text_BoardedDoor:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is boarded shut. A\n"
	.string "HALCYON notice reads:\l"
	.string "PROPERTY ACQUIRED.$"

@ >>> requiem towns
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns.py)

Gardenshade_EventScript_Gardener_Burn::
	msgbox Gardenshade_Text_GardenerBurn, MSGBOX_NPC
	end

Gardenshade_EventScript_Gardener_Seal::
	msgbox Gardenshade_Text_GardenerSeal, MSGBOX_NPC
	end

Gardenshade_Text_GardenerBurn:
	.string "GARDENER: FERN says the fire took\n"
	.string "the last of the poison with it.\l"
	.string "The ash on my beds is just ash\l"
	.string "now.$"

Gardenshade_Text_GardenerSeal:
	.string "GARDENER: Seedlings from FERN's\n"
	.string "lab. Every house gets a tray.\l"
	.string "Mine came up green!$"

@ <<< requiem towns

@ >>> door lines (tools/ashen/gen_door_lines.py)
Gardenshade_EventScript_DoorLine1::
	msgbox Gardenshade_Text_DoorLine1, MSGBOX_SIGN
	end

Gardenshade_EventScript_DoorLine2::
	msgbox Gardenshade_Text_DoorLine2, MSGBOX_SIGN
	end

Gardenshade_Text_DoorLine1:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The door is boarded shut. A\n"
	.string "HALCYON notice reads: PROPERTY\l"
	.string "ACQUIRED.$"

Gardenshade_Text_DoorLine2:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Boarded shut. Seed packets are\n"
	.string "still pinned to the door:\l"
	.string "sunflowers, beans, squash.\p"
	.string "Nothing grew.$"

@ <<< door lines

@ >>> static (tools/ashen/gen_static.py)
Gardenshade_EventScript_Static::
	msgbox Gardenshade_Text_Static, MSGBOX_NPC
	end

Gardenshade_Text_Static:
	.string "FERN says plants know when the\n"
	.string "soil's poisoned. HALCYON's\l"
	.string "pharmacy knew too.\p"
	.string "Their stock codes still open the\n"
	.string "crates. MINTYFRESH gets you a box\l"
	.string "of Nature MINTS.\p"
	.string "SHINYCHARM gets you the charm\n"
	.string "they kept for the executives.\p"
	.string "The STATIC lifted both. Use them\n"
	.string "before HALCYON notices.$"

@ <<< static

@ >>> last post (tools/ashen/gen_letters.py)
Gardenshade_EventScript_Letter::
	lock
	faceplayer
	goto_if_unset FLAG_ASHEN_LETTERS_STARTED, Gardenshade_EventScript_LetterPlain
	setvar VAR_0x8004, 5
	special AshenLetterTest
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_EventScript_LetterAfter
	msgbox Gardenshade_Text_LetterHand, MSGBOX_DEFAULT
	msgbox Gardenshade_Text_LetterRead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 5
	special AshenLetterMark
	copyvar VAR_0x8009, VAR_RESULT   @ giveitem uses 0x8006 and 0x8007
	giveitem ITEM_MAX_REVIVE
	goto_if_eq VAR_0x8009, 7, EventScript_AshenLettersDone
	release
	end

Gardenshade_EventScript_LetterPlain::
	msgbox Gardenshade_Text_LetterPlain, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_LetterAfter::
	msgbox Gardenshade_Text_LetterAfter, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_LetterHand:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You hand over the letter. To\n"
	.string "ROWAN, GARDENSHADE. From his\l"
	.string "sister in the OLD CINDERHALL\l"
	.string "allotments.$"

Gardenshade_Text_LetterRead:
	.string "ROWAN: Seeds! She sent me seeds.\n"
	.string "Her blue tomatoes. “Plant them by\l"
	.string "the south wall, they like the\l"
	.string "sun.”\p"
	.string "The packet's still sealed. Some\n"
	.string "seeds keep.$"

Gardenshade_Text_LetterAfter:
	.string "ROWAN: FERN says the soil by the\n"
	.string "south wall is clean enough now.\l"
	.string "We'll see what comes up.$"

Gardenshade_Text_LetterPlain:
	.string "OLD ROWAN: The post stopped\n"
	.string "coming the night of the ASHFALL.\l"
	.string "I still check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
Gardenshade_OnTransitionPhoto::
	call Gardenshade_OnTransitionGreenhouse
	call Gardenshade_OnTransitionSiren
	setvar VAR_0x8004, 1
	special AshenPhotoTest
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_OnTransitionPhotoEnd
	setflag FLAG_TEMP_1F
Gardenshade_OnTransitionPhotoEnd::
	return

Gardenshade_EventScript_Photo::
	lock
	msgbox Gardenshade_Text_PhotoOpen, MSGBOX_DEFAULT
	playse SE_DEX_PAGE
	msgbox Gardenshade_Text_PhotoShows, MSGBOX_DEFAULT
	setvar VAR_0x8004, 1
	special AshenPhotoSet
	setflag FLAG_TEMP_1F
	removeobject LOCALID_PHOTO_GARDENSHADE
	msgbox Gardenshade_Text_PhotoTaken, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_PhotoOpen:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A courier's satchel, split at the\n"
	.string "seams. LANTERN PRESS is stamped\l"
	.string "on the flap. Inside, one\l"
	.string "photograph, sealed in a sleeve.$"

Gardenshade_Text_PhotoShows:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The fields behind the gym in full\n"
	.string "bloom, a striped tent, children\l"
	.string "with flower crowns.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}On the back, in pencil: “THE\n"
	.string "BLOOM FAIR, GARDENSHADE. INES,\l"
	.string "for the PRESS.”$"

Gardenshade_Text_PhotoTaken:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You put the print away carefully.$"

@ <<< photos

@ >>> toys (tools/ashen/gen_strays.py)
Gardenshade_EventScript_Harte::
	lock
	faceplayer
	setvar VAR_0x8004, 14
	special AshenToyTest
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_EventScript_HarteDone
Gardenshade_EventScript_HarteLoop::
	special AshenToyNextReward
	goto_if_eq VAR_RESULT, 6, Gardenshade_EventScript_HarteCount
	copyvar VAR_0x8009, VAR_0x8005   @ giveitem uses 0x8006 and 0x8007
	goto_if_eq VAR_RESULT, 0, Gardenshade_EventScript_HarteThank0
	goto_if_eq VAR_RESULT, 1, Gardenshade_EventScript_HarteThank1
	goto_if_eq VAR_RESULT, 2, Gardenshade_EventScript_HarteThank2
	goto_if_eq VAR_RESULT, 3, Gardenshade_EventScript_HarteThank3
	goto_if_eq VAR_RESULT, 4, Gardenshade_EventScript_HarteThank4
	goto_if_eq VAR_RESULT, 5, Gardenshade_EventScript_HarteThank5
	end

Gardenshade_EventScript_HarteThank0::
	msgbox Gardenshade_Text_HarteThank0, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HarteThank1::
	msgbox Gardenshade_Text_HarteThank1, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HarteThank2::
	msgbox Gardenshade_Text_HarteThank2, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HarteThank3::
	msgbox Gardenshade_Text_HarteThank3, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HarteThank4::
	msgbox Gardenshade_Text_HarteThank4, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HarteThank5::
	msgbox Gardenshade_Text_HarteThank5, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_HartePay

Gardenshade_EventScript_HartePay::
	goto_if_eq VAR_0x8009, 1, Gardenshade_EventScript_HartePay1
	goto_if_eq VAR_0x8009, 2, Gardenshade_EventScript_HartePay2
	goto_if_eq VAR_0x8009, 3, Gardenshade_EventScript_HartePay3
	goto_if_eq VAR_0x8009, 4, Gardenshade_EventScript_HartePay4
	goto_if_eq VAR_0x8009, 5, Gardenshade_EventScript_HartePay5
	goto_if_eq VAR_0x8009, 6, Gardenshade_EventScript_HartePay6
	end

Gardenshade_EventScript_HartePay1::
	giveitem ITEM_SOOTHE_BELL
	goto Gardenshade_EventScript_HarteLoop

Gardenshade_EventScript_HartePay2::
	giveitem ITEM_PP_UP, 2
	goto Gardenshade_EventScript_HarteLoop

Gardenshade_EventScript_HartePay3::
	giveitem ITEM_RARE_CANDY, 3
	goto Gardenshade_EventScript_HarteLoop

Gardenshade_EventScript_HartePay4::
	giveitem ITEM_ABILITY_CAPSULE
	goto Gardenshade_EventScript_HarteLoop

Gardenshade_EventScript_HartePay5::
	giveitem ITEM_NUGGET, 2
	goto Gardenshade_EventScript_HarteLoop

Gardenshade_EventScript_HartePay6::
	giveitem ITEM_BOTTLE_CAP
	goto Gardenshade_EventScript_HarteFinal

Gardenshade_EventScript_HarteFinal::
	msgbox Gardenshade_Text_HarteFinal, MSGBOX_DEFAULT
	givemon SPECIES_TOGEPI, 25
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, Gardenshade_EventScript_HarteNoRoom
	setvar VAR_0x8004, 14
	special AshenToySet
	playfanfare MUS_OBTAIN_ITEM
	message Gardenshade_Text_HarteGotTogepi
	waitmessage
	waitfanfare
	msgbox Gardenshade_Text_HarteBye, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteNoRoom::
	msgbox Gardenshade_Text_HarteNoRoom, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteCount::
	goto_if_eq VAR_0x8005, 6, Gardenshade_EventScript_HarteFinal
	special AshenToyFound
	goto_if_eq VAR_RESULT, 0, Gardenshade_EventScript_HarteIntro
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Gardenshade_Text_HarteCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 0, Gardenshade_EventScript_HarteHint0
	goto_if_eq VAR_0x8005, 1, Gardenshade_EventScript_HarteHint1
	goto_if_eq VAR_0x8005, 2, Gardenshade_EventScript_HarteHint2
	goto_if_eq VAR_0x8005, 3, Gardenshade_EventScript_HarteHint3
	goto_if_eq VAR_0x8005, 4, Gardenshade_EventScript_HarteHint4
	goto_if_eq VAR_0x8005, 5, Gardenshade_EventScript_HarteHint5
	release
	end

Gardenshade_EventScript_HarteIntro::
	msgbox Gardenshade_Text_HarteIntro, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint0::
	msgbox Gardenshade_Text_HarteHint0, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint1::
	msgbox Gardenshade_Text_HarteHint1, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint2::
	msgbox Gardenshade_Text_HarteHint2, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint3::
	msgbox Gardenshade_Text_HarteHint3, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint4::
	msgbox Gardenshade_Text_HarteHint4, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteHint5::
	msgbox Gardenshade_Text_HarteHint5, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_HarteDone::
	msgbox Gardenshade_Text_HarteDone, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_HarteIntro:
	.string "HARTE: I taught the infant class\n"
	.string "at the school. Twenty-two little\l"
	.string "ones.\p"
	.string "We sheltered there that night.\n"
	.string "Everyone got out before the\l"
	.string "playroom roof came down.\l"
	.string "Everyone.\p"
	.string "But HALCYON's trucks cleared the\n"
	.string "rubble and tipped it along the\l"
	.string "roads, and our toy box went with\l"
	.string "it.\p"
	.string "Every child had a doll with a\n"
	.string "name tag. They're grown now,\l"
	.string "scattered all over. Some still\l"
	.string "ask.\p"
	.string "If you see one of our dolls out\n"
	.string "there, would you bring it to me?\l"
	.string "I'll send it home.$"

Gardenshade_Text_HarteThank0:
	.string "HARTE: ROSA's PIKACHU! She's an\n"
	.string "engineer's apprentice in RUSTLINE\l"
	.string "now. She'll pretend she doesn't\l"
	.string "want it.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteThank1:
	.string "HARTE: BENJI's SKITTY. He cried\n"
	.string "for a week. He drives a water\l"
	.string "truck now, out the north road.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteThank2:
	.string "HARTE: AMARA's SWABLU. She sewed\n"
	.string "that heart on herself, aged five.\l"
	.string "Crooked as anything.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteThank3:
	.string "HARTE: TEO's MARILL. Still\n"
	.string "squeaks! He's at sea with the\l"
	.string "BRINEWORKS boats.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteThank4:
	.string "HARTE: ODIN's DUSKULL. Nobody\n"
	.string "else would hold it. He's studying\l"
	.string "at the cathedral. Of course he\l"
	.string "is.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteThank5:
	.string "HARTE: LILY's TORCHIC... at a\n"
	.string "grave? Oh. That's where her\l"
	.string "grandfather is. She must have\l"
	.string "left it with him.\p"
	.string "HARTE: Here. The school fund\n"
	.string "would want you to have something.$"

Gardenshade_Text_HarteCount:
	.string "HARTE: {STR_VAR_1} of our six\n"
	.string "dolls are home.$"

Gardenshade_Text_HarteHint0:
	.string "HARTE: The trucks went in\n"
	.string "RUSTLINE too. There might be one\l"
	.string "of ours there.$"

Gardenshade_Text_HarteHint1:
	.string "HARTE: The trucks went out in the\n"
	.string "GLASSFIELDS too. There might be\l"
	.string "one of ours there.$"

Gardenshade_Text_HarteHint2:
	.string "HARTE: The trucks went in\n"
	.string "LANTERNROW too. There might be\l"
	.string "one of ours there.$"

Gardenshade_Text_HarteHint3:
	.string "HARTE: The trucks went along\n"
	.string "FLOODGATE ROAD too. There might\l"
	.string "be one of ours there.$"

Gardenshade_Text_HarteHint4:
	.string "HARTE: The trucks went in HOLLOW\n"
	.string "WOOD too. There might be one of\l"
	.string "ours there.$"

Gardenshade_Text_HarteHint5:
	.string "HARTE: The trucks went in the OLD\n"
	.string "QUARTER too. There might be one\l"
	.string "of ours there.$"

Gardenshade_Text_HarteFinal:
	.string "HARTE: All six. The toy box is\n"
	.string "empty again, in the good way.\p"
	.string "Our class pet hatched the week\n"
	.string "before the ASHFALL. It never knew\l"
	.string "the school, only my flat.\p"
	.string "It should see the world. Take our\n"
	.string "TOGEPI. Tell it about the\l"
	.string "children sometimes.$"

Gardenshade_Text_HarteGotTogepi:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}MISS HARTE's TOGEPI joined you!$"

Gardenshade_Text_HarteBye:
	.string "HARTE: Every one of them got out.\n"
	.string "I like to say it out loud now and\l"
	.string "then.$"

Gardenshade_Text_HarteNoRoom:
	.string "HARTE: You've no room for our\n"
	.string "TOGEPI. Make some, and come back.$"

Gardenshade_Text_HarteDone:
	.string "HARTE: ROSA wrote to me. She\n"
	.string "sleeps with that PIKACHU on the\l"
	.string "shelf above her bed. Twenty-two\l"
	.string "years old.$"

@ <<< toys

@ >>> townsfolk2 (tools/ashen/gen_strays.py)
Gardenshade_EventScript_Tf2Beekeeper::
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_EventScript_Tf2BeekeeperBurn
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_EventScript_Tf2BeekeeperSeal
	msgbox Gardenshade_Text_Tf2Beekeeper, MSGBOX_NPC
	end

Gardenshade_EventScript_Tf2BeekeeperBurn::
	msgbox Gardenshade_Text_Tf2BeekeeperBurn, MSGBOX_NPC
	end

Gardenshade_EventScript_Tf2BeekeeperSeal::
	msgbox Gardenshade_Text_Tf2BeekeeperSeal, MSGBOX_NPC
	end

Gardenshade_Text_Tf2Beekeeper:
	.string "BEEKEEPER: My COMBEE hives died\n"
	.string "the first summer.\p"
	.string "I keep the boxes painted anyway.\n"
	.string "If anything ever comes back, it\l"
	.string "should have somewhere to live.$"

Gardenshade_Text_Tf2BeekeeperBurn:
	.string "BEEKEEPER: Still no bees. The\n"
	.string "boxes are grey with ash now. I\l"
	.string "paint them again every Sunday.$"

Gardenshade_Text_Tf2BeekeeperSeal:
	.string "BEEKEEPER: A COMBEE moved into\n"
	.string "box three! Just one. I've named\l"
	.string "her HOPE, which is embarrassing.$"

Gardenshade_EventScript_Tf2Grandma::
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_EventScript_Tf2GrandmaBurn
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_EventScript_Tf2GrandmaSeal
	msgbox Gardenshade_Text_Tf2Grandma, MSGBOX_NPC
	end

Gardenshade_EventScript_Tf2GrandmaBurn::
	msgbox Gardenshade_Text_Tf2GrandmaBurn, MSGBOX_NPC
	end

Gardenshade_EventScript_Tf2GrandmaSeal::
	msgbox Gardenshade_Text_Tf2GrandmaSeal, MSGBOX_NPC
	end

Gardenshade_Text_Tf2Grandma:
	.string "GRANDMA: My grandson sends me\n"
	.string "pictures from the SPIRE. Green\l"
	.string "lawns, blue water.\p"
	.string "I tell him the garden's doing\n"
	.string "lovely. He doesn't need to know.$"

Gardenshade_Text_Tf2GrandmaBurn:
	.string "GRANDMA: He wrote that the\n"
	.string "SPIRE's emptying out. He wants to\l"
	.string "come home. I told him the\l"
	.string "garden's lovely.$"

Gardenshade_Text_Tf2GrandmaSeal:
	.string "GRANDMA: He's coming home next\n"
	.string "month. I planted his old bed with\l"
	.string "FERN's seedlings. It really is\l"
	.string "lovely now.$"

@ <<< townsfolk2

@ >>> barter (tools/ashen/gen_strays.py)
Gardenshade_EventScript_BarterMaren::
	lock
	faceplayer
	goto_if_gt VAR_ASHEN_BARTER, 6, Gardenshade_EventScript_BarterMarenDone
	goto_if_lt VAR_ASHEN_BARTER, 6, Gardenshade_EventScript_BarterMarenWaiting
	checkitem ITEM_MIRACLE_SEED
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_BarterMarenWant
	msgbox Gardenshade_Text_BarterMarenPitch, MSGBOX_DEFAULT
	removeitem ITEM_MIRACLE_SEED
	giveitem ITEM_ABILITY_PATCH
	giveitem ITEM_BIG_NUGGET
	setvar VAR_ASHEN_BARTER, 7
	msgbox Gardenshade_Text_BarterMarenThanks, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_BarterMarenDone::
	msgbox Gardenshade_Text_BarterMarenDone, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_BarterMarenWaiting::
	msgbox Gardenshade_Text_BarterMarenWaiting, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_BarterMarenWant::
	msgbox Gardenshade_Text_BarterMarenWant, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_BarterMarenPitch:
	.string "MAREN: Nothing I plant comes up.\n"
	.string "FERN says the soil is getting\l"
	.string "better. I say show me.\p"
	.string "Is that... a MIRACLE SEED? Where\n"
	.string "did you... No. Don't tell me.\l"
	.string "Give it here before I cry on it.$"

Gardenshade_Text_BarterMarenThanks:
	.string "MAREN: I'll plant it in my\n"
	.string "mother's bed. Come back and look\l"
	.string "at it some day.$"

Gardenshade_Text_BarterMarenDone:
	.string "MAREN: Look. LOOK. Green. One\n"
	.string "green thing in GARDENSHADE, and\l"
	.string "it's mine. Well. It's ours.$"

Gardenshade_Text_BarterMarenWaiting:
	.string "MAREN: Trade? I don't need much.\n"
	.string "But what I need, nobody in\l"
	.string "GARDENSHADE has had since the\l"
	.string "ASHFALL.$"

Gardenshade_Text_BarterMarenWant:
	.string "MAREN: What I need is a MIRACLE\n"
	.string "SEED. Bring me one and I'll make\l"
	.string "it worth your while.$"

@ <<< barter

@ >>> green (tools/ashen/gen_strays.py)
Gardenshade_EventScript_GreenAlba::
	lock
	faceplayer
	goto_if_lt VAR_ASHEN_STORY, 11, Gardenshade_EventScript_GreenAlbaEarly
	special AshenGreenState
	goto_if_eq VAR_RESULT, 2, Gardenshade_EventScript_GreenAlbaDone
	goto_if_eq VAR_RESULT, 0, Gardenshade_EventScript_GreenAlbaIntro
	special AshenGreenSurvey
	goto_if_eq VAR_RESULT, 6, Gardenshade_EventScript_GreenAlbaPay
	buffernumberstring STR_VAR_1, VAR_RESULT
	goto_if_eq VAR_0x8005, 0, Gardenshade_EventScript_GreenAlbaNothingNew
	playse SE_RG_CARD_FLIP
	msgbox Gardenshade_Text_GreenAlbaLogged, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_GreenAlbaHint

Gardenshade_EventScript_GreenAlbaNothingNew::
	msgbox Gardenshade_Text_GreenAlbaCount, MSGBOX_DEFAULT
Gardenshade_EventScript_GreenAlbaHint::
	checkitem ITEM_SITRUS_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_GreenAlbaMoreSeeds
Gardenshade_EventScript_GreenAlbaHintPlace::
	goto_if_eq VAR_0x8006, 0, Gardenshade_EventScript_GreenAlbaHint0
	goto_if_eq VAR_0x8006, 1, Gardenshade_EventScript_GreenAlbaHint1
	goto_if_eq VAR_0x8006, 2, Gardenshade_EventScript_GreenAlbaHint2
	goto_if_eq VAR_0x8006, 3, Gardenshade_EventScript_GreenAlbaHint3
	goto_if_eq VAR_0x8006, 4, Gardenshade_EventScript_GreenAlbaHint4
	goto_if_eq VAR_0x8006, 5, Gardenshade_EventScript_GreenAlbaHint5
	release
	end

Gardenshade_EventScript_GreenAlbaHint0::
	msgbox Gardenshade_Text_GreenAlbaHint0, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaHint1::
	msgbox Gardenshade_Text_GreenAlbaHint1, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaHint2::
	msgbox Gardenshade_Text_GreenAlbaHint2, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaHint3::
	msgbox Gardenshade_Text_GreenAlbaHint3, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaHint4::
	msgbox Gardenshade_Text_GreenAlbaHint4, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaHint5::
	msgbox Gardenshade_Text_GreenAlbaHint5, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaMoreSeeds::
	msgbox Gardenshade_Text_GreenAlbaMoreSeeds, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 3
	goto Gardenshade_EventScript_GreenAlbaHintPlace

Gardenshade_EventScript_GreenAlbaEarly::
	msgbox Gardenshade_Text_GreenAlbaEarly, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaIntro::
	msgbox Gardenshade_Text_GreenAlbaIntro, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 6
	setvar VAR_0x8004, 1
	special AshenGreenSet
	msgbox Gardenshade_Text_GreenAlbaPlaces, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaPay::
	msgbox Gardenshade_Text_GreenAlbaPay, MSGBOX_DEFAULT
	giveitem ITEM_MIRACLE_SEED
	giveitem ITEM_BIG_ROOT
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_0x8004, 2
	special AshenGreenSet
	msgbox Gardenshade_Text_GreenAlbaPaid, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_GreenAlbaDone::
	msgbox Gardenshade_Text_GreenAlbaDone, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_GreenAlbaEarly:
	.string "ALBA: I keep the seed bank for\n"
	.string "the lab. Nothing to plant in yet.\l"
	.string "The soil isn't ready, or we\l"
	.string "aren't.$"

Gardenshade_Text_GreenAlbaIntro:
	.string "ALBA: You brought FERN the soil\n"
	.string "report. So you know: it was never\l"
	.string "the fire that killed the ground.\l"
	.string "It was what came after.\p"
	.string "I kept OKONKWO's seed bank\n"
	.string "through all of it. SITRUS. Hardy,\l"
	.string "and nothing out there grows it\l"
	.string "now.\p"
	.string "Plant one in the soil beds of six\n"
	.string "places for me. When you visit,\l"
	.string "I'll log every place where a\l"
	.string "SITRUS is growing. If you pick it\l"
	.string "later, it still counts.$"

Gardenshade_Text_GreenAlbaPlaces:
	.string "ALBA: WITHERED WALK, the berry\n"
	.string "planter by the dead grove; the\l"
	.string "GLASSFIELDS, the soil by the rest\l"
	.string "stop; FLOODGATE ROAD, the two\l"
	.string "berry rows by the levee; HOLLOW\l"
	.string "ROAD, the village beds or the\l"
	.string "dead lake shore; PYLON WALK, the\l"
	.string "soil by the pond; SPIRE ROAD, the\l"
	.string "pilgrims' pond or the sealed\l"
	.string "tomb.\p"
	.string "Talk to soft soil to plant a\n"
	.string "berry from your BAG.$"

Gardenshade_Text_GreenAlbaLogged:
	.string "ALBA: You've been planting! I've\n"
	.string "logged it. {STR_VAR_1} of 6\l"
	.string "places are green again.$"

Gardenshade_Text_GreenAlbaCount:
	.string "ALBA: {STR_VAR_1} of 6 places\n"
	.string "logged so far. Nothing new is\l"
	.string "growing since you were last here.$"

Gardenshade_Text_GreenAlbaHint0:
	.string "ALBA: Next, try WITHERED WALK:\n"
	.string "the berry planter by the dead\l"
	.string "grove.$"

Gardenshade_Text_GreenAlbaHint1:
	.string "ALBA: Next, try the GLASSFIELDS:\n"
	.string "the soil by the rest stop.$"

Gardenshade_Text_GreenAlbaHint2:
	.string "ALBA: Next, try FLOODGATE ROAD:\n"
	.string "the two berry rows by the levee.$"

Gardenshade_Text_GreenAlbaHint3:
	.string "ALBA: Next, try HOLLOW ROAD: the\n"
	.string "village beds or the dead lake\l"
	.string "shore.$"

Gardenshade_Text_GreenAlbaHint4:
	.string "ALBA: Next, try PYLON WALK: the\n"
	.string "soil by the pond.$"

Gardenshade_Text_GreenAlbaHint5:
	.string "ALBA: Next, try SPIRE ROAD: the\n"
	.string "pilgrims' pond or the sealed\l"
	.string "tomb.$"

Gardenshade_Text_GreenAlbaMoreSeeds:
	.string "ALBA: Out of seeds? Here, the\n"
	.string "bank can spare a few more.$"

Gardenshade_Text_GreenAlbaPay:
	.string "ALBA: All six. Six places with\n"
	.string "something green that wasn't\l"
	.string "planted by HALCYON.\p"
	.string "I'll plant the last of the bank\n"
	.string "here in GARDENSHADE. Take these.\l"
	.string "They grow things.$"

Gardenshade_Text_GreenAlbaPaid:
	.string "ALBA: When it rains, go and look\n"
	.string "at them. It's the best thing in\l"
	.string "CINDERHALL.$"

Gardenshade_Text_GreenAlbaDone:
	.string "ALBA: The SITRUS out on the roads\n"
	.string "are spreading. Birds carry the\l"
	.string "seeds now. That's how it starts.$"

@ <<< green

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

Gardenshade_EventScript_Twin_Burn2::
	msgbox Gardenshade_Text_TwinBurn2, MSGBOX_NPC
	end

Gardenshade_EventScript_Twin_Seal2::
	msgbox Gardenshade_Text_TwinSeal2, MSGBOX_NPC
	end

Gardenshade_Text_TwinBurn2:
	.string "Mama says the flowers woke up and\n"
	.string "went north with the Covenant.\p"
	.string "I don't think that's how flowers\n"
	.string "work.$"

Gardenshade_Text_TwinSeal2:
	.string "The flowers woke up! Mama cried.\n"
	.string "Then I cried. Then we picked\l"
	.string "some.$"

@ <<< requiem towns 2

@ >>> sirens (tools/ashen/gen_strays.py)
Gardenshade_OnTransitionSiren::
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN
	setvar VAR_0x8004, 1
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_OnTransitionSirenEnd
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
Gardenshade_OnTransitionSirenEnd::
	return

Gardenshade_EventScript_Siren::
	lock
	setvar VAR_0x8004, 1
	special AshenSirenTest
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_EventScript_SirenOn
	msgbox Gardenshade_Text_SirenDead, MSGBOX_DEFAULT
	setvar VAR_0x8004, 15
	special AshenSirenTest
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_SirenNoCable
	msgbox Gardenshade_Text_SirenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_EventScript_SirenEnd
	setvar VAR_0x8004, 1
	special AshenSirenSet
	setvar VAR_OBJ_GFX_ID_C, OBJ_EVENT_GFX_ASHEN_SIREN_ON
	removeobject LOCALID_SIREN_GARDENSHADE
	addobject LOCALID_SIREN_GARDENSHADE
	playse SE_PIN
	waitse
	msgbox Gardenshade_Text_SirenSpliced, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_SirenNoCable::
	msgbox Gardenshade_Text_SirenNoCable, MSGBOX_DEFAULT
Gardenshade_EventScript_SirenEnd::
	release
	end

Gardenshade_EventScript_SirenOn::
	msgbox Gardenshade_Text_SirenOn, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_SirenDead:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON civil-defence siren on\n"
	.string "a rusted pole. Its junction box\l"
	.string "hangs open. Someone cut the\l"
	.string "cables, neatly, with bolt\l"
	.string "cutters.$"

Gardenshade_Text_SirenNoCable:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You'd need cable to fix it.$"

Gardenshade_Text_SirenAsk:
	.string "Splice TAMSIN's cable into the\n"
	.string "junction box?$"

Gardenshade_Text_SirenSpliced:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You twist the new cable onto the\n"
	.string "old terminals and shut the box.\l"
	.string "Up on the horn, the red beacon\l"
	.string "starts to blink.$"

Gardenshade_Text_SirenOn:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The siren's beacon blinks red\n"
	.string "over the garden gate. It's\l"
	.string "waiting.$"

@ <<< sirens

@ >>> hallsign (tools/ashen/gen_strays.py)
Gardenshade_EventScript_HallSign_Gardenshade_Hall::
	msgbox Gardenshade_Text_HallSign_Gardenshade_Hall, MSGBOX_SIGN
	end

Gardenshade_Text_HallSign_Gardenshade_Hall:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}GROWERS' HALL - DOOR OPEN.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Seed swaps, the toy teacher and\n"
	.string "the grove's growers.$"

@ <<< hallsign

@ >>> ashfall (tools/ashen/gen_strays.py)
Gardenshade_EventScript_GardenerAshfall::
	msgbox Gardenshade_Text_GardenerAshfall, MSGBOX_NPC
	end

Gardenshade_Text_GardenerAshfall:
	.string "GARDENER: We plant something\n"
	.string "every year today. Something has\l"
	.string "to come up out of all that ash.$"

@ <<< ashfall

@ >>> greenhouse (tools/ashen/gen_strays.py)
Gardenshade_OnLoadGreenhouse::
	call Gardenshade_GreenhouseTest
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_OnLoadGreenhouseEnd
	setmetatile 3, 5, 0x14b, TRUE
	setmetatile 4, 5, 0x14c, TRUE
	setmetatile 5, 5, 0x14c, TRUE
	setmetatile 6, 5, 0x14c, TRUE
	setmetatile 7, 5, 0x14d, TRUE
	setmetatile 3, 7, 0x14b, TRUE
	setmetatile 4, 7, 0x14c, TRUE
	setmetatile 5, 7, 0x14c, TRUE
	setmetatile 6, 7, 0x14c, TRUE
	setmetatile 7, 7, 0x14d, TRUE
Gardenshade_OnLoadGreenhouseEnd::
	return

Gardenshade_OnTransitionGreenhouse::
	setflag FLAG_TEMP_1B
	call Gardenshade_GreenhouseTest
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_OnTransitionGreenhouseEnd
	clearflag FLAG_TEMP_1B
Gardenshade_OnTransitionGreenhouseEnd::
	return

@ VAR_RESULT = TRUE once the beds are turned over (bit 0 of VAR_ASHEN_GREENHOUSE; the var is only ever 0 or odd)
Gardenshade_GreenhouseTest::
	setvar VAR_RESULT, FALSE
	goto_if_eq VAR_ASHEN_GREENHOUSE, 0, Gardenshade_GreenhouseTestEnd
	setvar VAR_RESULT, TRUE
Gardenshade_GreenhouseTestEnd::
	return

Gardenshade_EventScript_Willa::
	lock
	faceplayer
	call Gardenshade_GreenhouseTest
	goto_if_eq VAR_RESULT, TRUE, Gardenshade_EventScript_WillaSeed
	goto_if_ge VAR_ASHEN_STORY, 11, Gardenshade_EventScript_WillaAsk
	msgbox Gardenshade_Text_WillaBefore, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_WillaAsk::
	msgbox Gardenshade_Text_WillaAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Gardenshade_EventScript_WillaLater
	msgbox Gardenshade_Text_WillaWork, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setvar VAR_ASHEN_GREENHOUSE, 1
	setmetatile 3, 5, 0x14b, TRUE
	setmetatile 4, 5, 0x14c, TRUE
	setmetatile 5, 5, 0x14c, TRUE
	setmetatile 6, 5, 0x14c, TRUE
	setmetatile 7, 5, 0x14d, TRUE
	setmetatile 3, 7, 0x14b, TRUE
	setmetatile 4, 7, 0x14c, TRUE
	setmetatile 5, 7, 0x14c, TRUE
	setmetatile 6, 7, 0x14c, TRUE
	setmetatile 7, 7, 0x14d, TRUE
	special DrawWholeMapView
	clearflag FLAG_TEMP_1B
	addobject LOCALID_GREENHOUSE_TREE_1
	addobject LOCALID_GREENHOUSE_TREE_2
	addobject LOCALID_GREENHOUSE_TREE_3
	addobject LOCALID_GREENHOUSE_TREE_4
	addobject LOCALID_GREENHOUSE_TREE_5
	addobject LOCALID_GREENHOUSE_TREE_6
	playse SE_M_DIG
	waitse
	fadescreen FADE_FROM_BLACK
	msgbox Gardenshade_Text_WillaDone, MSGBOX_DEFAULT
	goto Gardenshade_EventScript_WillaSeed
	end

Gardenshade_EventScript_WillaLater::
	msgbox Gardenshade_Text_WillaLater, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_WillaSeed::
	goto_if_set FLAG_DAILY_ASHEN_GREENHOUSE, Gardenshade_EventScript_WillaTomorrow
	msgbox Gardenshade_Text_WillaSeedIntro, MSGBOX_DEFAULT
	special AshenGreenhouseSeed
	goto_if_eq VAR_RESULT, 0, Gardenshade_EventScript_WillaSeed0
	goto_if_eq VAR_RESULT, 1, Gardenshade_EventScript_WillaSeed1
	goto_if_eq VAR_RESULT, 2, Gardenshade_EventScript_WillaSeed2
	goto_if_eq VAR_RESULT, 3, Gardenshade_EventScript_WillaSeed3
	goto_if_eq VAR_RESULT, 4, Gardenshade_EventScript_WillaSeed4
	goto_if_eq VAR_RESULT, 5, Gardenshade_EventScript_WillaSeed5
	goto_if_eq VAR_RESULT, 6, Gardenshade_EventScript_WillaSeed6
	goto_if_eq VAR_RESULT, 7, Gardenshade_EventScript_WillaSeed7
	goto Gardenshade_EventScript_WillaSeed0

Gardenshade_EventScript_WillaSeed0::
	giveitem ITEM_LUM_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed1::
	giveitem ITEM_SITRUS_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed2::
	giveitem ITEM_LIECHI_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed3::
	giveitem ITEM_GANLON_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed4::
	giveitem ITEM_SALAC_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed5::
	giveitem ITEM_PETAYA_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed6::
	giveitem ITEM_APICOT_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaSeed7::
	giveitem ITEM_STARF_BERRY
	goto_if_eq VAR_RESULT, FALSE, Gardenshade_EventScript_WillaFull
	goto Gardenshade_EventScript_WillaGot

Gardenshade_EventScript_WillaGot::
	setflag FLAG_DAILY_ASHEN_GREENHOUSE
	addvar VAR_ASHEN_GREENHOUSE, 256
	msgbox Gardenshade_Text_WillaPlant, MSGBOX_DEFAULT
	release
	end

Gardenshade_EventScript_WillaFull::
	release
	end

Gardenshade_EventScript_WillaTomorrow::
	msgbox Gardenshade_Text_WillaTomorrow, MSGBOX_DEFAULT
	release
	end

Gardenshade_Text_WillaBefore:
	.string "WILLA: This was the CINDERHALL\n"
	.string "GREENHOUSE. Sixty years of\l"
	.string "seedlings, and the glass came\l"
	.string "down in one night.\p"
	.string "Nobody will let me plant until we\n"
	.string "know what's in the soil. FERN's\l"
	.string "testing it now.$"

Gardenshade_Text_WillaAsk:
	.string "WILLA: FERN's report is out! The\n"
	.string "poison's in the dust, not the\l"
	.string "soil underneath.\p"
	.string "If we turn the beds over, they'll\n"
	.string "grow again. Will you lend me your\l"
	.string "back for an hour?$"

Gardenshade_Text_WillaWork:
	.string "WILLA: Grab a spade! Top layer\n"
	.string "off, into the sacks, good earth\l"
	.string "up.$"

Gardenshade_Text_WillaDone:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The two beds are dark, wet soil\n"
	.string "again.\p"
	.string "WILLA: Look at that. Plant\n"
	.string "anything you like here. I'll keep\l"
	.string "the weeds off.$"

Gardenshade_Text_WillaLater:
	.string "WILLA: When you've the time,\n"
	.string "then.$"

Gardenshade_Text_WillaSeedIntro:
	.string "WILLA: I saved seeds from the old\n"
	.string "greenhouse. One a day, and\l"
	.string "they're the rare ones.$"

Gardenshade_Text_WillaPlant:
	.string "WILLA: Plant it in my beds and\n"
	.string "it'll come up strong.\p"
	.string "Put two kinds side by side, and\n"
	.string "now and then the plants cross. A\l"
	.string "LUM next to a SITRUS, say. You\l"
	.string "never know what comes up.$"

Gardenshade_Text_WillaTomorrow:
	.string "WILLA: That's today's seed gone.\n"
	.string "The beds are yours, though. Water\l"
	.string "them!$"

@ <<< greenhouse
