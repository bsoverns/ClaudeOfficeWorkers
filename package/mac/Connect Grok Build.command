#!/bin/bash
# Connects Grok Build on this Mac, desktop and terminal apps, to the Grok Build office (run once, and again if you move this folder).
cd "$(dirname "$0")"
xattr -dr com.apple.quarantine . 2>/dev/null
./GrokOffice.app/Contents/MacOS/GrokOffice --install
echo; read -n 1 -s -r -p "Done. Press any key to close."
