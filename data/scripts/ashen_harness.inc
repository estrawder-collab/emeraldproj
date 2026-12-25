@ Ashen Requiem: test-harness scripts (hl.c `script N`, debug builds only call them)
EventScript_AshenHarnessHatchEgg::
	lockall
	giveegg SPECIES_TOGEPI
	getpartysize
	subvar VAR_RESULT, 1
	copyvar VAR_0x8004, VAR_RESULT
	special EggHatch
	waitstate
	releaseall
	end

@ hl.c `script 4`: plays the cry of the species in VAR_0x8004 with the music faded out (cry recordings)
EventScript_AshenHarnessPlayCry::
	lockall
	fadeoutbgm 0
	delay 30
	playmoncry VAR_0x8004, CRY_MODE_NORMAL
	waitmoncry
	delay 20
	fadeinbgm 0
	releaseall
	end
