@ Ashen Requiem: PRESS NEWSBOYS (tools/ashen/gen_outbreak_news.py).

EventScript_AshenNewsboy::
	lock
	faceplayer
	special AshenOutbreakBuffer
	goto_if_eq VAR_RESULT, FALSE, AshenNews_Quiet
	msgbox AshenNews_Text_Swarm, MSGBOX_DEFAULT
	release
	end

AshenNews_Quiet::
	msgbox AshenNews_Text_Quiet, MSGBOX_DEFAULT
	release
	end

AshenNews_Text_Swarm:
	.string "EXTRA, EXTRA! The LANTERN PRESS\n"
	.string "wildlife desk reports a swarm of\l"
	.string "{STR_VAR_1} on {STR_VAR_2}!\p"
	.string "Get out there before it moves on!\n"
	.string "Swarms only last the day.$"

AshenNews_Text_Quiet:
	.string "Quiet day at the PRESS. No swarms\n"
	.string "reported. Come back tomorrow,\l"
	.string "there's always tomorrow!$"

