@ Ashen Requiem postgame: the flooded mouth of the CORE's old cooling intake (Underwater Seafloor Cavern layout).
@ Surfacing here comes up inside the Sunken Intake.
SunkenIntake_Underwater_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, SunkenIntake_Underwater_OnResume
	map_script MAP_SCRIPT_ON_LOAD, SunkenIntake_Underwater_OnLoad
	.byte 0

SunkenIntake_Underwater_OnResume:
	setdivewarp MAP_SUNKEN_INTAKE, 10, 17
	end

@ No submarine here: rock where vanilla docked Team Aqua's sub
SunkenIntake_Underwater_OnLoad:
	setmetatile 5, 3, METATILE_Underwater_RockWall, TRUE
	setmetatile 6, 3, METATILE_Underwater_RockWall, TRUE
	setmetatile 7, 3, METATILE_Underwater_RockWall, TRUE
	setmetatile 8, 3, METATILE_Underwater_RockWall, TRUE
	setmetatile 5, 4, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 6, 4, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 7, 4, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 8, 4, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 5, 5, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 6, 5, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 7, 5, METATILE_Underwater_FloorShadow, FALSE
	setmetatile 8, 5, METATILE_Underwater_FloorShadow, FALSE
	end
