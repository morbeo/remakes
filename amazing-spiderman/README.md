# Threadline

A browser remake of the 1990 DOS game The Amazing Spider-Man (Oxford Digital Enterprises / Paragon): a flip-screen puzzle platformer where the hero crawls up walls and along ceilings, swings on a web line, trips switches and fights traps on the way to a rescue. Everything here is original: the hero (Wren), the villain (the Projectionist), the film-lot setting, the rooms, the art and the sound. Graphics are drawn in code and sound is synthesised, so the page works offline from one file.

## Play

The Projectionist has tied up the crew of the Lumen Lot inside their own sets. Work through five sets of three rooms and free the crew member at the end of each; your brother Ossie is in the last one. Rooms flip like screens: walk off an open edge to reach the next one.

| | |
| --- | --- |
| Move | Arrows or `W` `A` `S` `D` move along whatever surface Wren is on: floor, wall or ceiling. The arrow pointing into the surface crouches, the one pointing away stands up, and pressed again while standing leaves the surface |
| Climb | Walk into a rough wall, or press `↑` facing one. Press `↑` in a jump to grab a ceiling. Walking or crawling past the edge of a rough block carries on round the corner (off a floor edge, hold `↓` or be crouched) |
| Jump | `↑` on a floor with no wall to climb, or `Z`, `Space` or `J` from any surface. Hold for a full jump, tap for a hop |
| Web | Hold `X` (or `K`, `C`) to take aim, steer the aim with the arrows, and let go to shoot; with no arrow it goes straight ahead (away from a wall you cling to). A marker shows where the line will land. In the air, `X` + an arrow shoots at once. A click or tap on the screen fires at that spot. Fire again to let go. No webs while crouching |
| Swing | A line fired from a surface hangs slack; jump or step off to swing on it. `←` `→` pump, `↑` `↓` climb up or down the line. Climb to the top and Wren catches hold of the ceiling or wall the line is stuck to |
| Restart room | `R` (free; use it if a crate gets stuck) |
| Game speed | `-` slower, `=` faster (25% to 150%), like the original's speed keys |
| Pause / mute | `P` or `Esc` / `M` |
| Touch | On-screen pad, WEB and JUMP buttons (hold WEB and press a direction to aim); tap the screen to fire at a spot |
| Gamepad | D-pad or stick moves, A jumps, X/B/RT fires the web, Start pauses |

## Rules

- **Energy** (red bar) drops on spikes (25), beams (30), the live rail (34), robots and drones (20) and turret shots (15). At zero you lose a life and the room restarts from where you entered it. Three lives per set; a set restarts when they run out. Hearts refill 35 energy.
- **The web never runs out** and has no range limit: the line flies until it hits something.
- **Rough brick** holds a climber and a web. **Glass** holds neither. The **live rail** shocks on touch.
- A web that hits a **switch** flips it; walking into one flips it too. A web that hits a robot, drone or turret ties it up for a few seconds.
- **Gates** (striped) open while their colour's switch is on. **Beams** come in two kinds: dotted when off, solid when on; some go off with their switch, some come on with it.
- **Crates** push when you walk into them. A purple gate stays open while something sits on its **plate**, a one-tile notch in the floor.
- The web line is instant and never tugs you: it lands the moment you fire, and only swinging or climbing it moves you. Climb up the line with `↑` before swinging low over spikes.
- Crouching makes Wren half as tall, so low gaps need it. Upright or crouched, on floors, walls or ceilings, he moves at one speed.
- Running jumps, wall jumps and fast swings end in a somersault.
- Movement keeps its momentum: runs accelerate and skid, swing speed carries into the jump and the landing, and a short tap of jump gives a short hop.
- Freeing a crew member unlocks the next set on the title screen (saved in the browser).

## Stunt Rehearsal

A practice room, open from the title screen (or `?set=practice`), for trying every move against traps that switch on and off by themselves. Nothing costs a life there, hearts come back, and a knockout sends you to the start.

- Rising spikes and pulsing beams cycle in waves; each one blinks before it switches on.
- A live floor strip powers up and down under a web anchor point.
- A row of rough blocks fades out and comes back, dropping anyone clinging to it.
- A ceiling turret pops up, fires for a while and hides again.
- Portals spawn drones and a floor hatch spawns robots; each lasts a while, then vanishes in a puff.

## Tilt Stage

The fourth set is built on a stunt rig, after the original's space set where every room has its own gravity. The Moon Set has low gravity, the Side Set is built on its side (gravity pulls to the right of the screen, and you fall through a gap in the "floor" into the next room) and the Upside-Down Set has gravity pulling up. The arrows always mean the screen direction.

## Classic feel

The title screen switches between **Modern** (quick and smooth) and **Classic (1990)**, which uses the numbers measured from the DOS original (see [RE.md](RE.md)): Wren walks 2.3 tiles a second with no run-up or skid, crouches for a moment before every jump, jumps 1.6 tiles high with 1.2 s in the air, has little air control, and is drawn at the original's 9 frames a second. Webs aim the original's four ways relative to facing: forward, up, diagonally up and diagonally down (`←`/`→` the other way turns round). The choice is saved in the browser.

## Layout

`index.html` holds everything: the room maps (30 by 18 tiles, or 18 by 30 for a room tipped on its side, as strings at the top of the script with a legend), the physics (fixed 60 Hz step; ground, air, wall, ceiling and swing states, run in each room's own gravity frame and turned only for drawing, the arrows and the exits), actors, drawing and the UI. `?set=2&room=3` jumps straight to a room for testing; `?set=practice` opens the practice room. `window.TL` exposes the state and a `sim(frames)` stepper for scripted tests and the screenshot recipe.
