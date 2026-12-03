# ClockWerx: research notes

Notes on the 1995 original, for the browser remake in this folder. Claims are cited in **Sources**. Anything marked *(guess)* is unverified. Numbers marked *(remake)* are tuning values chosen in `src/sim.js`, not measurements of the original.

## 1. Overview

| | |
| --- | --- |
| Title | ClockWerx. Lineage: *Spin Doctor* (Mac, 1992-94), then ClockWerx (1995), then *Ultimate Spin Doctor* (1996 re-release) [1][3][4][6] |
| Developer | Callisto Corporation, Natick, Massachusetts. Founders: Robert Harris, Mike Barta, Seth Lipkin [7] |
| Designer | Alvin Mullin, per Home of the Underdogs [2]. Seth Lipkin was on the small original team [5] |
| Publisher | Spectrum HoloByte (Mac and Windows, 1995). Expert Software (*Ultimate Spin Doctor*, 1996) [2][8] |
| Platforms | Mac (April 1995 per TCRF [9]) and Windows 3.1/95. Japan-only ports by Axes Art Amuse / Tokuma Shoten for Super Famicom, PlayStation and Saturn (1996). A 3DO port was cancelled [1] |
| Branding | Box and title screen say "Alexey Pajitnov introduces". Pajitnov endorsed it but did not design it [1][2] |
| Music | Peter Drescher (Mac/PC) [1] |
| Later | iPhone port of *Spin Doctor* by original developers, about 2009-2012 [4][5] |

**Core loop.** You are a clock hand pivoting on a dot and turning all the time. As its free tip passes a neighbouring dot you can jump to it. Hop from dot to dot across a grid to reach the goal dot before time runs out. Avoid enemy hands, spikes, oil globs and other hazards. Any fatal touch restarts the level, or the last way station [1][10]. It is "part strategy game and part kinetic sculpture" (Macworld, quoted at [3]).

## 2. Controls

Original: four actions on the keyboard, with no rotation speed control [1]. Mouse control also existed *(guess: the remake's Options screen offers "control: keyboard/mouse", which suggests a manual source)*.

| Action | Original meaning [1] | Remake keys (P1 / P2) | Mouse / touch (remake) |
| --- | --- | --- | --- |
| Swing | Jump to the dot the tip is passing; spin direction reverses | `X` `.` / `2` `6` `↓` | Tap the neighbouring dot |
| Flip | Jump and reverse at once, so on-screen spin direction is kept *(see Open questions)* | `Shift` / `1` `4` `+` `←` | Double-tap the neighbouring dot |
| Bounce | Reverse when passing a dot, without jumping | `Z` `/` / `3` `5` `→` | Pad button |
| Reverse | Reverse at once, anywhere | `Space` / `Enter` `0` `↑` | Tap own dot |
| Restart | R or Esc destroys your hand and resets [6] | `R` (Esc pauses) | Menu |

Proposed mapping (already mostly in place): keep the one-key-per-action keyboard layout. On touch, keep tap-target input but also offer large fixed buttons, because hitting a moving dot is hard on a phone. Treat inputs as buffered until the next 90 degree mark.

## 3. Mechanics

### Core rules
- The hand rotates around its pivot dot without stopping. Jumps can only happen when the tip lines up with an orthogonally adjacent dot, every quarter turn [1][11].
- After a normal swing the hand pivots on the new dot, starting from where its tip touched. Spin direction reverses, like a real swinging stick [1].
- Walls bounce (reverse) the hand instead of killing it (remake design; consistent with "bounce" sound in review [10] *(guess)*).
- Touching an enemy hand, spike or other hazard kills you and restarts the level [10].
- You can share a dot with an enemy if you stay on its opposite side, since most enemy hands spin at the same rate [1].
- There is a time limit per level, except on the lowest difficulty or the first level [3][10]. Remaining time scores points [8][12].

### Objects (names from sources; behaviour details partly from the remake)

| Object | Behaviour | Source |
| --- | --- | --- |
| Goal dot | Grab it to finish the level | [1][6] |
| Bonus dot | Shiny dot that gives points when grabbed | [10] |
| Enemy hands | Green, red, blue and pink/purple-spotted. Each follows a fixed pattern and only grabs dots marked in its colour. Touch is fatal | [1][6][10] |
| Spikes | Static and moving; shown as red balls in the PC version | [10] |
| Walls | Block and bounce hands | [3] |
| Doors and switches | A switch opens or closes doors | [1][3] |
| Oil / acid globs ("green droplets") | Wake up and chase or follow the player | [1][2][6] |
| Lighter, fuse and bomb | Light the fuse; the bomb blasts nearby things | [3][5] |
| Hyperdots | Teleport to a paired dot | [1][3][6] |
| Slowdown dot | Enemies move at half speed while you orbit it | [6] |
| Death dot | Safe to hold, but jumping straight from one death dot to another kills | [6] |
| Way station | Save point within a level | [6] |
| Ring dot | Vanishes when you let go | [6] |
| Disappearing dots | Possibly the same as ring dots *(guess)* | [10] |
| Flames | Mentioned by a player; may be the bomb blast or the death effect *(guess)* | [8] |
| Guns/triggers, wallbusters, moving, extended, shield and up/down dots, hourglasses | In the remake and its README, said to come from the manual. **Not independently confirmed** by any source found | remake |

### Numbers
- Number of levels: "about 100" [12], "100" [10], "over 100" [2], and 106 environments in Spin Doctor [3].
- Difficulty levels: four [3][12]. Spin Doctor named them Pre-Med, Intern, Resident and Specialist [6]. ClockWerx names are not confirmed (remake uses Child/Easy/Medium/Hard).
- Higher difficulty brings faster spin, more enemy hands, more hazards and less time [10].
- Exact speeds, timings and point values were **not found** in any source. Remake values *(remake)*: spin 1.5/2/2.5/3 quarter turns per second; time × ∞/1.5/1/0.8; completion bonus 500/1000/2000/3000; 0/10/15/20 points per second left; ring dots return after 6 quarter turns.

## 4. Feel

- Everything runs off the quarter turn. Moving dots move "one position per quarter revolution" (manual, as cited in remake comments). The board is in effect a discrete clock, and the puzzle is timing your choice at each 90 degree mark [1].
- Constant rotation with no stopping. The tension comes from choosing at the right mark, not from aiming [5].
- Controls should respond instantly, with no input lag [12] (weak source).
- The camera is fixed: one screen per level, top-down [8][12].
- Sounds: a "bounce" when the hand reverses, a click on each dot switch, and a fiery explosion on death [10].

## 5. Structure

- About 100 levels in rising difficulty. The first ten teach each hazard [10].
- Choose one of four difficulties. A level's score depends on time left and bonuses [10][12].
- Player profiles and high scores *(guess; the remake has them)*.
- A video tutorial shipped with the games [6].
- A "Levels File" option was meant for expansions, but no editor or level packs ever shipped [6]. The Mac demo used separate "Demo Graphics" and "Demo Levels" files [9].
- Copy protection: clock-trivia questions answered from the manual [6].
- Japanese ports added a human hero, claymation cutscenes and an ending [6]. The Western PC/Mac versions have a light story: repair the Master Clock of the Universe [2][6].
- Two-player: Wikipedia lists single-player only [1]. The remake has a two-player mode (see Open questions).

## 6. Presentation

- PC version: a yellow/gold player hand on a light grey dot, a dark grey background, and enemy hands and their dots in matching colours [10].
- Clockwork theme: gears and brass *(guess from box art and title)*. It ran at 640×480 on Windows 3.1/95-era hardware *(guess)*.
- Music: a looping piano piece that the player can set to repeat or turn off [10]. The remake's menu offers None / Play Once / Play Pause / Play Loop.
- Sound effects are simple and functional [10].

## 7. Remake notes

- **Keep:** quarter-turn timing, the four-action control set, the per-colour enemy dot rules, the death-dot / slowdown / way-station rules, the difficulty-scaled time and spin speed, and restart on death.
- **Modernise:** touch input with buffered actions, a swing indicator, pause, larger hit targets, colour-blind-safe enemy colours (add shapes or patterns, not just hue), and a reduced-motion option.
- **Legal:** do not use the names "ClockWerx", "Spin Doctor" or Pajitnov in a way that suggests endorsement. Use no original sprites, music, manual text, trivia questions or level layouts. The game is described here; nothing is copied. The remake's levels are generated and original, per its README.

## Gaps (remake vs. original)

- **Element set unverified.** The remake has guns/triggers, wallbusters, shield, up/down, extended and moving dots, and hourglasses. Its README says they come from the manual, but no public source found here confirms them. Check against a scanned manual.
- **Copy-protection quiz.** The remake asks clock questions and cites "the margin of page N of the ClockWerx manual" (`src/app.js` `QUESTIONS`/`clockQuestion`). The page numbers and margin notes refer to a manual the remake doesn't ship. The questions read as original, but the page references could imply copied structure. Consider removing the quiz or making it a skippable flavour item that doesn't cite the original manual.
- **Difficulty names.** The remake uses Child/Easy/Medium/Hard. The original names are unknown; Spin Doctor used medical ranks.
- **Two-player mode.** It is in the remake, but sources list the original as single-player [1].
- **Enemy colours.** The remake uses blue, green and red. The original also had a pink/purple-spotted enemy [10].
- **No tutorial video.** The remake has a legend of mini-levels instead, which is a reasonable substitute.
- **Level count.** The remake has 100 levels in 10 stages. The original count is somewhere between 100 and 106.
- **Copy protection, Levels File loading and claymation** (Japanese ports only) are rightly left out, apart from the quiz above.

## 8. Open questions

- Exact original spin speeds, time limits and scoring per difficulty: no source found.
- ClockWerx's difficulty names.
- Whether ClockWerx (PC/Mac) had a two-player mode. The remake's P2 keypad layout suggests a manual source, but Wikipedia says single-player.
- What "flip" exactly means. Wikipedia calls it "move and reverse simultaneously". The remake treats it as "jump, keep spin". Both describe the same thing if a normal swing reverses the spin, which needs confirming.
- Whether "disappearing dots" [10] and ring dots [6] are the same element.
- Whether mouse control existed, and how it worked.
- One player's comment that "a single button" controls the hand [8] conflicts with the four keys in [1]. It may describe a simplified option.
- The exact number of levels per difficulty, and whether the layouts differ by difficulty.

## 9. Sources

1. Wikipedia, *ClockWerx*: https://en.wikipedia.org/wiki/ClockWerx
2. Home of the Underdogs, *ClockWerx*: https://homeoftheunderdogs.net/game.php?id=205
3. Macintosh Repository, *Spin Doctor* (quotes a 1994 Macworld review): https://www.macintoshrepository.org/4603-spin-doctor
4. MobyGames, *ClockWerx*: https://www.mobygames.com/game/449/clockwerx/
5. MacRumors, "Spin Doctor brings retro Mac gaming to the iPhone" (2012): https://www.macrumors.com/2012/01/30/spin-doctor-brings-retro-mac-gaming-to-the-iphone/
6. TV Tropes, *ClockWerx*: https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ClockWerx
7. Wikipedia, *Callisto Corporation*: https://en.wikipedia.org/wiki/Callisto_Corporation
8. My Abandonware, *ClockWerx* (description and user comments): https://www.myabandonware.com/game/clockwerx-3s1
9. The Cutting Room Floor, *ClockWerx (Mac OS Classic)*: https://tcrf.net/ClockWerx_(Mac_OS_Classic)
10. HonestGamers, *ClockWerx (PC) review*: https://www.honestgamers.com/2473/pc/clockwerx/review.html
11. VOGONS thread (player recollection of the mechanics): https://www.vogons.org/viewtopic.php?p=212073
12. Retro Replay, *ClockWerx*. Low reliability: parts read as generated text, so it is used only where other sources agree: https://retro-replay.com/db/macintosh/clockwerx
13. MobyGames releases: https://www.mobygames.com/game/449/clockwerx/releases/
