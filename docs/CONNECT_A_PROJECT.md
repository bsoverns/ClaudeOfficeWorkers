# Setting up the Claude Office (any machine)

The office has two halves:

- **The office itself** (`src/server.py` + `src/index.html`): runs on the machine, shows the animation.
- **The hooks**: a few lines in Claude Code's settings that make each session report to the
  office. You install them **globally** (every project on that machine) or **per project**.

Both halves live on the same machine. Each machine gets its own copy.

Using Cursor? It has a separate office and separate hooks: see [Cursor](#cursor) below. The rest of this page is about Claude Code.

Using Grok Build? Cursor is now Grok Build (the name changed on 2026-11-30). Grok Build has its own office. See [Grok Build](#grok-build) below.

Only want your tokens and costs? The [Usage Widget](../README.md#usage-widget) needs none of this: no hooks and no office.

---

## Cursor

The Cursor office is a second program, in `CursorOffice.zip` / `CursorOffice-mac.zip` (port 8778, change it with `CURSOR_OFFICE_PORT`), independent of the Claude Code one.

| | Standalone app | From source |
|---|---|---|
| Connect all projects | `Connect Cursor.bat` / `.command` | `py src\install_cursor_hooks.py` |
| Disconnect | `Disconnect Cursor.bat` / `.command` | `py src\install_cursor_hooks.py --uninstall` |
| One project only | `CursorOffice.exe --install --project C:\repo` | `py src\install_cursor_hooks.py --project C:\repo` |
| Open the office | `CursorOffice.exe` / `CursorOffice.app` | `scripts\start_cursor.bat` or `py src\server.py --cursor` |

Connecting writes `~/.cursor/hooks.json` (with `--project`, `<repo>/.cursor/hooks.json`), backs up any existing file
and keeps your other hooks. Don't commit a project's copy: it holds paths from your PC, so add it to `.gitignore`.
Cursor reloads the file when it's saved; restart Cursor if nothing shows up, and look in its Hooks output channel if it still doesn't.
If you move the folder, connect again. See [Cursor office](../README.md#cursor-office) for what it shows, its speed and how to turn on the optional cost screen (click it on the help desk to use your Cursor login, plus `CURSOR_SESSION_TOKEN` if Cursor keeps that login encrypted, or set `CURSOR_ADMIN_KEY`).

**Cost screen says *Cursor now keeps its login encrypted*?** Newer Cursor builds lock their saved login away. Copy your
`WorkosCursorSessionToken` cookie from cursor.com (F12 → Application → Cookies → `https://cursor.com`, double-click the value,
Ctrl+C), run `setx CURSOR_SESSION_TOKEN "<the value>"`, and reopen the Cursor office. Step by step, with what to check after:
[Cursor office → Cost](../README.md#cursor-office). Copy it again when it expires and the screen shows ERROR.

---

## Grok Build

The Grok Build office is a third program, in `GrokOffice.zip` / `GrokOffice-mac.zip`. It uses port 8780. To change the
port, set `GROK_OFFICE_PORT`. It does not use the Claude Code office or the Cursor office.

| | Standalone app | From source |
|---|---|---|
| Connect all projects | `Connect Grok Build.bat` / `.command` | `py src\install_grok_hooks.py` |
| Disconnect | `Disconnect Grok Build.bat` / `.command` | `py src\install_grok_hooks.py --uninstall` |
| One project only | `GrokOffice.exe --install --project C:\repo` | `py src\install_grok_hooks.py --project C:\repo` |
| See the hook JSON only | | `py src\install_grok_hooks.py --print` |
| Open the office | `GrokOffice.exe` / `GrokOffice.app` | `scripts\start_grok.bat` or `py src\server.py --grok` |

Grok Build has two apps. Connecting sets up both:

- **Desktop app** (Cursor renamed): the installer adds its hooks to `~/.cursor/hooks.json`. It keeps your other hooks.
- **Terminal app**: the installer writes `~/.grok/hooks/grok-office.json`.

With `--project`, the installer writes `<repo>/.cursor/hooks.json` and `<repo>/.grok/hooks/grok-office.json`. It makes a
backup of each file before it changes it.

1. With `--project`: in the terminal app, run `/hooks-trust` in the project folder. The terminal app runs the hooks of a project only after you trust it.
2. With `--project`: do not commit the two files. They contain paths from your PC. Add them to `.gitignore`.
3. If the office shows nothing, restart Grok Build.
4. If you move the office folder, connect again.

The Grok Build office has no cost screen. It never connects to the internet.

If you connect the Cursor office and the Grok Build office, both offices show the same desktop app chats. The desktop app
is Cursor renamed, and Cursor and Grok Build both read `~/.cursor/hooks.json`. The installers tell you when this occurs.
See [Grok Build office](../README.md#grok-build-office) for more.

---

## 0. Easiest: the standalone app (no Python needed)

Download `ClaudeOffice.zip` from the latest release
(<https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest>), or build it yourself with
`scripts\build.bat` (it lands in `dist\`). It's the whole office in one program.

1. Copy `ClaudeOffice.zip` to the PC and unzip it somewhere it can stay, e.g.
   `C:\Tools\ClaudeOffice\`. Keep the `_internal` folder next to the exe.
2. Double-click **`Connect Claude Code.bat`** once. That's the global install (2a below)
   pointing at the exe. Restart any open Claude Code sessions.
3. Double-click **`ClaudeOffice.exe`** whenever you want the office. It opens in its own
   window; click **Clock in** once for sound. Closing the window shuts it down about a
   minute later. (Pin the exe to the taskbar for one-click access.)

Per project instead of global: in that project, paste the 2b prompt but use
`"C:\Tools\ClaudeOffice\ClaudeOffice.exe" --install --project .` as the command.
Test without Claude: `ClaudeOffice.exe cmd demo` (all `src\office.py` commands work after `cmd`).
Undo: **`Disconnect Claude Code.bat`**.

If you move the folder, run `Connect Claude Code.bat` again. Windows SmartScreen or a
work antivirus may warn about an unsigned exe the first time; if IT blocks it, use the
Python version below instead.

### On a Mac

Download `ClaudeOffice-mac.zip` from the same release, or build it with `scripts/build_mac.sh`.
It needs Python 3 as `python3` (Homebrew's, or the system one: `xcode-select --install`).

1. Unzip it somewhere it can stay, e.g. `/Applications/ClaudeOffice-mac/`.
2. The app isn't signed, so clear the download flag once in Terminal:
   `xattr -dr com.apple.quarantine /Applications/ClaudeOffice-mac`
3. Double-click **`Connect Claude Code.command`** (the global install, 2a), then restart any
   open Claude Code sessions.
4. Open **`ClaudeOffice.app`** whenever you want the office (drag it to the Dock for one click).

Per project: `/Applications/ClaudeOffice-mac/ClaudeOffice.app/Contents/MacOS/ClaudeOffice --install --project .`
Test without Claude: the same path with `cmd demo`. Undo: **`Disconnect Claude Code.command`**.
If you move the folder, run `Connect Claude Code.command` again.

---

## 1. Python version: get the files onto the machine

**Personal PC:** already done, in `C:\Sandbox\Games\ClaudeOfficeWorkers`.

**Work PC (or any new machine):**

1. Copy the whole `ClaudeOfficeWorkers` folder over (USB, OneDrive, zip, or git). You only
   need the `src` and `scripts` folders (plus `README.md` and this file).
   Put it anywhere, e.g. `C:\Tools\ClaudeOfficeWorkers`. Nothing depends on the path:
   the installer writes whatever folder it is run from into the hooks.
2. Check Python 3.9 or newer is installed: `py --version` (or `python --version`).
   No packages are needed.
3. Start the office: double-click `scripts\start.bat`, then click **Clock in** in the browser.
4. Optional check: `py src\office.py demo` should send three workers across the office.

> Work machines: it only listens on `127.0.0.1` (nothing leaves the PC), and needs no
> admin rights or installs. If port 8777 is taken, see "Changing the port" below.

---

## 2a. Connect globally (recommended): every project, one time per machine

From a command prompt, in the office folder:

```
py src\install_hooks.py
```

That adds the hooks to `%USERPROFILE%\.claude\settings.json` (a backup is saved next to it
first; your other settings and hooks are kept). Restart any Claude Code sessions that were
already open. Done: every project on this machine now reports to the office.

Undo: `py src\install_hooks.py --uninstall`

If you ever **move the folder**, run `py src\install_hooks.py` again from the new place (it
replaces the old entries).

---

## 2b. Connect one project at a time

Use this instead of 2a when you only want some projects to report (e.g. on the work PC).
Open Claude Code in the project and paste the block below once. **Change the first line
to where the office folder is on that machine.**

```
My Claude Office is at: C:\Sandbox\Games\ClaudeOfficeWorkers

Connect this project to it. It's an animated office on this PC that shows when you are
working, stuck, or waiting on me.

1. Run: py "<office folder>\src\install_hooks.py" --project .
   It adds async hooks to .claude/settings.local.json (personal, git-ignored) that run
   claude_hook.py, which posts what you're doing to http://127.0.0.1:8777. The hook is
   silent, always exits 0, and does nothing if the office isn't running.
2. Check .claude/settings.local.json is ignored by git
   (git check-ignore -v .claude/settings.local.json). If not, add it to .gitignore.
   Don't commit it: it contains paths on this PC.
3. If the global hooks are also installed (look for claude_hook.py in
   %USERPROFILE%\.claude\settings.json), stop and tell me: the project hooks would make
   every event report twice.
4. Tell me to restart this session so the hooks load. After the restart, my next prompt
   should send a worker to the boss.
```

Undo for one project: `py "<office folder>\src\install_hooks.py" --project . --uninstall`

---

## 3. Optional: tell Claude about it (either setup)

Hooks do all the reporting; Claude doesn't need to know. If you want Claude to respect
"done" as the end of a task, add this to the project's `CLAUDE.md` (or your personal
`%USERPROFILE%\.claude\CLAUDE.md` to cover every project):

```
## Claude Office
- My sessions report to the Claude Office through hooks. Nothing to do while working.
- When I say "done", "thanks" or "task complete", the task is finished and my worker goes
  back to the break room. Don't start new work after that unless I ask.
- Never edit or remove the Claude Office hooks unless I ask.
```

---

## Changing the port

Default is 8777. To use another, e.g. 8790: set a user environment variable
`CLAUDE_OFFICE_PORT=8790` (Windows: Settings → "Edit environment variables for your
account"), then restart the office and Claude Code. The server, the hook and `src\office.py`
all read it. Open the page at `http://127.0.0.1:8790/` (`scripts\start.bat` opens 8777, so edit
the URL in it too).

---

## What you'll see

Pick a theme on the clock-in screen: **Dev Shop**, **Sci-Fi Station**, **Haunted House**, **Neon City**,
**North Pole**, **Pirate Cove**, **Stone Age**, **Hero HQ** or **Might & Mayhem** (the default; there a party of
4 or 5 goes on each task). In every theme workers spread out over the stations and
start each new task at a different one; see README. Classic Office is no longer offered; a saved Classic opens Might & Mayhem.


| Claude is…                                 | The worker…                                     |
|--------------------------------------------|-------------------------------------------------|
| given a new prompt                         | is paged by the boss, gets a work slip, goes to a station (same worker for the same session) |
| using tools                                | works at the station; a bubble shows the tool ("Editing app.js") |
| hitting a failed tool or command           | queues at the Troubleshooting help desk          |
| asking permission, or finished its turn    | waits in the mailroom waving an envelope; chime + red tab icon |
| told "done" / "thanks", Done ✓, or `/clear` | celebrates and goes back to the break room      |
| starting subagents                         | becomes team lead in the meeting room; each helper is paged there for their slip |

## Quick reference

| Task | Command (run in the office folder) |
|---|---|
| Start the office | `scripts\start.bat` |
| Connect all projects | `py src\install_hooks.py` |
| Disconnect all | `py src\install_hooks.py --uninstall` |
| Connect one project | `py src\install_hooks.py --project C:\path\to\project` |
| Disconnect one project | `py src\install_hooks.py --project C:\path\to\project --uninstall` |
| See the hook JSON only | `py src\install_hooks.py --print` |
| Test without Claude | `py src\office.py demo` |
| Mac | the same commands with `python3` and `/` paths, e.g. `python3 src/install_hooks.py` |
