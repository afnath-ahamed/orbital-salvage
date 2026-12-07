# Orbital Salvage

Orbital Salvage is a 2D arcade game built with Python and Pygame. Pilot a recovery ship, fire pulses at alien probes, and clear increasingly fast waves. Your all-time best score is saved between launches.

![Orbital Salvage gameplay showing the recovery ship firing blue pulses at a probe fleet, with the score, best score, level, and remaining ships along the top.](assets/screenshots/gameplay.png)

<a name="setup"></a>
<a name="run-the-game"></a>

## Quick start

With Python 3.12 installed, run these commands from the repository root.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\orbital_salvage.py
```

### macOS and Linux

```sh
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python orbital_salvage.py
```

## Controls

| Input | Action |
| --- | --- |
| Click **Play** or press **Enter** | Start or restart a round |
| **←** / **→** | Move the ship |
| **Space** | Fire a pulse |
| **Q**, **Esc**, or close the window | Quit |

## How to play

Each round starts with three ships. Hit a probe to earn 50 points, and clear the fleet to advance a level and face a faster wave. Up to four pulses can be active at once. A probe hitting your ship or reaching the bottom costs one ship. After the third loss, the title bar shows **Game Over** and **Play** returns. A new round resets your score, level, ships, and fleet speed while keeping **Best**.

New records are saved to `~/.orbital-salvage/high_score.json` and restored on launch.

## Run the tests

From the repository root, run the unit tests for settings, fleet difficulty, round statistics, and high-score storage.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

**macOS and Linux**

```sh
./.venv/bin/python -m pytest -q
```

Expected result is **25 passed**.

## Project guide

The Chapters 12–14 guide explains how the game was built and covers the architecture, acceptance checks, and troubleshooting. [Read the project guide](https://github.com/afnath-ahamed/AI-Engineering/blob/main/01-python-mathematics/01-python/02-game-development/chapters-12-14/README.md)
