# Spy vs. Spy: research notes

Notes on the 1984 original, used as a design brief for **Dead Drop** (this folder). Facts come from the sources at the bottom; guesses are marked *(guess)*.

## 1. Overview

| | |
| --- | --- |
| Year | 1984 (C64 and Atari 8-bit, North America, November) [W] |
| Developer | Mike Riedel (design, C64 code); First Star Software (publisher). Atari port by Jim Nangano. C64 music by Nick Scarim [W] |
| Licence | Based on Antonio Prohias' *Spy vs. Spy* strip in MAD Magazine [W] |
| Platforms | C64, Atari 8-bit (1984); Apple II, Amstrad CPC, ZX Spectrum (1985, Beyond Software in UK); NES (Kemco), Master System (Sega), PC-88, X1 (1986, Japan); BBC, Electron, C16 (1987); Amiga, Atari ST (1989); Game Boy (1991); GBC (1999) [W] |
| Sequels | *II: The Island Caper*, *III: Arctic Antics* [W] |

**Core loop:** two spies, White and Black, roam the same embassy at the same time, each on their own half of a split screen ("Simulvision"). Each searches furniture for a briefcase and four items (passport, money, key, secret plans), booby-traps furniture and doors for the other, picks up remedies to survive the rival's traps, clubs the rival when they meet, and races to the one exit door that leads to the airport before their personal clock runs out [W][C64][AMI].

## 2. Controls

**Original (C64/Atari, one joystick per player)** [C64][AMI]

| Input | Action |
| --- | --- |
| Stick | Walk (up = into the room, down = toward the viewer); move the cursor in the trapulator |
| Fire once | Search the furniture / open the door in front of you; confirm the trap choice; set the held trap |
| Fire twice | Jump to the trapulator (trap picker and map) |
| Fire held + up/down | Overhead club swing (fight mode) |
| Fire held + left/right | Jab / stab (fight mode) |
| S | Music on/off (C64) |
| Run/Stop | Pause; F5 aborts to options (C64) |

Keyboard ports: ZX Spectrum P2 on Q/S (up/down), N/M (left/right), 1 (fire); P1 redefinable [SPEC]. BBC/Electron: Z X F C + G vs M < ; > + * [BBC].

**Proposed mapping (what Dead Drop already uses, which fits):**

| | Move | Search / fight | Set trap | Next trap | Map |
| --- | --- | --- | --- | --- | --- |
| Keyboard P1 | WASD | F / Space | G / E | R / Q | (always visible) |
| Keyboard P2 | Arrows | Enter / . | / / RShift | , / RCtrl | |
| Gamepad | Stick / d-pad | A | X | B / Y | |
| Touch | Virtual stick | Search button | Trap button | Next button | |

The original's double-tap-into-trapulator is the most criticised part of the game ("slow, cumbersome") [DDG]. Direct trap/next buttons are a good modernisation.

## 3. Mechanics

### Goal
- Find the briefcase plus passport, money, key and plans; each exists once per game [AMI].
- Without the briefcase you carry one thing at a time; items go into the briefcase once you have it [SPEC][AMI]. Amiga: an item found without the case goes into a white satchel [AMI].
- Leave by the marked exit door with everything. Trying it without the full set gets you turned back by airport security (Amiga: costs 80 points) [AMI][SPEC].
- Required items never spawn in remedy locations [AMI].

### Traps (the "trapulator")
Five trap buttons plus a map button; the device also shows your clock and inventory [C64][AMI].

| Trap | Where | Remedy | Remedy found in (fixed furniture type) |
| --- | --- | --- | --- |
| Bomb | Any furniture, not doors | Water bucket | Red fire box (left wall) |
| Spring | Any furniture, not doors | Wire cutters | White tool box (right wall) |
| Water bucket (acid on C64 per [C64]) | Doors only | Umbrella | Coat rack |
| Gun with string | Doors only (string stretched to the door) | Scissors | First-aid kit (back wall) |
| Time bomb | Anywhere; armed at once | None | Explodes after **15 s**, catches everyone in the room |

Sources: [AMI][BBC][C64][SPEC][CRASH]. The C64 wiki calls the bomb's remedy a "toolbox" in the red fire box, likely a translation slip [C64].

- Either spy triggers any set trap, including their own [W][AMI].
- Setting a trap takes several seconds and is deducted from your clock; Amiga: +30 points for placing one [AMI].
- Number of traps per spy is limited [W]; exact counts not found.
- Remedies can be carried and moved between rooms, one at a time [AMI][SPEC]. Defusing with one: +40 points (Amiga) [AMI].
- Traps are drawn black, remedies in colour (Amiga) [AMI].

### Death and time
- Each spy has a separate countdown; both start equal [AMI][BBC].
- Death costs time: Wikipedia says 30 s per death [W]; Amiga manual says the time bomb costs 7 s real + 20 s game time (27 s) [AMI]. The clock keeps running while you are knocked out [AMI][BBC].
- Dead spy floats up as an angel, then respawns shortly after [W][DDG].
- A fallen spy's items are hidden in that room's furniture; traps and remedies they carried are lost [AMI][DDG].
- Clocks never hit zero at the same moment; the survivor keeps playing; traps of a timed-out spy stay live [AMI][BBC].

### Combat
- Both spies in one room: the screens merge into a single view; neither can search or use the trapulator; doors still work [C64][AMI][CRASH].
- Clubs: about **5** (BBC) to **7** (Amiga) solid hits to knock a spy out; strength regenerates slowly [AMI][BBC].
- Winner can search for the loser's dropped items [AMI].
- Amiga scoring: +80 win a fight, -20 lose, +60 steal an item [AMI].

### Map
- Current room blinks, visited rooms are filled, a dot marks rooms that still hold a required item (not which one) [AMI][C64].
- Does not show the rival [AMI]. Costs 70 points per use (Amiga) [AMI][SPEC].
- Breadcrumb arrows under the room show the last ~9 moves on low levels only [AMI].

### Computer opponent
- IQ 1 to 5 [SPEC][CRASH]. At IQ 5 it knows where every item and the exit are and walks the shortest route; it can walk into traps (including its own), hunts the player after respawning and loots them [DDG].

### Scoring
Points exist on most versions; BBC gives an end rank instead of a number [BBC]. Amiga table: +80 fight win, -20 fight loss, +30 trap set, -80 caught in trap / turned back by security, +60 steal item, -70 map use, +40 remedy used [AMI].

## 4. Feel

- Rooms are shown as a fixed, front-on box with a slightly raised camera; the spy walks in 2.5D (left/right plus depth) [AMI] (C64 screenshots; no camera movement).
- Searching needs exact positioning: a flash/tone confirms you are in range [AMI]. Players complained that missing by a pixel wastes time and can drop items [DDG]. Keep the flash, but be generous with range.
- Pacing is tense and deliberate: watching the rival's half of the screen and remembering where you set traps is the main skill [SPEC][DDG].
- Combat is button-mashing in practice; the better stick fighter wins [DDG].
- Cartoon slapstick deaths (explosion soot, spring launch, bucket on head, angel float) sell the MAD-strip mood [W].

## 5. Structure

- Modes: 1 player vs computer, or 2 players simultaneous [W][C64].
- 8 embassy layouts from 6 to 36 rooms, larger ones with hidden passages; combined with IQ 1 to 5 = "40 levels" (Spectrum) [CRASH][SPEC]. BBC: difficulty 1 to 7 sets room count and time [BBC]. Amiga: random embassies, some two-floor with ladders and holes under rugs [AMI].
- Both spies may start in the same room a few steps apart (BBC) [BBC].
- One round per game; no saving. Win = escape with everything; otherwise the plane leaves [AMI].

## 6. Presentation

- Split screen: White on top, Black below, trapulator panel at the side [AMI]. One shared view when together [CRASH].
- C64: colourful rooms and spies; Spectrum: mostly black and white [CRASH].
- C64 music by Nick Scarim: a jaunty, sneaky looped tune (toggle with S) [W][C64]. Sound effects: footsteps, door creaks, bleeps on setting traps, thwacks in fights, explosion, alarm light flashing when time is nearly up [AMI][CRASH].
- Characters are the MAD spies: pointy-nosed, wide-brimmed hats, identical but for colour. Their likeness is trademarked; a remake must use its own designs.

## 7. Remake notes

- **Keep:** simultaneous split screen; one-carry rule except the briefcase; trap/remedy pairs; time bomb as the undefusable room-clearer; own traps can kill you; timer as the shared resource (deaths cost time); dropped loot on death; watching the rival's screen.
- **Modernise:** direct trap/next buttons instead of double-tap menus; generous interaction range; always-on mini map; touch controls; gamepad support; colour-independent trap markers (icons, not just colour); optional pause.
- **Legal:** "Spy vs. Spy", the spy characters and the MAD look are trademarks (DC/Warner). Use an original title (Dead Drop does), original character designs, no MAD lettering, no Nick Scarim tune, no original room layouts. Mechanics are not protected.

## 8. Open questions

- Death time penalty: 30 s [W] vs 20 s game + downtime [AMI]; likely varies per port.
- Starting clock per level; trap counts per spy: not found.
- Whether setting a trap costs a fixed time or just the animation length.
- C64 room counts per level (Spectrum says 6 to 36; C64 level count may differ).
- NES differences (Kemco port): not researched here.
- Amiga says winning requires reaching the exit; Spectrum text hints the guard checks for "four objects" only; all other sources include the briefcase.

## 9. Gaps (Dead Drop vs original)

| Area | Original | Dead Drop |
| --- | --- | --- |
| Remedies | Hidden in fixed furniture (fire box, tool box, coat rack, first-aid kit) | Lie on the floor; reappear elsewhere after use |
| Time bomb | 15 s fuse | 10 s fuse |
| Death penalty | ~30 s (or 20 s + downtime) | 15 s plus 5 s respawn |
| Same room | Screens merge; no searching or trap setting | Split screen stays; searching and trapping still allowed (*from code reading*) |
| Setting traps | Costs clock time, scores points | 0.5 s animation only; 2 of each trap, 1 time bomb |
| Gun trap | Gun with string strung to a door | Gun simply set on a door |
| Combat | Hold fire + stick: overhead swing or jab; 5-7 hits | One button swing, about 4-5 hits (20-25 damage of 100) |
| Map | Separate screen; dots for item rooms; costs points | Always visible; shows exit and your position |
| Scoring | Points / rank | None; win or lose only |
| Levels | 8 layouts (6-36 rooms) x IQ 1-5 | 3 random sizes (9, 12, 20 rooms) x 3 CPU levels x 3 clock lengths |
| Extras | none | Online play, gamepads, procedural embassies |

## 10. Sources

- [W] Wikipedia, Spy vs. Spy (1984 video game): https://en.wikipedia.org/wiki/Spy_vs._Spy_(1984_video_game)
- [C64] C64-Wiki, Spy vs Spy: https://c64-wiki.com/wiki/Spy_vs_Spy
- [AMI] Amiga manual (1989): https://www.gamesdatabase.org/Media/SYSTEM/Commodore_Amiga//Manual/formated/Spy_vs._Spy_-_1989_-_Wicked_Software.htm
- [SPEC] ZX Spectrum instructions: https://sunsite.icm.edu.pl/packages/sinclair/docs/instructions/games-text/spyvsspy.txt and https://rk.nvg.ntnu.no/sinclair/instructions/spyvsspy.html
- [CRASH] Crash #19 review: https://www.crashonline.org.uk/19/spyvsspy.htm
- [BBC] BBC/Electron instructions: https://8bs.com/elecgame/spy_vs_spy.htm
- [DDG] Data Driven Gamer, C64 playthrough: https://datadrivengamer.blogspot.com/2022/11/game-346-spy-vs-spy.html
