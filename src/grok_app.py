r"""GrokOffice.exe: the Grok Build office as its own program (built by scripts/build.bat from app.py's code).

  GrokOffice.exe                       open the Grok Build office in its own window (port 8780)
  GrokOffice.exe --server [port]       run its server only, no window, until stopped
  GrokOffice.exe --install [--project C:\repo] [--uninstall]
                                       connect Grok Build, desktop and terminal apps (same as src/install_grok_hooks.py)
  GrokOffice.exe --hook desktop|tui    what Grok Build runs for each event (reads stdin)
  GrokOffice.exe cmd <args>            same as src/office.py, against this office

This office has no cost screen. Also runs unbuilt: `py src/grok_app.py ...`. On a Mac, GrokOffice.app does the same.
"""
from __future__ import annotations

import app

if __name__ == "__main__":
    app.main(grok=True)
