@ Ashen Requiem: Museum of Renewal (Lilycove museum 1F layout). Halcyon's version of the city's history.

HalcyonSpire_Museum_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, HalcyonSpire_Museum_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, HalcyonSpire_Museum_OnTransition
	.byte 0

@ Postgame: the "closed" upstairs (16,1) is the stairwell of the MERIDIAN, Halcyon's old siren mast. Boarded
@ (gen_boards.py) until story 39; then the stairs come back and the curator stands aside.
HalcyonSpire_Museum_OnLoad:
	goto_if_lt VAR_ASHEN_STORY, 39, HalcyonSpire_Museum_OnLoadEnd
	setmetatile 17, 1, 0x20E, FALSE
HalcyonSpire_Museum_OnLoadEnd:
	end

HalcyonSpire_Museum_OnTransition:
	goto_if_lt VAR_ASHEN_STORY, 39, HalcyonSpire_Museum_OnTransitionEnd
	setobjectxyperm LOCALID_SPIRE_MUSEUM_CURATOR, 18, 2
	setobjectmovementtype LOCALID_SPIRE_MUSEUM_CURATOR, MOVEMENT_TYPE_FACE_LEFT
HalcyonSpire_Museum_OnTransitionEnd:
	end

HalcyonSpire_Museum_EventScript_Guide::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_Museum_EventScript_GuidePost
	msgbox HalcyonSpire_Museum_Text_Guide, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_GuidePost::
	msgbox HalcyonSpire_Museum_Text_GuidePost, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Curator::
	goto_if_ge VAR_ASHEN_STORY, 39, HalcyonSpire_Museum_EventScript_CuratorPost
	msgbox HalcyonSpire_Museum_Text_Curator, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_CuratorPost::
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Museum_EventScript_CuratorSeal
	msgbox HalcyonSpire_Museum_Text_CuratorBurn, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_CuratorSeal::
	msgbox HalcyonSpire_Museum_Text_CuratorSeal, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Kid::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Museum_EventScript_Kid_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Museum_EventScript_Kid_Seal2  @ requiem2
	msgbox HalcyonSpire_Museum_Text_Kid, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Teacher::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Museum_EventScript_Teacher_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Museum_EventScript_Teacher_Seal2  @ requiem2
	msgbox HalcyonSpire_Museum_Text_Teacher, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Survivor::
	goto_if_set FLAG_REQUIEM_BURN, HalcyonSpire_Museum_EventScript_Survivor_Burn2  @ requiem2
	goto_if_set FLAG_REQUIEM_SEAL, HalcyonSpire_Museum_EventScript_Survivor_Seal2  @ requiem2
	msgbox HalcyonSpire_Museum_Text_Survivor, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_ExhibitFounding::
	msgbox HalcyonSpire_Museum_Text_ExhibitFounding, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_ExhibitCore::
	msgbox HalcyonSpire_Museum_Text_ExhibitCore, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_ExhibitNight::
	msgbox HalcyonSpire_Museum_Text_ExhibitNight, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_ExhibitRenewal::
	msgbox HalcyonSpire_Museum_Text_ExhibitRenewal, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_ExhibitGarden::
	msgbox HalcyonSpire_Museum_Text_ExhibitGarden, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_ExhibitDirector::
	msgbox HalcyonSpire_Museum_Text_ExhibitDirector, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_Plaque::
	msgbox HalcyonSpire_Museum_Text_Plaque, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_Statue::
	msgbox HalcyonSpire_Museum_Text_Statue, MSGBOX_SIGN
	end

HalcyonSpire_Museum_EventScript_Model::
	msgbox HalcyonSpire_Museum_Text_Model, MSGBOX_SIGN
	end

HalcyonSpire_Museum_Text_Guide:
	.string "Welcome to the MUSEUM OF RENEWAL!\n"
	.string "The upstairs gallery is closed\l"
	.string "for the ceremony.$"

HalcyonSpire_Museum_Text_GuidePost:
	.string "The upstairs was never a gallery.\n"
	.string "The stairs go up the MERIDIAN, the\l"
	.string "old siren mast. It's open now.$"

HalcyonSpire_Museum_Text_CuratorBurn:
	.string "I wrote every caption in here.\n"
	.string "Now I let people climb the stairs\l"
	.string "I kept locked.\p"
	.string "The ELITE FOUR went up last night.\n"
	.string "So did someone in handcuffs.$"

HalcyonSpire_Museum_Text_CuratorSeal:
	.string "The inquiry asked for my captions.\n"
	.string "All of them. I gave them the stairs\l"
	.string "instead.\p"
	.string "The ELITE FOUR are up there giving\n"
	.string "statements. And the DIRECTOR, with\l"
	.string "his daughter.$"

HalcyonSpire_Museum_Text_Curator:
	.string "Every exhibit here was approved by\n"
	.string "HALCYON's history committee.\p"
	.string "History is far too important to\n"
	.string "leave to historians.$"

HalcyonSpire_Museum_Text_Kid:
	.string "The CORE model lights up when you\n"
	.string "press the button! Then it goes\l"
	.string "dark. Then the DIRECTOR appears!$"

HalcyonSpire_Museum_Text_Teacher:
	.string "Children, quiet please. We're\n"
	.string "here to learn the right answers.$"

HalcyonSpire_Museum_Text_Survivor:
	.string "That painting shows the night of\n"
	.string "the CORE. It's all wrong.\p"
	.string "The sky wasn't orange. It was\n"
	.string "white. Pure white. Then silence.\p"
	.string "I was there. They weren't.$"

HalcyonSpire_Museum_Text_ExhibitFounding:
	.string "“THE FOUNDING: Cinderhall grows\n"
	.string "around the great CORE, a gift of\l"
	.string "HALCYON engineering.”$"

HalcyonSpire_Museum_Text_ExhibitCore:
	.string "“THE CORE: Clean power for every\n"
	.string "home, for forty years.”$"

HalcyonSpire_Museum_Text_ExhibitNight:
	.string "“THE INCIDENT: A tragic failure,\n"
	.string "caused by human error on the\l"
	.string "night shift.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Someone has scratched a word into\n"
	.string "the frame: LIARS.$"

HalcyonSpire_Museum_Text_ExhibitRenewal:
	.string "“RENEWAL: HALCYON steps in to\n"
	.string "rebuild, at no cost to the city.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}In the corner, a tiny line of\n"
	.string "print: “Land titles transferred\l"
	.string "to HALCYON INDUSTRIES.”$"

HalcyonSpire_Museum_Text_ExhibitGarden:
	.string "“THE FUTURE: Towers, gardens and\n"
	.string "light, from the SPIRE to the sea.”$"

HalcyonSpire_Museum_Text_ExhibitDirector:
	.string "A portrait of DIRECTOR AUREL THANE,\n"
	.string "smiling, cutting a ribbon.\p"
	.string "The plaque reads: “He never gave\n"
	.string "up on Cinderhall.”$"

HalcyonSpire_Museum_Text_Plaque:
	.string "A list of the night shift's names,\n"
	.string "under the heading “RESPONSIBLE.”\p"
	.string "{COLOR BLUE}{SHADOW LIGHT_BLUE}Your family name is on it.$"

HalcyonSpire_Museum_Text_Statue:
	.string "A bronze statue of the DIRECTOR\n"
	.string "holding up a tiny city.$"

HalcyonSpire_Museum_Text_Model:
	.string "A scale model of the new\n"
	.string "Cinderhall. Every building wears\l"
	.string "the HALCYON logo.$"

@ >>> requiem towns 2
@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)

HalcyonSpire_Museum_EventScript_Kid_Burn2::
	msgbox HalcyonSpire_Museum_Text_KidBurn2, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Kid_Seal2::
	msgbox HalcyonSpire_Museum_Text_KidSeal2, MSGBOX_NPC
	end

HalcyonSpire_Museum_Text_KidBurn2:
	.string "The CORE model doesn't light up\n"
	.string "anymore. Somebody pulled the\l"
	.string "plug. Mom says good.$"

HalcyonSpire_Museum_Text_KidSeal2:
	.string "The CORE model has a new button!\n"
	.string "It shows the night as it really\l"
	.string "was. Then four hundred and twelve\l"
	.string "lights.$"


HalcyonSpire_Museum_EventScript_Teacher_Burn2::
	msgbox HalcyonSpire_Museum_Text_TeacherBurn2, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Teacher_Seal2::
	msgbox HalcyonSpire_Museum_Text_TeacherSeal2, MSGBOX_NPC
	end

HalcyonSpire_Museum_Text_TeacherBurn2:
	.string "Children, gather round. Today we\n"
	.string "are here to learn the right\l"
	.string "questions.$"

HalcyonSpire_Museum_Text_TeacherSeal2:
	.string "Children, gather round. Today we\n"
	.string "read the names. All of them. Take\l"
	.string "your time.$"


HalcyonSpire_Museum_EventScript_Survivor_Burn2::
	msgbox HalcyonSpire_Museum_Text_SurvivorBurn2, MSGBOX_NPC
	end

HalcyonSpire_Museum_EventScript_Survivor_Seal2::
	msgbox HalcyonSpire_Museum_Text_SurvivorSeal2, MSGBOX_NPC
	end

HalcyonSpire_Museum_Text_SurvivorBurn2:
	.string "The painting's gone. Burned, with\n"
	.string "half the museum's lies. I came to\l"
	.string "see the empty wall.\p"
	.string "It's the truest thing in here.$"

HalcyonSpire_Museum_Text_SurvivorSeal2:
	.string "They asked me to tell what I saw\n"
	.string "that night, for the new exhibit.\l"
	.string "White. Then silence.\p"
	.string "This time they wrote down every\n"
	.string "word.$"

@ <<< requiem towns 2
