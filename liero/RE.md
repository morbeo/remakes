# Liero 1.36: reverse-engineering notes

Notes from taking apart a privately owned copy of Liero 1.36 (the 2013 bundle: `LIERO.EXE` 1.33 data, `openliero.exe`,
`LIERO.CHR`, `LIERO.SND`) to make Burrow Feud play like it. **No code, graphics, sounds, levels or text from the original
are in this repository.** The tool in `tools/` only reads your own copy. The numbers it extracts (weapon and physics
tables) are game rules, and Burrow Feud embeds them so the weapons behave as in the original.

Status: every table the game logic uses is decoded and cross-checked against OpenLiero's own TC export of the same
data (`TC/openliero/*.cfg` in the OpenLiero source); all 40 weapons, 24 particle types, 14 explosion types and
57 constants match. The run-time rules below come from reading the OpenLiero 1.36 source, which is a line-by-line
port of the 1.33 executable (its comments cite 1.33 code addresses such as `Liero.exe: 291C`).

## Tools

| Tool | Needs | What it does |
| --- | --- | --- |
| `tools/liero_re.py dump` | Python 3 | Every table as JSON: constants, weapons, particles, explosions, dirt masks, materials, bonus timers, AI odds |
| `tools/liero_re.py weapons` / `constants` | Python 3 | Weapon table as Markdown; constants raw and in px/frame |
| `tools/liero_re.py masks` | Python 3 | Size of each dirt-effect mask in `LIERO.CHR` (the hole radii the remake uses) |
| `tools/liero_re.py sprites --out out` | Python 3 | `LIERO.CHR` as PNG sheets (large, small, text sprites), using the palette in the EXE |
| `tools/liero_re.py sounds [--out out]` | Python 3 | Lists `LIERO.SND`, optionally writes each sample as WAV |
| `tools/liero_re.py js` | Python 3 | The compact `LDATA` table pasted into `index.html` (with the remake's weapon names) |

```sh
export LIERO_DIR=~/games/liero        # folder with LIERO.EXE, LIERO.CHR, LIERO.SND
python3 liero/tools/liero_re.py constants
python3 liero/tools/liero_re.py weapons
python3 liero/tools/liero_re.py sprites --out out
```

## The files

| File | Size | Contents |
| --- | --- | --- |
| `LIERO.EXE` | 135,856 | DOS MZ executable of 1.33, **not packed**. 1.34+ only read it as a data file: the tables are parallel arrays at fixed file offsets (below) |
| `openliero.exe` | 506,368 | The real 1.36 game (Win32, SDL). It loads its rules from `LIERO.EXE` |
| `LIERO.CHR` | 35,028 | 10-byte header, 110 sprites of 16x16, 4 bytes, 130 of 7x7, 4 bytes, 26 of 4x4. One byte per pixel (palette index), **stored column by column** |
| `LIERO.SND` | 471,754 | `u16` count, then 16-byte entries (`char name[8]`, `u32 offset`, `u32 length`), then 30 signed 8-bit mono samples at 22,050 Hz |
| `LIERO.OPT`, `NAMES.DAT` | 7 / 485 | Settings and player names |

## Data layout in LIERO.EXE

All tables are *structure of arrays*: one array per field, one entry per item. `u8-1` means the stored byte is the
index plus one (0 means none).

| Table | Offset | Entries | Fields, in order |
| --- | --- | --- | --- |
| Weapons, part 1 | 112806 (0x1B8A6) | 40 | detectDistance u8, affectByWorm bool, blowAway u8 |
| Weapons, part 2 | 112966 (0x1B946) | 40 | gravity s16, shadow, laserSight, launchSound u8-1, loopSound, exploSound u8-1, speed s16, addSpeed s16, distribution s16, parts u8, recoil u8, multSpeed s16, delay s16, loadingTime s16, ammo u8, createOnExp u8-1, dirtEffect u8-1, leaveShells u8, leaveShellDelay u8, playReloadSound, wormExplode, explGround, wormCollide u8, fireCone u8, collideWithObjects, affectByExplosions, bounce u8, timeToExplo s16, timeToExploV s16, hitDamage u8, bloodOnHit u8, startFrame s16, numFrames u8, loopAnim, shotType u8, colorBullets u8, splinterAmount u8, splinterColour u8, splinterType u8-1, splinterScatter u8, objTrailType u8-1, objTrailDelay u8, partTrailType u8, partTrailObj u8-1, partTrailDelay u8 |
| Weapon names | 0x1B676 | 40 | Pascal strings in 14-byte fields |
| Particles ("nobjects") | 111430 | 24 | detectDistance, gravity, speed, speedV, distribution, blowAway, bounce, hitDamage, wormExplode, explGround, wormDestroy, bloodOnHit, startFrame, numFrames, drawOnMap, colorBullets, createOnExp, affectByExplosions, dirtEffect, splinterAmount, splinterColour, splinterType, bloodTrail, bloodTrailDelay, leaveObj, leaveObjDelay, timeToExplo, timeToExploV |
| Explosions ("sobjects") | 115218, 115368 | 14 | startSound, numSounds, animDelay, startFrame, numFrames, detectRange, damage, blowAway s32 (13 slots; the 14th overlaps the next array); then shadow, shake, flash, dirtEffect |
| Dirt effects | 0x1C1EA.. | 9 | mask frame, texture frame, texture variants, "draws back" flag |
| Palette | 132774 | 256 | RGB, 6 bits each |
| Materials | 0x1C2E0, 0x1AEA8 | 256 | Six 256-bit sets per palette index: dirt, dirt2, rock, background, see-shadow, worm |
| Bonus timers | 0x1C1E2 | 2x2 | weapon crate 3000 + rand 2000 frames, health crate 2000 + rand 2000 |
| AI odds | 0x1AEF0 | 2x7 | 1-in-N chance per frame that the old AI toggles each control |

Physics constants are not in a table: they are immediate operands of instructions, so a 24-bit value is built from a
16-bit operand plus a sign-extended byte from a second instruction. The offsets are in `CONSTANTS` in the tool.

## Units and the frame

- Logic runs at **70 frames per second** (game timers count seconds as `cycles % 70`).
- Positions and speeds are **16.16 fixed point**: 65,536 = 1 pixel, speeds in pixels per frame.
- Angles are 0-127 (128 per turn), from a table where angle *a* points at (-sin, cos)(2πa/128): 0 is down, 32 left,
  64 up, 96 right.
- A weapon's `speed` is in hundredths of a table unit: launch velocity = `dir[angle] * speed / 100`.
- Frame order: explosion animations, weapon objects, particles, blood drops, crate spawn roll, worms (input, weapons,
  physics), ninja ropes, game-mode timers.

## Worm physics (extracted values)

| Constant | Raw | Meaning |
| --- | --- | --- |
| WormGravity | 1500 | 0.023 px/frame², about 112 px/s² |
| WalkVelLeft/Right | 3000 | added per frame while walking, until MaxVel 29184 (0.45 px/frame, 31 px/s) |
| JumpForce | 56064 | 0.86 px/frame up; only from the ground, and the key must be released between jumps |
| WormFricMult/Div | 89/100 | horizontal speed kept per frame while standing on something |
| MinBounce* | 53248 | above 0.81 px/frame a worm bounces off a wall at -1/3 speed (with a thump); below it stops dead |
| AimAcc, MaxAimVel | 4000, 70000 | aiming accelerates to about 1 angle step per frame; AimFric 83/100 when released |
| Aim limits | 12-64 left, 64-116 right | 52 steps of the 128 per side: about 30° below horizontal to straight up |
| Spawn | rect 5,5,494x340 | at least 160 px from the enemy; the worm drops until ground is 4 px below, then a hole (dirt effect 0) is dug round it |

Collision is not a box. Each frame the worm tests seven points one pixel to each side (x±1, y-3..3) and three points
four pixels above and below (x-1..1, y±4) at its *next* position. Each count is a "reaction force". It moves on an axis
only while fewer than two points block that way, and if it is pressed from below and from a side it is nudged up one
pixel and retested: that is how worms walk up slopes and steps. The level edge adds 5 to the facing count.

Digging is Left and Right held together: every time the pair is pressed, effect 7 (a 3.8 px hole) is stamped 2 and 4
table units along the aim. Holding the pair only digs once; you tap it.

## Ninja rope

Change + Jump throws the hook at 4 px/frame along the aim, with its own gravity (1000). It sticks to dirt, rock, the
level edge or the other worm (then both are pulled), throwing up 11 dirt crumbs. Rope length is kept in 1/16 px:
attach length 450 (28 px), reel 24 per frame (1.5 px) with Change + Up/Down, min 170 (11 px), max 4000 (250 px).
When the rope is longer than its length it pulls the worm by `diff * 4 / 3 / curLen` per frame: a soft spring, not a
rigid rod. Jump on its own drops the rope.

## Weapons

Firing: the shot starts `detectDistance + 5` table units along the aim, 1 px above the worm. Weapons with
`affectByWorm` add the worm's velocity scaled by `100 / speed`. `parts` objects are created with ±`distribution` random
spread each. Recoil pushes the worm back by `dir * recoil / 100`. After `ammo` shots the clip reloads for
`loadingTime * setting%` frames; `delay` is the gap between shots.

Each frame a weapon object moves, then: steerable shots (missile) blend toward their heading 8:1 and speed up while Up
is held; type 3 shots accelerate by `addSpeed`; bouncing objects reverse the blocked axis (scaled by `bounce%`) and lose
1/5 of the other; `multSpeed` drags; trails spawn smoke or particles; gravity applies only in free air; a fuse counts
down; and any worm pixel within `detectDistance` takes `hitDamage`, `blowAway` push and blood. Beam weapons (shot type
4) repeat the whole step 8 times per frame, and the laser repeats until it hits something.

Explosions (sobjects) damage worms in a square of ±`detectRange`: damage = `damage * power / range`, where power is
the average of range minus distance on each axis. They push worms (if slower than 2 px/frame on that axis), weapon
objects and particles, knock dirt crumbs out of the walls (1 in 8 dirt pixels in half the range), set off crates and
the booby trap, and stamp their dirt effect.

| Explosion | Range | Damage | Push | Hole radius |
| --- | --- | --- | --- | --- |
| large | 20 | 15 | 3000 | 7.3 px |
| large (smaller) | 15 | 13 | 3000 | 5.2 px |
| medium (bigger) | 14 | 12 | 3000 | 5.2 px |
| medium | 14 | 10 | 3000 | 5.2 px |
| medium (smaller) | 10 | 8 | 3000 | 4.1 px |
| small | 8 | 5 | 3000 | 3.4 px |
| small (silent) | 8 | 7 | 0 | 3.4 px |

Hole radii are the area of each mask in `LIERO.CHR` as an equal-area circle (`liero_re.py masks`). Effects 4 and 6
*add* dirt instead (dirtball, greenball). Pixels on the rim of a hole are darkened, not removed.

### Weapon table

Speeds and gravity converted to per second at 70 frames per second; delay in frames. Sorted by the remake's names.

| Weapon (remake name) | Speed px/s | Parts | Clip | Reload s | Delay | Hit dmg | Explosion | Splinters | Gravity px/s² | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| BAZOOKA | 140 | 1 | 3 | 5.9 | 75 | 12 | large explosion | 12 | 0 | accelerates |
| BIG NUKE | 119 | 1 | 1 | 10.0 | 0 | 0 |  | 50 | 75 | bounce 65%, fuse 2.4 s |
| BLASTER | 105 | 1 | 3 | 4.6 | 80 | 0 | large explosion | 45 | 75 |  |
| BOOBY TRAP | 70 | 1 | 1 | 4.3 | 0 | 5 | large explosion | 0 | 112 | bounce 30%, fuse 57.1 s |
| BOUNCY MINE | 70 | 1 | 1 | 3.6 | 0 | 18 | medium explosion | 7 | 75 | bounce 100%, fuse 171.4 s |
| BOUNCY SPLITTER | 154 | 1 | 4 | 5.6 | 30 | 0 | medium explosion | 5 | 15 | bounce 100%, fuse 5.4 s |
| CANNON | 140 | 1 | 6 | 6.4 | 10 | 0 | medium explosion | 5 | 52 |  |
| CHAINGUN | 175 | 1 | 50 | 4.5 | 3 | 3 | small explosion | 0 | 52 |  |
| CLUSTER BOMB | 119 | 1 | 1 | 5.7 | 0 | 0 | large explosion | 20 | 97 | bounce 50%, fuse 1.9 s |
| CRACKLER | 119 | 1 | 1 | 7.9 | 0 | 0 | medium explosion | 8 | 75 | bounce 90%, fuse 5.7 s |
| DART | 154 | 1 | 5 | 2.9 | 30 | 5 | small explosion | 0 | 15 |  |
| DIRTBALL | 140 | 1 | 5 | 3.2 | 20 | 0 |  | 5 | 75 | bounce 30%, fuse 1.1 s, adds dirt |
| DOOMSDAY | 119 | 2 | 8 | 7.1 | 11 | 0 | medium explosion | 0 | 0 | accelerates |
| EXPLOSIVES | 105 | 3 | 1 | 1.6 | 0 | 0 | large explosion | 0 | 75 | bounce 30%, fuse 0.8 s |
| FAN | 126 | 1 | 150 | 3.1 | 0 | 0 |  | 0 | 0 | fuse 0.6 s |
| FLAMER | 98 | 2 | 100 | 4.6 | 2 | 1 |  | 0 | -22 | fuse 0.6 s, digs |
| FLOAT MINE | 28 | 1 | 2 | 4.0 | 20 | 0 | large explosion | 8 | 0 | bounce 100%, fuse 185.7 s |
| FRUIT BOMB | 119 | 1 | 1 | 8.6 | 0 | 0 | large explosion | 22 | 97 | bounce 40%, fuse 2.1 s |
| GAUSS GUN | 140 | 5 | 1 | 5.7 | 5 | 0 | medium explosion | 1 | 4 | beam (8 steps/frame), recoil 90 |
| GRENADE | 119 | 1 | 1 | 3.7 | 0 | 0 | large explosion | 50 | 97 | bounce 40%, fuse 1.6 s |
| HANDGUN | 252 | 1 | 15 | 3.1 | 20 | 6 | small explosion | 0 | 52 | laser sight |
| HOPPER | 133 | 1 | 1 | 4.3 | 0 | 0 | large explosion | 1 | 82 | fuse 1.9 s |
| LASER | 70 | 1 | 80 | 5.7 | 0 | 1 | tiny explosion (silent) | 0 | 0 | beam (instant) |
| MINE | 66 | 1 | 1 | 3.1 | 0 | 12 | large explosion | 5 | 75 | bounce 40%, fuse 214.3 s |
| MINI NUKE | 126 | 1 | 2 | 6.4 | 30 | 0 |  | 6 | 75 | bounce 75%, fuse 1.0 s |
| MINI ROCKETS | 119 | 1 | 10 | 5.4 | 7 | 2 | medium explosion (smaller) | 0 | 0 | accelerates |
| MINIGUN | 182 | 1 | 70 | 7.1 | 0 | 2 | small explosion | 0 | 52 |  |
| MISSILE | 161 | 1 | 1 | 6.9 | 0 | 12 | large explosion | 12 | 0 | steerable |
| NAPALM | 91 | 1 | 1 | 3.7 | 0 | 0 |  | 17 | 75 | fuse 1.7 s |
| RAINMAKER | 105 | 1 | 1 | 9.1 | 0 | 5 | large explosion | 10 | 75 | bounce 80%, fuse 2.1 s, recoil 50 |
| RICOCHET | 210 | 1 | 2 | 7.7 | 70 | 49 | zap flash | 0 | 0 | bounce 100%, fuse 14.3 s |
| RIFLE | 175 | 1 | 1 | 3.9 | 0 | 34 | small explosion | 4 | 1 | beam (8 steps/frame), laser sight, recoil 70 |
| RUBBER RAMPAGE | 133 | 1 | 10 | 3.7 | 2 | 0 | small explosion | 0 | 52 | bounce 99%, fuse 8.3 s |
| SHOTGUN | 175 | 15 | 5 | 3.4 | 57 | 1 | small explosion | 0 | 52 | recoil 55 |
| SLIMEBALL | 140 | 1 | 40 | 3.1 | 4 | 0 |  | 0 | 52 | adds dirt |
| SPIKEBALLS | 77 | 8 | 1 | 5.7 | 0 | 9 | small explosion | 0 | 75 | bounce 60%, fuse 10.0 s |
| SPLITTER | 154 | 1 | 5 | 5.1 | 20 | 0 | medium explosion | 5 | 15 |  |
| SUPER SHOTGUN | 182 | 40 | 2 | 6.0 | 80 | 1 | small explosion | 0 | 52 | recoil 200 |
| UZI | 154 | 1 | 15 | 2.0 | 1 | 2 | small explosion | 0 | 52 |  |
| WINCHESTER | 175 | 1 | 9 | 5.9 | 35 | 12 | small explosion | 3 | 1 | beam (8 steps/frame) |

## Crates, blood, death

- Each frame a crate spawns with chance 1 in 1700 while fewer than 4 exist, at a random spot with a free 5x5 area.
  It is a health crate or a weapon crate (random weapon) with equal odds, falls at 1500 gravity and bounces at 40%.
- Health crates heal `(10 + rand 51)%` and are only taken when hurt. Weapon crates replace the current weapon with a
  full clip, except 2 in 10 explode (large explosion). Unclaimed crates go off when their timer runs out and flicker
  for the last 220 frames.
- Below a quarter health a worm bleeds at random. On death it bursts into 120 blood drops and 8 gibs, the screen waits
  150 frames, the camera slides to the new spawn point, and the player presses Fire to come back.
- Blood drops (max 500) fall at gravity 1000 and stain the first dirt or rock pixel they hit.

## Game modes

- **Kill'em All**: 15 lives by default; the game ends when a worm has none left.
- **Game of Tag**: the last worm killed is "it" and its clock runs while both worms are alive; the first to 600 s
  (default) loses. Killing "it" does not pass "it" on unless the killer was "it".
- **Holdazone** (new in 1.36): a 50x34 zone in a free area. 70 frames alone inside captures it; the holder's timer
  counts seconds; the zone moves when its 30 s timeout runs out; it counts down every frame while held and every 4th frame while empty, and gains time when the holder changes.

## Random levels in the original

Liero already shipped a random level generator: a smoothed random dirt pattern over a solid 504x350 level,
5-54 "tunnel clusters" each stamping a few rows of 5 px holes along a drifting direction, 5-19 big (32x32) and
5-29 small (16x16) rock sprites, a quarter of them along the bottom. Burrow Feud's **Classic burrow** style follows
that recipe with its own rock shapes; the other styles (caverns, sky islands, canyon, hive) are new.

## What the remake changes

- Graphics are drawn in code (worms, projectiles, explosions, crates, terrain textures and colours), and sounds are
  synthesised; the 30 sample slots keep the original's roles (shot, explosion sizes, hurt, death, reload, rope throw).
- Hit tests use an 8x8 worm mask instead of the sprite's pixels.
- The CPU player is new: it aims with a ballistic solution, digs and detours round rock, ropes up to higher targets,
  steers missiles and picks the weapon that suits the range. The original's AI toggles controls at random odds.
- Weapon names that were brands or very distinctive are renamed: Chiquita Bomb = Fruit Bomb, Zimm = Ricochet,
  Larpa = Splitter, Bouncy Larpa = Bouncy Splitter, Hellraider = Rainmaker, Grasshopper = Hopper,
  RB Rampage = Rubber Rampage, Greenball = Slimeball.
- One original quirk is kept: the respawn distance test compares the old x position itself, not its distance from
  the new one.
