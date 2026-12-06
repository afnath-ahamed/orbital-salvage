# Orbital Salvage

Orbital Salvage is a Python arcade game in development, built with Pygame. Pilot a recovery craft, collect orbital debris, and clear as many waves as you can.

## Project status

The integrated game is playable from **Play** through **Game Over** and restart. Hit probes with pulses to earn points, and clear the fleet to advance a level and face a faster wave. The scoreboard shows your score, all-time Best, level, and remaining ships. Each round starts with three ships. After the third loss, the title bar shows **Game Over** and Play returns. Starting a new round resets the score, level, ships, and fleet speed while keeping Best.

New records are saved to `~/.orbital-salvage/high_score.json` in your home directory and restored on launch. If a save fails, the game keeps the new Best in memory and reports the error in the terminal. [High-score persistence walkthrough](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#91-exercise-14-5--save-an-all-time-high-score)

The Phase 04 guide covers the file structure, object relationships, and frame-by-frame data flow. It also explains how the finished controller updates the scoreboard and compares the game’s settings with the workbook. [Project integration guide](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#7-phase-04--project-integration) · [Final controller and scoreboard walkthrough](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#75-final-integrated-main-controller) · [Final game settings](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#77-final-game-settings--quick-reference)

## Setup

Use Python 3.12 and run these commands from the repository root.

### Windows PowerShell

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -c "import pygame; print(pygame.version.ver)"
```

### macOS and Linux

```sh
python3 --version
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -c "import pygame; print(pygame.version.ver)"
```

In VS Code, open the Command Palette and run **Python: Select Interpreter**. Choose `.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on macOS and Linux.

## Run the game

After setup, launch the game from the repository root.

**Windows PowerShell**

~~~powershell
.\.venv\Scripts\python.exe .\orbital_salvage.py
~~~

**macOS and Linux**

~~~sh
./.venv/bin/python orbital_salvage.py
~~~

Click **Play** or press **Enter** to start or restart. Hold **Left** or **Right** to move the ship and press **Space** to fire. Up to four pulses can be active at once. Press **Q**, **Esc**, or close the window to quit.

See the opening and active gameplay screens and follow a round from Play to Game Over. [Practical game preview](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#78-practical-game-preview)

Use the 32-check plan to verify a complete round. The troubleshooting guide points to the game code to inspect when a check fails. [Phase 05 acceptance checklist](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#project-acceptance-checklist) · [Common errors and troubleshooting](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#common-errors-and-troubleshooting)

## Run the tests

After setup, run the unit tests from the repository root. They cover game settings, fleet difficulty, round statistics, and high-score storage without opening a window.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

**macOS and Linux**

```sh
./.venv/bin/python -m pytest -q
```

Expected result is **25 passed**. [Phase 05 pytest walkthrough](https://github.com/afnath-ahamed/AI-Engineering/tree/main/01-python-mathematics/01-python/02-game-development/chapters-12-14#automated-testing-with-pytest)

## Game assets

- `assets/images/ship.png` is the player recovery craft.
- `assets/images/alien.png` is the alien probe.

Both original sprites are PNGs with transparent backgrounds.
