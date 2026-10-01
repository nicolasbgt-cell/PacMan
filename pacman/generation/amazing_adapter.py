from pacman.contracts.maze_sources import MazeData
from mazegenerator import MazeGenerator


def generate(width: int, height: int, seed: int) -> MazeData:

    """Generate a Pac-Man maze via A-Maze-ing."""

    try:
        generator = MazeGenerator(
                size=(width, height),
                entry_cell=(1, 1),
                exit_cell=(1, 1),
                perfect=False,
                seed=seed,)
    except ValueError as error:
        raise RuntimeError(f"Maze generation failed: {error}") from error

    return MazeData(
            maze=generator.maze,
            width=width,
            height=height,
            perfect=False,
            seed=seed,
            )
