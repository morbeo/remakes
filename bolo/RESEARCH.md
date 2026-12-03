# Bolo (Apple II, 1982): research notes

Design brief for the Iron Warren remake in this folder. Covers the 1982 Apple II tank maze game, not the 1987 networked Bolo (see the note at the end of the Overview).

## Overview

| | |
| --- | --- |
| Year | 1982 |
| Developer | Elvyn Software (the manual text spells it "Evlyn"); programmer credited by Wikipedia and retro365 as **Jim Lane** [1][3][6] |
| Publisher | Synergistic Software [1][6] |
| Platform | Apple II (48K, keyboard). An unofficial MS-DOS port by "MrRm" (1993) exists [5] |
| Genre | Top-down, smooth-scrolling, multidirectional maze shooter, single player [1][3] |
| Inspiration | Keith Laumer's *Bolo* stories about self-aware tanks of the Dinochrome Brigade [1] |

- **Core loop**: pick a level (1-9) and a maze density (1-5); the game generates a random rectangular maze holding **six enemy bases** that keep building tanks. Drive the maze using the radar and base locator, fight off the tanks, blast through each base's self-healing wall and hit the circle at its centre. When all six fall, a new maze at the same settings is generated [1][2].
- **Reception**: tied with *Choplifter* as SoftTalk's #1 game of 1982; *Softline* (1983) rated it above *Tron* for animation, graphics and playability; Lev Grossman ranked it 3rd of the "10 Greatest Apple II games" in *Time* (2010), praising the smooth scrolling and enemy AI [1][3].
- **Not this game**: *Bolo* (1987) by Stuart Cheshire, first on the BBC Micro and then the Macintosh, is an unrelated networked tank game for up to 16 players over AppleTalk or UDP. It has pillboxes, refuelling bases to capture, mines, and a builder "little green man". Cheshire called the shared name "an unfortunate coincidence". It lives on as WinBolo and WeBolo [4][7].

## Controls

Original layout (Apple II keyboard; left-handed set in brackets) [2]:

| Action | Key |
| --- | --- |
| Throttle up (forward +1, or reverse -1) | `O` (`W`) |
| Throttle down (reverse +1, or forward -1) | `.` (`X`) |
| Turn hull 45 deg CCW / CW | `K` / `;` (`A` / `D`) |
| Throttle up + turn CCW / CW | `I` / `P` (`Q` / `E`) |
| Reverse + turn CCW / CW | `,` / `/` (`Z` / `C`) |
| Stop | `L` (`S`) |
| Rotate turret 45 deg CCW / CW | `1` / `2` (`:` / `-`) |
| Fire | `Space` |
| Pause | `Esc` |
| Sound to speaker or cassette port | `Ctrl+S` |

- Speed is **stepped and latched**: the tank keeps moving at the set speed with no key held. Turning is in 45 deg steps, so there are 8 headings [2][6].
- The turret turns on its own, independent of the hull. The layout lets two people share one tank, one driving and one gunning [3].
- The DOS port maps movement to the cursor keys, turret to `1`/`2` and fire to `3` [5].

Proposed modern mapping:

| Action | Keyboard | Mouse | Touch |
| --- | --- | --- | --- |
| Drive / turn | `W` `S` throttle steps, `A` `D` turn (classic); or hold-to-drive arcade mode | - | Left virtual stick |
| Turret | `Q` `E` rotate, or follow mouse | Aim with pointer | Right stick aims (twin-stick) or auto-aim option |
| Fire | `Space` / `J` | Left click | FIRE button, or fire on right-stick release |
| Stop | `X` | - | Double-tap the stick |
| Map / pause | `Tab` / `Esc` | - | On-screen buttons |

## Mechanics

**Maze**
- Random rectangular maze, newly generated every game; generation could take "a few seconds to three minutes" on a 1 MHz Apple II [2].
- Five **densities**: more density means more walls [1][2].
- The screen shows about **1/132 of the maze** at a time (Wikipedia figure; maybe 12 x 11 screens, which is a guess) [1].

**Player tank**
- 8 headings, stepped forward and reverse speeds, independent turret [2].
- **Instant death**: a hit from a shell, contact with a tank or base, hitting a wall, or running out of fuel all cost a tank [1]. Wall contact being lethal is a big difference from modern takes; worth checking in an emulator.
- **Fuel** is shown as a red stripe. Destroying a base refuels the tank [1][2]. No source gives the burn rate.
- **Lives**: Wikipedia says 4 tanks and no extra tanks can be earned [1]; the circulating manual text says 5 tanks plus 1 extra for each cleared maze [2]. Conflict, see Open questions.

**Shells**
- Player shells fly in the turret's direction. The manual warns of **shrapnel ricocheting back** when firing at walls or bases [2].
- Collision is pixel-accurate [3].

**Bases (six per maze)**
- Manufacture enemy tanks continuously [1][2].
- Guarded by **self-healing walls** that have to be shot through; the base dies only when the **circle at its centre** is hit [2]. MobyGames calls the generators "armored" and says they need several shots [6].

**Enemy tanks** [1][2]

| Type (manual name) | Behaviour |
| --- | --- |
| Drone | Primitive and slow, wanders at random; common early |
| Torpedo tank | Faster |
| Hunter/killer | Deadly; pursues |
| Assassin | "Intelligent"; chases the player at high speed by the most efficient route |

- All enemies fire lethal shells. On the higher levels pursuers move as fast as the player [1].

**Scoring** [2]

| Target | Points |
| --- | --- |
| Enemy tank | level number (1-9) |
| Base | 100 x level number (100-900) |

**HUD** [2]: score, tanks left, fuel gauge, **base locator** (green squares in four quadrants point towards the nearest bases), and a **radar scope** showing your position in the maze.

## Feel

- Fast, smooth hardware-free scrolling at a high frame rate was the showpiece; players remember it as one of the most impressive Apple II action games [1][3][8].
- The controls are deliberately awkward: latched throttle, 45 deg steps and a separate turret make driving while aiming hard. *Softline* said it demanded "near-superhuman coordination" [3]. Players recall fleeing at top difficulty with the turret pointing backwards [8].
- Enemies come from every direction; ricochets and lethal walls punish firing at close range.
- Guess: the camera stays centred on the player tank (smooth scrolling suggests so; not confirmed).

## Structure

- Start menu: level 1-9 x density 1-5 [1][2].
- One maze holds six bases. Clearing them shows a congratulatory Brigade message, then a new maze at the same level and density. Difficulty does not ramp inside a session; the player picks it [1][2].
- Game over when the tanks run out. No save; the manual mentions no high-score table.

## Presentation

- Apple II hi-res (280x192, a few artifact colours). Plain, clean line graphics; *Electronic Games* found them "a bit plain" next to *Star Maze* [1].
- Control panel beside or below the play view with the red fuel stripe, green locator squares and the radar [2].
- Sound: speaker beeps and explosions (a cassette-port output option suggests external amplification was an option) [2]. Music, if any, is not documented.
- Theme: military sci-fi with Dinochrome Brigade and Regiment flavour text [1][2].

## Remake notes

- **Keep**: six base-factories per maze, base walls that regenerate, hitting the base core, tank types that escalate from wanderers to pathfinding hunters, the radar and base direction locator, fuel as a timer that a kill refills, random mazes with a density setting.
- **Modernise**: optional hold-to-drive steering next to the classic latched throttle; twin-stick or mouse turret; wall bumps should not kill by default (classic option); colour-blind-safe palette; pause on blur; touch sticks.
- **Legal**: "Bolo" is the name of both Laumer's stories and the original game. Use original names (as Iron Warren does), original drawn-in-code graphics and synthesised sound, and avoid the Dinochrome Brigade name and the original's text. Random mazes make layout copying a non-issue.

## Gaps

Differences between Iron Warren (`bolo/index.html`, `bolo/README.md`) and the 1982 original:

| Original | Iron Warren |
| --- | --- |
| Turret rotates on its own (`1`/`2`) | Gun fixed to the hull heading; no turret control |
| Latched, stepped throttle; 45 deg turns | Analogue hold-to-drive (Tank or Direct steering) |
| One hit or a wall touch kills; 4-5 tanks | Hull points (4 + upgrades); walls are safe; permadeath run |
| Fuel gauge, refilled by base kills | No fuel |
| Always 6 bases per maze | 2-7 hives that grow with depth, plus a boss "hive core" every 5th depth |
| Self-healing walls around the base, hit the centre circle | Hive has hit points (about 6 + 0.6 x depth); no regenerating shield wall |
| Player chooses level 1-9 and density 1-5 | Depth ramps difficulty; no density choice; seeded or daily runs |
| Drone / torpedo / hunter-killer / assassin | Tank / darter / brute / static turret (the turret has no original equivalent) |
| Scoring: level per tank, 100 x level per base | Fixed values (tank 50, hive 400, and so on) plus scrap |
| Radar plus 4-quadrant base locator | Minimap with fog of war, hive pings, compass arrow |
| Ricochet shrapnel is a hazard | Ricochet is a player feature (bouncing shells, upgrades) |
| Not in the original | Upgrades, scrap shop, depth modifiers, cracked walls, pickups, exit hatch |

## Open questions

- **Lives**: 4 tanks and no extras (Wikipedia) vs 5 tanks and +1 per cleared maze (manual text) [1][2]. Version difference?
- The manual text carries "Copyright 1992", probably a typo for 1982, and calls itself "possibly not complete" [2].
- Is wall contact really fatal, or only base and tank contact? [1] says walls are; the manual is silent.
- Fuel burn rate, shell speed, tank speeds, maze size in screens, base wall regrowth rate: undocumented. They need emulator measurement (for example in AppleWin).
- Do enemy shells ricochet too, and can enemy shells hit enemy tanks?
- Which levels introduce which enemy types?

## Sources

1. Wikipedia, *Bolo (1982 video game)*: https://en.wikipedia.org/wiki/Bolo_(1982_video_game)
2. Manual text, "Synergistic Software Presents BOLO" (asimov mirror): https://archive.retro.co.za/mirrors/apple/ftp.apple.asimov.net-19990630/pub/apple_II/documentation/games/bolo/bolo.doc
3. retro365, "Bolo, a forgotten masterpiece of technical prowess": https://retro365.blog/2022/05/31/q-bits-from-my-personal-collection-bolo-a-forgotten-masterpiece/
4. Wikipedia, *Bolo (1987 video game)*: https://en.wikipedia.org/wiki/Bolo_(1987_video_game)
5. begoon/bolo (remaster project; notes on the 1993 DOS port): https://github.com/begoon/bolo
6. MobyGames, Bolo (Apple II and later remakes): https://www.mobygames.com/game/70165/bolo/
7. MobyGames, Bolo (Cheshire, networked): https://mobygames.com/game/29438/bolo
8. My Abandonware, Bolo (Apple II), publisher info and user comments: https://www.myabandonware.com/game/bolo-7lj
9. *Softline*, Nov 1982 (period coverage, not read in full): https://archive.org/download/Softline_1982_11/Softline_1982_11.pdf
