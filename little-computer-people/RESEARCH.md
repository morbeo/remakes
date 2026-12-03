# Little Computer People: research notes

Design brief for the remake in this folder (*Tiny Tenant*). Sources are listed at the end; claims marked **(guess)** are unverified.

## 1. Overview

| | |
| --- | --- |
| Year | 1985 (C64: NA 27 Sep 1985, EU Nov 1985) [W] |
| Designers | Rich Gold (concept), David Crane (design, programming, interactivity); Steve Cartwright added the card games late on [W] |
| Publisher | Activision |
| Platforms | C64 (disk and a cut-down tape version), ZX Spectrum (128K, **guess**), Amstrad CPC, Apple II (Dec 1985), Atari ST and Amiga (1987). Japan: *Apple Town Story* (Famicom Disk System, 1987, female lead, music by Nobuo Uematsu) and a PC-8801 version (Dec 1987, female lead) [W][Moby] |
| Dev time | About two years, against the 4-5 months usual for the time [W] |
| Reception | Zzap!64 97% Gold Medal; Golden Joystick Best Original Game 1986; BYTE game of the month Dec 1986; CGW: "more cute than fun or challenging" [W] |

**Core loop:** an empty three-storey house is shown in cross-section. After a few minutes a small man walks in, inspects every room, goes away and comes back with his belongings and usually a dog. From then on he lives his own routine (cooks, eats, drinks, washes, sleeps, plays piano, puts on records, watches TV, reads, exercises, phones, types letters, feeds the dog). The player is framed as a "researcher" or caretaker: you keep him supplied with food and water, cheer him up with gifts, pats and calls, type polite requests, and play card or word games when he invites you. There is no goal, score or end state [W][Manual].

## 2. Controls

### Original (C64 / Apple II / ST / Amiga; Spectrum uses EXTEND instead of CTRL) [Manual][C64W][Daze][WoS]

| Key | Effect |
| --- | --- |
| CTRL-F | Food delivered to the front door |
| CTRL-W | Water tank topped up by about one glass per press |
| CTRL-D | Dog food delivered |
| CTRL-A | Ring the alarm clock (wakes him) |
| CTRL-C | Phone rings; he likes calls, but not too often |
| CTRL-P | Pat him; only works while he sits in his easy chair by the fireplace [STN] |
| CTRL-R | A record left at the door |
| CTRL-B | A book left at the door (Commodore only per the C64/Apple manual) |
| Typing + Return | Free-text sentence to the parser (about 160 words [R365]); "please" and "thank you" help |
| F-keys / digits | Inside mini-games (see Mechanics) |

- Commands are ignored during the 5-10 minute move-in [Manual].
- At start-up you enter your name, the date and (on Commodore) the time [Manual].
- No source found describes mouse use in the ST or Amiga versions; the ST review lists keyboard only [STN].

### Proposed mapping for a remake

| Action | Keyboard | Mouse | Touch |
| --- | --- | --- | --- |
| Talk | Type + Enter | Say button | On-screen keyboard via text field |
| Food / water / dog food / book / record | Ctrl+F/W/D/B/R (or Alt on browsers that grab Ctrl) | Toolbar buttons | Toolbar buttons |
| Alarm, phone, pat | Ctrl+A/C/P | Click clock, phone, tenant | Tap |
| Speed / pause | Space, 1-3 | Buttons | Buttons |
| Close dialog | Esc | Close / click outside | Tap outside |

## 3. Mechanics

### Needs and mood
- Supplies tracked: food (fridge), water (tank), dog food. Hunger and thirst over a long time cause sickness [Manual].
- Four moods, shown as a face icon [Manual][C64W]:

| Mood | Meaning | Fix |
| --- | --- | --- |
| Happy | Getting plenty of attention | Keep it up |
| Content | Fine, could be better | Mood boosters |
| Sad | Needs attention now | Pat, phone, games, gifts |
| Sick (green face) | Long without food and water; turns green and stays in bed | Restock food and water |

- Records and books help only with mild sadness [WoS].
- He should not oversleep; he prefers your attention [Manual].
- Whether he dies from neglect is disputed: one Amiga page says he "eventually gets sick and dies" but admits never testing it [Daze]; the manual only describes sickness. See Open questions.

### Personality and identity
- Each disk carries a serial number that seeds his name (one of 256), shirt colour, looks, personality, appetite, musical skill and game skill [W][C64W]. On C64 the seed is on track 18, sector 17 [C64W].
- He may refuse commands depending on mood and character [W].
- The manual ends with an observation log (appetite, mood, music, game ability) and asks owners to mail findings in [Manual].

### Activities seen in the original [STN][W][Moby][R365][Stuff]
- Cook, eat, drink, brush teeth after meals, wash hands, shower, use the toilet.
- Sleep, exercise/aerobics in the bedroom, dance to records.
- Play piano (17 music pieces in total in the game [C64W]), play records on the stereo.
- Watch TV, read the newspaper, read books, use his own computer, light the fire, phone friends.
- Feed and play with the dog.
- Type letters on his typewriter about his mood and needs (roughly once a week [R365]; also on request: "Please type a letter to me"). He also sends a terse letter if ignored [Stuff].
- Taps on the inside of the screen when left alone long enough [TVT].

### Example requests understood [C64W][STN]
"Please play with me", "please play the piano", "please play another song", "please dance", "please talk to me", "please type a letter", "please build/light a fire", "please drink", "please put on a record", "feed dog". "logon please" runs a hidden Name Changer [C64W].

### Mini-games (he invites you, or "please play with me") [Manual][WoS][STN]

| Game | Rules / numbers |
| --- | --- |
| Anagrams | He picks a word; you get 8-9 guesses; one hint at a time (no two in a row) |
| Card War | 52 cards, 26 each; ties trigger WAR with 4 face-down cards each, then one more flip |
| 5-Card Draw Poker | 400 chips each on C64/Apple, 200 on the cassette guide; bet and raise capped at 20 |
| Others | ST review counts five games incl. a word puzzle; C64 Wiki mentions Hearts and Hangman in the vocabulary |

- Let him win sometimes to keep him happy [C64W].
- Tape version has no card games, no memory and no move-in [W].

### Time and saving
- Day cycle is six real hours, not tied to the clock [W].
- Time is deemed to pass between sessions using the date/time you enter; needs keep running down while you are away [R365][Stuff].
- State is written to the disk; mood changes and wake-ups carry over [STN]. On C64 the disk write happens while he is behind the bathroom door, hiding the sprite flicker [TVT][R365].
- Never write-protect the disk (ST version locks up) [STN].
- Utilities: LCP Evictor (empty house), LCP Creator (new tenant), LCP Hotel (copy to another disk) [C64W].

## 4. Feel

- Pure observation: a single fixed screen, no scrolling, no camera moves [W].
- Movement is slow and deliberate; he walks between floors on stairs and pauses at each object to animate a short loop **(guess, from screenshots)**.
- Charm comes from small touches: the dog, toilet visits behind a closed door, the tenant knocking on the screen, typed letters [TVT][Stuff].
- Responses to typing are deliberately unreliable; he sometimes ignores you, which sells the illusion of a will of his own [W].
- Long idle stretches are fine; it was pitched almost as a "screensaver" you check on [Daze].

## 5. Structure

- No modes, levels or win state. One house, one tenant per disk.
- Session flow: boot, enter name/date/time, wait for move-in (first visit only), then open-ended care.
- Difficulty is just neglect: needs decay in real time, and a sick tenant stays in bed until fed and watered.

## 6. Presentation

- Side cross-section "doll's house" of three floors (sometimes described as two and a half) [W][R365].
- Rooms and objects named in sources: kitchen with fridge and water tank/bottle, living room with easy chair by the fireplace, TV, piano, stereo/record player, desk with typewriter, phone, bedroom with bed, closet and dresser, bathroom with shower and toilet, filing cabinet, front door [STN][C64W][Moby].
- Small sprite character in a coloured shirt (colour from the seed) [C64W]; the dog is a small sprite that wanders.
- Sound: alarm bell, piano tunes, records, footsteps, dog noises; 17 pieces of music [C64W][STN][Stuff].
- ST/Amiga: same game with nicer graphics; the ST needed a colour monitor and 1 MB or TOS in ROM [R365][STN].

## 7. Remake notes

- **Keep:** fixed cross-section house; one seeded tenant with a dog; needs that decay while you are away; four-step mood readout; polite typed requests that can be refused; letters on a typewriter; delivery-to-the-door gifts; a pat that only works in the right spot; card and word mini-games against the tenant; a move-in sequence; hiding saves behind a closed door is a nice in-world touch.
- **Modernise:** buttons for every CTRL command (touch); speed control and pause; autosave to local storage; readable fonts and text-size option; captions for sounds; avoid requiring typing on mobile (suggested-phrase chips).
- **Legal:** the name *Little Computer People*, the house layout, the character sprite, the tunes and the manual text belong to Activision. Use an original title (done: *Tiny Tenant*), original house and art, original music, and write letters and dialogue fresh. Mechanics and the general idea are not protected.

## 8. Gaps (Tiny Tenant vs the original)

Based on `README.md` and a skim of `index.html`.

| Area | Original | Tiny Tenant |
| --- | --- | --- |
| Setting | Three-storey detached house, cross-section | Flat in a socialist-era panel block, with lobby, lift, stairs, neighbours |
| Needs | Food, water, dog food; four moods incl. Sick | Seven needs (food, water, energy, fun, clean, company, health) and a five-step mood label |
| Care commands | CTRL-F/W/D/A/C/P/R/B | Buttons for parcels, knock, phone, pat; no keyboard shortcuts besides typing and Esc; no alarm clock (knock/phone wake instead) |
| Water | Player tops up a water tank, glass by glass | Tenant drinks from the kitchen tap; no water delivery |
| Pat | Only in the easy chair | Click the tenant anywhere |
| Mini-games | Anagrams, Card War, 5-Card Draw Poker (+ others) | 21 only |
| Activities | Includes fireplace, own computer, newspaper | Adds smoking, rakia/beer, sunflower seeds, walking the dog, lift breakdowns; no fireplace or newspaper found |
| Gifts | Food, dog food, book, record | Adds tonic, cigarettes, rakia |
| Time | Six-hour real day; time passes while off | 1 game minute per second at 1x (24 min day), 4x and 15x; local-storage save |
| Seed | Disk serial, 256 names | `?seed=` URL parameter, procedural names, looks, voice and tunes |
| Music | 17 fixed pieces | Generated piano tunes that improve with practice |
| Screen taps, toilet save trick | Present | Not checked in this skim |

## 9. Open questions

- Can the tenant die from neglect? The manual and most sources mention only sickness; one Amiga page says death, untested.
- Exact decay rates, timings and how many hours offline catch up on next load are undocumented; a disassembly would be needed.
- Poker starting chips: 400 (C64/Apple manual) vs 200 (cassette-era guide).
- Full list of mini-games per platform (Hearts, Hangman, word puzzle are mentioned but not documented).
- Whether the ST/Amiga versions added mouse control.
- Whether the Spectrum version needed 128K and which features it had.
- Exact floor-by-floor room layout; screenshots would settle it (but the remake should not copy it anyway).

## 10. Sources

- [W] Wikipedia: https://en.wikipedia.org/wiki/Little_Computer_People
- [C64W] C64-Wiki: https://www.c64-wiki.com/wiki/Little_Computer_People
- [Manual] Owner's Guide, C64 and Apple II: https://www.mogelpower.de/manuals/Little_Computer_People_English_Manual_C64_Apple_II.pdf
- [WoS] Cassette-era instructions, World of Spectrum: https://worldofspectrum.org/pub/sinclair/games-info/l/LittleComputerPeople.txt
- [STN] ST-News review: https://st-news.com/issues/st-news-volume-1-compendium/diverse/little-computer-people
- [Daze] Dazeland Amiga page: https://dazeland.com/en/Amiga/Little_Computer_People.html
- [R365] Retro365 blog: https://retro365.blog/2024/11/14/little-computer-people-when-digital-life-came-to-life/
- [Stuff] Stuff.tv retrospective: https://www.stuff.tv/?p=252556
- [TVT] TV Tropes: https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/LittleComputerPeople
- [Moby] MobyGames: https://www.mobygames.com/game/9241/little-computer-people/
