from dataclasses import dataclass


@dataclass(frozen=True)
class MazeSnapshot:
    height: int
    width: int
    maze: tuple[tuple[int, ...], ...]

@dataclass(frozen=True)
class PlayerSnapshot:
    grid_pos: tuple[int, int]