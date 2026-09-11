from dataclasses import dataclass


WALL_NORTH = 1
WALL_EAST = 2
WALL_SOUTH = 4
WALL_WEST = 8


@dataclass
class MazeData:
    """Maze data returned by a generator adapter."""

    maze: list[list[int]]
    width: int
    height: int
    perfect: bool
    seed: int
