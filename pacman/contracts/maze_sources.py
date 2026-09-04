from dataclasses import dataclass


@dataclass
class MazeData:
    """Maze data returned by a generator adapter."""

    maze: list[list[int]]
    width: int
    height: int
    perfect: bool
    seed: int