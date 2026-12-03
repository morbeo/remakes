"""Checks run on pull requests.

Usage:
  python3 tools/check_games.py              # both checks
  python3 tools/check_games.py --listing    # only the static checks (no browser needed)
  python3 tools/check_games.py --load       # only: every game loads in Chromium without console errors or exceptions
  python3 tools/check_games.py excitebike   # limit the page and load checks to the named games
  python3 tools/check_games.py --strict     # also fail on the known problems listed in KNOWN

Static checks (--listing):
  - every game folder is linked from the root index.html and the README.md table
  - each game's index.html starts with <!doctype html> and has <html lang>, <meta charset> and a viewport meta
  - no external <script src>, <link href>, <img>/<audio>/<video>/<source>/<iframe> src (pages must work offline)
  - no Claude artifact leftovers (<meta name="claude:...">)
  - each game has a screenshot.webp for its landing-page card

A game is a top-level folder with an index.html. The static checks need only Python. The load check needs Python
Playwright; it uses the preinstalled Chromium at /opt/pw-browsers/chromium when present, or CHROMIUM=/path/to/chrome.
Problems listed in KNOWN are reported as expected and do not fail the run (unless --strict); a KNOWN entry that
no longer matches is reported as stale so it can be removed. Exits non-zero when anything unexpected fails.
"""
import argparse, functools, http.server, os, re, sys, threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETTLE_MS = 2000

# Known problems that another change is fixing: (game, check) -> reason. Remove entries as fixes land.
HEADS = "pending the game page head clean-up"
KNOWN = {
    ("arctic-adventure", "external"): HEADS,
    ("clockwerx", "artifact"): HEADS,
    ("elasto-mania", "head"): HEADS,
    ("elasto-mania", "external"): HEADS,
    ("elasto-mania", "artifact"): HEADS,
    ("excitebike", "head"): HEADS,
    ("excitebike", "external"): HEADS,
    ("excitebike", "artifact"): HEADS,
}
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:)?//", re.I)  # http://, https://, protocol-relative //


def games():
    return sorted(d.name for d in ROOT.iterdir() if d.is_dir() and not d.name.startswith(".") and (d / "index.html").is_file())


def check_listing(names):
    landing = (ROOT / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    problems = []
    for g in names:
        if not re.search(r"""href=["'](?:\./)?%s/?["']""" % re.escape(g), landing):
            problems.append(f"{g}/: missing from the root index.html (no link to {g}/)")
        if not re.search(r"\]\((?:\./)?%s/?\)" % re.escape(g), readme):
            problems.append(f"{g}/: missing from the README.md table (no link to {g}/)")
    return problems


def tags(html, name):
    """Attribute dicts of every <name ...> tag."""
    out = []
    for m in re.finditer(r"<%s\b([^>]*)>" % name, html, re.I):
        out.append({k.lower(): (v1 if v1 is not None else v2 if v2 is not None else v3)
                    for k, v1, v2, v3 in re.findall(r"""([\w:-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?""", m.group(1))})
    return out


def check_page(game):
    """Static checks on one game's index.html and folder. Returns [(check, message)]."""
    raw = (ROOT / game / "index.html").read_text(encoding="utf-8")
    # ignore comments and the bodies of scripts and styles, so markup built in JavaScript strings is not mistaken for tags
    html = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    html = re.sub(r"(<(script|style)\b[^>]*>).*?(</\2\s*>)", r"\1\3", html, flags=re.S | re.I)
    out = []
    if not re.match(r"\s*<!doctype html>", html, re.I):
        out.append(("head", "index.html does not start with <!doctype html> (renders in quirks mode)"))
    html_tag = tags(html, "html")
    if not html_tag or not html_tag[0].get("lang"):
        out.append(("head", "no <html lang=...>"))
    metas = tags(html, "meta")
    if not any("charset" in m or (m.get("http-equiv") or "").lower() == "content-type" for m in metas):
        out.append(("head", "no <meta charset>"))
    if not any((m.get("name") or "").lower() == "viewport" for m in metas):
        out.append(("head", 'no <meta name="viewport">'))
    for tag, attr in (("script", "src"), ("link", "href"), ("img", "src"), ("audio", "src"), ("video", "src"),
                      ("source", "src"), ("iframe", "src"), ("embed", "src"), ("object", "data")):
        for t in tags(html, tag):
            url = (t.get(attr) or "").strip()
            if EXTERNAL.match(url):
                out.append(("external", f"external <{tag} {attr}>: {url}"))
    for m in metas:
        if (m.get("name") or "").lower().startswith("claude:"):
            out.append(("artifact", f'Claude artifact leftover <meta name="{m["name"]}">'))
    if not (ROOT / game / "screenshot.webp").is_file():
        out.append(("screenshot", f"no screenshot.webp (make it with: python3 tools/screenshots.py {game})"))
    return out


def check_pages(names, strict):
    """Run check_page on each game; split results into (problems, expected, stale)."""
    problems, expected, seen = [], [], set()
    for g in names:
        for check, msg in check_page(g):
            line = f"{g}/: {msg}"
            if (g, check) in KNOWN and not strict:
                seen.add((g, check))
                expected.append(f"{line} [expected: {KNOWN[(g, check)]}]")
            else:
                problems.append(line)
    stale = [f"{g}/: KNOWN entry '{c}' no longer fails; remove it from KNOWN in tools/check_games.py"
             for g, c in KNOWN if g in names and (g, c) not in seen and not strict]
    return problems, expected, stale


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def check_load(names):
    from playwright.sync_api import sync_playwright

    handler = functools.partial(Quiet, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    exe = os.environ.get("CHROMIUM") or ("/opt/pw-browsers/chromium" if Path("/opt/pw-browsers/chromium").exists() else None)
    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        for g in names:
            page = browser.new_page(viewport={"width": 1280, "height": 720})
            errors = []
            # external requests (web fonts) are answered with an empty 200, so the result does not depend on the network
            page.route(lambda u: not u.startswith(base), lambda r: r.fulfill(status=200, body="", content_type="text/plain"))
            page.on("response", lambda r, e=errors: r.status >= 400 and e.append(f"HTTP {r.status}: {r.url}"))
            page.on("console", lambda m, e=errors: m.type == "error" and e.append(f"console error: {m.text}"))
            page.on("pageerror", lambda x, e=errors: e.append(f"uncaught exception: {x}"))
            try:
                page.goto(f"{base}/{g}/", wait_until="load", timeout=30000)
                page.wait_for_timeout(SETTLE_MS)
            except Exception as x:
                errors.append(f"failed to load: {x}")
            page.close()
            print(f"{'FAIL' if errors else 'ok  '} {g}")
            problems += [f"{g}/: {e}" for e in errors]
        browser.close()
    server.shutdown()
    return problems


def main():
    ap = argparse.ArgumentParser(description="Check the games listing, each game page's head and assets, and that each game loads cleanly.")
    ap.add_argument("games", nargs="*", help="limit the page and load checks to these game folders")
    ap.add_argument("--listing", action="store_true", help="only the static checks: listing, page head, external assets, screenshot")
    ap.add_argument("--strict", action="store_true", help="also fail on the known problems listed in KNOWN")
    ap.add_argument("--load", action="store_true", help="only the Chromium load check")
    a = ap.parse_args()
    both = not (a.listing or a.load)
    every = games()
    unknown = [g for g in a.games if g not in every]
    if unknown:
        sys.exit(f"not a game folder: {', '.join(unknown)}")
    problems, expected, stale = [], [], []
    if a.listing or both:
        problems += check_listing(every)
        p, expected, stale = check_pages(a.games or every, a.strict)
        problems += p
    if a.load or both:
        problems += check_load(a.games or every)
    for line in expected + stale:
        print(f"note: {line}")
    for pr in problems:
        print(pr, file=sys.stderr)
    extra = f" ({len(expected)} expected)" if expected else ""
    print(f"{len(problems)} problem(s){extra}" if problems else f"all checks passed{extra}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
