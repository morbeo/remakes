# Liero: research notes

Design brief for a browser remake. Facts are cited in the Sources section. Anything marked **(unsure)** comes from memory or a single weak source and needs checking against Liero 1.36 itself. `liero/tools/liero_re.py` reads exact numbers (weapon table, physics constants) from your own copy of the game, and nothing from the original is stored in this repo.

## 1. Overview

| | |
|---|---|
| Original | Liero, Joosa Riekkinen (Finland), MS-DOS, 1998 [W] |
| Last DOS build | 1.33, archived 1999-02-13 [V]. liero.be says development stopped in January 2000 [LB] |
| Source | The Pascal source was lost in a disk crash, so OpenLiero rebuilt the game from scratch [W] |
| Inspirations | MoleZ (gameplay, some sounds) and Tunneler (split screen) [W][M] |
| Licence | 1.33 data and binaries are freeware, later released under the WTFPL [W]. That does not cover our remake's assets, which must be original |

**Core loop:** two worms share one destructible dirt level, each shown in its own half of a split screen. Before the match, each player picks 5 of the 40 weapons. Ammo is unlimited, but every weapon has a clip and a reload time [M][TL]. Players dig, jump and swing on the ninja rope to hunt each other, and a kill costs the victim one life. Crates drop health or a weapon. In the default mode, the last worm with lives left wins.

## 2. History and versions

| Version | Year | Notes |
|---|---|---|
| 0.x to 1.32 | 1998 | DOS builds, no change notes survive [V] |
| 1.33 | 1999 | Final original DOS release, which needs real DOS or DOSBox [V][LB] |
| OpenLiero | 2007 | C++/SDL reimplementation by Erik Lindroos (gliptic), meant to be an exact simulation of 1.33 that uses the original data files [LB][W] |
| 1.34 | 2008 | OpenLiero becomes the official Liero, endorsed by Riekkinen [W][V] |
| 1.35b2 | 2009 | Windows, with a Mac build in 2013. lierolibre (2012) forks it with free replacement sounds [V][LB] |
| 1.36 | 2013-09 | Reorganised menus, a new "superior" AI selectable under CONTROLLER, an end-of-game statistics screen, a new **Holdazone** mode, replays, player profiles, and F5/F6 for full screen and 2x window [V][LB] |
| 1.37o / 1.38o "orbmit" | 2016 / 2018 | Göteborg community fork: SDL2, spectator window, AI improvements, new **Scales of Justice** mode [V][GO] |

**Descendants:**
- Liero Xtreme (Jason Boettcher, 2002), then OpenLieroX: moddable, networked, with many more weapons [W].
- Gusanos and NiL: open clones [W].
- WebLiero (2019): browser game with online play, built on Basro's Haxball netcode [W][IT].
- Later games that cite Liero as an influence: Soldat, Noita [W].

## 3. Controls

The original has 7 keys per player, both players on one keyboard, and no mouse [TL].

| Action | Input |
|---|---|
| Walk | Left / Right |
| Aim | Up / Down (aim speeds up while held, then glides on friction: `AimAcc`, `AimFric*` constants) |
| Dig | Tap Left and Right together (press Left+Right) [TL] |
| Jump | Jump. Also releases the rope [TL] |
| Fire | Fire |
| Swap weapon | Change + Left/Right [TL] |
| Throw ninja rope | Change + Jump [TL] |
| Reel rope in / out | Change + Up/Down [TL] |

- Change is only a modifier and does nothing on its own [TL].
- Aim covers roughly the forward half-circle plus some down-angle; the lowest angle is about 45 degrees from straight down [TL]. Facing flips with walk direction.

**Proposed mapping:**
- Player 1: R / F / D / G aim up, aim down, left, right; Left Ctrl fire, Left Shift change, Left Alt jump. Player 2 uses the arrow-key block with the right-hand modifiers (defaults from OpenLiero's `settings.cpp`, checked) [SRC].
- Player 2: arrow keys, with fire / change / jump on Right-Ctrl / Right-Shift / Enter, or keypad keys.
- Single player against the AI: also allow a mouse scheme with the pointer setting the aim angle, left click to fire, right click for the rope, and the wheel to change weapon. Keep it optional, because keyboard aim speed is part of the game's skill.
- Touch, one player against the AI: left thumb on a virtual stick (x walks, y aims, both sideways halves together dig). Right side has Fire, Jump and Rope buttons plus a weapon strip.
- Touch, two players: each player gets their own edge of the screen in landscape (unsure if this is usable on small phones).

## 4. Mechanics

**Worms:**
- Each worm has 100 health by default (`WormSettings` in OpenLiero) and 15 lives in Kill'em All [SRC].
- A dead worm respawns after a short delay at a random open spot. There is a minimum distance from the enemy and from its own last death point (`WormMinSpawnDist*` constants).
- Blood and gibs fly on hits and deaths.
- Recoil and explosions push worms around. There is no notable air drag, and air control cannot push you faster than walking speed [TL].

**Ninja rope:**
- The rope works like a spring, with its own length range (`NRMinLength`, `NRMaxLength`) and pull and release speeds [TL].
- It can attach to dirt, rock, or the enemy worm, which lets you drag them [W].
- Mastering the rope is the main skill gap between players.

**Weapons:**
- There are 40 weapons. Each player takes 5, chosen or randomised [M][W].
- Each weapon has a clip size (`ammo`) and a `loadingTime`. When the clip empties, the weapon reloads, and the global loading-time setting scales that wait [TL].
- With "Change while loading" on, you can switch away from a reloading weapon. Otherwise you are stuck holding it [TL].
- Every weapon is data-driven, from fields read from LIERO.EXE (see `liero_re.py`):
  - speed, gravity, spread, number of parts, recoil and bounce
  - fuse time and the dirt mask it digs
  - hit damage and shrapnel type and count
  - trails, laser sight, and whether it collides with worms
- **Recreate the remake's weapons from these behaviours with new names and art. Don't copy the table one-for-one unless the licence is checked.**

**Bonus crates:**
- Crates fall under gravity, bounce, and flicker before they disappear (`Bonus*` constants).
- A health crate restores a random amount (`BonusMinHealth` + random `BonusHealthVar`).
- A weapon crate replaces your current weapon [M][AE].
- Some crates explode when picked up, set by `BonusExplodeRisk` [AE].
- An optional setting shows names on bonuses. Without it, players often avoid crates [AE].
- Crates are not dropped by killed worms: each frame a new crate spawns with chance 1 in `BonusDropChance` (1700), up to 4 at once, at a random free spot [SRC].

**Terrain:**
- Dirt is destructible.
- Rock is indestructible [W].
- Each explosion digs out a mask of its own shape and size.
- Some weapons create dirt instead. Greenball builds green dirt that can block a path or serve as a bridge [TL].

## 5. Feel

- **Tick rate:** 70 logic ticks per second, which matches VGA mode 13h refresh. The OpenLiero port treats 1 s as 70 ticks [PR][RE].
- **Fixed point:** all positions and speeds use 16.16 fixed point [RE]. Keep the same integer step for determinism and replays.
- **Level and screen:** the level is **504 x 350** pixels [PR]. The screen is 320 x 200, split into two **158 px** wide viewports with a HUD strip (the respawn camera code clamps to level width minus 158, which confirms it). Each camera follows its own worm and stops at the level edges. Show a minimap; players recommend leaving it on [TL].
- **Pace:** kills come every few seconds. Worms are tiny (about 7 px, unsure), projectiles are fast, and screens are full of particles and blood.
- **Collision:** each pixel is classed as background, dirt or rock. Worms climb small steps, and bounce speeds have minimum values (`MinBounce*`).
- **Split-screen tension:** both players can see the other's screen, which is part of the game [TL].

## 6. Structure and modes

| Mode | Rule |
|---|---|
| Kill'em All | Each worm has N lives, and the last worm standing wins. This is the standard competitive mode [TL] |
| Game of Tag | The last worm killed is "it"; its timer goes up one second per 70 frames while both worms are alive. A kill by a non-"it" worm does not move "it" off the victim. First timer to reach the limit (600 s default) loses [SRC] |
| Holdazone | Added in 1.36 [V]. A 50x34 zone spawns in a free area; standing in it alone for 70 frames captures it, the holder's timer counts seconds, and the zone moves when its 30 s timeout runs out (shortened while nobody holds it) [SRC] |
| Scales of Justice | orbmit fork only [GO]. The port's notes say it "recycles lives" [PR]. Exact rule unsure (possibly the killer gains the life the victim loses) |
| Capture the Flag | Wikipedia lists it, but it may be a LieroX feature or a confusion (unsure) [W] |

**Levels and progression:**
- Levels are either a random level from the built-in generator or a `.lev` file. The generator runs in stages: field, splats, stones, tunnels, formations, rocks, then a shadow pass [PR].
- Common settings: lives, time limit, loading time %, max bonuses, blood amount, map regeneration, and the AI controller. Player profiles and replays came in 1.36 [LB].
- There is no campaign. You play against the AI or a local opponent. The original AI is weak, and its reputation is poor [M].

## 7. Community settings and weapon reputation

- **"Standard" game:** Kill'em All, an open level, unmodified weapons, and a meaningful loading time. One veteran prefers **50%** [TL]. A 0% loading time turns the game into spam.
- **Ranked by duelists:** Gauss Gun is "feared": 1 shot per clip, 3 hits kill, very loud. Zimm bounces fast and deals about 49.9% per hit [TL].
- **Most tactical:** the Mininuke [TL].
- **Often called overpowered or banned (unsure, from memory, no source found):** Laser, Gauss Gun, Larpa and Chiquita in close maps, Doomsday, and Big Nuke. Bouncing weapons, mines and Larpa backfire in narrow maps [AE].
- **Defensive weapons** such as Greenball, Dirtball and Fan are usually weak, but useful as a jetpack or for blocking [AE][TL].
- **Other house rules:** random weapons, no duplicate weapons, a fixed level, crates off or names-on-bonuses on, and "change while loading" set by agreement [TL][AE].

## 8. Presentation

- Uses a 256-colour VGA palette, with a few colours animated (palette cycling).
- The level is a brown dirt texture over dark rock, with shadow shading where dirt has been dug.
- Worms are tiny, and blood is red.
- There is no music. LIERO.SND holds 30 mono 8-bit signed samples at 22,050 Hz (checked with `liero_re.py sounds`), some taken from MoleZ [W]: shots, explosions, worm screams and reload clicks.
- **Remake:** use a light-theme menu, draw everything in code, and synthesise all sound. Explosions should be noise bursts with a pitch drop, gunshots short clicks, and the rope a whip sound.

## 9. Notes for the remake

1. **70 Hz fixed timestep with deterministic integer physics**, which allows replays and fair AI. Render at whatever rate the display supports.
2. **Level of 504 x 350 pixels with pixel terrain** in dirt, rock and background. Explosions dig masks, and some weapons add dirt.
3. **The rope is the heart of the game.** Make it a spring with reel in and out, attachable to the enemy, and released by Jump.
4. **Clip plus loading time per weapon**, with a global loading % (default 100, and offer 50) and a "change while loading" toggle.
5. **Pick 5 of N weapons**, with a randomise button. Invent original weapons that cover the same roles: hitscan, bouncer, cluster, mine, guided missile, dirt-maker and nuke.
6. **Split screen with two narrow viewports and a minimap.** On phones, offer single screen against the AI.
7. **Random level generator** built on our own algorithm, with the same feel (open caverns, tunnels, rock clumps). Never import `.lev` layouts.
8. Modes: Kill'em All first, then Game of Tag. Holdazone is optional.

## 10. Open questions

- Exact Game of Tag, Holdazone and Scales of Justice rules, and default lives and health. Check the 1.36 menus or the OpenLiero source (`gliptic/liero`).
- Default key bindings for both players in 1.33.
- Viewport width (158 px) and HUD layout need to be confirmed from a screenshot.
- Whether any weapon is formally banned in tournaments, as opposed to just disliked.

## 11. Sources

- [W] Wikipedia, Liero: https://en.wikipedia.org/wiki/Liero
- [LB] liero.be (official downloads and history): https://liero.be
- [V] Liero Hellhole, all versions: https://liero.nl/browse/versions
- [GO] orbmit fork README: https://github.com/suomipelit/liero
- [SRC] OpenLiero 1.36 source: https://github.com/gliptic/liero
- [PR] Rust port notes (modes, generator stages, 504x350, 70 ticks/s): https://github.com/hamiltoon/openliero/pull/7
- [TL] "On weaponized earthworms" (controls, house rules, weapons): https://tl.net/blogs/375918-on-weaponized-earthworms
- [AE] Liero Extreme arsenal tactics: https://lieroextreme.liero.be/arsenal.html
- [M] MobyGames: https://www.mobygames.com/game/2411/
- [IT] itch.io page (versions, WebLiero origin): https://hacker-b1acto.itch.io/liero
- [RE] `liero/tools/liero_re.py` in this repo (70 FPS, 16.16 fixed point, constant names)
