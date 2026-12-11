@echo off
rem Disconnects Grok Build from the Grok Build office.
cd /d "%~dp0"
GrokOffice.exe --install --uninstall
