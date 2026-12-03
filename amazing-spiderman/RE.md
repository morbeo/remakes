# The Amazing Spider-Man (DOS, 1990): reverse-engineering notes

Notes from taking apart the CGA build of the 1990 DOS game (Oxford Digital Enterprises / Paragon) to make
Threadline closer to it. Everything here was worked out from a privately owned copy. **No code, graphics, maps
or text from the original are in this repository**; the tools in `tools/` only read your own copy.

Status: room format and the movement engine are decoded and checked against the running game. Sprites, the
object list in each room, enemies and scoring are only partly understood (see [Open questions](#open-questions)).

## Tools

| Tool | Needs | What it does |
| --- | --- | --- |
| `tools/spl.js` | Node 18+ | Unpacks `ROOMS.SPL` / `BACKS.SPL`; lists rooms (exits, gravity, name) or renders them to PNG |
| `tools/re/spidey_re.py disasm` | `pip install capstone` | Recursive-descent disassembly of `SPIDEY.EXE` |
| `tools/re/spidey_re.py states` | Python 3 | Dumps Spidey's movement scripts as a state graph |
| `tools/re/spidey_re.py boot` / `trace` | `pip install unicorn pillow` | Boots the game headless (`tools/re/dosemu.py`), steps frames with held keys, prints Spidey's position per frame, saves CGA screenshots |

```sh
export SPIDEY_DIR=~/games/spiderman          # folder with SPIDEY.EXE, ROOMS.SPL, ...
node amazing-spiderman/tools/spl.js rooms
node amazing-spiderman/tools/spl.js sheet --out out          # out/rooms.png, every room
python3 amazing-spiderman/tools/re/spidey_re.py boot          # out/ingame.pkl + out/boot.png
python3 amazing-spiderman/tools/re/spidey_re.py trace "R*10 .*2 U*12 F*3 FR*3 .*4" --shots 3
```

The emulator is a small DOS/BIOS/CGA shim around Unicorn rather than DOSBox-X: it is scriptable from Python,
runs in a cloud sandbox, and can stop exactly at the top of each game frame. Keys are written straight into the
game's key-state table, so a trace is frame-exact and repeatable.

## The files

| File | Size | Contents |
| --- | --- | --- |
| `SPIDEY.EXE` | 231,936 | MZ executable, **not packed** (strings are plain). Hand-written 8086 assembly, no compiler runtime. Code is in two segments (`2CE9` game, `3091` sound/timer); `0FB3` is the data segment; the rest of the image is BSS that the data files are loaded into |
| `LOADSCRN.CGA`, `WINSCRN.CGA` | 16,000 | Full screens: CGA memory dump, two 8,000-byte banks (even lines, then odd lines), 2 bits per pixel |
| `BLOCKS.CGA` | 8,192 | Foreground tiles, 8x8 px, 16 bytes each (2 bytes per row, 2 bpp). A room uses tile numbers 1-63 |
| `SCENERY.CGA` | 4,096 | 256 backdrop tiles, same format |
| `SPIDS1/2.CGA`, `MASKS1/2.CGA` | 8,192 each | Spidey's frames and their AND masks. Rows are 6 bytes (24 px); frames look pre-shifted for sub-byte x positions (not fully mapped yet) |
| `SPIDFIGR.CGA`, `SKELFIGR.CGA` | 3,072 | The large Spider-Man figure in the right-hand panel, and the skeleton version shown as energy runs out |
| `HISCORE.CGA`, `CHARSET.CGA` | 3,040 / 2,048 | High-score panel, font |
| `ROOMS.SPL`, `BACKS.SPL` | 12,124 / 11,155 | Packed rooms and backdrops (below) |
| `MOVERTAB.DAT` | 768 | 256 three-byte records, mostly `00 00 B8`; used by moving objects (not decoded) |
| `MUS.COM` | 86 | A tiny PC-speaker beeper |

The EXE also asks for `.EGA` versions of the screens and tiles (VGA/EGA/Tandy/CGA are picked from a menu at start);
only the CGA set is in this copy.

## Start-up and the frame loop

1. Text-mode menu: video mode `1`-`4` (VGA, EGA, Tandy, CGA). Stored at `DS:0004`; bit 1 set means a 4-colour mode.
2. Loads the screens and tiles, then the title screen with a language menu (English, French, German, Italian, Spanish).
3. Hooks **INT 9** (its own keyboard handler: a 128-byte key-down table at `DS:968A`, indexed by scancode) and
   **INT 8** (the PIT is reprogrammed faster for music; the old BIOS handler is chained at the normal 18.2 Hz).
4. Main menu: Play, "Spidey Take 0", Exit, `J` joystick / `K` keys. A set of comic trivia questions is used as copy
   protection.

**Frame rate.** Each frame starts by waiting until DOS's time of day (INT 21h/2Ch, hundredths) has moved on by at
least `DS:9742` hundredths. The default is **10**. Because DOS time only advances on 18.2 Hz ticks, that is two ticks:
**one game frame every 0.11 s, about 9.1 frames per second**. `-` and `=` change the value (1 to 50), so the
player can run the game at anything from 18.2 fps down to 2 fps. All movement below is per game frame.

Per frame the loop: reads input; for each actor runs its script step, collision and contacts; handles room exits;
redraws changed tiles (tile values with low bits `18`-`1F` animate by cycling their two low bits); draws actors;
updates the HUD (score, room name, the Spider-Man figure in the right panel).

## Controls

Input is folded into one byte per frame: `8` up, `4` right, `2` down, `1` left, `10` fire. Keys: cursor keys or
`Q` `A` `O` `P`, space (also Ins and the keypad) to fire; the keypad diagonals set two bits. `S` toggles sound.

## Rooms

`ROOMS.SPL` and `BACKS.SPL` are archives of 64 entries. The file starts with big-endian 16-bit offsets (the first
offset is also the table size, `0x82`); empty entries have equal offsets. Each entry is packed with a small LZ/RLE
scheme: four header bytes (a fill byte and three escape bytes `E1 E2 E3`), then a stream where any other byte is a
literal and:

| Code | `n < 0x80` | `n > 0x80` |
| --- | --- | --- |
| `E1 n` | repeat the previous byte `n+2` times | copy `256-n` bytes from one row (32 bytes) back |
| `E2 n [b]` | write the fill byte `n+2` times | copy `257-n` bytes from `b` bytes back |
| `E3 n b` | copy `n+2` bytes from `0x200+b` back | copy `257-n` bytes from `0x100+b` back |

`Ex 80` is the escape byte itself. (`tools/spl.js` has a 30-line decoder.)

A room unpacks to about 750-930 bytes:

| Offset | Size | Meaning |
| --- | --- | --- |
| `000` | 704 | Tile map, 32 x 22 tiles of 8x8 px (256x176 px). Bits 0-5: foreground tile in `BLOCKS` (0 = show the backdrop). Bits 6-7: collision class |
| `2C0` | 1 | Film set x 4 (sets 0-7; the "Take" rooms between sets use 0) |
| `2C1` | 1 | Backdrop entry in `BACKS.SPL` (a 32 x 22 map into `SCENERY`) |
| `2C2` | 4 | Exits: room above, right, below, left (0 = none). The neighbours are unpacked too, ready for the flip |
| `2C6` | 1 | Flags (not decoded) |
| `2C7` | 2 | **Gravity**, y then x, signed, in quarter pixels per frame per frame |
| `2C9` | 5 | Running indices into the object tables (not decoded) |
| `2CE` | 24 | Room name, space padded, shown in the HUD |
| `2E6` | rest | Objects: switches, hazards, enemies (not decoded) |

Collision classes (`tile & C0`): `00` empty, `C0` solid, `40` and `80` are two single-class surfaces. Probes in the
movement scripts test for "empty", "any solid" or "exactly one of 40/80".

**World structure.** 52 rooms in use, in a prologue (the studio at midnight, lift and shaft), then seven film sets
of four to six rooms, each set ending in a "Take N" room that leads to the next set, then a video-code room and a
final room. Most rooms have gravity `(4, 0)`. Exceptions: the horror set has two rooms at `3` (lighter); the
sci-fi and space sets have rooms with **no gravity**, **sideways gravity** (`x = +4`, `x = -1`, `x = +1`), **reversed
gravity** (`y = -4`) and **low gravity** (`1`, `2`). A mine room uses `3`.

## Actors

Up to N actors (`DS:928B`), `0x32` bytes each from `DS:92B2`; actor 0 is Spidey.

| Offset | Meaning |
| --- | --- |
| `00` | Input bits this frame (for enemies: from their AI) |
| `01` | x, signed word, pixels |
| `03` | y, pixels |
| `04` | **Orientation**: bit 0 swaps x and y (on a wall), bit 1 and bit 2 flip an axis. Facing left is bit 1 |
| `05` | Sprite frame |
| `10` | Current script's flags (bit 0: physics on; bit 1: carries a web anchor) |
| `11` | Contact bits found by the physics step (blocked left/down/right/up) |
| `12` / `14` | Script pointer / where to go if the script's own probes fail |
| `16` / `18` | Quarter-pixel remainder / velocity (x, y) |
| `20`-`25` | Bounding box, used for touching enemies and pickups |
| `26` | Energy |

## The movement engine

Spidey (and every enemy) is driven by **data, not code**: a graph of small scripts in the data segment, run by one
interpreter (`2CE9:0889`). The same scripts serve floor, wall and ceiling, because every offset in them is
rotated by the actor's orientation before use. Walking up a wall is the floor walk with x and y swapped.

A script is:

1. A flags byte.
2. **Entry probes**: a list of `(mode, dx, dy)` tile offsets around the actor that must be empty / solid / a
   surface for the script to be allowed. Checked before every step; if they fail, jump to the fallback script.
3. A fallback script, an optional anchor word, and an entry velocity (or, without physics, a snap offset: the
   actor is aligned to the 8-px grid on entry).
4. **Steps**, one per frame: sprite frame, `(dx, dy)` move, an orientation change, and a list of contact points.
5. A **transition table** checked after the last step: `(condition, script)` pairs. A condition matches input
   bits (exact or any-of, after rotating the input into the actor's frame) and optionally the contact bits. The
   first match whose entry probes pass wins; otherwise the default script runs (often the same one again).

Because a step's move is fixed, motion is in deliberate, chunky steps rather than continuous. Only scripts with
the physics flag (falling, swinging, flying after letting go of a web) integrate a velocity: each frame,
`velocity += gravity` (the room's two bytes), both axes clamped to **±0x1C quarter-pixels (7 px) per frame**, and
the position moves by `velocity / 4` with the remainder kept.

### Measured movement (CGA build, default speed, one frame = 0.11 s)

Taken with `spidey_re.py trace` in the first room. Tiles are 8 px; Spidey stands about 3 tiles tall.

| Move | What happens |
| --- | --- |
| Stand | One frame, waits for input |
| Walk | 4-frame cycle moving **+2, +2, +3, +1 px**: 8 px (one tile) per 4 frames, **about 18 px/s**. Two cycles alternate legs (frames 0-3, 4-7). Releasing the key finishes the current step first |
| Turn | 2 frames on the spot (the sprite flips; x jumps by the sprite width) |
| Jump straight up | 1 crouch frame, then airborne 11 frames: y moves **-3 -4 -3 -2 -1 0 +1 +2 +3 +4 +3**, peak **13 px** (1.6 tiles) |
| Jump while walking | Same arc with x carried along (+3 px/frame at take-off) |
| Step up | Up+forward next to a one-tile ledge: a 3-frame vault (+4 px, -4, -4) onto it |
| Walk off a ledge | Falls with the walk's x speed kept; y +1 +2 +3 ... |
| Grab | Pressing a direction in the air next to a wall or ceiling clings to it (orientation changes); from a wall, climbing over the top is a 5-frame mantle |
| Web | Hold fire: aiming pose. Fire + direction picks one of four aims relative to facing: up, forward, diagonal up and diagonal down. Releasing fire shoots, and **the line arrives the same frame** (no travel time). Then up starts swinging: a pendulum of about 1 px across per frame; down and up climb the line. Fire again lets go, keeping the swing's speed, with a somersault, and the physics step takes over |
| Fall damage | None seen; landing is a 1-frame crouch |

## Compared with Threadline (PR #19)

Threadline runs at 60 fps with 16 px tiles. Converted to the same units (tiles per second):

| | Original | Threadline now |
| --- | --- | --- |
| Frame rate | 9.1 fps, adjustable 2-18 | 60 fps, smooth |
| Walk speed | 2.3 tiles/s, stepped | about 8.6 tiles/s, continuous |
| Jump height | 1.6 tiles | about 3.6 tiles |
| Jump air time | 1.2 s | about 0.6 s |
| Web | Instant, 4 aims, hold-aim-release | Instant, 8 aims plus tap-to-aim, hold fire and press a direction (same idea) |
| Walls and ceilings | Same scripts rotated; grab by pressing into a surface in the air | Same behaviour |
| Gravity | Per room, can be sideways, reversed or off | Constant |
| Room flip | 32x22-tile rooms, exits by edge | Same idea, 30x18 tiles |

So Threadline already plays the original's way (instant web, crawling on any surface, flip-screen rooms), but
about four times faster with jumps twice as high. The biggest unused idea is **per-room gravity**: whole rooms
where gravity points sideways or up, which suits a film-studio setting (a set built on its side).

## Open questions

- Sprite sheet layout: frame heights and the pre-shift scheme in `SPIDS*` / `MASKS*`, and the frame table at `DS:AA3D`.
- The room object list (`2E6` onward) and the `2C9` indices: which bytes are switches, beams, enemies and pickups.
- `MOVERTAB.DAT` and enemy scripts (the same interpreter with AI input from `2CE9:1218`).
- Energy, damage and score values; the trivia check; the video code.
- Sound: the INT 8 player in segment `3091` (PIT channel 2 square waves).
