from pacman.contracts.snapshots import MazeSnapshot
from pacman.contracts.maze_sources import WALL_NORTH, WALL_SOUTH
from pacman.contracts.maze_sources import WALL_EAST, WALL_WEST
from collections import deque



def check_dimention(data: MazeSnapshot) -> bool:

    if len(data.maze) != data.height:
        return False

    for row in data.maze:
        if len(row) != data.width:
            return False

    return True

def check_value(data: MazeSnapshot) -> bool:

    for row in data.maze:
        for case in row:
            if case < 0 or case > 15:
                return False

    return True

def check_connect(data: MazeSnapshot) -> bool:

    found = False
    for y, row in enumerate(data.maze):
        if found != False:
            continue
        for x, case in enumerate(row):
            if case != 15:
                start_x, start_y = x, y
                found = True
                break

    start = deque([(start_x, start_y)])
    visited = set([(start_x, start_y)])

    while start:

        poparty = start.popleft()
        cx, cy = poparty

        if data.maze[cy][cx] & WALL_NORTH == 0:
            pos_north = cx, cy -1
        if data.maze[cy][cx] & WALL_EAST == 0:
            pos_east = cx + 1, cy_
        if data.maze[cy][cx] & WALL_SOUTH == 0:
            pos_south = cx, cy + 1
        if data.maze[cy][cx] & WALL_WEST == 0:
            pos_west = cx - 1, cy