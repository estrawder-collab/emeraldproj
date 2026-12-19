@ Ashen Requiem postgame: the Sunken Intake (own layout, gen_sunkenintake.py; dark: the STORM LANTERN lights it).
@ The cemented HALCYON crate at the old pipe (5,2) holds the CORE's control recorder from the night of the disaster.
SunkenIntake_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, SunkenIntake_OnResume
	.byte 0

SunkenIntake_OnResume:
	setdivewarp MAP_SUNKEN_INTAKE_UNDERWATER, 6, 5
	end

SunkenIntake_EventScript_Crate::
	lock
	goto_if_set FLAG_ASHEN_FOUND_RECORDER, SunkenIntake_EventScript_CrateEmpty
	msgbox SunkenIntake_Text_Crate, MSGBOX_DEFAULT
	special BufferPlayerSurname
	msgbox SunkenIntake_Text_Playback, MSGBOX_DEFAULT
	msgbox SunkenIntake_Text_ParentVoice, MSGBOX_DEFAULT
	msgbox SunkenIntake_Text_ThaneVoice, MSGBOX_DEFAULT
	msgbox SunkenIntake_Text_Static, MSGBOX_DEFAULT
	setflag FLAG_ASHEN_FOUND_RECORDER
	release
	end

SunkenIntake_EventScript_CrateEmpty::
	msgbox SunkenIntake_Text_CrateEmpty, MSGBOX_DEFAULT
	release
	end

SunkenIntake_Text_Crate:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}A HALCYON shipping crate. Someone\n"
	.string "poured cement over the lid.\p"
	.string "{PLAYER} cracked the seal with\n"
	.string "the SLEDGEHAMMER.\p"
	.string "Inside, wrapped in plastic: the\n"
	.string "CORE's control recorder.\p"
	.string "The tape is dry.\n"
	.string "{PLAYER} pressed PLAY.$"

SunkenIntake_Text_Playback:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}03:12. Alarms. A voice, far from\n"
	.string "the microphone, over the hiss of\l"
	.string "steam.$"

SunkenIntake_Text_ParentVoice:
	.string "ENGINEER {STR_VAR_1}: Pit to control.\n"
	.string "We've got four valves open.\p"
	.string "Pressure's dropping. It's\n"
	.string "dropping! Two more and we're\l"
	.string "clear!\p"
	.string "If anyone's listening... tell my\n"
	.string "kid I'm sorry I missed dinner.$"

SunkenIntake_Text_ThaneVoice:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}03:13. A door. Footsteps. Then a\n"
	.string "calm voice, close to the mic.{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}\p"
	.string "THANE: Lock the pit doors.\n"
	.string "Then seal this room.\p"
	.string "Nobody heard any of this.$"

SunkenIntake_Text_Static:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Static.\p"
	.string "{PLAYER} played it again.\n"
	.string "Then once more.\p"
	.string "Then {PLAYER} put the recorder\n"
	.string "in the bag, very carefully.$"

SunkenIntake_Text_CrateEmpty:
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}The empty HALCYON crate. It still\n"
	.string "smells of cement.$"
