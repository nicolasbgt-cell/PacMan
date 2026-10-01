*This activity has been created as part of the 42 curriculum by tiplalon and nbigot.*

# PACMAN

## Description

PACMAN is a maze-based game written in Python with Pygame. The maze is
generated dynamically and the player must collect every pacgum while
avoiding the ghosts before the level timer expires.

The game contains ten configurable levels, player movement, ghost
behaviour, collisions, scoring, lives, super-pacgums, highscores and
optional cheat commands.

## Play the game

The packaged game is available on itch.io:

- [PACMAN 42](https://nicolasbgt.itch.io/pacman-42?secret=MGLZhanZjjalxuTeehx2uCzE9as)

## Team responsibilities

- `tiplalon`: game engine, player and ghost behaviour, collisions,
  gameplay rules, sessions, configuration, services and automated tests.
- `nbigot`: maze generation integration, validation, graphical
  presentation, themes and Pygame rendering.

## General Software Architecture

The project separates its responsibilities into several layers:

- `pacman/contracts`: shared commands, events and immutable snapshots.
- `pacman/generation`: maze generation, conversion and validation.
- `pacman/engine`: gameplay state and rules, independent of Pygame.
- `pacman/application`: coordination of screens, levels and services.
- `pacman/services`: highscores and cheat commands.
- `pacman/presentation`: Pygame input handling and rendering
  (`control.py`: main loop and input routing, `screens.py`: one draw
  function per screen, `renderer.py`: assets and game elements,
  `theme.py`: red and blue themes).

The presentation sends commands to the application and reads snapshots.
It does not modify the internal state of the engine directly, except for
the cheat keys, which call the cheat service on the current session.

## Installation

The project requires Python 3.10 or later.

Clone the repository and enter its directory:

```bash
git clone https://github.com/42learners/Common-core---Pacman-610ebd62-150b-4055-bcc2-1ebd35cd92a2.git
cd Common-core---Pacman-610ebd62-150b-4055-bcc2-1ebd35cd92a2
```

Create a virtual environment:

```bash
python3 -m venv pac_venv
```

Activate it:

```bash
source pac_venv/bin/activate
```

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

These steps can also be performed automatically with:

```bash
make install
```

The main dependencies are:

- `pygame` for the graphical presentation;
- `pytest` for automated tests;
- `flake8` for style checking;
- `mypy` for static type checking.

To leave the virtual environment:

```bash
deactivate
```

## Instructions

The final game is intended to be launched with:

```bash
make run
```

This command executes:

```bash
pac_venv/bin/python3 pac-man.py config.json
```

The game window opens on the splash screen (press Space), then the main
menu. The path of the configuration file is passed as an argument, so
another file can be used with `python3 pac-man.py <config_file>`.

## Controls

| Key | Action |
|---|---|
| W A S D / arrow keys | Move (in game), navigate (in menus) |
| Enter | Confirm |
| Space | Start from the splash screen, pause / resume in game |
| Esc | Back to the menu |
| T | Switch theme (red / blue), not while typing a name |
| Q | Quit (during a game) |

### Cheat keys (during a game)

| Key | Effect |
|---|---|
| F1 | Toggle invincibility |
| F2 | Freeze / unfreeze ghosts |
| F3 | Extra life  |
| F4 | Skip level|

## Screens

Splash, main menu, highscores, instructions, game, pause, game over,
victory and player-name entry. The screen shown is always the one held
by the game session.

## Configuration

The game settings are stored in `config.json`. Full lines beginning with
`#` or `//` can be used as comments.

The available settings are:

- `highscore_filename`: path of the highscore file
- `lives`: initial number of lives
- `points_per_pacgum`: points awarded for a pacgum
- `points_per_super_pacgum`: points awarded for a super-pacgum
- `points_per_ghost`: points awarded for eating a frightened ghost
- `level_max_time`: maximum level duration in seconds
- `frightened_duration`: frightened ghost duration in seconds
- `levels`: dimensions and generation seed of each maze

The configuration loader supplies safe default values when a setting is
missing or invalid. At least ten levels are always created. The first
level uses a fixed seed, while later levels receive a random seed when
they are started.

## Highscores

Highscores are stored in the JSON file selected by
`highscore_filename`. Entries are sorted from the highest score to the
lowest, and only the ten best entries are retained.

Invalid, missing or unreadable files do not stop the game: the service
starts with an empty highscore list. Player names are trimmed, limited
to ten characters and may contain only letters, digits or spaces.

The highscore logic is implemented in
`pacman/services/highscore_service.py` and is exposed to the
presentation through `pacman/application/application.py`.

## Maze Generation

Mazes are generated through the A-Maze-ing adapter located in
`pacman/generation/amazing_adapter.py`. The adapter isolates the
external generator from the rest of the application and returns a
`MazeData` object.

Each maze cell is represented by an integer bitmask:

- `1`: north wall;
- `2`: east wall;
- `4`: south wall;
- `8`: west wall.

Several walls can be combined in the same value. For example, a value
of `3` represents north and east walls.

Before allowing movement, `pacman/engine/maze.py` verifies:

1. that the current position is inside the maze
2. that the current cell has no wall in the requested direction
3. that the destination is inside the maze
4. that the destination has no opposite wall

## Implementation

The application is assembled by
`pacman/application/bootstrap.py`, which connects the configuration,
maze generator, game engine, session and persistent services.

The main execution flow is:

```text
Pygame input
    -> Command
    -> Application
    -> GameSession
    -> GameEngine
```

The engine returns gameplay events to the session:

```text
GameEngine
    -> GameEvent
    -> GameSession
```

The presentation obtains immutable snapshots for display:

```text
GameEngine and GameSession
    -> Snapshots
    -> Pygame rendering
```

This separation keeps graphical code outside the gameplay rules. The
engine can therefore be tested without opening a Pygame window.

`GameEngine` coordinates player movement, ghost updates, collisions and
consumptions. `GameSession` manages score, lives, timers, level changes,
pause, victory and game-over states. `Application` routes user commands
according to the current screen.

## Tests

Run all automated tests with:

```bash
python3 -m pytest -q
```

Check code style and static typing with:

```bash
make lint
```

## Resources

The following resources were used during development:

- [Python documentation](https://docs.python.org/3/) for dataclasses,
  enums, JSON handling, paths and type annotations;
- [Pygame documentation](https://www.pygame.org/docs/) for input,
  windows, surfaces and rendering;
- [pytest documentation](https://docs.pytest.org/) for automated tests;
- [mypy documentation](https://mypy.readthedocs.io/) for static typing;
- [Flake8 documentation](https://flake8.pycqa.org/) for style checking;
- the A-Maze-ing package supplied for dynamic maze generation.
- [PyInstaller documentation](https://pyinstaller.org/en/stable/) for
  packaging the game and locating bundled resources at run time;
- Packaging and resource paths. While reviewing another group's Pacman
  project, I saw that they locate their resources with a helper based on
  `sys._MEIPASS` (the folder PyInstaller uses for a packaged game). This is
  the technique described in the PyInstaller documentation. I did not copy
  their code: `pacman/paths.py` was generated by me. The idea comes from that group (jkonop, milda-si) and from PyInstaller.

## Project Management

Development was divided into feature branches and reviewed through
GitHub pull requests. Tasks were separated between the game engine,
application services, maze generation and graphical presentation.

Detailed project-management information is available in
[the project-management document](docs/project-management/README.md).


### Use of AI

An AI assistant (Claude) was used by `nbigot` for the presentation part:

- to understand and debug errors (pygame, Git merge conflicts, mypy and
  flake8 messages);
- to review the structure of the code (single source of screen state,
  splitting rendering into `screens.py`);
- to get guidance on small pieces of code (name entry, pause overlay,
  cheat keys, `run()` entry point), which were then written, tested and
  adapted by the author.

Every suggestion was tested in the game and reviewed before being kept.

An AI assistant (OpenAI Codex) was used by `tiplalon` as a learning,
debugging and review tool:

- to explain Python concepts, architecture choices and error messages;
- to diagnose failing pytest, Flake8 and mypy checks;
- to discuss the separation between the engine, application, services,
  contracts and presentation layers;
- to suggest test cases and edge cases for movement, collisions,
  configuration and highscores;
- to review Git changes, pull requests and project documentation;
- to create early visual concepts for the blue menu theme.

All retained suggestions were read, understood, adapted when necessary
and verified with automated or manual tests. Architectural decisions and
final implementation choices remained the responsibility of the project
authors, and AI assistance did not replace peer review.
