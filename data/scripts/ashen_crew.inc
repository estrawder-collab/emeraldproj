@ Ashen Requiem: THE NIGHT CREW (tools/ashen/gen_crew.py). VAR_ASHEN_CREW: signed 0-5, paid 8-13, done 14, started 15.

EventScript_AshenCrew0::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew0Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew0Sign
	msgbox AshenCrew_Text_0Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew0Sign::
	msgbox AshenCrew_Text_0Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_0Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 0
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_0Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew0Done::
	msgbox AshenCrew_Text_0Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_0Before:
	.string "PERCY: I rigged the gantry on the\n"
	.string "CORE night shift. Now I mend\l"
	.string "nets. Same knots.$"
AshenCrew_Text_0Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show PERCY the roster BECK\n"
	.string "kept for the night of the\l"
	.string "ASHFALL, and your dad's ID.$"
AshenCrew_Text_0Memory:
	.string "PERCY: BECK's roster? ...Your dad\n"
	.string "was on my gantry.\p"
	.string "He tied the worst knots on the\n"
	.string "crew and laughed about it every\l"
	.string "single time.\p"
	.string "Give it here. I'll sign. In ink.$"
AshenCrew_Text_0Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}PERCY signed BECK's roster.$"
AshenCrew_Text_0Done:
	.string "PERCY: Has BECK framed that\n"
	.string "roster yet? He should.$"
EventScript_AshenCrew1::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew1Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew1Sign
	msgbox AshenCrew_Text_1Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew1Sign::
	msgbox AshenCrew_Text_1Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_1Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 1
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_1Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew1Done::
	msgbox AshenCrew_Text_1Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_1Before:
	.string "DOT: I welded the cooling lines.\n"
	.string "Every seam I ever made held.\l"
	.string "That's not why it went.$"
AshenCrew_Text_1Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show DOT the roster BECK kept\n"
	.string "for the night of the ASHFALL, and\l"
	.string "your dad's ID.$"
AshenCrew_Text_1Memory:
	.string "DOT: He brought me a flask every\n"
	.string "winter night. Said welders forget\l"
	.string "to drink. He wasn't wrong.\p"
	.string "Pen. Now.$"
AshenCrew_Text_1Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}DOT signed BECK's roster.$"
AshenCrew_Text_1Done:
	.string "DOT: Has BECK framed that roster\n"
	.string "yet? He should.$"
EventScript_AshenCrew2::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew2Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew2Sign
	msgbox AshenCrew_Text_2Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew2Sign::
	msgbox AshenCrew_Text_2Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_2Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 2
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_2Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew2Done::
	msgbox AshenCrew_Text_2Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_2Before:
	.string "SAMSON: Night shift on the pumps,\n"
	.string "eleven years. I still wake at\l"
	.string "02:00 for the pressure check.$"
AshenCrew_Text_2Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show SAMSON the roster BECK\n"
	.string "kept for the night of the\l"
	.string "ASHFALL, and your dad's ID.$"
AshenCrew_Text_2Memory:
	.string "SAMSON: At 02:51 the pressure\n"
	.string "jumped. Your dad was first to the\l"
	.string "valves. Before anyone called it.\p"
	.string "Sign? Gladly. Hand it over.$"
AshenCrew_Text_2Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}SAMSON signed BECK's roster.$"
AshenCrew_Text_2Done:
	.string "SAMSON: Has BECK framed that\n"
	.string "roster yet? He should.$"
EventScript_AshenCrew3::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew3Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew3Sign
	msgbox AshenCrew_Text_3Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew3Sign::
	msgbox AshenCrew_Text_3Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_3Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 3
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_3Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew3Done::
	msgbox AshenCrew_Text_3Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_3Before:
	.string "LUZ: I wired the alarm panel.\n"
	.string "HALCYON had it switched to\l"
	.string "MAINTENANCE that week. I flagged\l"
	.string "it. Twice.$"
AshenCrew_Text_3Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show LUZ the roster BECK kept\n"
	.string "for the night of the ASHFALL, and\l"
	.string "your dad's ID.$"
AshenCrew_Text_3Memory:
	.string "LUZ: He's the one who told me to\n"
	.string "flag it the second time. “Paper\l"
	.string "trail,” he said. “Always leave a\l"
	.string "paper trail.”\p"
	.string "So here's some paper. Signed.$"
AshenCrew_Text_3Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}LUZ signed BECK's roster.$"
AshenCrew_Text_3Done:
	.string "LUZ: Has BECK framed that roster\n"
	.string "yet? He should.$"
EventScript_AshenCrew4::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew4Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew4Sign
	msgbox AshenCrew_Text_4Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew4Sign::
	msgbox AshenCrew_Text_4Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_4Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 4
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_4Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew4Done::
	msgbox AshenCrew_Text_4Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_4Before:
	.string "OLLIE: I cooked for the night\n"
	.string "crew. Soup at midnight, tea at\l"
	.string "three. Nobody came up for the\l"
	.string "tea.$"
AshenCrew_Text_4Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show OLLIE the roster BECK\n"
	.string "kept for the night of the\l"
	.string "ASHFALL, and your dad's ID.$"
AshenCrew_Text_4Memory:
	.string "OLLIE: He came up for tea at\n"
	.string "02:40, every night. That night he\l"
	.string "didn't.\p"
	.string "I kept his cup warm until they\n"
	.string "told us.\p"
	.string "I'll sign. And I'll put the cup\n"
	.string "on the shelf here, where people\l"
	.string "can see it.$"
AshenCrew_Text_4Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}OLLIE signed BECK's roster.$"
AshenCrew_Text_4Done:
	.string "OLLIE: Has BECK framed that\n"
	.string "roster yet? He should.$"
EventScript_AshenCrew5::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew5Done
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrew5Sign
	msgbox AshenCrew_Text_5Before, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew5Sign::
	msgbox AshenCrew_Text_5Ask, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_5Memory, MSGBOX_DEFAULT
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 5
	special AshenBitSet
	playse SE_PIN
	msgbox AshenCrew_Text_5Signed, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrew5Done::
	msgbox AshenCrew_Text_5Done, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_5Before:
	.string "RENATA: I ran the crane over the\n"
	.string "CORE's west side. I can see the\l"
	.string "stack from up here. I try not to\l"
	.string "look.$"
AshenCrew_Text_5Ask:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}You show RENATA the roster BECK\n"
	.string "kept for the night of the\l"
	.string "ASHFALL, and your dad's ID.$"
AshenCrew_Text_5Memory:
	.string "RENATA: I saw him from the crane\n"
	.string "cab. He went back down the ladder\l"
	.string "at 03:05. Down. Not up.\p"
	.string "Sign it? Give it here. Make them\n"
	.string "read it.$"
AshenCrew_Text_5Signed:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}RENATA signed BECK's roster.$"
AshenCrew_Text_5Done:
	.string "RENATA: Has BECK framed that\n"
	.string "roster yet? He should.$"
EventScript_AshenCrewBeck::
	lock
	faceplayer
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 14
	special AshenBitTest
	goto_if_eq VAR_RESULT, TRUE, EventScript_AshenCrewBeckDone
	goto_if_lt VAR_ASHEN_STORY, 6, EventScript_AshenCrewBeckEarly
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckIntro
EventScript_AshenCrewBeckLoop::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 0
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext0
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 8
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank0
EventScript_AshenCrewBeckNext0:
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 1
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext1
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 9
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank1
EventScript_AshenCrewBeckNext1:
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 2
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext2
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 10
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank2
EventScript_AshenCrewBeckNext2:
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 3
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext3
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 11
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank3
EventScript_AshenCrewBeckNext3:
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 4
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext4
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 12
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank4
EventScript_AshenCrewBeckNext4:
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 5
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckNext5
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 13
	special AshenBitTest
	goto_if_eq VAR_RESULT, FALSE, EventScript_AshenCrewBeckThank5
EventScript_AshenCrewBeckNext5:
	goto EventScript_AshenCrewBeckCount

EventScript_AshenCrewBeckThank0::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 8
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank0, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 2
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckThank1::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 9
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank1, MSGBOX_DEFAULT
	giveitem ITEM_PP_UP, 2
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckThank2::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 10
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank2, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckThank3::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 11
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank3, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 3
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckThank4::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 12
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank4, MSGBOX_DEFAULT
	giveitem ITEM_BOTTLE_CAP
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckThank5::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 13
	special AshenBitSet
	msgbox AshenCrew_Text_BeckThank5, MSGBOX_DEFAULT
	giveitem ITEM_BIG_NUGGET
	goto EventScript_AshenCrewBeckLoop

EventScript_AshenCrewBeckCount::
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 6
	special AshenBitCount
	goto_if_eq VAR_RESULT, 6, EventScript_AshenCrewBeckFinal
	goto_if_eq VAR_RESULT, 0, EventScript_AshenCrewBeckNone
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox AshenCrew_Text_BeckCount, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8006, 0, EventScript_AshenCrewBeckHint0
	goto_if_eq VAR_0x8006, 1, EventScript_AshenCrewBeckHint1
	goto_if_eq VAR_0x8006, 2, EventScript_AshenCrewBeckHint2
	goto_if_eq VAR_0x8006, 3, EventScript_AshenCrewBeckHint3
	goto_if_eq VAR_0x8006, 4, EventScript_AshenCrewBeckHint4
	goto_if_eq VAR_0x8006, 5, EventScript_AshenCrewBeckHint5
	release
	end

EventScript_AshenCrewBeckNone::
	msgbox AshenCrew_Text_BeckNone, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint0::
	msgbox AshenCrew_Text_BeckHint0, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint1::
	msgbox AshenCrew_Text_BeckHint1, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint2::
	msgbox AshenCrew_Text_BeckHint2, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint3::
	msgbox AshenCrew_Text_BeckHint3, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint4::
	msgbox AshenCrew_Text_BeckHint4, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckHint5::
	msgbox AshenCrew_Text_BeckHint5, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckEarly::
	msgbox AshenCrew_Text_BeckEarly, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckIntro::
	msgbox AshenCrew_Text_BeckIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_AshenCrewBeckIntroNo
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 15
	special AshenBitSet
	msgbox AshenCrew_Text_BeckIntroYes, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckIntroNo::
	msgbox AshenCrew_Text_BeckIntroNo, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckFinal::
	msgbox AshenCrew_Text_BeckFinal, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_BeckFinalWrite, MSGBOX_DEFAULT
	msgbox AshenCrew_Text_BeckFinalAfter, MSGBOX_DEFAULT
	givemon SPECIES_GURDURR, 30
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EventScript_AshenCrewBeckNoRoom
	setvar VAR_0x8005, VAR_ASHEN_CREW
	setvar VAR_0x8004, 14
	special AshenBitSet
	playfanfare MUS_OBTAIN_ITEM
	message AshenCrew_Text_BeckGotGurdurr
	waitmessage
	waitfanfare
	msgbox AshenCrew_Text_BeckBye, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckNoRoom::
	msgbox AshenCrew_Text_BeckNoRoom, MSGBOX_DEFAULT
	release
	end

EventScript_AshenCrewBeckDone::
	msgbox AshenCrew_Text_BeckDone, MSGBOX_DEFAULT
	release
	end

AshenCrew_Text_BeckEarly:
	.string "BECK: I ran the night crew at the\n"
	.string "CORE. I don't talk about it. Not\l"
	.string "to strangers.$"
AshenCrew_Text_BeckIntro:
	.string "BECK: That ID you're carrying. I\n"
	.string "signed that man's timesheet every\l"
	.string "night for nine years.\p"
	.string "Night crew, CORE maintenance.\n"
	.string "Seven of us on the gantry that\l"
	.string "night. Your dad, me, and five\l"
	.string "more.\p"
	.string "HALCYON's roster says the night\n"
	.string "crew was “not on site”. That's a\l"
	.string "lie, and every one of us knows\l"
	.string "it.\p"
	.string "The others scattered after. Find\n"
	.string "them and get them to sign this.\l"
	.string "Seven names, in ink. Will you?$"
AshenCrew_Text_BeckIntroYes:
	.string "BECK: They drink where they\n"
	.string "always drank. The halls.\p"
	.string "SALTGATE's docks, THE KILN,\n"
	.string "LANTERNROW, the BRINEWORKS, the\l"
	.string "OLD QUARTER and the SKYWAY.\p"
	.string "Tell them BECK still has the\n"
	.string "roster. They'll know what that\l"
	.string "means.$"
AshenCrew_Text_BeckIntroNo:
	.string "BECK: ...Fair. It's a heavy sheet\n"
	.string "of paper.$"
AshenCrew_Text_BeckThank0:
	.string "BECK: PERCY signed? Ha! Still\n"
	.string "writes like he ties knots.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckThank1:
	.string "BECK: DOT. She never forgave\n"
	.string "HALCYON for what they said about\l"
	.string "her seams.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckThank2:
	.string "BECK: SAMSON. He tried to get\n"
	.string "back to the pumps that night. We\l"
	.string "had to hold him.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckThank3:
	.string "BECK: LUZ kept copies of\n"
	.string "everything. Of course she did.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckThank4:
	.string "BECK: OLLIE. Still cooking for\n"
	.string "people, then. Good.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckThank5:
	.string "BECK: RENATA saw more than any of\n"
	.string "us. I'm glad she wrote her name.\p"
	.string "BECK: Here. From the crew fund.\n"
	.string "We never spent it.$"
AshenCrew_Text_BeckCount:
	.string "BECK: {STR_VAR_1} of the six have\n"
	.string "signed.$"
AshenCrew_Text_BeckNone:
	.string "BECK: No signatures yet. They\n"
	.string "drink in the halls. Tell them\l"
	.string "BECK still has the roster.$"
AshenCrew_Text_BeckHint0:
	.string "BECK: Still missing PERCY. Try\n"
	.string "the DOCKERS' HALL in SALTGATE.$"
AshenCrew_Text_BeckHint1:
	.string "BECK: Still missing DOT. Try THE\n"
	.string "BATHHOUSE in THE KILN.$"
AshenCrew_Text_BeckHint2:
	.string "BECK: Still missing SAMSON. Try\n"
	.string "THE LAST LANTERN in LANTERNROW.$"
AshenCrew_Text_BeckHint3:
	.string "BECK: Still missing LUZ. Try THE\n"
	.string "PUMP SHED in the BRINEWORKS.$"
AshenCrew_Text_BeckHint4:
	.string "BECK: Still missing OLLIE. Try\n"
	.string "THE VIGIL HOUSE in the OLD\l"
	.string "QUARTER.$"
AshenCrew_Text_BeckHint5:
	.string "BECK: Still missing RENATA. Try\n"
	.string "the PYLON 9 LODGE on the SKYWAY.$"
AshenCrew_Text_BeckFinal:
	.string "BECK: Six. All six.\p"
	.string "BECK: And the seventh line...$"
AshenCrew_Text_BeckFinalWrite:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}BECK writes your dad's name in,\n"
	.string "slowly, and underlines it twice.$"
AshenCrew_Text_BeckFinalAfter:
	.string "BECK: There. The night crew was\n"
	.string "on site. All seven of us. Let\l"
	.string "HALCYON argue with the ink.\p"
	.string "BECK: One more thing. GURDURR\n"
	.string "here carried girders on the\l"
	.string "gantry with your dad. It's been\l"
	.string "waiting in the yard for eight\l"
	.string "years.\p"
	.string "BECK: I think it's been waiting\n"
	.string "for you.$"
AshenCrew_Text_BeckGotGurdurr:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The night crew's GURDURR joined\n"
	.string "you!$"
AshenCrew_Text_BeckBye:
	.string "BECK: Go on. Your dad would've\n"
	.string "liked you. You're stubborn.$"
AshenCrew_Text_BeckNoRoom:
	.string "BECK: Your team's full. GURDURR\n"
	.string "can wait a bit longer. It's good\l"
	.string "at that.$"
AshenCrew_Text_BeckDone:
	.string "BECK: The roster's on the wall\n"
	.string "now. Seven names. People stop and\l"
	.string "read it.$"
