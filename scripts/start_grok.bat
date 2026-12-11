@echo off
rem Opens the Grok Build office: starts its own server process (port 8780) and the page.
cd /d "%~dp0..\src"
start "" http://127.0.0.1:8780/
py server.py --grok %*
