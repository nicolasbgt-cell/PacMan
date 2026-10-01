from pacman.contracts.snapshots import MazeSnapshot
from pacman.contracts.maze_sources import WALL_NORTH, WALL_SOUTH
from pacman.contracts.maze_sources import WALL_EAST, WALL_WEST
from collections import deque


def check_dimention(data: MazeSnapshot) -> bool:

    """Check that the maze size is valid."""

    if len(data.maze) != data.height:
        return False

    for row in data.maze:
        if len(row) != data.width:
            return False

    return True


def check_value(data: MazeSnapshot) -> bool:

    """Check that every cell holds a valid wall bitmask."""

    for row in data.maze:
        for case in row:
            if case < 0 or case > 15:
                return False

    return True


def check_connect(data: MazeSnapshot) -> bool:

    """Check that all corridor cells are connected."""

    found = False
    for y, row in enumerate(data.maze):
        for x, case in enumerate(row):
            if case != 15:
                start_x, start_y = x, y
                found = True
                break
        if found:
            break

    if not found:
        return False

    start = deque([(start_x, start_y)])
    visited = set([(start_x, start_y)])

    while start:

        poparty = start.popleft()
        cx, cy = poparty

        if data.maze[cy][cx] & WALL_NORTH == 0:
            pos_north = cx, cy - 1
            if pos_north[1] >= 0:
                if pos_north not in visited:
                    visited.add(pos_north)
                    start.append(pos_north)
                if data.maze[pos_north[1]][pos_north[0]] & WALL_SOUTH:
                    return False

        if data.maze[cy][cx] & WALL_EAST == 0:
            pos_east = cx + 1, cy
            if pos_east[0] < data.width:
                if pos_east not in visited:
                    visited.add(pos_east)
                    start.append(pos_east)
                if data.maze[pos_east[1]][pos_east[0]] & WALL_WEST:
                    return False

        if data.maze[cy][cx] & WALL_SOUTH == 0:
            pos_south = cx, cy + 1
            if pos_south[1] < data.height:
                if pos_south not in visited:
                    visited.add(pos_south)
                    start.append(pos_south)
                if data.maze[pos_south[1]][pos_south[0]] & WALL_NORTH:
                    return False

        if data.maze[cy][cx] & WALL_WEST == 0:
            pos_west = cx - 1, cy
            if pos_west[0] >= 0:
                if pos_west not in visited:
                    visited.add(pos_west)
                    start.append(pos_west)
            if data.maze[pos_west[1]][pos_west[0]] & WALL_EAST:
                return False

    count = 0
    for row in data.maze:
        for case in row:
            if case != 15:
                count += 1

    if count != len(visited):
        return False

    return True


def validate_maze(data: MazeSnapshot) -> bool:

    """Run every maze check and reject an invalid maze."""

    if not check_dimention(data):
        return False
    if not check_value(data):
        return False
    if not check_connect(data):
        return False

    return True
