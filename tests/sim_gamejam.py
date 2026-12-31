"""Checks the Game Jam office: its team, team log, port and hook installer.

    py tests/sim_gamejam.py

Uses port 8793 only. It never contacts the real offices. Standard library only.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request

PORT = "8793"
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
APP = os.path.join(SRC, "gamejam_app.py")
TMP = tempfile.mkdtemp(prefix="gamejam-sim-")
ENV = dict(os.environ, GAMEJAM_OFFICE_PORT=PORT, LOCALAPPDATA=TMP)
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
FAILS = []


def check(ok: bool, what: str) -> None:
    print(("ok    " if ok else "FAIL  ") + what)
    if not ok:
        FAILS.append(what)


def state() -> dict:
    return json.loads(OPENER.open(f"http://127.0.0.1:{PORT}/api/state", timeout=5).read())


def hook(event: str, **more: object) -> None:
    p = {"hook_event_name": event, "session_id": "jam", "cwd": "C:\\x\\AIGameJam", **more}
    r = subprocess.run([sys.executable, APP, "--hook"], input=json.dumps(p).encode(), env=ENV, capture_output=True, timeout=10)
    check(r.returncode == 0 and not r.stdout and not r.stderr, f"{event}: the hook is silent and exits 0")


def member(name: str) -> dict:
    return next(m for m in state()["team"]["members"] if m["name"] == name)


def start() -> subprocess.Popen:
    proc = subprocess.Popen([sys.executable, APP, "--server"], env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try:
            state()
            break
        except OSError:
            time.sleep(0.1)
    return proc


def test_team() -> None:
    team = state()["team"]
    names = {m["name"] for m in team["members"]}
    check(names == {"Morpheus", "Oracle", "Neo", "Trinity"}, f"only the lean team is shown at first: {sorted(names)}")
    with open(os.path.join(SRC, "team.json"), encoding="utf-8") as f:
        everyone = json.load(f)["members"]
    shown = {m["name"] for m in everyone if not m.get("on_request")}
    check(all(m["reports_to"] in shown or i == 0 for i, m in enumerate(everyone)), "everyone reports to a member who is always shown")
    hook("UserPromptSubmit", prompt="Build the menu")
    hook("PreToolUse", tool_name="Agent", tool_use_id="t1", tool_input={"description": "Switch: build the menu", "subagent_type": "general-purpose"})
    hook("SubagentStart", agent_id="a1", agent_type="general-purpose")
    check(any(j["agent"] == "Switch" for j in state()["jobs"]), "a helper is matched to its team member")
    names = {m["name"] for m in state()["team"]["members"]}
    check("Switch" in names and len(names) == 5, "an on-request member appears with the first task")
    hook("PostToolUseFailure", agent_id="a1", error="Tests failed")
    hook("SubagentStop", agent_id="a1")
    hook("SubagentStart", agent_id="a2", agent_type="Explore")
    hook("SubagentStop", agent_id="a2")
    hook("Stop", last_assistant_message="The menu is ready.")
    log = [(e["name"], e["what"]) for e in state()["team"]["log"]]
    check(log == [("Switch", "trouble"), ("Switch", "finished"), ("", "finished"), ("Morpheus", "reported")], f"team log: {log}")
    check(member("Switch")["done"] == 1 and member("Neo")["done"] == 0, "finished tasks are counted for each member")


def test_installer() -> None:
    path = os.path.join(TMP, ".claude", "settings.local.json")
    os.makedirs(os.path.dirname(path))
    other = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": '"C:/x/ClaudeOffice/ClaudeOffice.exe" --hook'}]}]}}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(other, f)

    def run(*args: str) -> dict:
        subprocess.run([sys.executable, *args], env=ENV, capture_output=True, timeout=10)
        with open(path, encoding="utf-8") as f:
            return json.load(f).get("hooks", {})

    run(APP, "--install", "--project", TMP)
    hooks = run(APP, "--install", "--project", TMP)
    check(len(hooks["Stop"]) == 2 and len(hooks["SubagentStart"]) == 1, "install twice: one hook, and the Claude Office hook stays")
    hooks = run(os.path.join(SRC, "install_hooks.py"), "--project", TMP, "--uninstall")
    check(len(hooks["Stop"]) == 1 and "gamejam" in json.dumps(hooks["Stop"]), "the Claude Office installer leaves this hook alone")
    check(run(APP, "--install", "--project", TMP, "--uninstall") == {}, "uninstall removes it")
    r = subprocess.run([sys.executable, APP, "--install"], env=ENV, capture_output=True, timeout=10)
    check(r.returncode == 1, "install without --project is refused")


def test_usage_filter() -> None:
    sys.path.insert(0, SRC)
    import server
    root = os.path.join(TMP, "cfg")
    now = server.datetime.now(server.timezone.utc).isoformat()
    for i, folder in enumerate(("C--Sandbox-Games-AIGameJam", "C--Sandbox-Games-Other")):
        d = os.path.join(root, "projects", folder)
        os.makedirs(d)
        with open(os.path.join(d, "s.jsonl"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"type": "assistant", "timestamp": now, "message": {
                "id": f"m{i}", "model": "claude-opus-5-6", "usage": {"input_tokens": 100, "output_tokens": 1}}}) + "\n")
    os.environ["CLAUDE_CONFIG_DIR"] = root
    usage = server.Usage()
    usage.only = "AIGameJam"
    usage.scan_today()
    check(sum(m["input"] for m in usage.public()["models"]) == 100, "only this project's tokens are counted")


def main() -> int:
    proc = start()
    try:
        test_team()
        proc.terminate()
        proc.wait(timeout=5)
        proc = start()
        check(len(state()["team"]["log"]) == 4 and member("Switch")["done"] == 1, "the team log survives a restart")
    finally:
        proc.terminate()
        proc.wait(timeout=5)
    test_installer()
    test_usage_filter()
    print(f"\n{len(FAILS)} failed" if FAILS else "\nall passed")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
