@ Ashen Requiem: Gardenshade (Verdanturf layout). Badge 3 town: the dead garden district.

Gardenshade_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gardenshade_OnTransitionPhoto
	map_script MAP_SCRIPT_ON_LOAD, Gardenshade_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Gardenshade_OnFrame
	.byte 0

@ postgame: Fern's crew has broken the concrete off the tunnel (8,1); its warp leads to MIREWOOD (gen_postgame_mire.py)
Gardenshade_OnLoad:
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
	goto_if_set FLAG_REQUIEM_BURN, Gardenshade_EventScript_Gardener_Burn  @ requiem
	goto_if_set FLAG_REQUIEM_SEAL, Gardenshade_EventScript_Gardener_Seal  @ requiem
	msgbox Gardenshade_Text_Gardener, MSGBOX_NPC
	end

Gardenshade_EventScript_Twin::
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
	.string "sister in the OLD CINDERHALL\n"
	.string "allotments.$"

Gardenshade_Text_LetterRead:
	.string "ROWAN: Seeds! She sent me seeds.\n"
	.string "Her blue tomatoes. “Plant them by\l"
	.string "the south wall, they like the\n"
	.string "sun.”\p"
	.string "The packet's still sealed. Some\n"
	.string "seeds keep.$"

Gardenshade_Text_LetterAfter:
	.string "ROWAN: FERN says the soil by the\n"
	.string "south wall is clean enough now.\l"
	.string "We'll see what comes up.$"

Gardenshade_Text_LetterPlain:
	.string "OLD ROWAN: The post stopped\n"
	.string "coming the night of 03:12. I\l"
	.string "still check, out of habit.$"

@ <<< last post

@ >>> photos (tools/ashen/gen_strays.py)
Gardenshade_OnTransitionPhoto::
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
	.string "on the flap. Inside, one\n"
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
