# Spacewar (DOS) – research notes

Design brief for **Sunwell Duel**, a browser remake of Spacewar "as played on DOS PCs". Claims carry a source tag like [U] (see **Sources**). Anything marked *(guess)* or *(unverified)* still needs checking against the DOS program or its `SPACEWAR.DOC`.

## 1. Overview

**Which DOS version.** The most likely candidate is **Bill Seiler's SpaceWar for the IBM PC (1985)**, which circulated as freeware or shareware.

- Home of the Underdogs credits it to "B. Seiler & Matthew Russell", copyright B. Seiler, 1985. It calls the game "very faithful to the original" and says it takes about 9 KB [U].
- Good Old Days also lists "B Seiler", 1985 [G].
- MobyGames has a shareware DOS entry that matches its feature set [M1].
- A shareware text file titled "SPACEWAR VERSION 1.70" survives in a CGA games collection (`GAME_CGA/SPACEWAR.LZH/SPACEWAR.DOC`) [D]. This is probably the same program at a later version *(unverified: the file could not be fetched)*.
- MobyGames lists an unrelated 1985 DOS "Spacewar" next to 1969 and 1976 versions [M2]. It is a simple sun-and-torpedoes port and **not** the version the remake follows.

**Lineage**

| Year | Version | Notes |
| --- | --- | --- |
| 1962 | *Spacewar!* for the DEC PDP-1 at MIT | Steve Russell, with Martin Graetz and Wayne Wiitanen (concept), Bob Saunders and Steve Piner (code), Dan Edwards (star gravity) and Peter Samson ("Expensive Planetarium" starfield). Playable by February 1962, released April 1962 [W]. |
| 1966–68 | "Minnesota Spacewar" on a CDC 3100 | Albert Kuhfeld. It added limited fuel and torpedoes, retro thrusters, and a "hyperspace" that makes the ship invisible but leaves it steerable, an ancestor of the cloak [K]. |
| 1974 | PDP-11 port, DECUS 11-192 | Bill Seiler and Larry Bryant. Setup prompts offer: sun with gravity on or off, reappearing torpedoes, torpedo count (default 64), hits needed to destroy a ship (default 32) and torpedo speed [L]. This is the first known Seiler Spacewar and already uses a hit-point-like damage model. |
| 1978 | Atari 2600 *Space War* | Good Old Days says the DOS game borrowed its shield/weapon energy split from this version [G]. |
| 1985 | IBM PC (DOS), B. Seiler | The version described in this file. |

**Core loop (DOS 1985).** Two ships, each flown by a human or the computer, duel on a black field. An optional central sun or planet pulls ships and torpedoes toward it [M1][U].

- Every action draws on one energy pool: firing long-range photon torpedoes or short-range phasers/lasers, using the impulse engine, cloaking and jumping to hyperspace [M1][G].
- Energy can be moved between the shield and the weapons pool [G].
- A ship with no shield energy left is destroyed by the next hit. The surviving ship wins the round [M1].

## 2. Controls

**Original inputs**

- **PDP-1:** At first, four front-panel switches per player. From March 1962, Saunders' hand-held control boxes: a rotate left/right lever, a thrust/hyperspace lever and a silent torpedo button [W].
- **PDP-11 (1974):** Analog joysticks, with one potentiometer for thrust and one for angle [L].
- **DOS 1985:** Both players share the PC keyboard. The exact key layout was not found online; it is in `SPACEWAR.DOC` [D] *(open question)*.

**Proposed mapping** (already used by the remake)

| Action | P1 keys | P2 keys | Touch |
| --- | --- | --- | --- |
| Rotate | A / D | J / L or arrow keys | left pad |
| Thrust | W | I / Up | right pad |
| Torpedo (blaster) | S / Space | K / Down | right pad |
| Laser/phaser | X | M or / | right pad |
| Hyperspace (teleport) | Q | U / Right Shift | right pad |
| Shield (hold) | E | O | left pad |
| Cloak (hold) | R | P | left pad |
| Energy to shield / shield to energy | Z / C | N / , | right pad |

- All keys can be rebound.
- On touch screens in 2-player mode, the second player's pad is mirrored across the top of the screen.
- Mouse: menus only. Mouse aiming would not fit the rotate-and-thrust feel.

## 3. Mechanics

**DOS 1985 (from secondary sources)**

| Element | Behaviour | Source |
| --- | --- | --- |
| Energy pool | Shared by weapons, engine, cloak and hyperspace. Split between shield and weapons, and the player controls the split. | [M1][G] |
| Photon torpedoes | Long range. Cost energy. Pulled by gravity. | [M1][U] |
| Phasers / lasers | Short range. Cost energy. | [M1][G] |
| Impulse engine | Thrust that costs energy. | [M1] |
| Cloak | Ship becomes invisible for a while. Costs energy. | [M1][G] |
| Hyperspace | Escape to another spot on screen. Costs energy. | [M1][G] |
| Gravity | Optional. Pulls ships **and torpedoes** toward the centre. | [M1] |
| Sun or planet | Optional and separate from the gravity toggle. Hitting it drains shield energy. | [M1][G] |
| Death | With zero shield, the next hit destroys the ship. | [M1] |
| Computer opponent | Either ship can be computer-controlled. A 2005 review calls the AI very weak. | [M1][G] |

**Energy numbers.** The remake's source comment and README say these come from the original DOS instruction screen. They **could not be checked against a primary source** during this research *(unverified)*.

| Item | Value |
| --- | --- |
| Torpedo | costs 1, deals 4 damage |
| Laser | costs 1, deals 2 damage |
| Engines | 1 energy per ½ s |
| Cloak | 1 energy per ½ s |
| Hyperspace | 8 energy |
| Recharge | 1 energy per 2 s |

**PDP-1 reference (for lineage)**

- The star's gravity bends the paths of ships. Ships that leave one edge come back on the opposite edge [W].
- Ships carry a limited number of torpedoes, and there is a cooldown between shots [W].
- The first version allowed three hyperspace jumps. Later versions removed the limit but gave each jump a chance of destroying the ship [W].
- The two ships are traditionally called the "Needle" and the "Wedge" *(from memory; the remake uses these names)*.

## 4. Feel

- Newtonian inertia: thrust adds velocity along the facing, and there is no drag *(standard for the series; guess for DOS)*.
- Inverse-square gravity is the skill ceiling. Good players curve torpedoes around the sun [U].
- Lasers are for close range and torpedoes are for long range [M1]. The interesting choice is managing energy: spend it on attack or keep it as shield [G].
- Cloak and hyperspace are escapes that cost resources. Minnesota's invisible-but-steerable hyperspace is the ancestor of the cloak [K].
- Camera: one fixed screen with the sun in the middle and no scrolling [U].

## 5. Structure

- Modes: human vs human, or human vs computer. Computer vs computer may also be possible *(guess, because either ship can be set to computer [M1])*.
- Options: gravity on/off and sun/planet on/off [M1][G]. The PDP-11 version also had torpedo count, hits to kill and torpedo speed [L]. The DOS version may have similar settings *(unverified)*.
- Rounds: the last ship standing wins [M1]. How the DOS version scored a match is unknown.
- No levels, campaign or saving.

## 6. Presentation

- Black-and-white vector-style line graphics, like the original [U].
- The archive filed it under CGA [D], so likely 320×200 or the 640×200 monochrome mode *(guess)*.
- A PCjr reviewer reports lockups in its "tweaked" CGA mode [M1].
- Sound: PC speaker beeps *(guess)*.
- The PDP-1 drew on a Type 30 point-plot CRT and added a real starfield ("Expensive Planetarium") [W].

## 7. Remake notes

- **Keep:**
  - The shared energy pool and the shield/energy transfer.
  - Torpedoes plus short-range lasers.
  - Cloak and hyperspace.
  - Separate toggles for gravity and for the sun.
  - A star whose contact drains shield.
  - Wraparound edges.
- **Modernise:**
  - A stronger CPU opponent than the original, with difficulty levels.
  - Touch pads and rebindable keys.
  - A light-themed menu.
  - Colour-blind-safe ship colours combined with distinct ship shapes.
  - A reduced-motion option for the teleport particles.
- **Legal:**
  - The DOS game was freeware or shareware, and its code and text are still under copyright.
  - The game concept is free to use.
  - Use original names, art and sound, and do not reproduce the DOS instruction text. The current Sunwell Duel name and its drawn-in-code ships meet this.

## 8. Open questions

- The exact DOS key layout, energy and shield limits, damage values and scoring. All of these should be in `SPACEWAR.DOC` v1.70 [D], which could not be retrieved.
- Do the remake's "instruction screen" numbers match v1.70 or an earlier version?
- Who is "Matthew Russell", the co-credit given by [U] only? It may be a confusion with Steve Russell.
- Are torpedoes in the DOS version unlimited (energy only) or also capped by a count?
- Did the DOS version have a shield the player switches on, as the remake's hold-to-shield does, or only a passive shield pool?
- Does the DOS version have recharge near the sun?
- Edges: wrap or bounce?
- Does hyperspace carry any risk of destroying the ship, as in the PDP-1 version?

## Gaps (Sunwell Duel compared with the DOS original)

- **Additions with no source found:**
  - Faster solar recharge near the star (up to 8×).
  - A bounce-edge option.
  - Configurable points-to-win.
  - Rich tuning UI with an Advanced settings panel.
  - Teleport animated as streaming particles.
  - Lasers that shoot down torpedoes.
- **Shield model:** In the remake, holding the shield key makes hits drain energy instead of shield. Sources only describe a shield/weapon energy split [G], so this is *unverified*.
- **Damage model:** The remake destroys a ship when its shield reaches 0 after a run of 4- and 2-point hits. MobyGames describes the original as: shield at zero, then the next hit kills [M1]. The behaviour is close, but the remake may lack that final "one more hit" step.
- **Presentation:** The remake uses colour ships on a light-themed page with synthesised sound. The original was monochrome CGA vector-style graphics with a PC speaker.
- **CPU opponent:** The remake's CPU is much stronger and has skill levels, while the original's was reportedly poor [G]. This is a deliberate improvement.
- **Energy numbers:** The defaults come from the remake's own claim about the DOS instruction screen and have not been independently verified.

## Sources

- [U] Home of the Underdogs, SpaceWar (DOS, 1985): https://homeoftheunderdogs.net/game.php?id=3916
- [G] Good Old Days, Spacewar review: https://goodolddays.net/en/game/Spacewar
- [M1] MobyGames, Spacewar (DOS shareware): https://www.mobygames.com/game/34848/spacewar/
- [M2] MobyGames, unrelated Spacewar entry (1969/1976/1985): https://www.mobygames.com/game/196577/spacewar/
- [D] "SPACEWAR VERSION 1.70" documentation (CGA collection, not retrievable during research): https://discmaster.textfiles.com/file/4599/All%20Fritz.zip/All%20Fritz/FILES/GAME_CGA/SPACEWAR.LZH/SPACEWAR.DOC
- [L] Mattis Lind, PDP-11 SPACEWAR (Seiler and Bryant 1974 port, DECUS 11-192): https://github.com/MattisLind/SPACEWAR
- [K] mass:werk, Minnesota Spacewar reconstructed: https://www.masswerk.at/spacewar/minnesota
- [W] Wikipedia, Spacewar!: https://en.wikipedia.org/wiki/Spacewar!
- Further reading: mass:werk Spacewar! emulation and code notes: https://www.masswerk.at/spacewar/ and https://masswerk.at/spacewar/inside/
