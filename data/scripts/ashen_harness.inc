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
