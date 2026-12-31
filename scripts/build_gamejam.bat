@echo off
rem Builds dist\GameJamOffice\GameJamOffice.exe.
rem "build_gamejam.bat deploy" also copies it to ..\@ActiveInProduction\GameJamOffice.
rem It never touches the ClaudeOffice, CursorOffice or GrokOffice folders.
cd /d "%~dp0.."
py -m PyInstaller --version >nul 2>&1 || py -m pip install pyinstaller || goto :fail
py tools\make_icon.py || goto :fail
py -m PyInstaller --noconfirm --clean --windowed --onedir --name GameJamOffice --icon office.ico --add-data "src\index.html;." --add-data "src\team.json;." src\gamejam_app.py || goto :fail
copy /y "LICENSE" "dist\GameJamOffice\" >nul
copy /y "docs\GAME_JAM_OFFICE.md" "dist\GameJamOffice\" >nul
echo Built dist\GameJamOffice\GameJamOffice.exe
if /i not "%~1"=="deploy" exit /b 0
if not exist "..\@ActiveInProduction\" goto :fail
robocopy "dist\GameJamOffice" "..\@ActiveInProduction\GameJamOffice" /E /R:2 /W:2 /NFL /NDL /NJH
if errorlevel 8 goto :locked
echo Deployed to ..\@ActiveInProduction\GameJamOffice
exit /b 0
:locked
echo Copy failed. Close GameJamOffice.exe and run this again.
exit /b 1
:fail
echo Build failed.
exit /b 1
