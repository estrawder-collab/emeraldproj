# Ashen Requiem: the male player's own sprites

Original art for the male protagonist (no Brendan pixels). The overworld sheets are drawn in the vanilla palette slots, so the overworld
palettes `gen_player_look.py` writes still apply. The two battle pictures share their own palette, written by
`install_front.py` (`gen_player_look.py` leaves that file alone). Every male player sheet is now his own.

| File in the game | Source here | How it's made |
|---|---|---|
| `graphics/trainers/front_pics/brendan.png` (64x64) and `graphics/trainers/palettes/brendan.pal` | `front_source.png`, `install_front.py` | The finished picture (made with Seele's sprite generator, 15 colours). The script fixes the colour order and writes the picture and the trainer palette |
| `graphics/trainers/back_pics/brendan.png` (64x256, 4 frames) | `backpic.py` | Drawn at 64x64 per frame to match the front picture (hair, goggle strap, scarf, coat, ember strap), in the palette `install_front.py` writes |
| `graphics/object_events/pics/people/brendan/walking.png` (9 frames, 16x32) | `ow.py` | Hand-placed frames: down, up, left standing; legs redrawn for the steps |
| `graphics/object_events/pics/people/brendan/running.png` (9 frames, 16x32) | `ow.py` | The walk frames with a longer stride, a lean and the scarf streaming back |
| `.../brendan/mach_bike.png` (9), `acro_bike.png` (27), `surfing.png` (6), `underwater.png` (4), `fishing.png` (12), `field_move.png` (5), `watering.png` (6), `decorating.png` (1) | `more.py` | Composed from the standing frames in `ow.py` plus props drawn in code (bikes, rod, watering can). Run `python3 more.py <brendan.pal> <output folder>` |

The Mach Bike has an ember frame and the Acro Bike an ash-grey one. Frame orders follow the vanilla sheets (see the
comments in `more.py`). The diving sprite is a dark silhouette, as vanilla's is.

Overworld frame order (both sheets): down, up, left, down step 1, down step 2, up step 1, up step 2, left step 1,
left step 2. Right is the left frames mirrored by the game.
