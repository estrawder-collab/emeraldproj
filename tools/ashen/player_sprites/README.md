# Ashen Requiem: the male player's own sprites

Original art for the male protagonist (no Brendan pixels). Each file is drawn in the vanilla palette slots, so the
palettes `gen_player_look.py` writes still apply, and the sprites that are still Brendan's (bike, surf, field move,
fishing, watering, decorating, underwater) keep working beside them until they are redrawn.

| File in the game | Source here | How it's made |
|---|---|---|
| `graphics/trainers/front_pics/brendan.png` (64x64) | `front64.txt` | Hand-finished pixel grid, one letter per pixel |
| `graphics/trainers/back_pics/brendan.png` (64x256, 4 frames) | `backpic.py` | Back view drawn as shapes, cel-shaded and reduced to 64x64 per frame |
| `graphics/object_events/pics/people/brendan/walking.png` (9 frames, 16x32) | `ow.py` | Hand-placed frames: down, up, left standing; legs redrawn for the steps |
| `graphics/object_events/pics/people/brendan/running.png` (9 frames, 16x32) | `ow.py` | The walk frames with a longer stride, a lean and the scarf streaming back |

Overworld frame order (both sheets): down, up, left, down step 1, down step 2, up step 1, up step 2, left step 1,
left step 2. Right is the left frames mirrored by the game.
