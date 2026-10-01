from pacman.contracts.snapshots import Direction
from pacman.contracts.maze_sources import (
    WALL_NORTH,
    WALL_EAST,
    WALL_SOUTH,
    WALL_WEST,
)


DIRECTION_OFFSETS = {
    Direction.UP: (0, -1),
    Direction.RIGHT: (1, 0),
    Direction.DOWN: (0, 1),
    Direction.LEFT: (-1, 0),
}


DIRECTION_WALLS = {
    Direction.UP: WALL_NORTH,
    Direction.RIGHT: WALL_EAST,
    Direction.DOWN: WALL_SOUTH,
    Direction.LEFT: WALL_WEST,
}


OPPOSITE_WALL = {
    WALL_NORTH: WALL_SOUTH,
    WALL_EAST: WALL_WEST,
    WALL_SOUTH: WALL_NORTH,
    WALL_WEST: WALL_EAST,
}


def can_move(
    maze: list[list[int]],
    x: int,
    y: int,
    direction: Direction,
) -> bool:
    """Return whether both sides of a passage are open."""
    if (
        not maze
        or y < 0
        or y >= len(maze)
        or x < 0
        or x >= len(maze[y])
    ):
        return False

    wall = DIRECTION_WALLS[direction]

    if maze[y][x] & wall:
        return False

    dx, dy = DIRECTION_OFFSETS[direction]
    destination_x = x + dx
    destination_y = y + dy

    if not 0 <= destination_y < len(maze):
        return False
    if not 0 <= destination_x < len(maze[destination_y]):
        return False

    destination = maze[destination_y][destination_x]

    return not (destination & OPPOSITE_WALL[wall])
