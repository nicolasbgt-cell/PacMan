from pacman.engine.maze import (
	WALL_EAST,
	WALL_NORTH,
	WALL_SOUTH,
	WALL_WEST,
	can_move,
)


def test_can_move_east_when_both_sides_are_open() -> None:
	maze = [[0, 0]]

	assert can_move(maze, x=0, y=0, direction=WALL_EAST)


def test_cannot_move_east_when_current_cell_has_wall() -> None:
	maze = [[WALL_EAST, 0]]

	assert not can_move(maze, x=0, y=0, direction=	WALL_EAST)


def test_cannot_move_east_when_destination_has_west_wall() -> None:
	maze = [[0, WALL_WEST]]

	assert not can_move(maze, x=0, y=0, direction=WALL_EAST)


def test_cannot_move_outside_maze() -> None:
	maze = [[0]]

	assert not can_move(maze, x=0, y=0, direction=WALL_EAST)


def test_can_move_in_all_directions() -> None:
	maze = [
		[0, 0, 0],
		[0, 0, 0],
		[0, 0, 0],
	]


	assert can_move(maze, x=1, y=1, direction=WALL_NORTH)
	assert can_move(maze, x=1, y=1, direction=WALL_EAST)
	assert can_move(maze, x=1, y=1, direction=WALL_SOUTH)
	assert can_move(maze, x=1, y=1, direction=WALL_WEST)


def test_cannot_move_from_outside_maze() -> None:
	maze = [[0, 0]]

	assert not can_move(maze, x=-1, y=0, direction=WALL_EAST)