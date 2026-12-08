# Trainer slots used by Ashen Requiem

Free slots ran out at 863. New trainers recycle unused vanilla Hoenn trainers: the vanilla constant
keeps its number (vanilla scripts still compile), its party in `src/data/trainers.party` is replaced,
and an alias in `include/constants/opponents.h` gives it a readable name. Never recycle a trainer that
appears in `gRematchTable` (src/battle_setup.c) or a gym-leader slot.

| Slot | Alias / name | Where |
| --- | --- | --- |
| 855-857 | TRAINER_CORIN_PIER_* | Saltgate pier |
| 858 | TRAINER_DEX_HARROW_1 | Saltgate gym |
| 859-861 | TRAINER_SMUGGLER_BOONE/RIKA/TACK | Saltgate Docks |
| 862-863 | TRAINER_DOCKHAND_MAEVE/OTTO | Saltgate gym |
| TRAINER_KALEB | TRAINER_RAILBRIDGE_KALEB | Old Rail Bridge |
| TRAINER_TIMMY | TRAINER_RAILBRIDGE_TIMMY | Old Rail Bridge |
| TRAINER_JOSEPH | TRAINER_RAILBRIDGE_JOSEPH | Old Rail Bridge |
| TRAINER_EDWARD | TRAINER_RAILBRIDGE_EDWARD | Old Rail Bridge |
| TRAINER_DALE | TRAINER_RAILBRIDGE_DALE | Old Rail Bridge |
| TRAINER_JACLYN | TRAINER_RUSTLINE_DEPOT_GUARD | Rustline depot door |
| TRAINER_ALYSSA | TRAINER_RUSTLINE_ASSESSOR | Rustline rail car |
| TRAINER_KIRK | TRAINER_RUSTLINE_GYM_KIRK | Rustline gym |
| TRAINER_SHAWN | TRAINER_RUSTLINE_GYM_SHAWN | Rustline gym |
| TRAINER_BEN | TRAINER_RUSTLINE_GYM_BEN | Rustline gym |
| TRAINER_VIVIAN | TRAINER_RUSTLINE_GYM_VIVIAN | Rustline gym |
| TRAINER_ANGELO | TRAINER_NADIA_KURZ_1 | Rustline gym leader |
| TRAINER_DEREK | TRAINER_WITHERED_DEREK | Withered Walk |
| TRAINER_BRANDI | TRAINER_WITHERED_BRANDI | Withered Walk |
| TRAINER_MELINA | TRAINER_WITHERED_MELINA | Withered Walk |
| TRAINER_AISHA | TRAINER_WITHERED_AISHA | Withered Walk |
| TRAINER_CLARK | TRAINER_GARDENSHADE_CLARK | Gardenshade |
| TRAINER_DAWSON | TRAINER_GARDENSHADE_DAWSON | Gardenshade |
| TRAINER_JARED | TRAINER_GARDENSHADE_GYM_JARED | Gardenshade gym |
| TRAINER_FLINT | TRAINER_GARDENSHADE_GYM_FLINT | Gardenshade gym |
| TRAINER_ASHLEY | TRAINER_GARDENSHADE_GYM_ASHLEY | Gardenshade gym |
| TRAINER_EDWARDO | TRAINER_GARDENSHADE_GYM_ROSA | Gardenshade gym |
| TRAINER_DARIUS | TRAINER_GARDENSHADE_GYM_DARIUS | Gardenshade gym |
| TRAINER_HUMBERTO | TRAINER_FERN_OKONKWO_1 | Gardenshade gym leader |
| TRAINER_CELINA | TRAINER_GLASS_CELINA | Glassfields |
| TRAINER_BEAU | TRAINER_GLASS_BEAU | Glassfields |
| TRAINER_HEIDI | TRAINER_GLASS_HEIDI | Glassfields |
| TRAINER_BECKY | TRAINER_GLASS_BECKY | Glassfields |
| TRAINER_BRYAN | TRAINER_GLASS_BRYAN | Glassfields |
| TRAINER_BRANDEN | TRAINER_GLASS_BRANDEN | Glassfields |
| TRAINER_GRUNT_MT_CHIMNEY_1 | TRAINER_FURNACE_CREW_1 | Furnace Tunnels |
| TRAINER_GRUNT_JAGGED_PASS | TRAINER_FURNACE_CREW_2 | Furnace Tunnels |
| TRAINER_GRUNT_MT_CHIMNEY_2 | TRAINER_FURNACE_GUARD | Furnace Tunnels |
| TRAINER_TABITHA_MT_CHIMNEY | TRAINER_FURNACE_VOSS | Furnace Tunnels boss (Voss again) |
| TRAINER_COLE | TRAINER_KILN_GYM_COLE | Kiln gym |
| TRAINER_GERALD | TRAINER_KILN_GYM_GERALD | Kiln gym |
| TRAINER_AXLE | TRAINER_KILN_GYM_AXLE | Kiln gym |
| TRAINER_DANIELLE | TRAINER_KILN_GYM_DANIELLE | Kiln gym |
| TRAINER_JACE | TRAINER_KILN_GYM_JACE | Kiln gym |
| TRAINER_KEEGAN | TRAINER_KILN_GYM_KEEGAN | Kiln gym |
| TRAINER_JEFF | TRAINER_KILN_GYM_JEFF | Kiln gym |
| TRAINER_ELI | TRAINER_KILN_GYM_ELI | Kiln gym |
| TRAINER_MAXIE_MT_CHIMNEY | TRAINER_BRAM_HOLLOWAY_1 | Kiln gym leader |
