from pacman.contracts.snapshots import Screen, SessionSnapshot
from pacman.contracts.snapshots import EngineSnapshot, PlayerSnapshot
from pacman.contracts.snapshots import Position, Direction
from pacman.generation.amazing_adapter import generate
from pacman.generation.maze_converter import to_maze_snapshot
from pacman.services.highscore_service import Highscore
from pacman.contracts.commands import Command


class Application:
    def session_snapshot(self) -> SessionSnapshot:
        return SessionSnapshot(
            screen=Screen.MENU,
            score=0,
            lives=3,
            level=1,
            remaining_time=90.0,
            paused=False,
            victory=False,
            game_over=False,
        )

    def engine_snapshot(self) -> EngineSnapshot:
        mg = generate(width=28, height=25, seed=1)
        maze_snapshot = to_maze_snapshot(mg)
        return EngineSnapshot(
            maze=maze_snapshot,
            player=PlayerSnapshot(grid_pos=Position(x=0, y=0),
                                  direction=Direction.RIGHT),
            ghosts=(),
            pacgums=frozenset(),
            super_pacgums=frozenset()
            )

    def handle_command(self, command: Command) -> None:
        ...

    def update(self, delta_time: float) -> None:
        ...

    def highscores(self) -> tuple[Highscore, ...]:
        return (Highscore(name="Tiphaine", score=2026),
                Highscore(name="Nicolas", score=2025),
                Highscore(name="pommepote", score=2024))
