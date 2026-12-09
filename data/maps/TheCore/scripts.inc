@ Ashen Requiem: the Core (Mt Chimney layout). The crater at the city's heart, where Halcyon is staging tomorrow's
@ "sealing ceremony". Halcyon cement crews and Covenant zealots, Maelis waiting, and Ilse Marrow at the old control
@ housing: gym leader 10 (Mixed, Wonder Room). Story 35 -> 36 (FLAG_BADGE10_GET, TM Earthquake).

TheCore_MapScripts::
	.byte 0

TheCore_EventScript_Ilse::
	lock
	faceplayer
	goto_if_set FLAG_BADGE10_GET, TheCore_EventScript_IlseAfter
	goto_if_lt VAR_ASHEN_STORY, 35, TheCore_EventScript_IlseNotYet
	msgbox TheCore_Text_IlseIntro, MSGBOX_DEFAULT
	closemessage
	trainerbattle_single TRAINER_ILSE_MARROW_1, TheCore_Text_IlseChallenge, TheCore_Text_IlseDefeat, TheCore_EventScript_IlseDefeated, NO_MUSIC
	goto TheCore_EventScript_IlseAfter
	end

TheCore_EventScript_IlseNotYet::
	msgbox TheCore_Text_IlseNotYet, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_IlseDefeated::
	msgbox TheCore_Text_IlseConfession, MSGBOX_DEFAULT
	closemessage
	message TheCore_Text_ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox TheCore_Text_BadgeInfo, MSGBOX_DEFAULT
	setflag FLAG_BADGE10_GET
	setvar VAR_ASHEN_STORY, 36
	goto TheCore_EventScript_GiveEarthquake
	end

TheCore_EventScript_GiveEarthquake::
	giveitem ITEM_TM_EARTHQUAKE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_TM_EARTHQUAKE_ILSE
	msgbox TheCore_Text_ExplainEarthquake, MSGBOX_DEFAULT
	msgbox TheCore_Text_IlsePost, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_IlseAfter::
	goto_if_unset FLAG_RECEIVED_TM_EARTHQUAKE_ILSE, TheCore_EventScript_GiveEarthquake
	msgbox TheCore_Text_IlsePost, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_Maelis::
	lock
	faceplayer
	goto_if_set FLAG_BADGE10_GET, TheCore_EventScript_MaelisAfter
	msgbox TheCore_Text_Maelis, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_MaelisAfter::
	msgbox TheCore_Text_MaelisAfter, MSGBOX_DEFAULT
	release
	end

TheCore_EventScript_Duff::
	trainerbattle_single TRAINER_CORE_DUFF, TheCore_Text_DuffIntro, TheCore_Text_DuffDefeat
	msgbox TheCore_Text_DuffPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Ember::
	trainerbattle_single TRAINER_CORE_EMBER, TheCore_Text_EmberIntro, TheCore_Text_EmberDefeat
	msgbox TheCore_Text_EmberPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Grady::
	trainerbattle_single TRAINER_CORE_GRADY, TheCore_Text_GradyIntro, TheCore_Text_GradyDefeat
	msgbox TheCore_Text_GradyPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Soot::
	trainerbattle_single TRAINER_CORE_SOOT, TheCore_Text_SootIntro, TheCore_Text_SootDefeat
	msgbox TheCore_Text_SootPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Pia::
	trainerbattle_single TRAINER_CORE_PIA, TheCore_Text_PiaIntro, TheCore_Text_PiaDefeat
	msgbox TheCore_Text_PiaPost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Ashe::
	trainerbattle_single TRAINER_CORE_ASHE, TheCore_Text_AsheIntro, TheCore_Text_AsheDefeat
	msgbox TheCore_Text_AshePost, MSGBOX_AUTOCLOSE
	end

TheCore_EventScript_Survivor::
	msgbox TheCore_Text_Survivor, MSGBOX_NPC
	end

TheCore_EventScript_Surveyor::
	msgbox TheCore_Text_Surveyor, MSGBOX_NPC
	end

TheCore_EventScript_Mixer::
	msgbox TheCore_Text_Mixer, MSGBOX_NPC
	end

TheCore_EventScript_ControlHousing::
	msgbox TheCore_Text_ControlHousing, MSGBOX_SIGN
	end

TheCore_EventScript_RimSign::
	msgbox TheCore_Text_RimSign, MSGBOX_SIGN
	end

TheCore_Text_IlseNotYet:
	.string "ILSE: ...Not yet.$"

TheCore_Text_IlseIntro:
	.string "ILSE: ...So you made it. CORIN let\n"
	.string "you by. Good. He needed that.\p"
	.string "MARA called me an hour ago. She\n"
	.string "was screaming. She's seen the plan.\p"
	.string "And now you're here, wanting to\n"
	.string "know what I did.\p"
	.string "I'm the last badge between you and\n"
	.string "AUREL. I don't hand truths to\l"
	.string "people who can't carry them.$"

TheCore_Text_IlseChallenge:
	.string "ILSE: I was CHAMPION of this city\n"
	.string "once.\p"
	.string "Show me what that half-drowned kid\n"
	.string "from the pier became!$"

TheCore_Text_IlseDefeat:
	.string "ILSE: ...There it is.$"

TheCore_Text_IlseConfession:
	.string "ILSE: The night of the CORE, AUREL\n"
	.string "called me at 03:30. The fire was\l"
	.string "still burning.\p"
	.string "He said there'd been an accident.\n"
	.string "That the city would tear itself\l"
	.string "apart looking for someone to blame.\p"
	.string "He asked me to lead the inquiry.\n"
	.string "The CHAMPION's word would calm\l"
	.string "everyone, he said.\p"
	.string "I didn't ask about his key. I\n"
	.string "didn't ask why he wasn't in the\l"
	.string "control room. I didn't want to know.\p"
	.string "The report said “human error, night\n"
	.string "shift.” It named the engineer who\l"
	.string "tried to vent the CORE by hand.\p"
	.string "Your parent. I signed it.\p"
	.string "Then I gave AUREL my title, and went\n"
	.string "to sit on a pier and pull drowning\l"
	.string "kids out of the harbor.\p"
	.string "As if that pays for anything.\p"
	.string "...Take the badge. You earned it.\n"
	.string "I never earned mine.$"

TheCore_Text_ReceivedBadge:
	.string "{PLAYER} received the ASH BADGE\n"
	.string "from ILSE MARROW.$"

TheCore_Text_BadgeInfo:
	.string "ILSE: The ASH BADGE. The last one.\p"
	.string "Your POKéMON will listen to you up\n"
	.string "to level 75 now. All the way.$"

TheCore_Text_ExplainEarthquake:
	.string "ILSE: EARTHQUAKE. Shake the ground\n"
	.string "he's standing on.$"

TheCore_Text_IlsePost:
	.string "ILSE: AUREL isn't here. He's at the\n"
	.string "POKéMON LEAGUE. He's been CHAMPION\l"
	.string "for eight years. Since I handed him\l"
	.string "the title.\p"
	.string "Tomorrow at noon he signs the\n"
	.string "sealing order in the CHAMPION's hall.\l"
	.string "Once it's signed, it's law.\p"
	.string "Beat him before then, in front of\n"
	.string "the whole city. Then nobody can\l"
	.string "bury the truth.\p"
	.string "I'll be there. And this time I'll\n"
	.string "say it out loud. All of it.$"

TheCore_Text_Maelis:
	.string "MAELIS: You came. I knew you\n"
	.string "would.\p"
	.string "Tomorrow AUREL pours his concrete.\n"
	.string "The truth goes under, with your\l"
	.string "parent's name on top of it.\p"
	.string "My people are ready to burn this\n"
	.string "place the moment he tries.\p"
	.string "Fire or concrete. One of them wins\n"
	.string "tomorrow.\p"
	.string "...Unless someone beats him first.\n"
	.string "Go and talk to ILSE. I'll wait.$"

TheCore_Text_MaelisAfter:
	.string "MAELIS: ILSE told you. Good.\p"
	.string "Now go and win. When the CHAMPION\n"
	.string "falls, come back here.\p"
	.string "This place needs an ending. It\n"
	.string "should be yours to choose.$"

TheCore_Text_DuffIntro:
	.string "Cement crew! Out of the way, we've\n"
	.string "got a crater to fill!$"

TheCore_Text_DuffDefeat:
	.string "That set fast.$"

TheCore_Text_DuffPost:
	.string "Fill it and forget it. That's the\n"
	.string "job. I don't ask what's under it.$"

TheCore_Text_EmberIntro:
	.string "The CORE wants to burn! We'll give\n"
	.string "it what it wants!$"

TheCore_Text_EmberDefeat:
	.string "The flame flickers...$"

TheCore_Text_EmberPost:
	.string "SISTER MAELIS says to wait for the\n"
	.string "ceremony. Then, the fire.$"

TheCore_Text_GradyIntro:
	.string "I'm the foreman on this pour.\n"
	.string "Nobody walks on my site!$"

TheCore_Text_GradyDefeat:
	.string "Fine! Walk, then!$"

TheCore_Text_GradyPost:
	.string "A hundred feet of concrete. The\n"
	.string "DIRECTOR checks the depth himself,\l"
	.string "every single night.$"

TheCore_Text_SootIntro:
	.string "You smell like the SPIRE. All\n"
	.string "clean. Let's fix that!$"

TheCore_Text_SootDefeat:
	.string "Covered in ash, and still lost.$"

TheCore_Text_SootPost:
	.string "I grew up two streets from the\n"
	.string "CORE. There's nothing left of them\l"
	.string "but this crater.$"

TheCore_Text_PiaIntro:
	.string "Site security. The ceremony is\n"
	.string "tomorrow. Nobody gets near the\l"
	.string "housing.$"

TheCore_Text_PiaDefeat:
	.string "...Nobody except you, apparently.$"

TheCore_Text_PiaPost:
	.string "The DIRECTOR wants the old control\n"
	.string "housing buried first. Before\l"
	.string "anything else. Odd, isn't it?$"

TheCore_Text_AsheIntro:
	.string "I've waited eight years to see\n"
	.string "this place burn. Don't get in the\l"
	.string "way!$"

TheCore_Text_AsheDefeat:
	.string "...Eight years. What's one more\n"
	.string "day.$"

TheCore_Text_AshePost:
	.string "MAELIS says you'll choose. I don't\n"
	.string "know why she trusts you.\p"
	.string "...Maybe I do.$"

TheCore_Text_Survivor:
	.string "I come up here every year on the\n"
	.string "night it happened.\p"
	.string "My daughter worked the night shift.\n"
	.string "HALCYON says it was her fault.\p"
	.string "Tomorrow they pour concrete on the\n"
	.string "place she died. I don't know what\l"
	.string "I'll do then.$"

TheCore_Text_Surveyor:
	.string "Radiation's still high near the\n"
	.string "summit. Don't stay too long.\p"
	.string "The official report says there's no\n"
	.string "radiation. So I'm not here.$"

TheCore_Text_Mixer:
	.string "The mixers run all night. You get\n"
	.string "used to the noise.\p"
	.string "You don't get used to the smell.$"

TheCore_Text_ControlHousing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The old CORE control housing,\n"
	.string "melted and black.\p"
	.string "A brass keyhole is marked\n"
	.string "DIRECTOR. Something is still in it:\l"
	.string "the bow of a key, snapped off.$"

TheCore_Text_RimSign:
	.string "THE CORE\n"
	.string "SITE OF THE SEALING CEREMONY.$"
