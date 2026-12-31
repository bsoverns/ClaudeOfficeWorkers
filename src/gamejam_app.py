r"""GameJamOffice.exe: the Game Jam office, a separate copy of the Claude Office that watches one project
and shows its development team (built by scripts/build_gamejam.bat from app.py's code).

  GameJamOffice.exe                       open the office in its own window (port 8781)
  GameJamOffice.exe --server [port]       run its server only, no window, until stopped
  GameJamOffice.exe --install --project C:\repo [--uninstall]
                                          connect one project (never all projects)
  GameJamOffice.exe --hook                what Claude Code runs for each event (reads stdin)
  GameJamOffice.exe cmd <args>            same as src/office.py, against this office

team.json holds the team: names, titles, models and who reports to whom. Set GAMEJAM_OFFICE_PORT to change
the port. Also runs unbuilt: `py src/gamejam_app.py ...`.
"""
from __future__ import annotations

import os
import sys

PORT = "8781"


def main() -> None:
    args = sys.argv[1:]
    # The hook, office.py and the server all read this variable. Set for this process only.
    os.environ["CLAUDE_OFFICE_PORT"] = os.environ.get("GAMEJAM_OFFICE_PORT") or PORT
    import app
    app._app_name = "Game Jam Office"
    if args[:1] == ["--hook"]:
        app.main()                 # first and fast: Claude Code waits for nothing here
        return
    if args[:1] == ["--install"]:
        if "--project" not in args:
            app._has_console = app.attach_console()
            app.tell("Use --project <folder>. The Game Jam office watches one project only.", error=True)
            sys.exit(1)
        import install_hooks
        install_hooks.GAMEJAM = True
    elif args[:1] == ["--server"] or not args:
        import server
        server.use_team()
    elif args[0] in ("-h", "--help", "/?"):
        app._has_console = app.attach_console()
        app.tell(__doc__ or "")
        return
    elif args[0].startswith(("--cursor", "--grok")):
        app._has_console = app.attach_console()
        app.tell(f"GameJamOffice.exe does not take {args[0]}.", error=True)
        sys.exit(1)
    app.main()


if __name__ == "__main__":
    main()
