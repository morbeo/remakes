# Arctic Adventure: research notes

Design brief for the Polar Delve remake. Sources are listed at the end; anything marked *(guess)* is not confirmed by a source.

## 1. Overview

| | |
| --- | --- |
| Title | Arctic Adventure (working title *Journey to the Center of the Earth*) [W][M] |
| Released | 9 October 1991 [W][3DR] |
| Developer / designer | George Broussard; credited to Micro F/X Software, published by Apogee [CDG][M] |
| Platforms | DOS; Windows and macOS re-release on Steam (2015) and in the 3D Realms Anthology (2014) [W] |
| Engine | FAST (Fluid Animation Software Technology), shared with *Pharaoh's Tomb* [W][3DR] |
| Distribution | Shareware: Volume 1 free, Volumes 2-4 sold. Freeware since 20 March 2009 [W][CDG] |

- Sequel to *Pharaoh's Tomb* (1990), set six months later. Nevada Smith follows a Viking cave map, torn into four pieces, to the Arctic [CDG][M].
- Core loop: choose a cave on an overworld map, then clear a single-screen room. Jump over or shoot the creatures, dodge traps, break ice blocks with pickaxes, grab treasure and reach the exit. Some caves give out keys or a boat that open other caves on the map. The 20th cave opens last, and its map quarter ends the volume [W][M].
- Sources describe it as "virtually identical to Pharaoh's Tomb" apart from the overworld map [CDG][W].

## 2. Controls

**Original** [LM][M]

| Action | Default | Notes |
| --- | --- | --- |
| Walk | Left / Right arrows | No "up" walk; movement is horizontal only |
| Jump | Space | |
| Fire revolver | F (also Z or M with arrows) | Three keyboard layouts selectable; joystick supported |
| Pause | P | |
| Save / load | Map screen only, one slot | No confirmation, so it is easy to overwrite [MR] |
| Cheat | M + F + X together | Gives keys, boat, unlimited ammo and pickaxes [CDG] |

- Pickaxe use: sources say pickaxes break ice blocks but not whether that needs a key or happens on contact *(guess: on contact, while you have pickaxes, as in other FAST games)*.

**Proposed mapping (matches the remake)**

| Action | Keyboard | Touch |
| --- | --- | --- |
| Walk | Arrows / A D | D-pad |
| Jump | Space, Z, Up | Jump button |
| Fire | X, F, Ctrl | Fire button |
| Tool | C, V, Shift | Tool button |
| Pause | P, Esc | Pause button |

- Mouse: menus and map selection only. Gamepad via the Gamepad API would be a nice extra.

## 3. Mechanics

**Player**
- Instant death on contact with any enemy or trap; there is no health bar (as in Pharaoh's Tomb) [PT].
- Lives: sources disagree. MobyGames and Lazy Mutt say five, Wikipedia and Classic DOS Games say infinite [M][LM][W][CDG]. See open questions.
- Weapon: a .38 revolver from "Dr. Jones" with limited ammo, refilled by pickups in the caves [W][M].

**Items**

| Item | Effect | Source |
| --- | --- | --- |
| Ammo | Refills the revolver | [M] |
| Pickaxe | Breaks one ice block; each cave needs a set number to finish | [M][MR] |
| Key | Unlocks a gated cave on the map | [W][M] |
| Boat | Opens the lake caves on the map | [W][M] |
| Treasure / bonus items | Score ("increase your wealth") | [3DR] |
| Map quarter | Found in cave 20; collecting it ends the volume | [W] |

- Pharaoh's Tomb point rules, not confirmed for Arctic Adventure: 100 coins give an extra life, five idols give 50,000, and some bricks hide bonuses when hit from below [PT].

**Enemies and hazards** [3DR][M][LM][MR]
- Enemies: yetis (abominable snowmen) and penguins, "and others". They walk **fixed patterns**, so you can shoot them or time a jump past them.
- Hazards: freezing water, spike pits, rolling snowballs or boulders, falling icicles or stalactites, stalagmites, slippery ice floors and hidden traps, which reviews say are often found too late.

**Bonus rooms**
- Some caves have a pipe or drain. Going down it leads to treasure rooms; Wikipedia says it unlocks four random bonus levels [W][M][MR].

**Scoring**
- Exact point values are not documented in the sources found. The main menu has a top-five high-score table [M].

## 4. Feel

- FAST moves objects by rectangular bounding regions rather than pixel-exact sprites, and was sold as flicker-free [PT][3DR]. Collision is box-based and forgiving at the edges *(guess for the exact boxes)*.
- Ice floors make you slide; reviewers say you must predict where you will stop [LM].
- Nevada always faces left or right; a reviewer wanted more animation [MR].
- Single static screen, so there is no camera. Enemy patterns are predictable, and difficulty comes from trap placement and knowing the layout.
- Jump arc, run speed and slide distance are undocumented. Measuring them in DOSBox (frame-stepping a longplay) would settle them.

## 5. Structure

- 4 volumes x 20 caves = 80 single-screen levels [W][3DR].
- Each volume starts on an overworld map, and caves can be played in any order, subject to keys and the boat. Cave 20 stays locked until the rest are cleared. Cleared caves show "Done" and cannot be replayed [W][M].
- Bonus treasure rooms are reached through pipes [W][M].
- Save: one slot, only on the map screen. Pharaoh's Tomb had nine [M][MR].
- Difficulty: harder than Pharaoh's Tomb, with plenty of trial and error [CDG][LM].
- Ending: hints at a hunt for lost African diamond mines, but no sequel was made [W].

## 6. Presentation

- CGA mode 04h: 320x200, 4 colours [CDG]. The palette is described as blue, white and pink, which suits the Arctic setting [MR] *(probably the cyan/magenta/white CGA palette)*.
- Cave walls are built from patterned blocks. The developer hid initials and a cheat hint in the block layouts [M].
- Sound: PC-speaker beeps and effects, no music during play noted [M][MR].

## 7. Remake notes

- **Keep:** single-screen rooms, instant-death traps, fixed enemy patterns, a slippery-ice feel, limited ammo and pickaxe tools, treasure for score, and the 4-colour CGA look with PC-speaker-style sound.
- **Worth adding:** an overworld map with free cave order, with keys and a boat gating some caves; a final locked cave; optional pipe bonus rooms.
- **Modernise:** autosave, or save anywhere on the map with a confirmation prompt; instant room retry; touch pad; a colour-blind-safe palette option; reduced flashing. Signpost hidden traps a little more fairly than the original did.
- **Legal:** the freeware release does not make the assets or name free to reuse. Keep the original name (Polar Delve), original sprites, sounds and level layouts, and avoid "Nevada Smith", the Dr. Jones revolver story and the Apogee or 3D Realms marks.

## 8. Gaps (Polar Delve vs. the original)

Based on `arctic-adventure/README.md` and a skim of `index.html`.

| Original | Polar Delve |
| --- | --- |
| 80 caves (4 x 20), overworld map, free order | 10 caves, unlocked in order from a title-card list |
| Keys and a boat unlock caves on the map | Keys open locked doors inside a cave; no boat |
| Revolver with ammo | Spears (3 per pickup) |
| Pickaxes break ice blocks | Pickaxes break cracked ice, used with a separate button (a reasonable split) |
| Yetis, penguins, rolling snowballs | Penguins, polar bears, bats, spiders and shootable icicles; no rolling snowballs or yetis |
| Horizontal movement and jump only (no ladders mentioned) | Ladders and climbing, plus jump-through ice ledges *(original unknown)* |
| Exit after clearing blocks | An igloo exit worth 1000 |
| Pipe bonus rooms | None |
| Map quarter ends the volume | Final "Viking Hoard" cave |
| Five or infinite lives; one save slot on the map | 3 lives, extra life every 10,000 points and 1UP pickups; progress and best score in localStorage |
| CGA 4-colour, 320x200 | 20x12 tiles of 16 px (320x192), drawn pixel art; check that the palette stays near 4 colours |

## 9. Open questions

- Lives: five [M][LM] or infinite [W][CDG]? Possibly infinite in the registered or later version and five in v1.0 *(guess)*.
- Exact point values, ammo per pickup and pickaxes per pickup.
- What the exit looks like: an opening, a door, or the room edge? Do keys open in-cave doors as well as map gates?
- Whether the bonus rooms are four random rooms [W] or fixed treasure rooms per pipe [M].
- Whether there are ladders or elevators (Pharaoh's Tomb had moving platforms and elevators [PT]).
- Jump height and width in tiles, and how far you slide on ice.
- v1.0 (Micro F/X) vs v2.0 (Apogee) differences [CDG].

## 10. Sources

- [W] Wikipedia, Arctic Adventure: https://en.wikipedia.org/wiki/Arctic_Adventure_(video_game)
- [M] MobyGames, Arctic Adventure: https://www.mobygames.com/game/716/arctic-adventure/
- [MR] MobyGames reviews: https://www.mobygames.com/game/716/arctic-adventure/reviews/
- [CDG] Classic DOS Games: https://www.classicdosgames.com/game/Arctic_Adventure.html
- [3DR] 3D Realms catalogue: https://archive.3drealms.com/catalog/arctic-adventure_41
- [LM] Lazy Mutt Games: https://lazymuttgames.com/dosgames/Artic-Adventure-1-1991/
- [PT] Wikipedia, Pharaoh's Tomb: https://en.wikipedia.org/wiki/Pharaoh%27s_Tomb
- Playable archive (for measuring feel): https://archive.org/details/msdos_Arctic_Adventure_1991
