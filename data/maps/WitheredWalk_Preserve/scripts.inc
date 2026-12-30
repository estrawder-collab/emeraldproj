@ Ashen Requiem: THE BREEDERS' PRESERVE gate, in the Withered Walk farmhouse (tools/ashen/gen_preserve.py).
WitheredWalk_Preserve_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, WitheredWalk_Preserve_OnFrame
	.byte 0

WitheredWalk_Preserve_OnFrame:
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_STEPS, WitheredWalk_Preserve_EventScript_TimeUp
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_BALLS, WitheredWalk_Preserve_EventScript_OutOfBalls
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_NO_BALLS_MID_BATTLE, WitheredWalk_Preserve_EventScript_OutOfBalls
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_RETIRING, WitheredWalk_Preserve_EventScript_Back
	map_script_2 VAR_SAFARI_WARP_STATE, SAFARI_WARP_WHITEOUT, WitheredWalk_Preserve_EventScript_Fainted
	.2byte 0

WitheredWalk_Preserve_EventScript_TimeUp::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_TimeUp, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_OutOfBalls::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_OutOfBalls, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Back::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	msgbox WitheredWalk_Preserve_Text_Back, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Fainted::
	lockall
	setvar VAR_SAFARI_WARP_STATE, 0
	special HealPlayerParty
	msgbox WitheredWalk_Preserve_Text_Fainted, MSGBOX_DEFAULT
	releaseall
	end

WitheredWalk_Preserve_EventScript_Warden::
	lock
	faceplayer
	showmoneybox 0, 0
	msgbox WitheredWalk_Preserve_Text_WardenAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, WitheredWalk_Preserve_EventScript_WardenNo
	getpartysize
	goto_if_ne VAR_RESULT, PARTY_SIZE, WitheredWalk_Preserve_EventScript_WardenRoom
	specialvar VAR_RESULT, ScriptCheckFreePokemonStorageSpace
	goto_if_eq VAR_RESULT, 1, WitheredWalk_Preserve_EventScript_WardenRoom
	msgbox WitheredWalk_Preserve_Text_WardenFull, MSGBOX_DEFAULT
	goto WitheredWalk_Preserve_EventScript_WardenEnd

WitheredWalk_Preserve_EventScript_WardenRoom::
	checkmoney 2000
	goto_if_eq VAR_RESULT, FALSE, WitheredWalk_Preserve_EventScript_WardenPoor
	playse SE_SHOP
	removemoney 2000
	updatemoneybox
	msgbox WitheredWalk_Preserve_Text_WardenBalls, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message WitheredWalk_Preserve_Text_GotBalls
	waitfanfare
	msgbox WitheredWalk_Preserve_Text_WardenGo, MSGBOX_DEFAULT
	closemessage
	hidemoneybox
	safari_enter SAFARI_EVENT_ASHEN
	warp MAP_SAFARI_PRESERVE_MEADOW, 19, 25
	waitstate
	end

WitheredWalk_Preserve_EventScript_WardenPoor::
	msgbox WitheredWalk_Preserve_Text_WardenPoor, MSGBOX_DEFAULT
	goto WitheredWalk_Preserve_EventScript_WardenEnd

WitheredWalk_Preserve_EventScript_WardenNo::
	msgbox WitheredWalk_Preserve_Text_WardenNo, MSGBOX_DEFAULT
WitheredWalk_Preserve_EventScript_WardenEnd::
	closemessage
	hidemoneybox
	release
	end

WitheredWalk_Preserve_EventScript_Notice::
	msgbox WitheredWalk_Preserve_Text_Notice, MSGBOX_SIGN
	end

WitheredWalk_Preserve_EventScript_Fay::
	msgbox WitheredWalk_Preserve_Text_Fay, MSGBOX_NPC
	end

WitheredWalk_Preserve_Text_WardenAsk:
	.string "I'm MAGGIE. GRANNY FAY's my nan.\n"
	.string "While the town burned, she kept\l"
	.string "the old stock alive in the back\l"
	.string "fields.\p"
	.string "Now we're letting them breed out\n"
	.string "wild again, and a few new ones\l"
	.string "turned up on their own.\p"
	.string "Two thousand gets you thirty\n"
	.string "SAFARI BALLS and six hundred\l"
	.string "steps in the preserve. Your own\l"
	.string "POKeMON stay with me. Going in?$"
WitheredWalk_Preserve_Text_WardenBalls:
	.string "Thank you. Here, your SAFARI\n"
	.string "BALLS.$"
WitheredWalk_Preserve_Text_GotBalls:
	.string "{PLAYER} received 30 SAFARI\n"
	.string "BALLS!$"
WitheredWalk_Preserve_Text_WardenGo:
	.string "BAIT calms them, a ROCK startles\n"
	.string "them still but they run sooner.\l"
	.string "ABE's at the gate inside if you\l"
	.string "want out early. Off you go.$"
WitheredWalk_Preserve_Text_WardenFull:
	.string "Your party and your boxes are\n"
	.string "full. Make room first, or what\l"
	.string "you catch has nowhere to go.$"
WitheredWalk_Preserve_Text_WardenPoor:
	.string "That's two thousand, love. Come\n"
	.string "back when you have it.$"
WitheredWalk_Preserve_Text_WardenNo:
	.string "They'll be there. That's the\n"
	.string "point of them.$"
WitheredWalk_Preserve_Text_TimeUp:
	.string "That's your six hundred steps.\n"
	.string "Did the grounds treat you well?$"
WitheredWalk_Preserve_Text_OutOfBalls:
	.string "All your SAFARI BALLS gone? Then\n"
	.string "that's the day. Come again.$"
WitheredWalk_Preserve_Text_Back:
	.string "Back early? ABE said you'd had\n"
	.string "enough. Come again.$"
WitheredWalk_Preserve_Text_Fainted:
	.string "Oh, you poor thing. Sit down,\n"
	.string "I've seen to your POKeMON.$"
WitheredWalk_Preserve_Text_Notice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}THE BREEDERS' PRESERVE. Fee\n"
	.string "2000: 30 SAFARI BALLS, 600 steps.\l"
	.string "No escape ropes, no flares. Mind\l"
	.string "the fences.$"
WitheredWalk_Preserve_Text_Fay:
	.string "Eight years I kept them back\n"
	.string "there. Fed them out of my own\l"
	.string "pantry when the shops shut.\p"
	.string "Every one that walks out of that\n"
	.string "hill wild again, that's a little\l"
	.string "bit of CINDERHALL coming home.$"
