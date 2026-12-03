# Virtua Cop: research notes

Design brief for the browser remake (Virtua Justice). Facts come from the sources at the bottom. Items marked **(guess)** or **(unverified)** are not confirmed by a source.

## 1. Overview

| | |
| --- | --- |
| Original | Virtua Cop (US/EU), arcade, Sega Model 2 |
| Developer | Sega AM2. Lead developers Katsunori Itai and Akihito Hiroyoshi; Yu Suzuki supervised/produced; music by Kentaro Koyama [W] |
| Arcade release | Japan Sept 1994, Europe Oct 1994, North America Nov 1994 [W] |
| Ports | Saturn (Nov 1995; Virtua Gun and mouse support, Training Mode), Windows as *Virtua Squad* (1996), PS2 *Elite Edition* with VC2 (2002, G-Con 2), Tiger R-Zone; N-Gage port cancelled [W] |
| Reception | Top-grossing dedicated arcade game of 1995 in Japan; Saturn sold ~482k in Japan [W] |

**Core loop:** a first-person light-gun rail shooter. The camera moves you through 3D, texture-mapped stages. Gangsters pop out from cover, and a lock-on sight marks whoever is about to fire. Shoot them before the sight closes, spare civilians, reload by firing off-screen, and pick up better guns. Each stage ends with a boss. Up to two players (Rage and Smarty) play at once against E.V.I.L. Inc. [W][FAQ]

## 2. Controls

| Original | Input |
| --- | --- |
| Arcade | Light gun per player: trigger fires; aim off-screen and pull the trigger to reload [FAQ] |
| Saturn | Virtua Gun, Saturn mouse or joypad (the pad moves an on-screen cursor) [W][GR]. Exact pad buttons are **(unverified)** |
| PC | Mouse, which GameSpot called smooth [W] |

Proposed browser mapping (the remake already matches most of this):

| Action | Keyboard | Mouse | Touch |
| --- | --- | --- | --- |
| Aim | (arrow keys move a cursor, optional) | Pointer | Finger position |
| Fire | Space / Z when a keyboard cursor is used | Left click | Tap |
| Reload | R | Right click, **or click outside the play area** (keeps the original gesture) | Reload button, or swipe off the screen edge **(idea)** |
| Pause | P / Esc | Button | Button |

## 3. Mechanics

### Lock-on sight (LOS)
- A ring marks the gangster who is most dangerous to you [FAQ][TV].
- **Yellow:** he is aiming at you. **Red with converging pointers:** he is about to fire. **Green:** you hit him, and the sight moves on to the next threat [FAQ]. TV Tropes calls it a "traffic-light" system [TV].
- Axe-throwers and grenade-throwers get **no** sight [FAQ].
- The camera zooms toward the enemy about to fire; the sight can be turned off in options [TV].
- Enemies mostly attack one at a time: the next one waits until the previous one is down. With two players, attacks can overlap [TV] **(fan claim)**.
- The FAQ advises two shots at the centre of the sight [FAQ].

### Damage and lives
- Each enemy shot that lands costs one life [W][FAQ]. The starting count is a cabinet setting **(unverified)**; lives can go above 5, and up to 9 is a rumour [FAQ].
- Shooting a civilian costs a life, according to Wikipedia [W]. The FAQ only lists losing your power-up as the penalty. See Open questions.
- Surrendering gangsters (empty hands raised) also count as do-not-shoot, except the Stage 1 boss [FAQ].

### Scoring
- Per-hit base values are **not documented** in the sources found [FAQ].
- **Justice Shot** (shoot the gun out of the hand; "NICE BULLSEYE" in the export versions): up to **5,000**, applied before the multiplier [FAQ][TV].
- Enemies react differently depending on where they are hit. Extra hits on a falling body score more **(unverified detail)** [W].
- **Multiplier x1 to x9:** each hit fills a yellow bar, and a full bar adds +1. Getting hit empties the bar and takes the multiplier down by 2 (minimum x1) [FAQ].
- Score cap 9,999,999 [FAQ].

### Weapons (one power-up at a time; every stage starts with the revolver) [FAQ]

| Weapon | Shots | Reload | Fire |
| --- | --- | --- | --- |
| Revolver (default) | 6 | Yes | Single |
| Automatic | 15 | Yes | Semi-auto |
| Shotgun | 6 | Yes | Single |
| Rifle | 24 | No | 3-round burst |
| Machine gun | 30 | No | Continuous |
| Magnum | ? | ? | Stage 3 pickup, stats unknown |

- You get power-ups by shooting floating items. You lose them when hit, and per the FAQ also when you shoot a civilian or a surrendering gangster. Wikipedia says civilian hits do **not** remove the weapon [W][FAQ].
- **Life Mark:** some gangsters drop one as they fade. Shoot it for +1 life [FAQ].

### Environment
- **Red barrels** explode after several hits. The blast kills gangsters but not civilians. Green barrels are inert [FAQ].
- Some crates explode, and breakable ones flash white on the first hit [FAQ].
- Glass cracks, then shatters on the second hit. VC was among the first games where you could shoot through glass [W][FAQ].
- Incoming axes, grenades, rockets and flames can be shot down [FAQ][TV].

### Bosses (one-liner before each fight; their projectiles can be shot) [TV][FAQ]

| Stage | Boss | Attack |
| --- | --- | --- |
| 1 | Kong | Rocket launcher; tries to surrender when one hit from death |
| 2 | King | Flamethrower, then hides behind crates while henchmen attack |
| 3 | "Boss" | Armed vehicle (golf cart [FAQ] or tank-like machine [TV]) |
| 3 finale | Joe Fang | Attack helicopter |

## 4. Feel
- Pacing is set by the sight timer: threats come one at a time, so a fast player clears a room in a rhythm of quick double-taps [TV][FAQ].
- Camera: a smooth on-rails dolly with sharp zoom-ins on the next shooter. This was reportedly inspired by a Pokka coffee TV advert [W].
- Hit reactions by body part and visible bullet holes or glass cracks make each shot readable [W][FAQ].
- Reloading off-screen with a light gun gives instant, physical feedback (flash and click) [FAQ]. The remake needs a reload that is just as quick.
- Model 2 ran at about 60 fps **(unverified, general knowledge)**. The Saturn and PC ports were choppier; reviewers called the PC version jerky [W].

## 5. Structure
- Three stages, labelled by difficulty (Beginner / Medium / Expert, or Easy / Medium / Hard) and playable in any order [TV][FAQ]:
  1. **Arms Black Market:** gatehouse, front gate, warehouse entrance, then inside the warehouse. Boss Kong.
  2. **Underground Weapon Storage:** tower, truck, bunker entrance, then underground. Boss King.
  3. **Gang Headquarters:** gatehouse, garage, lobby, office. Bosses "Boss", then Joe Fang.
- Progression per FAQ: choosing 1 lets you pick 2 or 3 next; choosing 2 leads to 3; finishing 3 plays the ending. This may be an operator setting [FAQ].
- VC1 has no branching routes; those arrived in VC2 [TV].
- **Saturn extras:** randomly generated Training Mode shooting gallery [W]; an FMV dock drive before Kong [W]; cheat-unlocked Ranking Mode with Free Play and Mirror Play [GR].
- Arcade continues use coins. Saving does not apply beyond high-score tables **(guess)**.

## 6. Presentation
- Flat-shaded and texture-mapped low-poly 3D, marketed as the "world's first texture mapped, polygon action game" [W].
- Industrial palette: concrete greys, crate browns, warm sodium lights. The HUD is bright, with a yellow/red/green sight **(description from memory, guess)**.
- Model 2 resolution is commonly listed as 496x384 **(unverified)**.
- Music: upbeat early-90s synth rock/funk by Kentaro Koyama. Sampled voice barks from civilians (Kenneth Ibrahim) and bosses [W].

## 7. Remake notes
- **Keep:** the sight timer and its colours, one threat at a time, the 6-round revolver, off-screen reload, Justice Shots, glass and barrels, shootable projectiles, a boss at the end of each stage, and stages that can be played in any order.
- **Modernise:** reload by right click or a button, plus off-screen click; scalable sight timing per difficulty; a colour-blind-safe sight (shape or pointer convergence as well as colour); larger touch targets; a hold-to-fire option for players with motor impairments.
- **Legal:** "Virtua Cop", the character names (Rage, Smarty, Janet), E.V.I.L. Inc., boss names, the Sarah Bryant cameo statue, music, voice lines and stage layouts are Sega property. Do not use them. Game mechanics are fine to reuse. The remake's original name and procedurally generated levels are the right approach.

## 8. Gaps (remake vs original)
Based on `virtua-cop/README.md` and a grep of `virtua-cop/index.html`:

| Area | Original | Remake |
| --- | --- | --- |
| Sight colours | Yellow when aiming, red when about to fire, green after you hit him [FAQ] | Green, then yellow (from 45%), then red (from 75%) as it closes (`drawRing`) |
| Multiplier | Yellow bar fills; x1 to x9; drops by 2 when you are hit [FAQ] | Kill chain within 1.3 s, capped at x5 (`chainMult`) |
| Justice Shot | Up to 5,000 before the multiplier | Flat +1,000, and the suspect surrenders |
| Multi-hit | Not documented | +500 / +1,000 for extra hits on a falling body |
| Reload | Fire off-screen | R / Space / right click / button; no off-screen gesture |
| Weapons | Revolver 6, automatic 15, shotgun 6, rifle 24 (burst), machine gun 30, magnum | Pistol 6, machine gun 40, shotgun 10 |
| Civilian hit | Loses power-up (FAQ), or a life (Wikipedia) | Loses a life (`civPenalty`) |
| Players | 1 or 2 simultaneous | Single player only (no 2P code found) |
| Stages | 3 fixed stages, any order, no forks | 5 procedural themes, looping, with route forks, set pieces and car chases (some of this comes from VC2) |
| Extras | Saturn Training Mode, Ranking and Mirror (cheat) | Shooting gallery (5 rounds), S to D ranks, replay, top-10; no mirror mode |
| Lives | Cabinet setting, max about 9 | 7 / 5 / 3 by difficulty, max 9 |

## 9. Open questions
- Does shooting a civilian cost a life, the power-up, or both? Wikipedia and the DChan FAQ disagree.
- Base points per hit and per body part, and the exact Justice Shot formula ("up to 5,000").
- Sight timer duration in seconds per stage and difficulty.
- Default lives and continue rules for the arcade and Saturn versions.
- Was the stage 3 "Boss" vehicle a golf cart or a tank?
- Saturn joypad button layout.

## 10. Sources
- [W] Wikipedia, *Virtua Cop*: https://en.wikipedia.org/wiki/Virtua_Cop
- [FAQ] DChan, *Virtua Cop FAQ v0.5* (GameFAQs mirror): https://gopherproxy.meulie.net/tilde.pink/0/~bencollver/gamefaqs/text/saturn/virtua-cop/FAQ-by--DChan.txt
- [TV] TV Tropes, *Virtua Cop*: https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/VirtuaCop
- [GR] GameRevolution, *Virtua Cop Saturn Cheats*: https://www.gamerevolution.com/guides/30933-virtua-cop-saturn-cheats
- Sega Retro, *Virtua Cop* (blocked by a bot check during research; worth reading by hand): https://segaretro.org/Virtua_Cop
