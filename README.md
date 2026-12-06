# Orbital Salvage

Orbital Salvage is a Python arcade game in development, built with Pygame. Pilot a recovery craft, collect orbital debris, and clear as many waves as you can.

## Project status

Phase 03 is in progress. The current build has a Play screen, a moving alien fleet, pulse collisions, and three ships per round. After the third loss, the title bar shows **Game Over** and Play returns so you can start a new round.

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


## Game assets

- `assets/images/ship.png` is the player recovery craft.
- `assets/images/alien.png` is the alien probe.

Both original sprites are PNGs with transparent backgrounds.
