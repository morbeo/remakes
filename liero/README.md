# Burrow Feud

A browser remake of Liero (Joosa Riekkinen, 1998): two worms in a destructible dirt level, five weapons each, a
ninja rope, and a lot of blood. The weapon, particle, explosion and worm-physics tables are the original's, read out
of a copy of the game with `tools/liero_re.py` (see [RE.md](RE.md)), and the game runs at the original 70 frames
per second in 16.16 fixed point. Every round is played on a **freshly generated level** from a seed. Graphics are
drawn in code and sound is synthesised, so the page works offline from one file.

## Play

Pick players (1 vs CPU, 2 on one keyboard, or watch two CPUs), a game type, a level style and a seed, then choose
five weapons each (or go straight in with five random ones). Worms respawn at a random spot after each death:
press Fire to come back.

| | 1 player | 2 players: P1 | 2 players: P2 |
| --- | --- | --- | --- |
| Walk | `←` `→` or `A` `D` | `A` `D` | `←` `→` |
| Aim | `↑` `↓` or `W` `S` | `W` `S` | `↑` `↓` |
| Fire | `X` or `K` | `Left Shift` or `F` | `/` or `Numpad 0` |
| Jump | `Z`, `J` or `Space` | `Z` or `E` | `.` or `Enter` |
| Change | `C`, `L` or `Shift` | `X` or `Q` | `,` or `Right Shift` |
| Dig | `←` + `→` together, or `V` | `A` + `D`, or `V` | `←` + `→`, or `M` |

- **Change + Left/Right** switches weapon. **Change + Jump** throws the ninja rope, **Change + Up/Down** reels it in
  and out, **Jump** lets go.
- `P` or `Esc` pauses, `N` toggles sound.
- On touch screens (one player) there are on-screen buttons: a d-pad on the left, Fire, Jump, Rope, Dig and Weapon on
  the right. Rope is Change + Jump held: keep holding it and use the d-pad to reel.

## Game types

| Game | Goal |
| --- | --- |
| Kill'em All | Last worm with lives left wins (5 to 30 lives, 15 in the original) |
| Game of Tag | The last worm killed is "it" and its clock runs. First to fill the time limit loses |
| Hold the Zone | Hold the dotted zone alone to capture it; the holder's clock counts up. First to the time target wins. The zone moves every 30 s or so |

## Levels

The level is 504 x 350 pixels of dirt (diggable), rock (not) and air, with shadows cast down-left as in the
original. Styles: **Classic burrow** (the original's own random-level recipe: solid dirt, short tunnel clusters,
boulders), **Caverns** (cellular-automaton caves), **Sky islands** (floating islands over hills: bring a rope),
**Canyon** (a ridge with tunnels and broken rock strata) and **Hive** (chambers with thin dirt walls). The same
style and seed always give the same level; the weapon screen shows a preview and can roll a new one.

## Options

- **Loading times** 50 / 100 / 200 % scales every reload, like the original's loading-time setting.
- **Bonus crates**: health crates (heal 10-60 %) and weapon crates (swap in a random weapon; 2 in 10 explode).
- **CPU skill**: easy, normal or hard (aim steadiness, lead on moving targets, how often it rethinks its weapon).

## Files

- `index.html`: the game.
- `RE.md`: what was decoded from the original and how the remake uses it, with the full weapon table.
- `RESEARCH.md`: background on the original and its community.
- `tools/liero_re.py`: reads the tables, sprites and sounds from your own copy of Liero 1.33-1.36.

Test hook: `window.BF` exposes the game state (`BF.G`), `BF.step()` (one 70 Hz frame) and `BF.render()`.
