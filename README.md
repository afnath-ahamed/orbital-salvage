<h1 align="center">Orbital Salvage</h1>

<p align="center"><strong>2D Space Arcade Game · Python &amp; Pygame</strong></p>

<p align="center">
  <a href="assets/screenshots/gameplay.png"><img src="assets/screenshots/orbital-salvage-cover.png" alt="Orbital Salvage cover art showing the recovery ship firing at a fleet of probes in orbit." width="880"></a>
</p>

<p align="center">Pilot a recovery ship, clear increasingly fast probe waves, and beat your all-time best.</p>

<p align="center">
  <a href="https://github.com/afnath-ahamed/orbital-salvage/releases/latest"><img alt="Latest GitHub release" src="https://img.shields.io/github/v/release/afnath-ahamed/orbital-salvage?label=Release"></a>
  <a href="https://github.com/afnath-ahamed/AI-Engineering/blob/main/01-python-mathematics/01-python/02-game-development/chapters-12-14/README.md"><img alt="Chapters 12–14 project guide" src="https://img.shields.io/badge/Project%20guide-4B61A5"></a>
  <a href="https://github.com/afnath-ahamed/orbital-salvage/actions/workflows/tests.yml"><img alt="GitHub Actions test status" src="https://github.com/afnath-ahamed/orbital-salvage/actions/workflows/tests.yml/badge.svg?branch=main"></a>
</p>

<p align="center">
  <a href="https://docs.python.org/3.12/"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&amp;logoColor=white" height="16"></a>
  <a href="https://pypi.org/project/pygame/2.6.1/"><img alt="Pygame 2.6.1" src="https://img.shields.io/badge/Pygame-2.6.1-1E6B50" height="16"></a>
</p>

<a name="setup"></a>
<a name="run-the-game"></a>

## Quick start

Install **Python 3.12**, then choose how to get the source.

- **Download a ZIP.** Choose **Source code (zip)** from the latest release, extract it, and open a terminal in the extracted project folder. [Latest release](https://github.com/afnath-ahamed/orbital-salvage/releases/latest)
- **Clone with Git.** Run the commands below.

```sh
git clone https://github.com/afnath-ahamed/orbital-salvage.git
cd orbital-salvage
```

From the project folder, run the commands for your platform.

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
| **Left Arrow** / **Right Arrow** | Move the ship |
| **Space** | Fire a pulse |
| **Q**, **Esc**, or close the window | Quit |

## How to play

- **Clear the fleet.** Each probe earns 50 points. Clearing a wave raises the level and increases fleet speed by 10%, up to 3 pixels per update. You can have four pulses on screen at once.
- **Protect your three ships.** A collision with a probe or a probe reaching the bottom costs one ship. On the third loss, the game ends the round and brings back Play.
- **Chase your Best.** New rounds reset score, level, ships, and fleet speed. An all-time record saves to `~/.orbital-salvage/high_score.json` and loads when the game opens.

## Technical overview

| Source | Responsibility |
| --- | --- |
| [orbital_salvage.py](orbital_salvage.py) | Runs the event loop, coordinates collisions, and handles round transitions. |
| [ship.py](ship.py), [pulse.py](pulse.py), [alien.py](alien.py) | Model and draw the player ship, pulses, and probes. |
| [settings.py](settings.py), [game_stats.py](game_stats.py) | Define game settings, track round statistics, and compare scores. |
| [button.py](button.py), [scoreboard.py](scoreboard.py) | Render Play, Score, Best, Level, and the remaining-ship icons. |
| [storage.py](storage.py) | Validates saved records and replaces the JSON file after a successful write. |

For the staged implementation, architecture diagrams, and acceptance checklist, see the [Chapters 12–14 project guide](https://github.com/afnath-ahamed/AI-Engineering/blob/main/01-python-mathematics/01-python/02-game-development/chapters-12-14/README.md).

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

The [test suite](tests/) covers settings, round statistics, and high-score persistence. [GitHub Actions](https://github.com/afnath-ahamed/orbital-salvage/actions/workflows/tests.yml) runs it on Windows and Linux.

## License

The source code and documentation are licensed under the [MIT License](LICENSE). The artwork and screenshots are excluded from that license.
