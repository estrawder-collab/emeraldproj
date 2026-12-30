# Ashen Requiem: graphics notes (short version)

The art side of Ashen Requiem, a story ROM hack on pokeemerald-expansion 1.17.3 by Demon_Quingar91. It's for planning or
making new GBA art. The full engineering notes are in CLAUDE.md in the repo.

## The look
Cinderhall is a region burned eight years ago when a reactor called the Core failed at 03:12. The colours are ash, ember
and parchment. Blue and teal are kept for the Halcyon corporation.

| Use | Colour (RGB) |
|---|---|
| Parchment (every text box, window fill and menu fill) | 246,238,218; lighter 248,240,222 |
| Ink (body text) | warm charcoal 78,64,58, shadow 214,200,186 |
| Ember (accents, highlights, cursors) | 200,96,48 / 222,108,40 / light 248,170,92 |
| Deep ember / maroon | 150,64,34 |
| Warm ash (panels, frames) | 146,122,104 / 126,106,92 / 116,98,86 |
| Charcoal (title bars, dark frames) | 66,52,46 / 50,40,36 / 34,28,26 |
| Halcyon (corporate villain) | steel, corporate teal, white; mark = sun over waves in a ring |
| Covenant (fire cult) | ash-grey robes, ember sash; mark = the Covenant sigil |
| Lantern Press (resistance newspaper) | ink navy, parchment |

Two colour rules stay cool on purpose: the male gender symbol, and a nature's lowered stat (slate blue).

## GBA rules every new picture must follow
- 4bpp: 16 colours per palette, and index 0 is transparent. That leaves 15 real colours, and the first colour in the PNG
  palette is the transparent one.
- Pixel art at native size: no anti-aliasing, no gradients, no semi-transparent pixels. Gen 3 style is a 1 px dark
  outline with 2-3 shades per material.
- A PNG whose palette is loaded with `sizeof()` must keep its vanilla palette length. A 256-colour PNG can overwrite
  other palettes (this turned the starter screen's label black once).
- Tiles are 8x8. A map metatile is 16x16: 2x2 tiles, two layers, and each tile picks one of the tileset's palettes.

| Kind of art | Size / layout |
|---|---|
| Overworld person | 16x32 frames, 9 in a row (144x32): down, up, left standing, then 2 walk frames each for down, up and left (right is left mirrored) |
| Big overworld sprite | 32x32 frames |
| Follower POKéMON | 32x32 frames, 6 in a row (192x32) |
| Trainer front picture | 64x64, one frame |
| Player back picture | 64x64 frames, 4 stacked (64x256) |
| POKéMON front | 64x64, 2 frames stacked (64x128); party icon 32x32 x2 |
| Item icon | 24x24 |
| Map tileset palettes | primary 0-5 (General: shared by every outdoor map), secondary 6-12 (one per town style) |

## How colour reaches the screen
- **Map tints** (`GetAshenTint`, src/fieldmap.c): each map recolours its tileset palettes at load. The settings are
  saturation and per-channel multipliers out of 256. WITHERED dry brown {200, 250, 205, 170} on the burn-zone maps, a
  partial strength on the edge towns (Old Rail Bridge 80/256, Rustline 160/256), none in the Halcyon Spire. After the
  ending choice: ASH grey (Burn) or half strength (Seal). Others: MEMORY sepia, MIRE, EMBER, STORM, MEMORIAL bronze,
  SALT, LAMPLIT (indoors at night).
  **So draw tiles in clean colour.** Don't pre-brown them, or the burn zone goes muddy twice over.
- **Day/night**: evening is an ember blend, night is dark. A colour with its light bit set (a `.pla` file next to the
  `.pal`) brightens towards a warm light at night instead of darkening: that's how windows and lamps glow.
- **Townsfolk** (NPC_1-4 palettes) swap to ash versions on burn-zone maps (`AshenObjectPalette`).
- **Battle scenes** take the tint of the map the battle started on.

## Palette tags in use (overworld sprites)
0x1170 Wren, 0x1171 Corin, 0x1172 Ilse, 0x1173 Mara, 0x1174 Maelis, 0x1175 Aurel, 0x1176 nurse/medic, 0x1177 clerk,
0x1178 raft, 0x1179 emote bubbles, 0x117A flames/candles/sirens, 0x117B embers, 0x117C ash footprints, 0x117D fireflies,
0x117E shiny glint, 0x117F Geiger marks, 0x1180 moon glints, 0x1181 scorched POKéMON, 0x1182 chimney smoke,
0x1183 leaves, 0x1184 heat shimmer, 0x1185 neon, 0x1186 quest "!", 0x1187 autosave badge, 0x1188 not-caught mark,
0x1189 unbeaten-trainer pip, 0x118A Mom/Dad, 0x118B the COVENANT robes (gen_covenant_robes.py), 0x118C-0x11A6 the
leaders' / Elites' / bosses' map sprites and the HALCYON / Covenant uniforms (gen_ow_match.py). **0x11A7+ are free.** There are only 16 sprite palette slots on screen at once, so share a palette
where you can.

Decorative sprites (0x117B-0x1185) are capped: they only spawn with 46 or fewer of the 64 sprite slots in use, and are
removed above 50. Any new decorative sprite must use the same budget.

## Where the art lives (generator scripts in tools/ashen/)
Almost all art is made by re-runnable Python generators, not hand-edited files. Many start from a git revision of the
vanilla file, so re-running them doesn't stack changes.
- **Characters**: `gen_cast_sprites.py` + `gen_cast_portraits.py` (Wren, Corin, Ilse, Mara, Maelis, Aurel: recoloured
  vanilla bases + hand pixel edits), `gen_npc_portraits.py` (leaders, Elites, bosses), `gen_trainer_pics.py` (41 generic
  trainer pictures by colour family), `gen_ow_match.py` (map sprites in their battle pictures' colours: the four shared
  NPC palettes get gen_trainer_pics' town rule, each recoloured leader / Elite / boss and the faction uniforms get a sprite
  of their own in a FireRed-only graphics id), `gen_townsfolk.py`, `gen_clinic_people.py`, `gen_alt_look.py` (the GO-GOGGLES
  alternate player look), `gen_cine_riders.py` (the intro/credits bike riders + Town Map heads).
- **UI**: `gen_ui_theme.py` (window frames, party, summary, bag, battle text box: HSV remap cool -> warm), `gen_text_tint.py`
  (ink + parchment fill), `gen_battle_menu.py`, `gen_battle_hud.py` (HP boxes), `gen_dex_screens.py`, `gen_box_wallpapers.py`,
  `gen_party_bg.py` (charred-ash pattern, also behind the move relearner and the egg hatch), `gen_stat_editor_theme.py`,
  `gen_screen_polish.py` (berry tag, summary fills), `gen_map_popups.py`, `gen_mugshots.py` (VS bands), `gen_transitions.py`,
  `gen_type_icons.py`, `gen_item_icons.py` (24x24 icons drawn from shapes), `gen_badges.py`, `gen_title.py`,
  `gen_summary_kit_page.py` (the summary's BATTLE FILE page tilemap, cut from the MOVES page's).
- **Battle forms**: `species/gimmick_forms/gen.py` (the four Megas and four Gigantamax forms of Cinderhall species:
  64x64 front + back on one 15-colour palette, shiny follows the base's shiny; drafts in `gimmick_forms/src/`).
- **World**: town/route generators (`gen_saltgate.py`, `gen_rustline.py`, ...), `gen_ruins.py` -> `gen_boards.py` ->
  `gen_scars.py` (wrecked buildings, boarded doors, burn scars), `gen_window_lights.py` (lit windows + street lamps),
  `gen_halcyon_logo.py` -> `gen_roof_colors.py` -> `gen_house_weather.py` -> `gen_gym_exterior.py`, `gen_gym_statues.py`
  (braziers), `gen_flames.py`, `gen_field_objects.py` (item satchel, charred bush, slag rocks), `gen_raft_sprite.py`,
  `gen_weather_fx.py`, `gen_field_fx.py`, `gen_battle_bgs.py`, `gen_region_map.py`.
- **Helpers**: `tsedit.py` (add tiles/metatiles to a tileset), `render_map.py` (layout to PNG; set `ASHEN_TINT=...` to
  preview a tint), `dedupe_tiles.py` (frees duplicate tiles in a full tileset).

## Run-order rules (the ones that bite)
- **The player art is original now** (round 40): the storm trainer and the ember girl, hand-built on the Ace Trainer M/F
  overworld frames (at most 20 px tall), battle pictures from Retro Diffusion drafts + hand edits, plus a GO-GOGGLES
  alternate copy of every sheet (`<name>_alt.png`). File names and constants still say BRENDAN / MAY. Do NOT re-run
  `gen_player_look.py`, `gen_bike_sprite.py`, `gen_fishing_art.py` or `gen_map_icons.py`: each rewrites player art from
  the old Brendan / May sheets. If one is needed for its other output, restore the player files from git afterwards
  (and re-run `gen_cine_riders.py` after `gen_map_icons.py`).
- Trainer and map generators write vanilla pictures/graphics back: re-run `gen_npc_portraits.py`,
  `gen_cast_sprites.py`, `gen_covenant_robes.py` and then `gen_ow_match.py` after any of them.
- New graphics ids can't go at the end of the list (saved VAR graphics would move): alias a FireRed-only id, as the
  robes and gen_ow_match.py do (the FRLG Pokemon dolls; check the id is unused in src/ and data/scripts first).
- Lit windows: clear the seam tiles -> `gen_window_lights.py` -> `gen_seam_tiles.py` -> `gen_border_subst.py` ->
  `gen_edge_extend.py` -> `restore_lost_metas.py` scan. `gen_seam_tiles` fills every free tile slot, so anything that
  needs tile room must run before it.
- Several tilesets are full (Glassfields, Brineworks, Lilycove/Spire): new art there has to reuse tiles or free some with
  `dedupe_tiles.py` first. Secondary tile slots 496-511 stay free (door animation frames).

## Bringing in art from AI tools (Seele, PixelLab, Retro Diffusion, ...)
1. Generate at the target size, or an exact 2x-4x of it, on a plain flat background, with no ground shadow or floor.
2. Scale down with nearest-neighbour only, then cut to 15 colours + a transparent background colour.
3. Sheets: every frame must sit inside its cell (16x32 people, 64x64 pictures) and stay aligned frame to frame (feet on
   the same row), or the walk cycle wobbles.
4. Keep the Gen 3 look: 1 px dark outline, few shades, nothing semi-transparent. Pick the palette from the table at the
   top, or let the burn-zone tint do the browning.
5. Hand the drafts over (the drafts folder on the PC, or attach them): fitting to the exact size, palette and frame layout,
   wiring them into the game and checking them headless is done on this side.

The protagonists' art followed this route (Retro Diffusion drafts, then fitting and hand edits), so new cast or NPC art
can too.
