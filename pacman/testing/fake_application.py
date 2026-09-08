from pacman.contracts.snapshots import Screen, SessionSnapshot
from pacman.contracts.snapshots import EngineSnapshot, PlayerSnapshot
from pacman.contracts.snapshots import Position, Direction, MazeSnapshot
from pacman.contracts.commands import Command


class FakeApplication:
    def session_snapshot(self) -> SessionSnapshot:
        return SessionSnapshot(
            screen = Screen.MENU,
            score = 0,
            lives = 3,
            level = 1,
            remaining_time = 90.0,
            paused = False,
            victory = False,
            game_over = False,
        )

    def engine_snapshot(self) -> EngineSnapshot:
        return EngineSnapshot(
            maze = MazeSnapshot(height=1, width=1, maze=((0,),)),
            player = PlayerSnapshot(grid_pos=Position(x=0, y=0),
                                    direction=Direction.RIGHT),
            ghosts = (),
            pacgums = frozenset(),
            super_pacgums = frozenset()
            )

    def handle_command(self, command: Command) -> None:
        ...

    def update(self, delta_time: float) -> None:
        ...