# Excitebike: research notes

Notes on the 1984 original, written to guide the Heatline MX remake in this folder. Facts are cited; guesses are marked *(guess)*.

## 1. Overview

| | |
| --- | --- |
| Year | Famicom: 30 Nov 1984 (JP). NES: 18 Oct 1985 (NA), 1 Sep 1986 (EU) [W] |
| Developer | Nintendo R&D4. Directed, produced and designed by Shigeru Miyamoto, programmed by Toshihiko Nakago, music by Akito Nakatsuka [W] |
| Platforms | Famicom/NES; arcade *Vs. Excitebike* (Dec 1984); PC-8801 and X1 (1985); Famicom Disk System *Vs. Excitebike* (1988); e-Reader, GBA Classic NES Series, 3DS *3D Classics*, Virtual Console, NES Classic, Switch Arcade Archives [W] |
| Sales | About 1.57 million Famicom copies [SW]; one of the best-selling NES games in North America [W] |

**Core loop:** a side-scrolling motocross race on a four-lane dirt track. Hold A to ride at normal speed or B to use turbo, which is faster but heats the engine. Use Up/Down to change lanes around mud, rivals and ramps, and Left/Right in the air to set the bike's pitch so you land parallel to the ground. Ride over cooling arrows to reset the heat, and finish fast enough to qualify for the next track [W][SW].

## 2. Controls

Original NES pad [SW][W]:

| Input | On the ground | In the air |
| --- | --- | --- |
| A | Accelerate (normal; heat stays moderate) | (no thrust) |
| B | Turbo (faster; heat rises to overheat) | Releasing B cools a little [SR] |
| Up / Down | Change lane | Changes landing lane; Up shortens the jump slightly, Down lengthens it [TAS] |
| Left | Wheelie (hold too long and you fall) | Nose up: higher, shorter flight |
| Right | | Nose down: lower, longer flight; slight speed gain [TAS] |
| A + B mashing | | After a crash the rider runs back to the bike faster |
| Start | Pause | |
| Select | Menu only | |

Proposed mapping (Heatline MX already uses most of this):

| Action | Keyboard | Touch | Gamepad *(suggestion)* |
| --- | --- | --- | --- |
| Gas | Z / J / Space | Right-thumb button | A / Cross |
| Turbo | X / K / Shift | Right-thumb button | B / Circle, or R2 |
| Lane | Up/Down, W/S | Up/down buttons on the left | D-pad / left stick |
| Pitch / wheelie | Left/Right, A/D | Left/right buttons on the left | D-pad / left stick |
| Recover after a crash | Mash gas or turbo | Tap either button | Mash |
| Pause | P / Esc | Pause button | Start |

## 3. Mechanics

### Speed and heat (RAM map figures [DC]; units are internal)

| Quantity | Value |
| --- | --- |
| Speed range | 0 up to about 46-47; values above that do not persist, which suggests a hard cap |
| Acceleration | Rises about 1 per A press and 2 per B press, so B accelerates better [DC][TAS] |
| Over-cap speed | Holding B does not bleed off speed gained above normal max (e.g. from ramp boosts) [TAS] |
| Heat at start | 08 (the RAM map writes values like this; probably hex, so 8 / 23 / 50 in decimal *(guess)*) |
| Heat holding A | Levels off at 17, so A alone never overheats (about half the overheat value) |
| Overheat | 32; the bike pulls to the side of the track and waits until it cools [SW]. The engine note changes from a hum to a whine as heat rises [SW] |
| Cooling arrows | Drive-over strips, more often on the top lane than the bottom; heat resets instantly [W][SW][DC] |
| Start countdown | One counter from 5 that decrements every 11 frames, then a per-frame counter; "go" at 2 [DC] |
| Timer | Counted in two decimal digits (hundredths), shown as mm:ss:hh *(display format is a guess from TAS notes)* [DC][TAS532] |

### Terrain and objects

- **Ramps** come in several sizes. On a launch, a steeper approach or a downhill entry lengthens the jump and an uphill entry shortens it [TAS532].
- **Small sharp kickers** (the "type H" small triangular ramps) add horizontal speed when jumped. Speedruns get most of their speed this way [TAS].
- **Low bumps** (no taller than the front tyre) should be crossed in a wheelie, or they slow you [SW].
- **Mud / rough patches** slow the bike. The top and bottom track edges (grass) also slow it [W][SW][DC].
- **Bottlenecks** narrow the track from four lanes to two [W].
- **Gaps** must be cleared [W].
- **Landing:** both wheels down together with the bike parallel to the slope keeps momentum. Uneven landings lose a lot of speed, and bad ones crash [W][SW]. You cannot land while tilted fully forward. Pressing Left just before touchdown saves it, and the bike then bounces on its front wheel; holding Right during the bounce gains speed [TAS].

### Rivals (Selection B)

- CPU riders share the track.
- Hitting a rival's rear wheel with your front wheel crashes you [SW].
- Cutting in so your rear wheel gets ahead of a rival's front wheel trips them. They tumble to the track edge and drop out for a while [SW].
- **Arcade only:** crash five rivals without crashing yourself and the heat gauge turns white, your colours change, and you get unlimited turbo until you crash [W].

### Crashes

- The rider is thrown, the bike tumbles, and the rider runs back to it. Mashing the buttons shortens the run [SW].
- The rider also falls from a wheelie held too long [SW].

### Scoring and qualifying

- Each track is raced for 2 laps [SW].
- To qualify for the next track, finish within the "3rd place" time shown in the lower left [SW]. *Vs.* (arcade) has its own placing rule; StrategyWiki says 5th [SW].
- The record time scrolls on a wall banner behind the track. Beating it takes first place [SW].
- The results screen shows numbered ranks (#1, #2...). Unused "1st/2nd/3rd" ordinal graphics remain in the ROM [TCRF].
- A score counter exists in RAM [DC]. How points are awarded is not documented (see Open questions).

## 4. Feel

- **Fixed side view with a raked four-lane track** (pseudo-3D). The camera scrolls horizontally only and keeps the player roughly at a fixed screen x *(guess from footage)*.
- **Speed is momentum-heavy.** The bike keeps the speed it has: turbo above cap is not dragged back, and ramp boosts can carry you past the normal max [TAS].
- **Air control is the skill.** Pitch changes flight shape (nose up gives high and short; nose down gives low and long) and decides whether you land cleanly [SW]. Low and long is usually faster [SW].
- **Lane changes are quick, stepwise moves** (four discrete lanes, stored as 1-4, with 0 meaning off-track) [DC]. Changing lane in the air shifts only where you land [TAS].
- **Heat management is the rhythm.** Turbo spends heat, and arrows refund it. Releasing turbo in the air is a micro-cooldown [SR].
- **Punishment is time, not lives.** Crashes and overheats cost seconds and there is no game over beyond failing to qualify *(guess: confirm with a longplay)*.

## 5. Structure

| Mode | Content |
| --- | --- |
| Selection A | Solo time trial, 2 laps per track [SW] |
| Selection B | Same tracks with CPU riders [SW] |
| Design | Build a course from 19 obstacle types (A-S), with CL to erase and END to finish and set the lap count. Race it in mode A or B [W][MAN] |

- **Tracks:** 5, plus an easier version of Track 1 at the start of the run. After Track 5 the game keeps cycling Track 5 [TAS532].
- **Reference times from a 2000s TAS** (mode B): training 40.19, Track 1 45.42, Track 2 50.25, Track 3 51.02, Track 4 46.64, Track 5 36.65 [TAS532]. These are a rough length guide: about 40-55 s for 2 laps at near-perfect play.
- **Difficulty** rises across tracks through denser obstacles, more bottlenecks and fewer boost ramps *(partly a guess)* [TAS].
- **Saving:**
  - JP Famicom: Design tracks saved and loaded through the Famicom Data Recorder cassette deck. The code is present but unusable in Western versions [W][TCRF].
  - FDS, GBA, Animal Crossing, N64 (*Excitebike 64* unlockable) and 3DS: limited save slots (one track on most; up to 32 on 3DS) [W][TCRF][SW].
- **FDS Vs. Excitebike (1988):** adds two-player split competition with rounds, track and lap options, and new music by Soyo Oka [W].

## 6. Presentation

- **Resolution:** NES 256x240, side-scrolling, with the track filling the lower two-thirds and grandstands and crowd above *(layout from common knowledge and footage; verify)*.
- **Palette:** light brown dirt, green turf border, blue sky band, and riders in distinct colours (the player is red/white) *(guess from footage)*.
- **HUD:** the top shows current and best time. The bottom shows the heat bar ("TEMP") and the 3rd-place time [SW][SR][DC].
- **Sound:**
  - No music during the race, just the constant engine drone, whose pitch rises with speed and whines near overheat [SW].
  - Short jingles at the title, start and finish *(guess: confirm)*.
  - Racing tune for the FDS version only, by Soyo Oka [W].
- **Crowd and track furniture:** cameramen and staff along the trackside, and scrolling banners showing the record time [SW] *(details from footage; verify)*.

## 7. Remake notes

**Keep:**
- Two-button gas/turbo.
- Heat bar with instant-reset arrows.
- Discrete four lanes.
- Pitch control decides landing quality.
- Ground wheelie for bumps.
- Rear-wheel-contact rules for rivals.
- Qualifying-time progression.
- Course editor.

**Modernise:**
- Seeded and procedural tracks (already done).
- Shareable course codes (already done).
- localStorage saves for the best time per track (already done).
- Touch pad.
- Haptics on crashes.
- Optional assists (landing-angle indicator, colour-blind-safe heat bar with numbers or patterns).
- Remappable keys.
- Reduced-motion toggle for screen shake.

**Legal:**
- "Excitebike" is a Nintendo trademark, so keep the original name (Heatline MX) and its own rider, bike and crowd art.
- No ripped sprites, tiles, sound effects or the Nakatsuka title tune.
- Do not reproduce the five original track layouts or the A-S piece set one-for-one; the procedural generator and the distinct piece list are the right approach.
- Mechanics such as heat, cooling arrows and lane racing are not protectable and are fine to reuse.

## 8. Gaps (Heatline MX vs the original)

From `README.md` and `index.html`:

| Area | Original | Heatline MX |
| --- | --- | --- |
| Laps / progression | 5 tracks × 2 laps, 3rd-place qualifying time to advance, Track 5 repeats | Single run per seeded track; best time saved; no laps, no qualifying chain |
| Modes | Selection A (solo) and B (rivals) | Always five CPU riders; no solo time-trial toggle |
| Crash recovery | Rider runs back to the bike; mashing buttons speeds it | Automatic respawn after a fixed 1.7 s, then 1.4 s of invulnerability |
| Overheat | Pull aside until cool (duration unknown) | Fixed 2.6 s stop, heat reset to 30 |
| Heat with gas only | Levels off around halfway, never overheats | Levels off at 38/100: matches in spirit |
| Cooling arrows | Instant reset | Coolers reset heat to 0: matches |
| Ground wheelie | Left = wheelie; needed for small bumps; held too long = fall | Leaning on the ground only tilts the bike; no bump penalty or wheelie fall |
| Rival contact | Front wheel into a rival's rear wheel = you crash; your rear wheel cutting ahead of theirs = they trip | Landing on a rival = takedown; running into a rival from behind while faster = you crash. No ground cut-in trip |
| Air lane change | Changes landing lane and slightly changes distance | Lane can change, with no distance effect *(as read; not play-tested)* |
| Track edges / bottlenecks | Grass edges slow you; 4-to-2 lane bottlenecks | Neither present |
| Boost kickers | Small sharp ramps add horizontal speed | Clean landings on down-slopes give ×1.06; no kicker launch boost |
| Turbo above cap | Not dragged back | Bled toward the cap at 220/s |
| Editor | 19 pieces (A-S) and a lap count | 13 original pieces plus lane-masked mud/cooler, up to 80 pieces, no lap count |
| Arcade bonus | Five takedowns without a crash gives unlimited turbo | None (possible optional mode) |
| Audio | No race music; engine drone | Synthesised engine plus effects (matches) |

## 9. Open questions

- **Scoring:** how the score counter in RAM is computed (time bonus? placing?). No source found.
- **Overheat duration:** the exact penalty in seconds or frames.
- **Crash recovery:** how much mashing shortens the run back to the bike.
- **Real units:** what the speed values (0-47) mean as pixels per frame.
- **Arcade placing rule:** StrategyWiki says "5th in Vs." while Wikipedia says top 3 for the NES; other arcade difficulty differences are undocumented.
- **3rd-place times:** the exact time for each track was not found (the web-fetch budget ran out before a longplay or manual check).
- **Rival AI:** whether CPU riders use turbo, overheat, or vary by track.
- **Arrow placement:** StrategyWiki's "top lane more often" claim, not verified track by track.
- **Design pieces:** the exact shapes of the 19 pieces are not listed in the sources read (deliberately not needed, because the remake should not copy them).

## 10. Sources

- [W] Wikipedia, *Excitebike*: https://en.wikipedia.org/wiki/Excitebike
- [SW] StrategyWiki, *Excitebike*: https://strategywiki.org/wiki/Excitebike
- [DC] Data Crystal, *Excitebike RAM map*: https://datacrystal.tcrf.net/wiki/Excitebike/RAM_map
- [TCRF] The Cutting Room Floor, *Excitebike (NES)*: https://tcrf.net/Excitebike_(NES)
- [TAS] TASVideos submission notes (track 1 tricks): https://tasvideos.org/529S
- [TAS532] TASVideos submission notes (all tracks, times): https://tasvideos.org/532S
- [SR] Speedrun.com forum, *Over heating*: https://www.speedrun.com/excitebike_nes/forums/a435o
- [MAN] Wii Virtual Console manual, Design Mode page: https://manual.mariocube.com/manual/0001000146424345/ukv/subpage_08/subpage_08.html
