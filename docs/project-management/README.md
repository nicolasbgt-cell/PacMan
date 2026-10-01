# Project Management

## Team

- `tiplalon`: game engine, gameplay rules, application layer,
  configuration, services and automated tests.
- `nbigot`: maze-generation integration, graphical presentation,
  rendering and visual themes.

Both contributors review integration points and pull requests.

## Workflow

Development follows this workflow:

1. update the local references from `origin/main`
2. create a dedicated feature branch
3. implement one focused change
4. run the relevant tests and quality checks
5. commit and push the branch
6. open a pull request against `main`
7. request a review from the other contributor
8. merge only after review and verification

Temporary files and unrelated changes are excluded from commits.

## Main milestones

| Milestone | Main content | Pull requests |
|---|---|---|
| Foundation | Contracts, maze data and generation adapter | #1–#5 |
| Maze movement | Wall validation and shared wall constants | #7, #9 |
| Player movement | Player state and collision-safe movement | #8, #13 |
| Presentation foundation | Snapshots, commands, renderer and themes | #11, #15 |
| Game coordination | Command handling in `GameEngine` | #14 |
| Level content | Pacgums, super-pacgums and spawn positions | #17 |
| Shared directions | `Direction` enum used by movement code | #18 |
| Game events | Events exchanged between engine and session | #20 |
| Complete engine | Ghosts, collisions, rules and engine updates | #21 |
| Game session | Score, lives, timer and level progression | #22 |
| Application services | Configuration, bootstrap, cheats and highscores | #23 |
| Validation and documentation | Player-name validation and seed documentation | #24, #25 |

## Architectural decisions

- Maze walls use bitmasks shared through `pacman/contracts`.
- Movement uses the shared `Direction` enum.
- The engine does not import Pygame.
- Commands enter the application from the presentation.
- Events report gameplay results to the session.
- Immutable snapshots expose state to the presentation.
- Configuration and persistent highscores are isolated in services.
- Features are covered by focused automated tests.

## Current integration work

The remaining integration work includes:

- connecting the real `Application` to the Pygame presentation
- replacing the remaining `FakeApplication` usage
- connecting keyboard commands to player movement
- rendering live engine and session snapshots
- validating the public `pac-man.py` entry point
- running the complete test, Flake8 and mypy suites
- performing final end-to-end gameplay tests

## Final validation checklist

- [ ] The game starts with `make run`.
- [ ] The configuration file is loaded.
- [ ] The player moves without crossing walls.
- [ ] Pacgums and super-pacgums update the score.
- [ ] Ghost collisions update lives and states.
- [ ] Pause, victory and game-over screens work.
- [ ] Ten levels can be completed.
- [ ] Highscores are validated and saved.
- [ ] All automated tests pass.
- [ ] Flake8 and mypy pass.
