# AGENTS.md

Rules for agents (and people) working in this repo.

## What this is

Claude Office Workers: an animated office that shows what Claude Code sessions are doing.
`src/server.py` (Python standard library, `http.server`) holds the jobs and worker rotation and
serves `src/index.html`, a single canvas page with no libraries. Claude Code reaches it through
hooks that run `src/claude_hook.py` (or `ClaudeOffice.exe --hook`). Cursor has its own office, a separate process of the
same server, fed by `src/cursor_hook.py` and built as its own program, `CursorOffice.exe` (`src/cursor_app.py`).
Cursor is now Grok Build (renamed 2026-11-30). Grok Build has a third office, `server.py --grok` (port 8780), fed by `src/grok_hook.py`
from both Grok Build apps (desktop: `.cursor/hooks.json`; terminal: `.grok/hooks/grok-office.json`) and built as `GrokOffice.exe`
(`src/grok_app.py`). It has no cost screen. `UsageWidget.exe` / `UsageWidget.app` (`src/usage_widget.py`) is another program:
a small `tkinter` window with today's Claude tokens and cost and your Cursor spend, reusing `Usage` and `CursorCost` from `server.py`. See `README.md` (its Files section maps the folders).

The Game Jam office (`src/gamejam_app.py`, port 8781, `GameJamOffice.exe`) is the Claude office for one project plus the team in
`src/team.json`; `server.TEAM` is None in every other office. See `docs/GAME_JAM_OFFICE.md`. Run `py tests/sim_gamejam.py` (port 8793)
after changing it, `handle_hook`, or `install_hooks.py`.

## Commands

- Check: `py -m py_compile src/app.py src/cursor_app.py src/usage_widget.py src/server.py src/office.py src/install_hooks.py src/claude_hook.py src/install_cursor_hooks.py src/cursor_hook.py src/grok_app.py src/grok_hook.py src/install_grok_hooks.py tools/make_icon.py`
- Run: `py src/server.py 8790` (a spare port; see Testing), page at `http://127.0.0.1:8790/`
- Demo: `set CLAUDE_OFFICE_PORT=8790` then `py src/office.py demo`
- Build the exe: `scripts/build.bat` (output in `dist/`, git-ignored). CI (`.github/workflows/build.yml`)
  builds and smoke-tests it on every PR and publishes a GitHub Release on every merge to `main`;
  keep its build steps in step with `scripts/build.bat`. On `main`, `build.bat` also copies the widget to
  `..\@ActiveInProduction\UsageWidget` if that folder's parent exists (`scripts/copy_widget.ps1`); on a branch it never does.
- Build the Mac app: `scripts/build_mac.sh` (output in `dist/`; no PyInstaller, runs anywhere with
  `python3` and `zip`). CI builds and smoke-tests it on `macos-latest` and attaches the zip to the release;
  keep the CI step in step with `scripts/build_mac.sh`. Mac-only code paths check `sys.platform == "darwin"`.

## Testing

- The owner's real office runs on port 8777, and every Claude Code session on this PC posts
  to it, including yours. Test on another port so you don't mix test jobs into the real office.
- Simulate Claude by piping hook JSON into `src/claude_hook.py` with `CLAUDE_OFFICE_PORT` set.
  Write JSON with Python or a file, not shell echo: shells eat the backslashes in Windows paths.
- `py tests/sim_hooks.py` does that for session names, team leads waiting on helpers and subagent characters, on port
  8790 only (it starts a server there if none is running). Run it after changing the hook or `handle_hook`.
- Don't run `src/install_hooks.py` without `--project <scratch folder>` or `--print` unless asked:
  it changes `~/.claude/settings.json` for every session. The same goes for `src/install_cursor_hooks.py` and `~/.cursor/hooks.json`.
- The Cursor office is a second process (`server.py --cursor`, port 8778; test on 8791). `py tests/sim_cursor_hooks.py`
  covers its hook and installer on port 8791. Run it after changing `cursor_hook.py`, `install_cursor_hooks.py` or `handle_hook`.
- The Grok Build office is a third process (`server.py --grok`, port 8780; test on 8792). `py tests/sim_grok_hooks.py`
  covers its hook, installer and the guards on port 8792. Run it after changing `grok_hook.py`, `install_grok_hooks.py`,
  `cursor_hook.py`, `claude_hook.py` or `handle_hook`. Don't run `src/install_grok_hooks.py` without `--project <scratch folder>`
  or `--print` unless asked: it changes `~/.cursor/hooks.json` and `~/.grok/hooks/`.
- `py tests/sim_usage_widget.py` checks the widget's numbers on made-up transcripts, with no window or internet. Run it after changing the widget, or `Usage` or `CursorCost` in `server.py`.

## Rules

- No internet except `CursorCost` in `server.py`: Cursor office and usage widget only (never the Claude office or the Grok Build office), and off until the user turns it on (the help desk screen's button, the Settings checkbox, the widget's menu or `CURSOR_ADMIN_KEY`).
  The Team API call must always filter by the user's email. The login route must read the token fresh, never save or log it, send it only to Cursor's own hosts, never follow a redirect with it, and show only the user's own spend (never `teamUsage`).
- Standard library only for the office; PyInstaller is only for building. Ask before adding
  packages, frameworks, CDNs or a build step for the page.
- Hooks must never get in Claude's way: silent, always exit 0, short timeouts, async.
- The same for Cursor, whose hooks differ: no async, and on a permission hook (`preToolUse`, `subagentStart`,
  `beforeShellExecution`, `beforeMCPExecution`, `beforeReadFile`, `beforeTabFileRead`) bad output blocks the action.
  Never install on one of those: on Windows the windowed exe's reply never reaches PowerShell, so it would block. `cursor_hook.py`
  always exits 0 and replies with JSON that changes nothing.
- The same for Grok Build: the desktop app follows the Cursor rule above (`grok_hook.py desktop`). In the terminal app,
  `PreToolUse` and `UserPromptSubmit` can block (exit 2 or a "block"/"deny" decision). Never install on `PreToolUse`.
  We hook `UserPromptSubmit`, but `grok_hook.py` always exits 0 with `{}`, so it never blocks.
- The terminal app sets `GROK_HOOK_EVENT` and also loads `.claude/settings.json` and `.cursor/hooks.json`. `claude_hook.py`
  skips any event when `GROK_HOOK_EVENT` is set. `cursor_hook.py` and `grok_hook.py desktop` skip it when `GROK_HOOK_EVENT`
  is set and `CURSOR_VERSION` is not (assumed: the desktop app always sets `CURSOR_VERSION`; not yet checked on Grok Build): `claude_hook.from_grok_terminal()`.
- Keep the API and the page in step: change an endpoint in `server.py`, update `index.html`
  and `office.py` in the same change. The roster and station list live in `server.py` (roster)
  and `index.html` `STATION_ORDER` (stations), which must match `STATIONS` in `server.py`.
  A theme (`THEMES` in `index.html`) is a set of 12 station definitions keyed by those slots
  (`STA` Classic, `DEV` Dev Shop, `GAMEDEV` Game Studio, `SCIFI`, `HORROR`, `CYBER` Neon City, `XMAS` North Pole, `PIRATE` Pirate Cove, `STONE` Stone Age, `HERO` Hero HQ,
  `FANTASY` Might & Mayhem). Classic is hidden from the Theme menu and the clock-in screen (a saved Classic opens Might & Mayhem)
  but stays as the base: its slots are what every theme maps onto. Might & Mayhem alone has `party: true` (parties, dice, the
  Dungeon Master, Hirelings; see "Might & Mayhem parties" in `index.html`); every other theme must keep one worker per task.
  Other optional theme fields: `plaque(s, x, y)` (draws the station titles) and `labels` (`{break, boss, trouble, mail}`, the
  room names in the top margin). Plus optional
  `costumes` (see `dress()`), `wash`, `decor`, `blocks` and `rooms` (skins for the troubleshooting room, meeting room
  and mailroom: `{trouble, meeting, mail}`, each with optional `back`/`fx`/`counter`|`table`/`duck`, plus `serving` (trouble: the
  "NOW SERVING" display text) and `tbd` (meeting: the whiteboard's idle text); assigned in the "Themed rooms" section, a missing entry means Classic, and furniture footprints must not change). Station draws use coordinates
  relative to the cell (x, y) and keep their equipment right of x + 92 (that area is blocked for walking).
- People walk on a grid (`FLOORS` minus `WALLS`, `FURNITURE`, station equipment and a theme's `blocks`), A* plus
  straightening in `findPath()`. When you draw new furniture or decor people could walk through, add
  its floor footprint to `FURNITURE` (or the theme's `blocks`). Rooms connect only through doorways: a gap
  between `FLOORS` rects is a wall, and an inner wall goes in `WALLS`; stepping onto a couch or cot never crosses one.
- `install_hooks.py` must stay idempotent and keep other people's hooks and settings.
- Every `<input>` needs a distinct `name=` and `autocomplete="off"`.
- The repo is public: no personal paths, tokens or prompts in commits, and no Claude Code session
  links (`Claude-Session:` lines) in commit messages: `.githooks/commit-msg` strips them and CI fails
  a PR that has one. Never commit `dist/`, `build/`, `.claude/` or settings backups.
- Base branch `main` (read "master" as `main`). **Never push to `main`**, not even a one-line
  fix: work on a feature branch named `YYYY-MM-DD_Short_Description` and open a PR. The owner
  is the only approver (`.github/CODEOWNERS` + the "Protect main" ruleset). An agent may
  squash-merge its own PR (`gh pr merge <n> --squash`) when the owner asked for it, in chat or in
  the ticket ("squash and merge"), and every CI check has passed. Then it pulls `main` and starts
  the next piece of work on a new branch. Otherwise it leaves the PR for the owner to merge.
  `.githooks/pre-push` refuses pushes to `main` (and `commit-msg` strips session links); enable them in each clone with
  `git config core.hooksPath .githooks`. Never bypass it (`--no-verify`).

## Documentation

Update `README.md` (and `docs/CONNECT_A_PROJECT.md` for setup changes) in the same change as the
code. Write for the owner reading it later.
