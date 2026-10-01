from pacman.contracts.maze_sources import MazeData
from pacman.contracts.snapshots import MazeSnapshot


def to_maze_snapshot(maze_data: MazeData) -> MazeSnapshot:

    """Convert generated maze data into a maze snapshot."""

    converted_maze = []
    row_maze = maze_data.maze

    for i in row_maze:
        converted_maze.append(tuple(i))

    return MazeSnapshot(
        height=maze_data.height,
        width=maze_data.width,
        maze=tuple(converted_maze),
    )
