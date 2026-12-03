# Elasto Mania: research notes

Notes on the original game, for the Spring Rider remake in this folder. Unverified claims are marked **(guess)**.

## 1. Overview

| | |
| --- | --- |
| Title | Elasto Mania (community short name "Elma") |
| Year | Released January/February 2000 (Wikipedia gives January 2000, Steam gives 1 Feb 2000) |
| Developer | Balázs Rózsa (programming); the internal levels have many credited designers |
| Predecessor | Action SuperCross ("Across", 1997), same author |
| Platforms | Windows (original). Later ports: BeOS. *Elasto Mania Remastered*: Steam (May 2020), then Switch, PS4/PS5, Xbox One/Series, GOG (2022) |
| Sequel | Elasto Mania 2 (iOS 2014, Windows 2017) |
| Levels | 54 internal levels in the full game; the shareware demo has the first 18 |

**Core loop:** a 2D side-view motorbike runs on a soft, springy physics model. Each level is a set of polygons. You steer the bike (throttle, brake, rotate, turn around), collect every apple, then touch the flower to finish. A run ends at once if the rider's head touches the ground or if the head or either wheel touches a killer. The clock counts up. Players chase their best time on each level, and the speedrun community has kept doing this for more than 20 years.

## 2. Controls

### Original (defaults, keyboard only)

| Action | Key | Notes |
| --- | --- | --- |
| Gas | Up | Spins the rear wheel only |
| Brake | Down | Locks both wheels |
| Rotate CCW (volt) | Left | Works on the ground and in the air |
| Rotate CW (volt) | Right | |
| Turn | Space | Flips which way the rider faces, so the other wheel becomes the driven wheel |
| Alovolt | Left+Right together, or a bindable key | A stronger clockwise volt; a curiosity, not needed for any internal level |
| Screenshot | I | |
| Menu / quit run | Esc | |

All keys can be rebound, and two-player split screen has a second key set **(guess on the details of the second set)**.

### Proposed browser mapping

| Action | Keyboard | Mouse | Touch |
| --- | --- | --- | --- |
| Gas | Up / W | - | Big button, bottom right |
| Brake | Down / S | - | Button, bottom right, below or beside gas |
| Rotate CCW / CW | Left / A, Right / D | - | Two buttons, bottom left |
| Turn | Space | - | Button between the two clusters |
| Alovolt | Left+Right, or bindable | - | Pressing both rotate buttons |
| Restart | Enter | Button | Button |
| Menu | Esc | Button | Button |

Touch buttons should be large, allow several to be held at once (multi-touch), and react on `pointerdown` with no delay.

## 3. Mechanics

### Rules
- **Finish:** touch the flower (exit). If the level has apples, you must take all of them first. Touching the flower before then does nothing.
- **Death:** the head touches any polygon; or the head or a wheel touches a killer. The run restarts.
- **Collision bodies:** only the **head and the two wheels** interact with the level. The bike frame and the rider's body pass through walls with no penalty (Wikipedia). Which parts can collect apples or the flower is not stated in the sources; head and wheels is the likely answer **(guess)**.
- **Double-apple bug:** if both wheels touch one apple on the same frame, it counts twice, so a level can end with an apple left. The community calls this the "Hooked bug" and uses it on purpose ("pick and skip").

### Objects

| Object | Count / limits | Behaviour |
| --- | --- | --- |
| Start | exactly 1 | Where the bike spawns |
| Flower (exit) | 1 or more | Goal; works only once every apple is taken |
| Apple (food) | 0 or more | Must all be taken. Each apple has a gravity setting: none, up, down, left or right. Taking a gravity apple changes the direction of gravity for the rest of the run (gravity levels sometimes need upside-down driving). |
| Killer | 0 or more | Spiky rotating wheel; head or wheel contact kills |
| Polygons | 1200 max (300 in older versions) | Solid ground. They must not intersect. Areas inside or outside alternate (even-odd), so caves, ceilings and thin "hang" polygons are all possible |
| Grass polygons | part of the polygon limit | Decorative only. The longest horizontal edge gets no grass |
| Pictures / textures | 5000 max | Decorative; come from the LGR graphics file |

Object limit: 252 in total (previously 52). Vertex limit: 20000 in total, 1000 per polygon.

### Bike and techniques (community names)
- **Volt:** a key press gives the bike a rotation impulse. Used mostly in the air to set the landing angle, and on the ground to lift a wheel.
- **Alovolt:** a strong clockwise volt.
- **Brutal volt:** a full 360° volt on flat ground. Combined with a bounce, it adds height or speed.
- **Bounce:** compress the suspension and let it go at the right moment, often with brake, to spring up.
- **Stretch:** at high speed, a wheel that is stopped suddenly stretches the elastic frame, and the frame snaps back.
- **Hang:** drive upside down on a thin polygon with one or both wheels.
- **Pipe:** ride sideways through a low tunnel, tapping turn or volt to keep the head off the floor and ceiling.
- **Pushing:** pressing against walls, stairs, ceilings or poles adds speed. Braking against a wall can turn momentum into a useful direction.
- **Turn in the air:** flipping direction moves the head, because the head is off the bike's centre. This is used to dodge killers.
- Every internal level can be finished without rotating, and many without gas. Brake is optional.

### Scoring and timing
- Time only, counting up. Shown as `m:ss,hh` (hundredths, comma as the decimal sign), e.g. `1:06,79`.
- Each level keeps a top-ten list of single-player times, plus one for multiplayer **(guess on the multiplayer list)**.
- Replays (`.rec`) are capped at 5 minutes and saved in a `rec` folder. The exact time of a replay needs an external tool, so the internal timer is finer than hundredths **(guess)**.
- No points, lives or apple score.

## 4. Feel

- **Elastic bike:** the wheels hang off the frame on springs. The bike wobbles, compresses on landing and stores energy that can be released, so bounces and stretches are where skill shows. Critics called the model "brutally unforgiving".
- **Rear-wheel drive:** only the driven wheel gets torque, and Turn swaps which wheel that is. Throttle also makes the bike pitch, so gas is used for balance as well as speed.
- **Brake locks both wheels.** Locked wheels slide, and braking on a slope or wall redirects momentum.
- **Volts are impulses, not a steady rotation.** The timing of each press matters more than holding the key. (This is how the community describes it; the exact impulse size is not documented.)
- **Grip:** high wheel friction. Players say that turning vsync off gives better grip and bounces, which suggests the physics step depends on the frame rate. A remake should use a fixed physics step.
- **Collision:** circles for the wheels and head, against line-segment polygons. No body or frame collision.
- **Camera:** follows the bike, with an option to keep it centred (recommended for pipes). The view does not rotate with gravity.
- **Fast restart:** a crash or Enter puts you back at the start almost at once. This drives the short, repeat-until-perfect loop.

## 5. Structure

- **Single player:** 54 internal levels, unlocked in order. The levels teach skills (driving, volting, hanging, gravity, killers) and get much harder towards the end. The last levels are notoriously hard.
- **Shareware:** the first 18 levels only. External levels and most replays need the registered version.
- **External levels:** `.lev` files made in the built-in editor. The editor checks that polygons do not intersect and that the start and flower are not inside the ground, then offers "Save and Play".
- **Multiplayer:** two-player split screen on one keyboard. The official 1.11a release has no online play. The community patch EOL (Elma Online, 2006) adds real-time online play, a battle system and stats.
- **Saving:** `state.dat` stores progress, top-ten lists and settings.
- **Secrets:** five secret areas hidden in internal levels.
- **Remastered (2020+):** more than 100 extra levels, Steam leaderboards, Workshop, achievements, cloud saves, split screen.

## 6. Presentation

- **Art:** small bitmaps in an LGR graphics file: tiled ground and sky textures, grass edges, decorative pictures (trees, signs and so on), an animated apple with 9 frames, an animated killer and flower, and a rider in a helmet on a motocross bike. The look is flat and colourful, late-90s shareware.
- **Resolution:** original default 640x480, with higher modes in options **(guess)**. Remastered supports modern resolutions.
- **Sound:** an engine note that changes pitch with wheel speed, plus short sounds for the apple, crash and finish. There is no in-game music track **(guess, not confirmed by the sources)**.
- **UI:** simple text menus, level list with best times, timer and apple counter on screen during play.

## 7. Remake notes

**Keep**
- Only the head and wheels collide. A head touch kills; a killer kills on head or wheel contact.
- Rear-wheel drive with a Turn that swaps the driven wheel; brake that locks both wheels.
- Volt as an impulse on key press (do not let holding the key rotate the bike forever), with alovolt when both are pressed.
- All apples before the flower; gravity apples.
- A springy suspension that stores energy, and a fixed physics step so results are the same at any frame rate.
- `m:ss,hh` timer, instant restart, a local top-ten list per level.
- A polygon level model: closed shapes, caves, ceilings and thin hangable polygons.

**Modernise**
- Touch controls with multi-touch support; scale the canvas to the screen; allow landscape and portrait.
- Remappable keys; options for a centred camera and reduced motion.
- Accessibility: high-contrast mode for objects, colourblind-safe colours for killer and apple versus flower, a pause that freezes the timer, an optional slow-motion practice mode that does not save times.
- Ghost replays of your best run, stored as input logs (deterministic physics makes this cheap).
- Level sharing by code or URL.

**Legal limits**
- Do not use the names "Elasto Mania", "Elma" or "Action SuperCross" as the product name. A plain tribute line is fine.
- Draw all art in code; synthesise all sounds; never load LGR or PCX graphics.
- Do not recreate the 54 internal levels or their names. Design original levels that teach the same skills.
- Game rules and mechanics (apples, flower, killers, elastic bike) are not protected by copyright, but the level files, graphics and text are.

## 8. Gaps (Spring Rider vs. the original)

Based on `README.md` and `index.html` in this folder.

| Area | Original | Spring Rider |
| --- | --- | --- |
| Level shape | Free polygons: caves, overhangs, thin hang bars, several separate shapes | One ground line from left to right plus rectangular blocks, with a far ceiling. No hanging or pipes on free shapes |
| Gravity apples | Up, down, left, right | None; gravity is always down |
| Rotation | Volt impulse per press; alovolt | Holding a key gives a continuous lean (capped); a fresh press adds a volt, with a 0.25 s cooldown. No alovolt |
| Collision with objects | Head and wheels (body passes through) | Apples and flower can also be taken with a body circle (radius 0.5) |
| Double-apple bug | Present | Absent (each apple counts once). Probably better to leave it out |
| Leaving the level | Not possible (closed polygons) | Falling below the map or past its ends kills |
| Levels | 54 internal levels | 6 levels plus a seeded random generator and an editor |
| Records | Top-ten list per level, replays, split-screen 2P | One best time per level; no replays, ghosts or 2P |
| Timer | `m:ss,hh` | `mm:ss:hh` (close enough; consider a comma or period for hundredths) |
| Physics step | Tied to frame rate (vsync affects grip) | Fixed 480 Hz step, which is better for reproducibility |
| Sharing | Files (`.lev`, `.rec`) | Level codes and links. The share link base points at an external artifact host, and the gallery needs a connection |

## 9. Open questions

- Exact physics constants: frame mass, wheel radius, spring stiffness, volt impulse size, gravity strength. No public disassembly was found in this pass. The Elmanager project (open source) and the EOL client may contain physics code worth checking.
- Does the rider's body or frame collect apples, or only the head and wheels?
- Exact rule for a flower touched before all apples are taken (it is ignored, but does it make any sound or cue?).
- Original resolution, colour depth, and whether there is any music.
- Internal timer resolution (hundredths shown; replays suggest finer).
- How Action SuperCross differs in detail (level count, physics changes). The page could not be fetched in this session because the fetch budget ran out.

## 10. Sources

- Wikipedia, Elasto Mania: https://en.wikipedia.org/wiki/Elasto_Mania (release, platforms, 54 and 18 levels, head and wheels collision, versions 1.11a/1.3, sequels, remaster)
- Elma Wiki, Playing: https://wiki.elmaonline.net/Playing (controls, alovolt, techniques: bounce, stretch, hang, brutal volt, pipe)
- Elma Wiki, Level editing: https://wiki.elmaonline.net/Editor (object types, apple gravity, grass polygons, limits, topology check)
- Moposite, Playing knowledge: https://moposite.com/info_knowledge_playing.php (technique categories, time format, gravity levels, rotate keys not required)
- Moposite, FAQ: https://moposite.com/info_help_faq.php (screenshot key, 5-minute replay cap, shareware limits, double-apple "Hooked" bug, vsync and grip, secret areas)
- Moposite, LGR dev kit readme: https://moposite.com/misc_text_files/elma_readme_dk.txt (food, killer and exit animations; QFOOD1-9)
- Steam, Elasto Mania Remastered: https://store.steampowered.com/app/1290220 (remaster features, more than 100 extra levels, split screen, leaderboards)
- Elmanager (level and replay tool, possible physics reference): https://github.com/Smibu/elmanager
- Moposite, Action SuperCross page (not fetched): https://moposite.com/info_games_across.php
