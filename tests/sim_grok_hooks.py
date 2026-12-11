"""Simulated Grok Build chats against a test Grok Build office: checks the event translation for both
apps (desktop, which is Cursor's hook system, and the terminal app), the double-firing guard, the
hook's JSON replies, the installer, that the office has no cost, and that the Claude hook stays out of
the terminal app's events.

    py tests/sim_grok_hooks.py

Uses port 8792 only (never the real offices on 8777, 8778 and 8780). Starts `src/server.py --grok 8792`
if nothing is listening there, and stops it afterwards. It clears the test office first. Payloads
follow Grok Build's hooks docs; this doesn't run Grok Build itself. Standard library only; scratch
files (home folder, project) go in a temp folder.
"""
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

PORT = 8792
CLOSED_PORT = 8793     # nothing listens here: the "office is closed" case
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
BASE = f"http://127.0.0.1:{PORT}"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
TMP = tempfile.mkdtemp(prefix="office-grok-sim-")
FAILS = []
BLOCKING = {"preToolUse", "subagentStart", "beforeShellExecution", "beforeMCPExecution", "beforeReadFile", "beforeTabFileRead"}
CLEAN_ENV = {k: v for k, v in os.environ.items() if not k.startswith("GROK_") and k != "CURSOR_VERSION"}
sys.path.insert(0, SRC)


def check(ok: bool, what: str) -> None:
    print(("ok    " if ok else "FAIL  ") + what)
    if not ok:
        FAILS.append(what)


def state() -> dict:
    return json.loads(OPENER.open(BASE + "/api/state", timeout=5).read())


def cmd(body: dict) -> dict:
    req = urllib.request.Request(BASE + "/api/cmd", data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    return json.loads(OPENER.open(req, timeout=5).read())


def job(jid: str) -> dict:
    return next((j for j in state()["jobs"] if j["id"] == jid), {})


def up() -> bool:
    try:
        OPENER.open(BASE + "/api/ping", timeout=1).read()
        return True
    except OSError:
        return False


def run(args: list, payload: bytes, **env: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], input=payload, capture_output=True,
                          timeout=10, env=dict(CLEAN_ENV, **env))


def grok(source: str, payload: object, **env: str) -> subprocess.CompletedProcess:
    data = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf-8")
    return run([os.path.join(SRC, "grok_hook.py"), source], data, **dict({"GROK_OFFICE_PORT": str(PORT)}, **env))


def replied(r: subprocess.CompletedProcess, what: str) -> object:
    try:
        reply = json.loads(r.stdout)
    except ValueError:
        reply = None
    check(r.returncode == 0 and isinstance(reply, dict) and not r.stderr,
          f"{what} exits 0 with a JSON reply (got {r.returncode}, {r.stdout!r}, {r.stderr!r})")
    return reply


def desktop(event: str, **fields: object) -> object:
    """The desktop app's payload: Cursor's, which it still carries (cursor_version included)."""
    p = {"hook_event_name": event, "conversation_id": "chat-1", "generation_id": "g", "cursor_version": "3.0",
         "workspace_roots": ["C:/work/shop"], "transcript_path": None, "user_email": "me@work.test", **fields}
    return replied(grok("desktop", p), f"desktop {event}")


def tui(event: str, **fields: object) -> object:
    """The terminal app's payload, plus the variables it sets for every hook."""
    p = {"hookEventName": event, "sessionId": "tui-1", "cwd": "C:/work/garage", "workspaceRoot": "C:/work/garage", **fields}
    env = {"GROK_HOOK_EVENT": event, "GROK_HOOK_NAME": "grok-office", "GROK_SESSION_ID": str(p.get("sessionId") or ""),
           "GROK_WORKSPACE_ROOT": "C:/work/garage"}
    return replied(grok("tui", p, **env), f"tui {event}")


def test_office() -> None:
    print("-- the Grok Build office")
    s = state()
    check(s["product"] == "Grok Build", f"the office says it is the Grok Build office ({s['product']})")
    check(s["cost"] is None, "it has no cost")
    r = cmd({"cmd": "cursor-cost", "on": True})
    check(r.get("ok") is False, f"turning cost on is refused ({r})")
    check(state()["cost"] is None, "and it stays off")


def test_desktop() -> None:
    print("-- a desktop app chat from prompt to done")
    check(desktop("beforeSubmitPrompt", prompt="Fix the login page") == {"continue": True}, "the prompt is explicitly let through")
    j = job("chat-1")
    check(j.get("status") == "working" and j.get("title") == "Fix the login page", f"prompt starts a job ({j})")
    check(j.get("project") == "shop", f"project comes from workspace_roots ({j.get('project')})")
    check(desktop("postToolUse", tool_name="Shell", tool_input={"command": "npm test"}, tool_output="SECRET") == {}, "a tool reply adds no context")
    check(job("chat-1").get("activity") == "$ npm test", f"Shell reads as a command ({job('chat-1').get('activity')})")
    desktop("postToolUseFailure", tool_name="Shell", tool_input={}, error_message="exit code 1", failure_type="error")
    j = job("chat-1")
    check(j.get("status") == "trouble" and j.get("message") == "exit code 1", f"a failed tool goes to troubleshooting ({j.get('status')})")
    check(desktop("stop", status="completed", loop_count=0) == {}, "stop sets no follow-up message")
    check(job("chat-1").get("status") == "waiting", "stop waits on you")
    desktop("sessionEnd", session_id="chat-1", reason="user_close", duration_ms=1)
    check(not job("chat-1"), "closing the chat yourself ends it")
    import grok_hook
    out = grok_hook.translate({"hook_event_name": "beforeSubmitPrompt", "conversation_id": "x", "prompt": "p" * 5000,
                               "user_email": "me@work.test", "transcript_path": "C:/t.jsonl"}, 1.0)
    check("user_email" not in out and "transcript_path" not in out and len(out["prompt"]) == 2000,
          f"no email or transcript leaves the hook, and the prompt is cut ({sorted(out)})")


def test_tui() -> None:
    print("-- a terminal app session from prompt to done")
    check(tui("UserPromptSubmit", prompt="Tune the engine") == {}, "the prompt reply is {} (allows)")
    j = job("tui-1")
    check(j.get("status") == "working" and j.get("title") == "Tune the engine", f"prompt starts a job ({j})")
    check(j.get("project") == "garage", f"project comes from cwd ({j.get('project')})")
    tui("PostToolUse", toolName="bash", toolInput={"command": "make all"}, toolOutput="SECRET")
    check(job("tui-1").get("activity") == "$ make all", f"bash reads as a command ({job('tui-1').get('activity')})")
    tui("PostToolUse", toolName="read_file", toolInput={"filePath": "C:/work/garage/engine.py"})
    check(job("tui-1").get("activity") == "Reading engine.py", f"read_file names the file ({job('tui-1').get('activity')})")
    tui("PostToolUse", toolName="Grep", toolInput={"pattern": "rpm"})
    check(job("tui-1").get("activity") == "Searching rpm", f"Claude-style names work too ({job('tui-1').get('activity')})")
    before = job("tui-1")
    tui("PreToolUse", toolName="bash", toolInput={"command": "rm -rf /"})
    check(job("tui-1").get("activity") == before.get("activity"), "PreToolUse is never reported")
    tui("PostToolUseFailure", toolName="bash", toolInput={}, error="exit status 2")
    j = job("tui-1")
    check(j.get("status") == "trouble" and j.get("message") == "exit status 2", f"a failed tool goes to troubleshooting ({j.get('status')}, {j.get('message')})")
    tui("PostToolUseFailure", toolName="bash", toolInput={}, errorMessage="", isInterrupt=True)
    check(job("tui-1").get("status") == "waiting", "an interrupt waits on you")
    tui("PostToolUse", toolName="glob", toolInput={"pattern": "*.py"})
    check(job("tui-1").get("status") == "working", "the next tool goes back to work")
    check(tui("Stop") == {}, "Stop replies {}")
    check(job("tui-1").get("status") == "waiting", "Stop waits on you")
    tui("SessionEnd", reason="prompt_input_exit")
    check(not job("tui-1"), "exiting the terminal app ends it")
    # only the environment: a payload with no session id still lands, from GROK_SESSION_ID
    r = grok("tui", {"hookEventName": "UserPromptSubmit", "prompt": "From the env"}, GROK_HOOK_EVENT="UserPromptSubmit",
             GROK_SESSION_ID="tui-env", GROK_WORKSPACE_ROOT="C:/work/env")
    replied(r, "tui event with ids only in the environment")
    check(job("tui-env").get("title") == "From the env", "the session id can come from GROK_SESSION_ID")
    tui("UserPromptSubmit", sessionId="tui-2", prompt="Add a page")
    tui("UserPromptSubmit", sessionId="tui-2", prompt="thanks")
    check(not job("tui-2"), 'saying "thanks" ends it')


def test_double_fire() -> None:
    print("-- the terminal app also reads .cursor/hooks.json: only its own entry reports")
    p = {"hook_event_name": "beforeSubmitPrompt", "conversation_id": "twice", "prompt": "Once only", "workspace_roots": ["C:/x"]}
    r = grok("desktop", p, GROK_HOOK_EVENT="UserPromptSubmit")
    check(replied(r, "the desktop entry under the terminal app") == {"continue": True} and not job("twice"),
          "the desktop entry stays quiet when GROK_HOOK_EVENT is set")
    p = {"hookEventName": "UserPromptSubmit", "sessionId": "twice-tui", "prompt": "Once only"}
    r = grok("desktop", p, GROK_HOOK_EVENT="UserPromptSubmit")
    check(replied(r, "a terminal payload through the desktop entry") == {} and not job("twice-tui"), "whatever payload it gets")
    r = grok("tui", p, GROK_HOOK_EVENT="UserPromptSubmit")
    check(job("twice-tui").get("title") == "Once only", "the tui entry reports it")
    r = grok("desktop", {"hook_event_name": "beforeSubmitPrompt", "conversation_id": "desk", "prompt": "From the desktop"})
    check(job("desk").get("title") == "From the desktop", "without GROK_HOOK_EVENT the desktop entry reports")
    r = grok("desktop", {"hook_event_name": "beforeSubmitPrompt", "conversation_id": "desk-2", "prompt": "Desktop sets both"},
             GROK_HOOK_EVENT="beforeSubmitPrompt", CURSOR_VERSION="3.0")
    check(job("desk-2").get("title") == "Desktop sets both", "with CURSOR_VERSION too (the desktop app) it still reports")


def test_robust() -> None:
    print("-- never in Grok Build's way")
    for source in ("desktop", "tui", ""):
        r = grok(source, b"not json")
        check(r.returncode == 0 and r.stdout == b"{}", f"bad input ({source or 'no source'}) still exits 0 with JSON ({r.returncode}, {r.stdout!r})")
    p = json.dumps({"hook_event_name": "beforeSubmitPrompt", "conversation_id": "bom", "prompt": "With a BOM"}).encode("utf-8")
    grok("desktop", b"\xef\xbb\xbf" + p)
    check(job("bom").get("title") == "With a BOM", "input with PowerShell's BOM still reports")
    t = time.time()
    r = grok("tui", {"hookEventName": "PostToolUse", "sessionId": "x", "toolName": "bash"}, GROK_OFFICE_PORT=str(CLOSED_PORT))
    check(r.returncode == 0 and r.stdout == b"{}", "a closed office still exits 0 with JSON")
    print(f"      (hook with the office closed took {time.time() - t:.2f}s)")


class Listener:
    """A stand-in office on a spare port that counts the posts it gets."""

    def __init__(self) -> None:
        self.got = []
        self.lst = socket.socket()
        self.lst.bind(("127.0.0.1", 0))
        self.lst.listen(5)
        self.lst.settimeout(0.2)
        self.stop = threading.Event()
        self.port = str(self.lst.getsockname()[1])
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self) -> None:
        while not self.stop.is_set():
            try:
                c, _ = self.lst.accept()
            except OSError:
                continue
            with c:
                c.settimeout(2)
                try:
                    self.got.append(c.recv(65536))
                    c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\n{}")
                except OSError:
                    pass

    def close(self) -> None:
        self.stop.set()
        self.lst.close()


def test_cursor_hook() -> None:
    print("-- the Cursor hook stays out of the terminal app's events")
    office = Listener()
    p = json.dumps({"hook_event_name": "beforeSubmitPrompt", "conversation_id": "c", "prompt": "Hi"}).encode("utf-8")
    hook = [os.path.join(SRC, "cursor_hook.py")]
    r = run(hook, p, CURSOR_OFFICE_PORT=office.port, GROK_HOOK_EVENT="UserPromptSubmit")
    time.sleep(0.3)
    check(r.returncode == 0 and r.stdout == b'{"continue": true}' and not office.got,
          f"under GROK_HOOK_EVENT alone it posts nothing and still replies ({len(office.got)} posts, {r.stdout!r})")
    r = run(hook, p, CURSOR_OFFICE_PORT=office.port, GROK_HOOK_EVENT="beforeSubmitPrompt", CURSOR_VERSION="3.0")
    time.sleep(0.3)
    check(r.returncode == 0 and len(office.got) == 1, f"with CURSOR_VERSION too (the desktop app) it posts ({len(office.got)} posts)")
    office.close()


def test_claude_hook() -> None:
    print("-- the Claude hook stays out of the terminal app's events")
    got = []
    lst = socket.socket()
    lst.bind(("127.0.0.1", 0))
    lst.listen(5)
    lst.settimeout(0.2)
    stop = threading.Event()

    def serve() -> None:
        while not stop.is_set():
            try:
                c, _ = lst.accept()
            except OSError:
                continue
            with c:
                c.settimeout(2)
                try:
                    got.append(c.recv(65536))
                    c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\n{}")
                except OSError:
                    pass

    threading.Thread(target=serve, daemon=True).start()
    port = str(lst.getsockname()[1])
    p = json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "leak", "prompt": "Hi", "cwd": "C:/x"}).encode("utf-8")
    r = run([os.path.join(SRC, "claude_hook.py")], p, CLAUDE_OFFICE_PORT=port, GROK_HOOK_EVENT="UserPromptSubmit")
    time.sleep(0.3)
    check(r.returncode == 0 and not r.stdout and not got, f"under GROK_HOOK_EVENT it posts nothing ({len(got)} posts)")
    r = run([os.path.join(SRC, "claude_hook.py")], p, CLAUDE_OFFICE_PORT=port)
    time.sleep(0.3)
    check(r.returncode == 0 and len(got) == 1, f"without it, the same event does post (the listener works: {len(got)} posts)")
    stop.set()
    lst.close()


def read(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def test_installer() -> None:
    print("-- installer on a scratch project, beside the Cursor office's hooks")
    import install_cursor_hooks as cur
    import install_grok_hooks as inst
    proj = os.path.join(TMP, "project")
    path = os.path.join(proj, ".cursor", "hooks.json")
    tui_path = os.path.join(proj, ".grok", "hooks", "grok-office.json")
    os.makedirs(os.path.dirname(path))
    theirs = {"command": "./mine.sh", "timeout": 9}
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"version": 1, "extra": True, "hooks": {"stop": [theirs], "afterFileEdit": [theirs]}}, f)
    msg = cur.install(proj)
    check("same desktop app chats" not in msg, "the Cursor installer alone says nothing about both offices")
    msg = inst.install(proj)
    check("same desktop app chats" in msg, "the Grok installer says both offices will show the same desktop chats")
    inst.install(proj)
    cfg = read(path)
    check(cfg["extra"] is True and theirs in cfg["hooks"]["stop"] and theirs in cfg["hooks"]["afterFileEdit"], "other hooks and settings are kept")
    check(all(sum(inst.ours(e) for e in cfg["hooks"][ev]) == 1 for ev in inst.DESKTOP_EVENTS), "installing twice adds each desktop hook once")
    check(all(sum(cur.ours(e) for e in cfg["hooks"][ev]) == 1 for ev in cur.EVENTS), "the Cursor office's hooks are still there, once each")
    allh = [e for ev in cfg["hooks"].values() for e in ev]
    check(not any(cur.ours(e) and inst.ours(e) for e in allh), "neither installer takes the other's entries for its own")
    check(not BLOCKING & set(cfg["hooks"]), "no desktop permission hook is installed")
    t = read(tui_path)
    check(set(t["hooks"]) == set(inst.TUI_EVENTS) and "PreToolUse" not in t["hooks"], f"the terminal app file has our events, never PreToolUse ({sorted(t['hooks'])})")
    check(all(h["type"] == "command" and h["command"].endswith(" tui") and h["timeout"] == 5
              for groups in t["hooks"].values() for g in groups for h in g["hooks"]), "each runs the hook as tui, timeout 5 s")
    check(all(e["command"].endswith(" desktop") for e in allh if inst.ours(e)), "each desktop entry runs the hook as desktop")
    msg = cur.install(proj)
    check("same desktop app chats" in msg, "and so does the Cursor installer when our entries are there")
    cfg = read(path)
    check(all(sum(inst.ours(e) for e in cfg["hooks"][ev]) == 1 for ev in inst.DESKTOP_EVENTS), "reinstalling Cursor keeps ours")
    inst.install(proj, uninstall=True)
    cfg = read(path)
    check(not any(inst.ours(e) for ev in cfg["hooks"].values() for e in ev), "uninstall removes our desktop entries")
    check(all(sum(cur.ours(e) for e in cfg["hooks"][ev]) == 1 for ev in cur.EVENTS) and theirs in cfg["hooks"]["stop"],
          "and leaves Cursor's and the other hooks")
    check(not os.path.exists(tui_path), "uninstall deletes the terminal app file")
    cur.install(proj, uninstall=True)
    check(read(path)["hooks"] == {"stop": [theirs], "afterFileEdit": [theirs]}, "with both gone, only the other hooks are left")
    check(any(".bak-office-" in f for f in os.listdir(os.path.dirname(path))), "a backup was written before changing it")

    print("-- installer in a scratch home folder")
    home = os.path.join(TMP, "home")
    os.makedirs(home)
    env = dict(CLEAN_ENV, USERPROFILE=home, HOME=home)
    r = subprocess.run([sys.executable, os.path.join(SRC, "install_grok_hooks.py"), "--print"], capture_output=True, timeout=30, env=env)
    check(r.returncode == 0 and b"grok_hook.py" in r.stdout and not os.listdir(home), "--print changes nothing")
    r = subprocess.run([sys.executable, os.path.join(SRC, "install_grok_hooks.py")], capture_output=True, timeout=30, env=env)
    hp, ht = os.path.join(home, ".cursor", "hooks.json"), os.path.join(home, ".grok", "hooks", "grok-office.json")
    check(r.returncode == 0 and os.path.isfile(hp) and os.path.isfile(ht), f"the default install writes both user files ({r.stdout[-200:]!r})")
    r = subprocess.run([sys.executable, os.path.join(SRC, "install_grok_hooks.py"), "--uninstall"], capture_output=True, timeout=30, env=env)
    check(r.returncode == 0 and not os.path.exists(ht) and read(hp)["hooks"] == {}, "--uninstall takes them out again")

    print("-- the installed commands run")
    p = json.dumps({"hook_event_name": "beforeSubmitPrompt", "conversation_id": "ps", "prompt": "Through the desktop command"})
    if os.name == "nt":
        r = subprocess.run(["powershell", "-NoProfile", "-Command", f"$input | {inst.hook_command('desktop')}"], input=p.encode("utf-8"),
                           capture_output=True, timeout=30, env=dict(CLEAN_ENV, GROK_OFFICE_PORT=str(PORT)))
    else:
        r = subprocess.run(["sh", "-c", inst.hook_command("desktop")], input=p.encode("utf-8"),
                           capture_output=True, timeout=30, env=dict(CLEAN_ENV, GROK_OFFICE_PORT=str(PORT)))
    check(r.stdout.strip() == b'{"continue": true}' and job("ps").get("title") == "Through the desktop command",
          f"the desktop command runs{' through PowerShell' if os.name == 'nt' else ''} ({r.stdout!r}, {r.stderr[:200]!r})")
    p = json.dumps({"hookEventName": "UserPromptSubmit", "sessionId": "sh", "prompt": "Through the tui command"})
    shell = ["cmd", "/d", "/c", inst.hook_command("tui")] if os.name == "nt" else ["sh", "-c", inst.hook_command("tui")]
    r = subprocess.run(shell, input=p.encode("utf-8"), capture_output=True, timeout=30,
                       env=dict(CLEAN_ENV, GROK_OFFICE_PORT=str(PORT), GROK_HOOK_EVENT="UserPromptSubmit"))
    check(r.stdout.strip() == b"{}" and job("sh").get("title") == "Through the tui command",
          f"the tui command runs through {shell[0]} ({r.stdout!r}, {r.stderr[:200]!r})")
    if os.name != "nt":
        return
    print("-- the tui command from a folder with a space in its name")
    spaced = os.path.join(TMP, "has space", "src")
    os.makedirs(spaced)
    for f in os.listdir(SRC):
        if f.endswith(".py"):
            shutil.copy2(os.path.join(SRC, f), spaced)
    r = subprocess.run([sys.executable, "-c", "import install_grok_hooks as i; print(i.hook_command('tui'))"],
                       cwd=spaced, capture_output=True, timeout=30, env=CLEAN_ENV)
    command = r.stdout.decode().strip()
    check("has space" not in command and '"' not in command and command.endswith(" tui"),
          f"a path with a space becomes its short name, unquoted ({command})")
    for n, shell in enumerate((["cmd", "/d", "/c", command], ["powershell", "-NoProfile", "-Command", f"$input | {command}"])):
        sid = f"space-{n}"
        p = json.dumps({"hookEventName": "UserPromptSubmit", "sessionId": sid, "prompt": "From a spaced folder"})
        r = subprocess.run(shell, input=p.encode("utf-8"), capture_output=True, timeout=30,
                           env=dict(CLEAN_ENV, GROK_OFFICE_PORT=str(PORT), GROK_HOOK_EVENT="UserPromptSubmit"))
        check(r.stdout.strip() == b"{}" and job(sid).get("title") == "From a spaced folder",
              f"it runs through {shell[0]} ({r.stdout!r}, {r.stderr[:200]!r})")


def test_grok_app() -> None:
    print("-- GrokOffice.exe is always the Grok Build office")
    import app
    check(app.grok_args([]) == ["--grok"], "no arguments opens the Grok Build office")
    check(app.grok_args(["--server", "8792"]) == ["--server", "--grok", "8792"], "--server is its server")
    check(app.grok_args(["--install", "--uninstall"]) == ["--grok-install", "--uninstall"], "--install connects Grok Build")
    check(app.grok_args(["--hook", "tui"]) == ["--grok-hook", "tui"], "--hook is the Grok Build hook")
    check(app.grok_args(["--grok-hook", "desktop"]) == ["--grok-hook", "desktop"], "the installed hook command works as it is")
    check(app.grok_args(["--cost-check"])[0] == "--grok-refuse", "--cost-check is refused, not passed on")
    check(all(app.grok_args([a])[0] == "--grok-refuse" for a in ("--cursor", "--cursor-hook", "--cursor-install", "--cursor-cost-check")),
          "the --cursor arguments are refused")
    check(app.cursor_args(["--cost-check"]) == ["--cursor-cost-check"], "CursorOffice.exe keeps its cost check")
    r = subprocess.run([sys.executable, os.path.join(SRC, "grok_app.py"), "--cost-check"], capture_output=True, timeout=30, env=CLEAN_ENV)
    check(r.returncode == 1 and b"no cost check" in r.stdout, f"GrokOffice --cost-check says so and opens no window ({r.returncode}, {r.stdout!r})")
    import server
    old = server.PRODUCT
    server.use_grok()
    os.environ.pop("GROK_OFFICE_PORT", None)
    check(server.default_port() == 8780 and server.default_port() != 8779, "its default port is 8780 (the widget holds 8779)")
    server.PRODUCT = old


def main() -> None:
    started = None
    if not up():
        started = subprocess.Popen([sys.executable, os.path.join(SRC, "server.py"), "--grok", str(PORT)],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=CLEAN_ENV)
        for _ in range(50):
            if up():
                break
            time.sleep(0.1)
    try:
        cmd({"cmd": "clear"})
        test_office()
        test_desktop()
        test_tui()
        test_double_fire()
        test_robust()
        test_cursor_hook()
        test_claude_hook()
        test_installer()
        test_grok_app()
    finally:
        if started:
            started.terminate()
            started.wait(10)
        shutil.rmtree(TMP, ignore_errors=True)
    print("all passed" if not FAILS else f"{len(FAILS)} failed:\n  " + "\n  ".join(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
