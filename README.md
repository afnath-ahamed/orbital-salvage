# Orbital Salvage

Orbital Salvage is a Python arcade game in development, built with Pygame. Pilot a recovery craft, collect orbital debris, and clear as many waves as you can.

## Project status

Phase 01 is complete. The current build opens a Pygame window, lets you move the recovery craft, and fires blue pulses. Chapter 13 starts with adding the first enemy.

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

## Run Phase 01

After setup, launch the game from the repository root.

**Windows PowerShell**

~~~powershell
.\.venv\Scripts\python.exe .\orbital_salvage.py
~~~

**macOS and Linux**

~~~sh
./.venv/bin/python orbital_salvage.py
~~~

Hold **Left** or **Right** to move the ship and press **Space** to fire. Up to four pulses can be active at once. Press **Q**, **Esc**, or close the window to quit.


## Game assets

- `assets/images/ship.png` is the player recovery craft.
- `assets/images/alien.png` is the alien probe.

Both original sprites are PNGs with transparent backgrounds.
