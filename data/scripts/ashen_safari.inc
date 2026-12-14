@ Ashen Requiem: the PRESS CAMERA (tools/ashen/gen_safari.py)

EventScript_AshenCamera::
	lockall
	playse SE_CLICK
	waitse
	special AshenCameraSnap
	goto_if_eq VAR_RESULT, 0, AshenCamera_Nothing
	goto_if_eq VAR_RESULT, 1, AshenCamera_New
	goto_if_eq VAR_RESULT, 2, AshenCamera_Other
	goto_if_eq VAR_RESULT, 3, AshenCamera_Again
	releaseall
	end

AshenCamera_Nothing::
	msgbox AshenCamera_Text_Nothing, MSGBOX_DEFAULT
	releaseall
	end

AshenCamera_New::
	playse SE_M_DETECT
	msgbox AshenCamera_Text_New, MSGBOX_DEFAULT
	releaseall
	end

AshenCamera_Other::
	msgbox AshenCamera_Text_Other, MSGBOX_DEFAULT
	releaseall
	end

AshenCamera_Again::
	msgbox AshenCamera_Text_Again, MSGBOX_DEFAULT
	releaseall
	end

AshenCamera_Text_Nothing:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Click. Just ash and empty road.\n"
	.string "There's no wild POKeMON close\l"
	.string "enough to photograph.$"

AshenCamera_Text_New:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Click! A clear shot of\n"
	.string "{STR_VAR_1}. One for INES's list!$"

AshenCamera_Text_Other:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Click! A nice photo of\n"
	.string "{STR_VAR_1}.$"

AshenCamera_Text_Again:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Click! Another {STR_VAR_1}. INES\n"
	.string "already has that one.$"

