#!/bin/bash
# Removes the office hooks from Grok Build.
cd "$(dirname "$0")"
./GrokOffice.app/Contents/MacOS/GrokOffice --install --uninstall
echo; read -n 1 -s -r -p "Press any key to close."
