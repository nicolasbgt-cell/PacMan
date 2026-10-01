from pacman.contracts.snapshots import Direction
from pacman.contracts.maze_sources import WALL_EAST, WALL_WEST
from pacman.engine.maze import can_move


def test_can_move_east_when_both_sides_are_open() -> None:
    maze = [[0, 0]]

    assert can_move(maze, x=0, y=0, direction=Direction.RIGHT)


def test_cannot_move_east_when_current_cell_has_wall() -> None:
    maze = [[WALL_EAST, 0]]

    assert not can_move(maze, x=0, y=0, direction=Direction.RIGHT)


def test_cannot_move_east_when_destination_has_west_wall() -> None:
    maze = [[0, WALL_WEST]]

    assert not can_move(maze, x=0, y=0, direction=Direction.RIGHT)


def test_cannot_move_outside_maze() -> None:
    maze = [[0]]

    assert not can_move(maze, x=0, y=0, direction=Direction.RIGHT)


def test_can_move_in_all_directions() -> None:
    maze = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
    ]

    assert can_move(maze, x=1, y=1, direction=Direction.UP)
    assert can_move(maze, x=1, y=1, direction=Direction.RIGHT)
    assert can_move(maze, x=1, y=1, direction=Direction.DOWN)
    assert can_move(maze, x=1, y=1, direction=Direction.LEFT)


def test_cannot_move_from_outside_maze() -> None:
    maze = [[0, 0]]

    assert not can_move(maze, x=-1, y=0, direction=Direction.RIGHT)
