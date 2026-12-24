@ Ashen Requiem: Catacombs B2F (Mt Pyre 2F layout). Sister Maelis shows the Core control log: Aurel Thane turned
@ the Director's key. Story 24 -> 25.

Catacombs_B2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Catacombs_B2F_OnTransitionGhost
	.byte 0

Catacombs_B2F_EventScript_Zander::
	trainerbattle_single TRAINER_CATACOMB_ZANDER, Catacombs_B2F_Text_ZanderIntro, Catacombs_B2F_Text_ZanderDefeat
	msgbox Catacombs_B2F_Text_ZanderPost, MSGBOX_AUTOCLOSE
	end

Catacombs_B2F_EventScript_Leah::
	trainerbattle_single TRAINER_CATACOMB_LEAH, Catacombs_B2F_Text_LeahIntro, Catacombs_B2F_Text_LeahDefeat
	msgbox Catacombs_B2F_Text_LeahPost, MSGBOX_AUTOCLOSE
	end

Catacombs_B2F_EventScript_Corin::
	msgbox Catacombs_B2F_Text_CorinWaits, MSGBOX_NPC
	end

Catacombs_B2F_EventScript_Maelis::
	lockall
	applymovement LOCALID_CATACOMB_MAELIS, Common_Movement_FacePlayer
	waitmovement 0
	special BufferPlayerSurname
	msgbox Catacombs_B2F_Text_MaelisWelcome, MSGBOX_DEFAULT
	msgbox Catacombs_B2F_Text_ControlLog, MSGBOX_DEFAULT
	msgbox Catacombs_B2F_Text_MaelisExplains, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Catacombs_B2F_EventScript_SaidYes
	msgbox Catacombs_B2F_Text_SaidNo, MSGBOX_DEFAULT
	goto Catacombs_B2F_EventScript_CorinSpeaks
	end

Catacombs_B2F_EventScript_SaidYes::
	msgbox Catacombs_B2F_Text_SaidYes, MSGBOX_DEFAULT
	goto Catacombs_B2F_EventScript_CorinSpeaks
	end

Catacombs_B2F_EventScript_CorinSpeaks::
	closemessage
	applymovement LOCALID_CATACOMB_CORIN, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Catacombs_B2F_Text_CorinQuiet, MSGBOX_DEFAULT
	closemessage
	msgbox Catacombs_B2F_Text_MaelisLeaves, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_CATACOMB_MAELIS
	removeobject LOCALID_CATACOMB_CORIN
	setflag FLAG_HIDE_CATACOMB_MAELIS
	setflag FLAG_HIDE_CATACOMB_CORIN
	fadescreen FADE_FROM_BLACK
	setvar VAR_ASHEN_STORY, 25
	releaseall
	end

Catacombs_B2F_Text_ZanderIntro:
	.string "COVENANT: You walk among the\n"
	.string "faithful. Prove you belong!$"

Catacombs_B2F_Text_ZanderDefeat:
	.string "COVENANT: You belong.$"

Catacombs_B2F_Text_ZanderPost:
	.string "COVENANT: I was a HALCYON guard.\n"
	.string "Then I saw what they guard.$"

Catacombs_B2F_Text_LeahIntro:
	.string "COVENANT: Every flame down here is\n"
	.string "a prayer. Let me pray at you!$"

Catacombs_B2F_Text_LeahDefeat:
	.string "COVENANT: Amen, I suppose.$"

Catacombs_B2F_Text_LeahPost:
	.string "COVENANT: SISTER MAELIS doesn't\n"
	.string "want to hurt anyone. She wants it\l"
	.string "to stop hurting.$"

Catacombs_B2F_Text_CorinWaits:
	.string "CORIN: ...She's waiting for you.\n"
	.string "Talk to her, not me.$"

Catacombs_B2F_Text_MaelisWelcome:
	.string "SISTER MAELIS: Child of {STR_VAR_1}.\n"
	.string "Welcome to the bottom of the\l"
	.string "city.\p"
	.string "VESPER showed you the KINDLING.\n"
	.string "Now I'll show you the hand.\p"
	.string "One of ours pulled this from the\n"
	.string "control room the morning after.\l"
	.string "Before HALCYON's cleaners came.$"

Catacombs_B2F_Text_ControlLog:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A scorched page from the CORE\n"
	.string "control log:\p"
	.string "03:12 SAFETY OVERRIDE ENGAGED.\n"
	.string "DIRECTOR'S KEY: A. THANE.\p"
	.string "03:14 MANUAL VENT ATTEMPT, PIT 2.\n"
	.string "ENGINEER {STR_VAR_1}.\p"
	.string "03:17 CONTAINMENT LOST.$"

Catacombs_B2F_Text_MaelisExplains:
	.string "{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}SISTER MAELIS: AUREL THANE.\n"
	.string "HALCYON's own director.\p"
	.string "He wanted his output numbers for\n"
	.string "the investors. He turned the key.\p"
	.string "Then he bought the ruins cheap\n"
	.string "and called himself our savior.\p"
	.string "And he put your mother's name on\n"
	.string "the report. “Human error.”\p"
	.string "This city is built on that lie.\n"
	.string "Every brick of it.\p"
	.string "When the LEAGUE crowns its next\n"
	.string "champion, the COVENANT will open\l"
	.string "the CORE and let the fire finish.\p"
	.string "A clean beginning. Will you help\n"
	.string "us, when the time comes?$"

Catacombs_B2F_Text_SaidYes:
	.string "SISTER MAELIS: Don't answer so\n"
	.string "fast, child. Hold that thought\l"
	.string "until the very end.\p"
	.string "You'll know when it's time.$"

Catacombs_B2F_Text_SaidNo:
	.string "SISTER MAELIS: Then we'll meet at\n"
	.string "the end, on opposite sides.\p"
	.string "I hope you change your mind.\n"
	.string "I'd rather not burn you too.$"

Catacombs_B2F_Text_CorinQuiet:
	.string "CORIN: ...You saw it. THANE did\n"
	.string "this. And everybody thanks him.\p"
	.string "...\p"
	.string "The fire part, though. Burning\n"
	.string "everyone else with him...\p"
	.string "Don't tell her I said that.$"

Catacombs_B2F_Text_MaelisLeaves:
	.string "SISTER MAELIS: Keep that page.\n"
	.string "Give it to the LANTERN PRESS.\l"
	.string "Let the whole city read it.\p"
	.string "FATHER OSRIC will want to battle\n"
	.string "you now. He's known for years,\l"
	.string "you see.\p"
	.string "Come, CORIN.$"

@ >>> ghost (tools/ashen/gen_strays.py)
Catacombs_B2F_OnTransitionGhost::
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Catacombs_B2F_OnTransitionGhostEnd
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, Catacombs_B2F_OnTransitionGhostEnd
	clearflag FLAG_TEMP_17
Catacombs_B2F_OnTransitionGhostEnd::
	return

Catacombs_B2F_EventScript_GhostName::
	lockall
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 5
	special AshenBitCount
	goto_if_ne VAR_RESULT, 5, Catacombs_B2F_EventScript_GhostNameFaint
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, Catacombs_B2F_EventScript_GhostNameRead
	msgbox Catacombs_B2F_Text_GhostName, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 13
	special AshenBitSet
	clearflag FLAG_TEMP_17
	addobject LOCALID_GHOST_LIDA
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_LIDA, Common_Movement_AshenGhostAppear
	waitmovement 0
	msgbox Catacombs_B2F_Text_GhostAppear, MSGBOX_DEFAULT
	releaseall
	end

Catacombs_B2F_EventScript_GhostNameRead::
	msgbox Catacombs_B2F_Text_GhostName, MSGBOX_DEFAULT
	releaseall
	end

Catacombs_B2F_EventScript_GhostNameFaint::
	msgbox Catacombs_B2F_Text_GhostFaint, MSGBOX_DEFAULT
	releaseall
	end

Catacombs_B2F_EventScript_GhostLida::
	lock
	faceplayer
	msgbox Catacombs_B2F_Text_GhostLida, MSGBOX_DEFAULT
	specialvar VAR_RESULT, CalculatePlayerPartyCount
	goto_if_eq VAR_RESULT, PARTY_SIZE, Catacombs_B2F_EventScript_GhostLidaFull
	closemessage
	playse SE_M_FAINT_ATTACK
	applymovement LOCALID_GHOST_LIDA, Common_Movement_AshenGhostFade
	waitmovement 0
	removeobject LOCALID_GHOST_LIDA
	setflag FLAG_TEMP_17
	setvar VAR_0x8005, VAR_ASHEN_GHOST
	setvar VAR_0x8004, 14
	special AshenBitSet
	givemon SPECIES_MIMIKYU, 40, ITEM_SPELL_TAG
	playfanfare MUS_OBTAIN_ITEM
	message Catacombs_B2F_Text_GhostGotMimikyu
	waitmessage
	waitfanfare
	msgbox Catacombs_B2F_Text_GhostAfter, MSGBOX_DEFAULT
	release
	end

Catacombs_B2F_EventScript_GhostLidaFull::
	msgbox Catacombs_B2F_Text_GhostFull, MSGBOX_DEFAULT
	release
	end

Catacombs_B2F_Text_GhostFaint:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched low on the wall, where\n"
	.string "a child could reach: a name, worn\l"
	.string "too faint to make out.$"

Catacombs_B2F_Text_GhostName:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Scratched low on the wall, where\n"
	.string "a child could reach:\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LIDA, 9. I WAS HERE.$"

Catacombs_B2F_Text_GhostAppear:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A lantern flickers by the altar.$"

Catacombs_B2F_Text_GhostLida:
	.string "LIDA: You read it. Out loud,\n"
	.string "even. Now somebody has.\p"
	.string "I'm not scared down here. I never\n"
	.string "was. I just didn't want to be\l"
	.string "nobody.\p"
	.string "My MIMIKYU wore my old coat so it\n"
	.string "could look like me, so Mama\l"
	.string "wouldn't be sad. It's been\l"
	.string "waiting with me all this time.\p"
	.string "Will you take it out into the\n"
	.string "light? It never liked the dark.\l"
	.string "Thank you, {PLAYER}.$"

Catacombs_B2F_Text_GhostFull:
	.string "LIDA: Your party's full... I'll\n"
	.string "wait. I'm good at waiting.$"

Catacombs_B2F_Text_GhostGotMimikyu:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The lantern goes out. A small\n"
	.string "grey shape is left by the altar.\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}{PLAYER} received MIMIKYU!$"

Catacombs_B2F_Text_GhostAfter:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}It holds a SPELL TAG, the kind\n"
	.string "the keepers tied to the Catacomb\l"
	.string "lamps.$"

@ <<< ghost
