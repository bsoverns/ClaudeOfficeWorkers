# Game Jam Office

The Game Jam office is a separate copy of the Claude Office. It watches one project and shows its development team.
It does not change the Claude Office, the Cursor office, or the Grok Build office.

| Item | Value |
|---|---|
| Program | `GameJamOffice.exe` |
| Port | 8781 (set `GAMEJAM_OFFICE_PORT` to change it) |
| Team file | `src/team.json` |
| Saved state | `%LOCALAPPDATA%\ClaudeOffice\state-8781.json` |

## What it shows

- **Development team**: the organization chart. Each row shows the member, the model, the current task, and the number of completed tasks.
  The chart shows the lean team. A different member appears after that member gets a task.
- **Team log**: the completed tasks, the problems, and the reports from the Project Manager. The office keeps the last 500 entries.
- **Token meter**: the tokens and the cost for the game project only.

The office matches a helper to a team member by name. The Project Manager must start each task description with the
name of the member and a colon. For example: `Neo: review the menu code`. The log shows other helpers as "not on the team".

The office shows a task only after a member starts it. It does not show the quality of the work.

## Build and deploy

1. Close `GameJamOffice.exe`.
2. Run `scripts\build_gamejam.bat deploy`.

The script copies the program to `..\@ActiveInProduction\GameJamOffice`.

## Connect a project

1. Run `GameJamOffice.exe --install --project C:\path\to\project`.
2. Start a new Claude Code session in the project.

The installer writes `.claude/settings.local.json` in the project. Do not commit that file. To disconnect the project,
run the same command with `--uninstall`.

If the Claude Office is connected to all projects, it also shows the game sessions. This is normal.

## Change the team

1. Edit `src/team.json`. Keep the Project Manager first. Each `reports_to` value must be the name of a member.
2. To hide a member until that member gets a task, add `"on_request": true`.
3. Make the same change in `docs/TEAM.md` in the game project.
4. Build and deploy the office again.

## Test

Run `py tests/sim_gamejam.py`. It uses port 8793 and a temporary folder.
