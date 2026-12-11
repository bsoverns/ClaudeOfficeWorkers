r"""Connect Grok Build to the Grok Build office (or disconnect it). install_cursor_hooks.py does the same for Cursor.

  py src\install_grok_hooks.py              add the office hooks for both Grok Build apps
  py src\install_grok_hooks.py --uninstall  remove them again
  py src\install_grok_hooks.py --print      just show the hooks JSON, change nothing
  py src\install_grok_hooks.py --project C:\path\to\repo [--uninstall]
                                   only that project (see below)

Grok Build has two apps with their own hook files:
  desktop app   ~/.cursor/hooks.json (as Cursor, which it used to be). Our entries go in beside anyone
                else's, the Cursor office's included; ours are recognized by grok_hook.py / --grok-hook.
  terminal app  ~/.grok/hooks/grok-office.json. That whole file is ours; --uninstall deletes it.
With --project: <repo>/.cursor/hooks.json and <repo>/.grok/hooks/grok-office.json. The terminal app
only runs a project's hooks once you trust the folder there (/hooks-trust).

The standalone build does the same with `GrokOffice.exe --install [...]`; its hooks run
`GrokOffice.exe --grok-hook desktop|tui` instead of Python, so the PC needs no Python.

A backup of a file is written next to it before any change. Installing either kind (exe or Python)
replaces the other.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
DESKTOP_FILE = os.path.join(HOME, ".cursor", "hooks.json")
TUI_NAME = "grok-office.json"
TUI_FILE = os.path.join(HOME, ".grok", "hooks", TUI_NAME)

# Only events that can't block. Desktop: never a permission hook (preToolUse, subagentStart, beforeShellExecution,
# beforeMCPExecution, beforeReadFile, beforeTabFileRead): bad output blocks the action.
DESKTOP_EVENTS = ("beforeSubmitPrompt", "postToolUse", "postToolUseFailure", "stop", "sessionEnd")
# Terminal app: never PreToolUse. UserPromptSubmit could block, but only on exit 2 or a "block" decision,
# and grok_hook.py always exits 0 with {}.
TUI_EVENTS = ("UserPromptSubmit", "PostToolUse", "PostToolUseFailure", "Stop", "SessionEnd")
TUI_TOOL_EVENTS = ("PostToolUse", "PostToolUseFailure")   # these take a matcher: "*" is every tool


def _program() -> list[str]:
    """The program and its first arguments: the exe itself when frozen, else python + grok_hook.py."""
    if getattr(sys, "frozen", False):
        return [sys.executable.replace("\\", "/"), "--grok-hook"]
    py = (os.environ.get("CLAUDE_OFFICE_PYTHON") or sys.executable).replace("\\", "/")
    return [py, os.path.join(HERE, "grok_hook.py").replace("\\", "/")]


def short_path(path: str) -> str:
    """The path with no spaces, if it has any: on Windows its 8.3 short name (GetShortPathNameW), with
    forward slashes. Unchanged if it has no space, or there is no short name (the volume can turn them off)."""
    if " " not in path or os.name != "nt":
        return path
    import ctypes
    buf = ctypes.create_unicode_buffer(32768)
    n = ctypes.windll.kernel32.GetShortPathNameW(path.replace("/", "\\"), buf, len(buf))
    return buf.value.replace("\\", "/") if 0 < n < len(buf) else path


def tui_word(word: str) -> str:
    """One word of the terminal app's command. Unquoted when it can be (see hook_command), else quoted."""
    word = short_path(word)
    return f'"{word}"' if " " in word else word


def hook_command(surface: str) -> str:
    """The command a Grok Build app runs, ending in which file it came from (desktop or tui).
    desktop: the desktop app runs hook commands through PowerShell on Windows, like Cursor, and
    PowerShell needs the & to run a quoted path.
    tui: the terminal app's shell on Windows isn't documented: it could be cmd, sh or PowerShell. An
    unquoted path with forward slashes runs the same in all three, so a path with a space becomes its
    8.3 short name. Only a path with no short name is quoted, which works in cmd and sh, not PowerShell."""
    prog, *args = _program()
    if surface == "desktop":
        prefix = "& " if os.name == "nt" else ""
        return f'{prefix}"{prog}" ' + " ".join(f'"{a}"' if a.endswith(".py") else a for a in args) + " desktop"
    return " ".join(tui_word(s) for s in (prog, *args, "tui"))


def ours(entry: object) -> bool:
    """One of our desktop entries. Never matches the Cursor office's (cursor_hook.py / --cursor-hook)."""
    cmd = str(entry.get("command", "")) if isinstance(entry, dict) else ""
    return "grok_hook.py" in cmd or "--grok-hook" in cmd


def desktop_hooks() -> dict:
    return {ev: [{"command": hook_command("desktop"), "timeout": 5}] for ev in DESKTOP_EVENTS}


def tui_hooks() -> dict:
    """The terminal app's file, in its Claude Code-like shape. Timeout in seconds (SessionEnd's own default is 1.5)."""
    hooks = {}
    for ev in TUI_EVENTS:
        group: dict = {"matcher": "*"} if ev in TUI_TOOL_EVENTS else {}
        group["hooks"] = [{"type": "command", "command": hook_command("tui"), "timeout": 5}]
        hooks[ev] = [group]
    return {"hooks": hooks}


def _backup(path: str, lines: list[str]) -> None:
    backup = f"{path}.bak-office-{time.strftime('%Y%m%d-%H%M%S')}"
    shutil.copy2(path, backup)
    lines.append(f"Backed up {path} to {backup}")


SAME_CHATS = ("Both offices will show the same desktop app chats: Grok Build's desktop app is Cursor renamed, "
              "and Cursor and Grok Build both read this file.")


def cursor_office_entry(entry: object) -> bool:
    """One of the Cursor office's entries (install_cursor_hooks.ours), without importing it."""
    cmd = str(entry.get("command", "")) if isinstance(entry, dict) else ""
    return "cursor_hook.py" in cmd or "--cursor-hook" in cmd


def install_desktop(path: str, uninstall: bool, lines: list[str]) -> None:
    """Add (or remove) our entries in a .cursor/hooks.json, keeping everyone else's."""
    config: dict = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            config = json.load(f)
        _backup(path, lines)
    cursor_too = any(cursor_office_entry(e) for es in (config.get("hooks") or {}).values() for e in es)
    config.setdefault("version", 1)
    hooks = config.setdefault("hooks", {})
    for ev in list(hooks):
        entries = [e for e in hooks[ev] if not ours(e)]
        if entries:
            hooks[ev] = entries
        else:
            del hooks[ev]
    if not uninstall:
        for ev, entries in desktop_hooks().items():
            hooks.setdefault(ev, []).extend(entries)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
        f.write("\n")
    lines.append(f"Removed the office hooks from {path}." if uninstall
                 else f"Installed office hooks for {len(DESKTOP_EVENTS)} desktop app events in {path}")
    if cursor_too and not uninstall:
        lines.append(f"This file also connects the Cursor office. {SAME_CHATS}")


def install_tui(path: str, uninstall: bool, lines: list[str]) -> None:
    """Write (or delete) our own file in a .grok/hooks folder."""
    if os.path.exists(path):
        _backup(path, lines)
    if uninstall:
        if os.path.exists(path):
            os.remove(path)
            lines.append(f"Removed {path}.")
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tui_hooks(), f, indent=2)
        f.write("\n")
    lines.append(f"Installed office hooks for {len(TUI_EVENTS)} terminal app events in {path}")


def install(project: str | None = None, uninstall: bool = False) -> str:
    """Add (or remove) the office hooks for both apps. Returns a message for the user; raises on bad input."""
    desktop, tui = DESKTOP_FILE, TUI_FILE
    if project:
        root = os.path.abspath(project)
        if not os.path.isdir(root):
            raise ValueError(f"No such folder: {root}")
        desktop = os.path.join(root, ".cursor", "hooks.json")
        tui = os.path.join(root, ".grok", "hooks", TUI_NAME)
    lines: list[str] = []
    install_desktop(desktop, uninstall, lines)
    install_tui(tui, uninstall, lines)
    if not uninstall:
        lines.append("Grok Build picks them up when the files are saved; restart it if nothing shows up.")
        if project:
            lines.append("In the terminal app, trust this folder (/hooks-trust) or its hooks won't run.")
            lines.append("Don't commit these files: they hold paths from this PC. Add .cursor/hooks.json and "
                         f".grok/hooks/{TUI_NAME} to .gitignore.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if "--print" in argv:
        print(f"Desktop app ({DESKTOP_FILE}, our entries only):")
        print(json.dumps({"version": 1, "hooks": desktop_hooks()}, indent=2))
        print(f"\nTerminal app ({TUI_FILE}):")
        print(json.dumps(tui_hooks(), indent=2))
        return
    project = None
    if "--project" in argv:
        i = argv.index("--project")
        if i + 1 >= len(argv):
            sys.exit("--project needs the project folder")
        project = argv[i + 1]
    try:
        print(install(project, "--uninstall" in argv))
    except ValueError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
