@ Ashen Requiem: coordinates for the Elite rooms' own floor plan (tools/ashen/gen_league_rooms.py).
PokemonLeague_EliteFour_SetAdvanceToNextRoomMetatiles::
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	setmetatile 8, 1, METATILE_EliteFour_OpenDoor_Frame, FALSE
	setmetatile 8, 2, METATILE_EliteFour_OpenDoor_Opening, FALSE
	setmetatile 0, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 1, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 2, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 3, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 4, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 5, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 6, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 10, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 11, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 12, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 13, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 14, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 15, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 16, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	special DrawWholeMapView
	return

PokemonLeague_EliteFour_EventScript_WalkInCloseDoor::
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp6
	waitmovement 0
	playse SE_TRUCK_DOOR
	setmetatile 7, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 8, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 9, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 7, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 8, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 9, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	special DrawWholeMapView
	return

@ Essentially unused, only necessary when re-entering an Elite Four room after defeating the member, which isnt normally possible
PokemonLeague_EliteFour_EventScript_ResetAdvanceToNextRoom::
	setmetatile 8, 1, METATILE_EliteFour_OpenDoor_Frame, FALSE
	setmetatile 8, 2, METATILE_EliteFour_OpenDoor_Opening, FALSE
	setmetatile 7, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 8, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 9, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 7, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 8, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 9, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 0, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 1, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 2, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 3, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 4, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 5, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 6, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 10, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 11, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 12, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 13, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 14, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	setmetatile 15, 2, METATILE_EliteFour_RightSpotlightOff, TRUE
	setmetatile 16, 2, METATILE_EliteFour_LeftSpotlightOff, TRUE
	return

PokemonLeague_EliteFour_EventScript_CloseDoor::
	setmetatile 7, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 8, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 9, 18, METATILE_EliteFour_EntryDoor_ClosedTop, TRUE
	setmetatile 7, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 8, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	setmetatile 9, 19, METATILE_EliteFour_EntryDoor_ClosedBottom, TRUE
	return
