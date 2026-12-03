# Marble Madness: research notes

Notes on the 1984 arcade original and its home ports, for the Ridge Roller remake in this folder. Numbers come from the sources listed at the end. Anything marked *(guess)* or *(unverified)* still needs checking.

## 1. Overview

| | |
| --- | --- |
| Year | December 1984 (arcade) [W] |
| Developer / publisher | Atari Games. Mark Cerny was lead designer and Bob Flanagan software engineer, and both programmed it. Development took about 10 months [W] |
| Hardware | Atari System 1, the first game on that board. Main CPU is a Motorola 68010 [W] (Atari Compendium says 68000 [AC]). A 6502 runs sound and coins. Written in C, the game logic runs at 30 Hz [W][AC] |
| Display | 19-inch Electrohome G07 raster CRT [W] |
| Players | 1 or 2 at the same time, on separate trackballs [W][AH] |
| Sales | About 4,000 cabinets. It was briefly the top earner, but Cerny said its arcade life was about six weeks because a game is short [W] |
| Ports | Amiga (1986), C64 (1986), Apple II (1987), IBM PC (1987), Apple IIGS, Atari ST, Amstrad CPC, ZX Spectrum, NES (Rare, 1989), Game Boy (1991), Genesis/Mega Drive (1991), Master System (1992), Game Gear (1992), GBC (1999), GBA (2005), FM Towns, PC-98, X68000, Tiger LCD, and mobile (THQ Wireless 2004, EA 2010) [W] |

**Core loop:** Guide a marble down an isometric course of floating blocks, ramps and chutes to the goal line before the clock runs out. Lives are unlimited. Falling too far or touching certain enemies breaks the marble, and the replacement costs you time. Unused seconds carry into the next race, and each race adds its own allowance. There are six races, and running out of time ends the game [W][TT][AH].

## 2. Controls

**Original**
- Arcade: an analogue trackball ("Trak-Ball"), one per player. The marble's acceleration follows how fast you spin the ball. Atari planned a motorised trackball that would push back with the marble's inertia, but it did not ship [W][AH].
- The arcade has no buttons during play, only 1P and 2P start.
- NES: the D-pad steers. The manual lets you hold the pad at 90 or 45 degrees to change the direction mapping. **A** is a "turbocharge" burst, Start pauses and Select chooses the player count [NM]. Most home ports use a directional pad or joystick [W].
- Amiga, ST and PC versions also took mouse input *(unverified for each port)*.

**Proposed remake mapping**

| Input | Mapping |
| --- | --- |
| Keyboard | Arrows or WASD in screen directions, with diagonals allowed. Add an option for isometric axes (the NES "45 degrees" mode) |
| Mouse | Pointer-lock trackball: mouse movement since the last frame becomes acceleration, which is closest to the arcade |
| Touch | Floating stick, or drag-as-trackball where swipe velocity becomes impulse; tilt sensor optional |
| Gamepad | Left stick for analogue acceleration *(suggested)* |
| Turbo | Optional, for NES-style play only. The arcade has none |
| Pause | Esc / P / button |

## 3. Mechanics

**General rules**
- **Timer** is the only real "life" meter. Seconds left at the goal carry over (except into the first race), and each race adds a fixed allowance [W][TT][NM].
- **Breaking the marble:** a long fall shatters it and a shorter one stuns it briefly [TT]. Rolling off the course also loses the marble, and you wait for a replacement nearby [NM][AH]. In 2P, a marble that scrolls off screen reappears with a 5-second penalty [FAQ].
- **Stuns:** a piston hit stuns. A hammer ("Bopper") hit stuns for about 1 s [FAQ].
- **Practice-race nudge:** a marble that sits still at the start gets a ramp raised under it that pushes it forward [AH][SW].
- **Magic wand:** sometimes appears when time is nearly gone and gives +10 s [TT][AH]. The trigger is not documented.

**Per-race allowance** (from an NES walkthrough [FAQ]; arcade values may differ, see Open questions)

| # | Race | Time added | Main hazards (described, not mapped) |
| --- | --- | --- | --- |
| 1 | Practice | 60 s | None. Wide course with a half-pipe at the end. Bonus floor numbers 3, 4, 5, 6 below the ramp |
| 2 | Beginner | +65 s | Black Steelie guarding a ramp, green "slinky"/slug enemies that hop at a slow marble, a drawbridge, and a split route (fast chute or longer narrow path) |
| 3 | Intermediate | +35 s | Marble Munchers, a row of acid pools (slimes), a wave floor that rolls the marble toward a cliff, a funnel, split routes, and a tower-jump shortcut [AC] |
| 4 | Aerial | +35 s | Vacuums that pop up and pull the marble off, pistons that launch it upward, a catapult across the stage, a gap that needs speed, and hammers on a narrow bridge at the end |
| 5 | Silly | +20 s | Slopes run backwards (marble rolls "uphill"). Falling off the edge still uses normal gravity [W][TT]. Mini Steelies and mini acid pools in a "nursery" can be squashed for +3 s each. Birds fly in straight lines |
| 6 | Ultimate | +20 s | Blue floor with no traction (heading is locked), red floor with some traction, narrow walls-free paths, and a final floor whose 2x2 blocks vanish in sequence |

**Enemies and objects**

| Name | Behaviour |
| --- | --- |
| Steelie (black marble) | Rolls toward the player and rams. It can be knocked off an edge for good, worth 1,000 points [AH][TT] |
| Marble Muncher | Green hopping creature that swallows the marble on contact. Learn its pattern [AH][NM] |
| Slinky / slug | Hops toward a marble that dawdles [FAQ] |
| Acid pool / slime | Oozes across the floor and destroys the marble on contact [TT][FAQ] |
| Vacuum | Pops out of the floor and sucks the marble toward an edge [TT][FAQ] |
| Hammer ("Bopper", "Hyperspace Mallet") | Pounds a narrow bridge and stuns about 1 s [TT][FAQ] |
| Piston | Launches the marble upward. Getting hit stuns it [FAQ] |
| Catapult | Throws the marble a long way. The landing is not fatal [FAQ] |
| Wave floor | A moving surface that carries the marble. Riding it is a shortcut [NM][FAQ] |
| Birds | Silly race only. They fly in straight lines [FAQ] |

**Scoring** (arcade, from Arcade History [AH]; the FAQ agrees on most points)
- 10 points per unit of movement (the FAQ says "per second of movement").
- End of race: race number x 1,000, plus 100 per second left.
- Practice-race bonus tiles: 3,000 to 6,000.
- Tube/tunnel bonuses: 2,000 or 4,000.
- Steelie knocked off: 1,000. Silly-race mini enemy: 500 points and +3 s.
- Finishing all six races: 20,000, plus 1,000 per second left, minus 1,000 per marble lost.
- Record: 187,880 (Stan Szczepanski) [AH].

**Two-player**
- Simultaneous race with blue and red marbles and separate clocks [W][TT].
- The first to each goal gets a bonus: 5 s [AH][TT].
- If the opponent reaches Silly, the other player gets +25 s for Ultimate. One continue at the partner's time is allowed [AH].

## 4. Feel

- **Inertia is everything.** Input changes acceleration, never position. The marble keeps its momentum, so players learn to "start the trackball early" for upcoming turns [AH].
- **Slopes** pull the marble downhill. Most courses fall toward the bottom of the screen and the camera scrolls with them. Silly reverses the slope response, not the falling [W][TT].
- **Surfaces** change grip: normal, green ooze areas, blue ice (no traction) and red (partial traction) [FAQ].
- **Falls** come in three outcomes: small drops are harmless, medium drops stun, and long drops shatter [TT]. There is no published height threshold *(guess: about 2 block heights to shatter, which the remake approximates with 2.8 levels)*.
- **Collisions:** marbles bounce off each other with roughly equal mass. Steelie shoves can push the player off an edge [TT].
- **Camera:** fixed isometric angle with vertical (and some horizontal) scrolling that follows the lead marble in 2P. The screen is narrower than the course in places *(unverified detail)*.
- **Update rate:** 30 Hz in the original [W]. A modern remake should simulate at a fixed step of 120 Hz or more and render smoothly.
- Cerny's inspirations were mini golf, racing games and M. C. Escher. Courses were modelled as heightmaps and pre-rendered with a ray-tracing step [W]. Clean shaded geometry is the look to match.

## 5. Structure

- Six fixed races in a fixed order, with no level select in the arcade. Practice is short, and the last three are tight on time and narrow [W][TT].
- The difficulty curve comes from shrinking time allowances (60, 65, 35, 35, 20, 20 per [FAQ]), narrower paths, more enemies and lower-grip floors.
- Branching routes trade risk for time or points [AH][FAQ].
- No saving. A high-score table ("High Rollers" on NES) [NM].
- C64 and Apple II versions add a secret extra level [W].
- Cut ideas: elastic barricade, teeter-totter, breakable glass supports, black holes, and chasing bumps [W]. These are free inspiration for original hazards.
- Sequel *Marble Man: Marble Madness II* (1991) was cancelled after location tests [W].

## 6. Presentation

- Isometric, shaded geometric blocks with grid lines on floors. Bright flat colour fields, checkered and polka-dot (Silly) patterns, and an Escher-like impossible look [W].
- Enemies are deliberately small and faceless [W].
- Resolution: System 1 runs at about 336x240 *(unverified, from memory)*.
- Sound: one of the first arcade games with true stereo, and the first with an FM chip (Yamaha, DX7-like). Music by Brad Fuller and Hal Canon, with a separate soundtrack per race [W][AH]. The exact chip set (often given as YM2151 plus POKEY and TMS5220 speech) is *unverified*.
- Music character: bright, melodic FM pieces with a jaunty, almost classical feel. The Silly theme is comic.

## 7. Remake notes

- **Keep:** the timer as the only resource with carry-over, inertia-heavy steering, fall height rules (harmless, stun, shatter), split routes, a steelie-type rival, variety in floor grip, and a short six-stage run that suits arcade sessions.
- **Modernise:** fixed-step physics, pointer-lock trackball and touch drag/tilt, optional assist (no shattering, gentler grip), high contrast for colour-blind players (do not signal floor type by colour alone), pause, remappable keys, and reduced-motion camera.
- **Legal:** "Marble Madness" is a trademark (now owned through Warner Bros. after Midway's assets). Use an original name, original course layouts, original enemies and synthesised music. Game mechanics (rolling marble, timer) are not protectable, but sprites, music, level maps and the name are. Do not copy race names or reproduce recognisable course layouts.

## 8. Open questions

- **Arcade time allowances:** the per-race seconds above come from an NES walkthrough. StrategyWiki gives 60 s for Practice. Arcade values for races 2 to 6 still need confirming (for example from MAME or a longplay).
- **Scoring:** "10 points per unit of movement" [AH] or "per second of movement" [FAQ]?
- **CPU:** 68010 [W] or 68000 [AC]?
- **Race themes:** a TV Tropes summary seems to put vacuums and a reversed layout in Aerial, while other sources give reverse slopes only to Silly. Silly is the reversed race; the Aerial claim is probably a mix-up.
- **Enemy naming:** "Bopper" [FAQ] and "Hyperspace Mallet" [TT] look like the same hammer. "Slinky" and "green slug" also look like one enemy *(guess)*.
- **Fall thresholds and stun duration** in game units are undocumented. A RAM or disassembly study would settle them.
- **Magic wand** trigger conditions are unknown.
- **Shortcut bonus amounts** per tube beyond 2,000 and 4,000.

## 9. Gaps (Ridge Roller vs the original)

From `README.md` and `index.html` in this folder.

- **Courses:** Ridge Roller generates endless courses from a seed. The original has six fixed, hand-built races with a final ending and a completion bonus.
- **No two-player race:** there are no red/blue marbles, no shared screen and no first-to-goal bonus.
- **Enemies:** the remake has only a dark rival marble (like a Steelie) and "coiled crawlers". There are no muncher-style swallowers, acid slimes, vacuums, hammers, pistons, catapult, wave floor, birds or vanishing floor tiles.
- **Reversed-gravity stage:** nothing like Silly's backwards slopes, and no squash-for-time bonus enemies.
- **Fall outcomes:** the remake only has harmless or shatter (over 2.8 levels). There is no medium-fall stun, and no hammer or piston stun.
- **Respawn:** the marble restarts at the last checkpoint ring. The original drops a new marble near where it was lost, after a delay. The two are close, but the remake's ring checkpoints are an addition.
- **Scoring:** the remake gives 25 points per second left plus 250 x course. The original gives 100 per second plus 1,000 x race, 10 per movement unit, shortcut and tube bonuses, and enemy kill points. The remake has no rewards for knocking the rival off.
- **Timer details:** there is no first-race exception to carry-over, and no magic-wand rescue.
- **Surfaces:** ice and goo roughly match the blue and green floors. There is no partial-grip red floor and no locked-heading ice.
- **No turbo:** this matches the arcade, so it is not a gap unless an NES mode is wanted.

## 10. Sources

- [W] Wikipedia, *Marble Madness*: https://en.wikipedia.org/wiki/Marble_Madness
- [AH] Arcade History, *Marble Madness*: https://www.arcade-history.com/game/1559/
- [TT] TV Tropes, *Marble Madness*: https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/MarbleMadness
- [NM] NES manual (text scan): https://archive.org/download/NESManuals/Marble%20Madness%20%28USA%29_text.pdf
- [FAQ] NMorgan, *Marble Madness FAQ/Walkthrough* (NES, v1.00, 2005): https://www.video-games-museum.com/en/faqs/Nes/5850-Marble-Madness.pdf
- [SW] StrategyWiki, Practice Race: https://strategywiki.org/wiki/Marble_Madness/Practice_Race
- [AC] Atari Compendium, arcade easter eggs: https://www.ataricompendium.com/game_library/easter_eggs/arcade/arcademarblemadness.html
- Not yet read (the fetch budget ran out): GameFAQs NES guide https://gamefaqs.gamespot.com/nes/587438-marble-madness/faqs/41823, Take on the NES Library https://takeontheneslibrary.com/finished/124-marble-madness/, and the MAME arcade entry https://archive.org/details/arcade_marble
