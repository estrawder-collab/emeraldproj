@ Ashen Requiem postgame: the flooded mouth of the CORE's old cooling intake (own layout, gen_intake_underwater.py).
@ Surfacing here comes up inside the Sunken Intake.
SunkenIntake_Underwater_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, SunkenIntake_Underwater_OnResume
	map_script MAP_SCRIPT_ON_LOAD, SunkenIntake_Underwater_OnLoad
	.byte 0

SunkenIntake_Underwater_OnResume:
	setdivewarp MAP_SUNKEN_INTAKE, 15, 16
	end

SunkenIntake_Underwater_OnLoad:
	end
