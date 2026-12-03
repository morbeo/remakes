# remakes

Browser remakes of old games. Each game lives in its own folder as a self-contained `index.html`; open it in a browser to play, or use the GitHub Pages site (deployed from `master` by `.github/workflows/pages.yml`).

| Game | Remake of | Folder |
| --- | --- | --- |
| Burrow Feud | Liero | [liero/](liero/) |
| ClockWerx | ClockWerx | [clockwerx/](clockwerx/) |
| Dead Drop | Spy vs Spy | [spy-vs-spy/](spy-vs-spy/) |
| Glint Shaft | Diamond Mine | [diamond-mine/](diamond-mine/) |
| Gold Raid | Lode Runner | [lode-runner/](lode-runner/) |
| Heatline MX | Excitebike | [excitebike/](excitebike/) |
| Iron Warren | Bolo (Apple II) | [bolo/](bolo/) |
| Polar Delve | Arctic Adventure | [arctic-adventure/](arctic-adventure/) |
| Ridge Roller | Marble Madness | [marble-madness/](marble-madness/) |
| Spring Rider | Elasto Mania | [elasto-mania/](elasto-mania/) |
| Sunwell Duel | Spacewar | [spacewar/](spacewar/) |
| Threadline | The Amazing Spider-Man (DOS) | [amazing-spiderman/](amazing-spiderman/) |
| Tiny Tenant | Little Computer People | [little-computer-people/](little-computer-people/) |
| Virtua Justice | Virtua Cop | [virtua-cop/](virtua-cop/) |

Open work for each game is tracked in [BACKLOG.md](BACKLOG.md).

The landing page shows a gameplay thumbnail for each game (`<game>/screenshot.webp`). Regenerate them with `python3 tools/screenshots.py` (needs Python Playwright; pass game folders to redo only those).

Pull requests run `.github/workflows/checks.yml`, which uses `tools/check_games.py`: every top-level folder with an `index.html` must be linked from the root `index.html` and the table above, have a `screenshot.webp`, and have a full head (doctype, `<html lang>`, charset, viewport) with no external scripts, stylesheets or media; every game must also load in Playwright Chromium with no console errors or uncaught exceptions. Run it locally with `python3 tools/check_games.py` (`--listing` or `--load` for one half, game folders to limit the page and load checks, `--strict` to also fail on the known problems listed in the script).

Run `python3 tools/smoke.py` to load every page in headless Chromium and fail on JavaScript errors or missing files (pass game folders to test only those). CI runs it on every PR and before each deploy.
