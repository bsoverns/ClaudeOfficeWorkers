"""Grok Build hook -> the Grok Build office (the third office process; cursor_hook.py feeds the second).

Grok Build (Cursor's new name) has two surfaces, and this one script serves both:
  desktop  the desktop app (ex-Cursor). Same hooks as Cursor: ~/.cursor/hooks.json and
           <project>/.cursor/hooks.json, camelCase events (hook_event_name, conversation_id, ...).
  tui      the terminal app. Its own hook files, ~/.grok/hooks/*.json and <project>/.grok/hooks/*.json,
           shaped like Claude Code's, with PascalCase events (hookEventName, sessionId, ...).
install_grok_hooks.py puts the surface after the command (`grok_hook.py desktop|tui`, or
`GrokOffice.exe --grok-hook desktop|tui`); the payload's own shape decides how it's read.

We turn each event into the office's own event names, field by field, and POST it to the Grok Build
office, port 8780 by default (GROK_OFFICE_PORT). Only events that can't block are hooked: see
install_grok_hooks.py. The reply is always JSON that changes nothing ({} or {"continue": true}),
which both surfaces read as "go ahead". Always exits 0, even on errors.

Double-firing: the terminal app also reads .cursor/hooks.json, so one TUI event could run both our
desktop entry and our tui entry. An entry installed as `desktop` stays quiet when the terminal app ran
it, and the tui entry reports that event. Assumed from Grok Build's docs (claude_hook.from_grok_terminal):
the terminal app sets GROK_HOOK_EVENT for every hook it runs, and the desktop app always sets
CURSOR_VERSION, so GROK_HOOK_EVENT without CURSOR_VERSION means the terminal app.
"""
from __future__ import annotations

import json
import os
import sys
import time

from claude_hook import from_grok_terminal, read_stdin
from cursor_hook import STOP_MESSAGES, USER_CLOSED, post, reply, tool_input   # same socket post and timeout as Cursor's
from cursor_hook import translate as translate_desktop

DEFAULT_PORT = "8780"   # not 8779: the usage widget holds that one
# The terminal app's events we report (PascalCase). Never PreToolUse, which can block: a finished
# tool (PostToolUse) is what keeps the worker busy, as with Cursor.
TUI_EVENTS = {"UserPromptSubmit": "UserPromptSubmit", "PostToolUse": "PreToolUse",
              "PostToolUseFailure": "PostToolUseFailure", "Stop": "Stop", "SessionEnd": "SessionEnd"}
# The terminal app's tool names aren't documented: these are guesses at the usual ones, matched
# without case, mapped to the names the office's speech bubbles know (server.py describe_tool).
TUI_TOOLS = {"bash": "Bash", "shell": "Bash", "run_command": "Bash", "run_terminal_cmd": "Bash", "powershell": "PowerShell",
             "read": "Read", "read_file": "Read", "view": "Read", "view_file": "Read",
             "edit": "Edit", "edit_file": "Edit", "str_replace": "Edit", "search_replace": "Edit", "multiedit": "MultiEdit",
             "write": "Write", "write_file": "Write", "create_file": "Write",
             "grep": "Grep", "search": "Grep", "grep_search": "Grep", "codebase_search": "Grep",
             "glob": "Glob", "file_search": "Glob", "list_dir": "Glob",
             "web_search": "WebSearch", "websearch": "WebSearch", "web_fetch": "WebFetch", "webfetch": "WebFetch", "fetch": "WebFetch",
             "task": "Agent", "agent": "Agent", "todo_write": "TodoWrite", "todowrite": "TodoWrite"}
CAMEL_INPUT = {"filePath": "file_path", "targetFile": "target_file"}   # in case the TUI's tool input is camelCase


def first(p: dict, *keys: str) -> object:
    """The first of these fields that's set. The TUI's fields past the documented ones are guesses."""
    return next((p[k] for k in keys if p.get(k) not in (None, "")), None)


def translate_tui(p: dict, ts: float) -> dict | None:
    """The office's event for a terminal-app event, or None if it isn't one we report. Built field by
    field like cursor_hook.translate, so tool output, file contents and transcripts never leave this script."""
    ev = TUI_EVENTS.get(str(first(p, "hookEventName", "hook_event_name") or os.environ.get("GROK_HOOK_EVENT") or ""))
    sid = first(p, "sessionId", "session_id") or os.environ.get("GROK_SESSION_ID")
    if not ev or not sid:
        return None
    cwd = first(p, "cwd", "workspaceRoot", "workspace_root") or os.environ.get("GROK_WORKSPACE_ROOT") or ""
    out = {"hook_event_name": ev, "session_id": str(sid), "cwd": str(cwd), "ts": ts}
    if ev == "UserPromptSubmit":
        out["prompt"] = str(first(p, "prompt", "userPrompt", "user_prompt") or "")[:2000]
    elif ev == "PreToolUse":
        name = str(first(p, "toolName", "tool_name") or "")
        out["tool_name"] = TUI_TOOLS.get(name.lower(), name)
        ti = first(p, "toolInput", "tool_input")
        if isinstance(ti, dict):
            ti = {CAMEL_INPUT.get(k, k): v for k, v in ti.items()}
        out["tool_input"] = tool_input(ti)
    elif ev == "PostToolUseFailure":
        out["error"] = str(first(p, "error", "errorMessage", "error_message") or "")[:2000]
        out["is_interrupt"] = bool(first(p, "isInterrupt", "is_interrupt"))
    elif ev == "Stop":
        out["last_assistant_message"] = STOP_MESSAGES.get(str(first(p, "status", "stopReason", "stop_reason") or ""), "")
    elif ev == "SessionEnd":
        reason = str(first(p, "reason", "endReason") or "")
        out["reason"] = USER_CLOSED if reason == "user_close" else reason
    return out


def translate(p: dict, ts: float) -> dict | None:
    """A desktop event (camelCase, as Cursor sends it) or a terminal-app one (PascalCase)."""
    out = translate_desktop(p, ts)
    if out:
        out.pop("user_email", None)   # only the Cursor office's cost screen wants it; this office has none
        return out
    return translate_tui(p, ts)


def main(source: str = "") -> None:
    """source: "desktop" or "tui", the hook file this command was installed in ("" if unknown)."""
    ts = time.time()
    event = ""
    try:
        # -sig: PowerShell, which runs the desktop app's hooks on Windows, can put a BOM in front of what it pipes
        p = json.loads(read_stdin().decode("utf-8-sig", "replace") or "{}")
        if not isinstance(p, dict):
            return
        event = str(first(p, "hook_event_name", "hookEventName") or "")
        if source == "desktop" and from_grok_terminal():
            return   # the terminal app ran our .cursor entry; its own .grok entry reports this event
        out = translate(p, ts)
        if out:
            post(os.environ.get("GROK_OFFICE_PORT") or DEFAULT_PORT, json.dumps(out).encode("utf-8"))
    finally:
        reply(event)   # {"continue": true} for the desktop's beforeSubmitPrompt, else {}


if __name__ == "__main__":
    try:
        main(sys.argv[1] if len(sys.argv) > 1 else "")
    except Exception:
        pass
    sys.exit(0)
