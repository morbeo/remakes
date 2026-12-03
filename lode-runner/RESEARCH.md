# Lode Runner: research notes

Covers the 1983 original and the two Presage/Sierra sequels whose tools and terrain the remake (Gold Raid) borrows. Facts are cited in **Sources**; anything marked *(guess)* is unverified.

## Overview

| | Lode Runner | The Legend Returns | Lode Runner Online: The Mad Monks' Revenge |
| --- | --- | --- | --- |
| Year | 1983 (Apple II, 23 June) [1] | 1994 [3] | 1995 [3] |
| Developer | Doug Smith; published by Broderbund [1] | Presage Software; Sierra On-Line; designer Jake Hoelter [3] | Presage / Sierra [3] |
| Platforms | Apple II first; Atari 8-bit, VIC-20, C64, IBM PC; later Mac, NES (Hudson), Irem arcade, ZX Spectrum, MSX, Game Boy and more [1] | DOS, Windows, Mac; later Saturn, PlayStation [3] | Windows, Mac *(guess: Mac version also shipped)* |
| Levels | 150 boards + editor [1][2] | 150 single-player in 10 worlds, 30 two-player [3] | Adds levels and network play; "fixed many bugs and added gameplay features" [3] |

- Origins: a Commodore PET game "Suicide" (James Bratsanos), ported to Prime/VAX at the University of Washington as "Kong" with ASCII graphics; Smith rewrote it in 6502 assembly as "Miner"; Broderbund renamed it and paid an advance for animation and 150 levels [1].
- Core loop: a single-screen maze of bricks, ladders and hand-over-hand bars. Collect every chest of gold while guards chase you. You cannot jump; your only weapon is digging a hole in the brick beside you, which traps guards (or lets you drop through) and refills after a delay. When all gold is taken, hidden ladders appear; climb off the top of the screen to win the level [1][2].
- Top-selling US computer game of 1983; 3 million+ copies across versions by 1999 [1].

## Controls

Original (Apple II) [4]:

| Action | Keyboard | Joystick |
| --- | --- | --- |
| Up / left / down / right | I / J / K / L | stick |
| Dig left / right | U / O | button 0 / button 1 |
| Pause | Esc | |
| Suicide when stuck | Ctrl-A | |
| Keyboard / joystick | Ctrl-K / Ctrl-J | |
| Quit to demo | Ctrl-R | |
| Sound, game speed up/down, flip joystick axes | Ctrl keys (exact letters illegible in the OCR) | |

IBM PC manual: arrows to move, Z/X to dig left/right, Esc-menu for keyboard/joystick, sound, speed, abort (A), quit, plus cheat keys for extra lives (M) and level select (L) that disable high-score saving [2].

Legend Returns / LRO *(guess, from memory of the PC versions)*: arrows to move, dig left/right keys, one key to use the carried tool.

Proposed modern mapping (matches what the remake already does):

- Keyboard: arrows/WASD move; Z/X (Q/E) dig; Space use tool; Esc pause; R sacrifice a life (the Ctrl-A equivalent).
- Gamepad: stick/d-pad; face or shoulder buttons dig; A tool.
- Touch: on-screen d-pad left, dig-left / dig-right / tool buttons right; pause button in a corner. Buttons need to be at least 44 px and not overlap the play area on phones.

## Mechanics

### Original (1983)

- **Win**: take every chest, hidden escape ladder appears, climb off the top row [2][4].
- **Hidden ladder**: if it doesn't appear, a guard is still carrying gold [2].
- **Digging**: only diagonally down-left or down-right of you, never directly under [1]. Only diggable brick; bedrock cannot be dug [2][4]. You can't dig while falling, and (per most ports) can't dig under a ladder, gold or a guard standing above the target *(standard behaviour; not confirmed in the manuals I read)*.
- **Holes refill** after a delay. A guard inside when it closes dies and respawns at the top of the screen [1][2]. A runner caught inside dies; the runner can never climb out [2].
- **Guards**: 1 to 5 per board [4]. Kill on touch. Fall into dug holes, are stuck for a while, then climb out if the hole is still open [2]. While stuck you can walk across their heads [2].
- **Gold carrying**: a guard can carry one bar, invisibly; it drops the bar when it falls into a hole [1][2]. Gold carried into an unreachable dead end is lost [2].
- **Falling** from any height is harmless; there is no jump [1].
- **Trap doors** look like brick but you fall through [1][4]. Hand-over-hand bars (ropes): hang and traverse; press down to drop.
- **Guard AI** (from analysis of Championship Lode Runner, same engine) [5]:
  - If on the runner's row with a clear path, walk straight at him (walls ignored, so they can walk into a wall).
  - Otherwise score each of down/up/left/right and pick the lowest: prefer reaching the runner's row (shortest first), then getting above him (closer better), then below. Ties go to the first checked; left is checked before right.
  - Won't climb a ladder off the runner's row; won't drop off a ladder into free fall except at its top or bottom.
  - Re-decides every step. Known quirks: loops at ladder bases, confused by ladders against walls.
  - Guards slow down as more are on screen [5].
- **Scoring** [2][4]:

  | Event | Points |
  | --- | --- |
  | Gold chest | 250 |
  | Guard trapped in a hole | 75 |
  | Guard dies in a refilled hole | 75 |
  | Level complete | 1,500 |

- **Lives**: start with 5, +1 per level [2][4].
- **Loop**: after board 150 the game restarts with faster guards [2].

### Legend Returns / Mad Monks' Revenge [3]

- Hero Jake Peril (P2 Wes Reckless); enemies are red-robed skeletal **Mad Monks**.
- One tool carried at a time:
  - Snare trap
  - Incapacitating gas spray
  - Jackhammer: drills down, including through bedrock
  - Small bomb and large bomb; only the large bomb destroys more than turf, and it removes everything except the exit
  - Pickaxe: knocks rock down from above to block monks
  - Goo bucket: coats surfaces to slow characters
- Terrain: diggable turf, bedrock, trapdoor turf, gooey turf (slows everyone).
- Night levels (Shadowlands world): dark except for a circle of light around the player.
- Exits are doors in these games rather than only ladders *(guess based on the remake's README; not confirmed in sources read)*.
- Phase blocks, teleporters, keys/locked doors, lethal liquid, befuddle gas and the pendant also appear in the remake's list; I could not confirm which sequel introduced each (see Open questions).

## Feel

- Grid-locked movement: entities move tile to tile, with sub-tile animation; inputs are buffered at tile centres *(guess; matches the 1983 feel and most faithful remakes)*.
- No acceleration, no jump, no fall damage: the game is about routing and timing, not dexterity [1].
- Speed is adjustable in the original via keys [2][4], so there is no single canonical speed.
- Holes are the clock: a dug hole buys a fixed time window, so the tension is in the refill delay vs. guard distance. Exact Apple II timings are in Baruch's disassembly [6] but I could not read it this session.
- Guards being slightly slower than the runner is what makes chases winnable *(guess; widely observed)*.
- Camera: fixed single screen, no scrolling (Apple II 280x192 hi-res; 28x16 tiles) *(tile grid: guess, but consistent with the remake's constants and common knowledge)*.

## Structure

- 1983: 150 boards in a fixed sequence, level select only via cheat key; high scores saved to disk; editor ("Game Generator") on separate data disk [2][4]. Editor shapes 0-9: blank, diggable brick, solid brick, ladder, bar, trap door, hidden ladder, gold, guard, player [4].
- Championship Lode Runner (1985): 50 harder boards [1].
- Legend Returns: 10 worlds of 15 levels (Moss Caverns, Fungus Delvings, Lost City of Ur, Crystal Hoard, Winter's Dungeon, Skeleton's Keep, Inferno's Playground, Shimmering Caverns, Shadowlands, Meltdown Metropolis), 30 two-player levels (co-op and head-to-head hotseat), level editor with tile sets, day/night and music choice [3].
- LRO: online play over the internet; extra levels [3].

## Presentation

- 1983 Apple II: black background, orange/red brick pattern, white ladders and bars, white stick-figure runner and guards, gold chests; status line "SCORE / MEN / LEVEL" along the bottom. Sparse beeps for digging, falling, gold *(from familiarity with the original; no source read)*.
- Legend Returns: painted SVGA tilesets per world, animated characters, CD-style music tracks selectable per level [3].

## Remake notes

- Keep: grid movement, side-only digging, hole refill timer, guard gold-carry, hidden exit, no jump, harmless falls, 250/75/75/1500 scoring, 5 lives +1 per level.
- Modernise: touch controls, gamepad, pause menu speed setting, undo-free "give up a life" key, colour-blind-safe distinct shapes for tool icons, reduced-motion option for flashes.
- Legal: "Lode Runner" is a trademark (now Tozai Games). Keep the remake's own name (Gold Raid), original levels, art and sound. Don't reproduce the 150 boards, sprites or Sierra tilesets/music.

## Gaps

Differences between Gold Raid (`index.html`, `README.md`) and the originals:

- **Monk AI**: Gold Raid uses breadth-first pathfinding to the nearest player (`pathStep`), which is smarter than the 1983 greedy row-first heuristic [5]. The original's predictable quirks (walking into walls, ladder-base loops, left-before-right ties) are a large part of how puzzles are solved; consider an "authentic AI" option.
- **Runner escapes holes**: Gold Raid lets a trapped runner climb out by tapping up; in the original a runner can never climb out [2].
- **Gold carry**: monks pick up gold with 55% chance and drop it after 3-9 s on a free floor tile. Original guards also drop gold randomly, but the exact rule is unverified.
- **Guard slowdown with count** [5] is not modelled (fixed `MONK = 0.62` speed factor).
- **Tool-pocketing monks**, live bombs, keys, pendant, teleporters, acid and phase blocks: present in Gold Raid; sequel provenance unconfirmed.
- **Exit doors with branching** (two doors to different levels) appear to be a Gold Raid addition *(guess)*.
- **Campaign**: 17 original levels vs. 150; no world themes or tile sets.
- **Scoring/lives** match the original (250 gold, 75 trap, 75 kill, 1,500 + extra life per level, 5 lives).
- **Screen**: 28x16 tiles at 280x192, matching the Apple II.
- **Versus modes** (Gold Rush, Race) and online 4-player are new; LRO had online play, but its modes aren't documented here.

## Open questions

- Exact Apple II hole lifetime, guard-stuck time and runner/guard speeds per game-speed setting (read Baruch's `main.pdf` [6]).
- Exact Apple II Ctrl keys for sound, speed and axis flip (OCR garbled) [4].
- Wikipedia says guards respawn at "random locations at the top" [1]; the manual just says "top of the screen" [2]. Is the column random or fixed?
- Rule for when a guard drops carried gold outside a hole.
- Which tools/terrain are Legend Returns vs. LRO additions (phase blocks, teleporters, locked doors and keys, befuddle gas, pendant, lethal liquid). Sources fetched list only snare, gas spray, jackhammer, two bombs, pickaxe, goo bucket and goo turf [3].
- LRO new modes and level count.
- The PC manual mentions "1,500 playable levels" from 150 boards looping at higher speed [2]; unclear how many speed tiers exist.
- Research was cut short by a web-fetch budget limit; the TASVideos NES page and Total Recall source were not read.

## Sources

1. Wikipedia, *Lode Runner*: https://en.wikipedia.org/wiki/Lode_Runner
2. Broderbund Lode Runner manual (IBM PC), MOCAGH: https://www.mocagh.org/broderbund/loderunner-manual.pdf
3. Wikipedia, *Lode Runner: The Legend Returns*: https://en.wikipedia.org/wiki/Lode_Runner:_The_Legend_Returns
4. Broderbund Lode Runner manual (Apple II, OCR): https://git.applefritter.com/Apple-2-SW/antoine-source/raw/commit/a029f39b726eb0bec80337f50c734c5958a34b77/loderunner/broderbund_loderunner_manual_ocr.pdf
5. Data Driven Gamer, *Championship Lode Runner: guard AI*: https://datadrivengamer.blogspot.com/2023/01/championship-lode-runner-guard.html
6. Robert Baruch, Apple II reverse engineering: https://github.com/RobertBaruch/lode_runner_reveng (announced at https://www.callapple.org/?p=75920)
7. Not yet read, worth checking: TASVideos NES notes https://tasvideos.org/GameResources/NES/LodeRunner ; Tozai Games history https://www.global.tozaigames.com/loderunner/history ; MobyGames https://www.mobygames.com/game/1131
