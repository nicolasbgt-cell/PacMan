"""Nicolas's part: everything that draws the maze and entities on screen.

This is the ONLY file where sprites/images should be loaded and blit()'d.
Tiphaine's engine/rules code never imports anything from here — it only
works with grid coordinates and the maze bitmask.
"""

from __future__ import annotations

import pygame

# Bitmask convention (shared contract with the engine side): a set bit
# means a wall is CLOSED in that direction. 1=North, 2=East, 4=South, 8=West.
# Value 15 marks an isolated "42" logo cell (walled on all sides).
WALL_NORTH = 1
WALL_EAST = 2
WALL_SOUTH = 4
WALL_WEST = 8

# --- Placeholder colors: replace this section once you have real sprites --
CORRIDOR_COLOR = (25, 25, 35)
WALL_COLOR = (230, 230, 230)
CELL_42_COLOR = (90, 40, 40)
PLAYER_COLOR = (240, 200, 40)
WALL_THICKNESS_RATIO = 0.12


def draw_maze(
    screen: "pygame.Surface",
    maze: list[list[int]],
    cell_size: int,
    offset: tuple[int, int] = (0, 0),
) -> None:
    """Draw a maze grid onto a pygame surface.

    Args:
        screen: target pygame surface to draw on.
        maze: 2D grid of bitmasks (rows of maze[y][x]).
        cell_size: size in pixels of one maze cell.
        offset: (x, y) pixel offset where the maze top-left starts.
    """
    ox, oy = offset
    thickness = max(1, int(cell_size * WALL_THICKNESS_RATIO))

    for y, row in enumerate(maze):
        for x, value in enumerate(row):
            cell_x = ox + x * cell_size
            cell_y = oy + y * cell_size
            fill_color = CELL_42_COLOR if value == 15 else CORRIDOR_COLOR
            pygame.draw.rect(
                screen, fill_color, pygame.Rect(cell_x, cell_y, cell_size, cell_size)
            )

            # TODO(Nicolas): replace these 4 pygame.draw.line calls with
            # screen.blit(your_tile_image, (cell_x, cell_y)) once you have
            # sprites. `value` (0-15) is already the tile index you need.
            if value & WALL_NORTH:
                pygame.draw.line(
                    screen, WALL_COLOR,
                    (cell_x, cell_y), (cell_x + cell_size, cell_y), thickness,
                )
            if value & WALL_SOUTH:
                pygame.draw.line(
                    screen, WALL_COLOR,
                    (cell_x, cell_y + cell_size),
                    (cell_x + cell_size, cell_y + cell_size), thickness,
                )
            if value & WALL_WEST:
                pygame.draw.line(
                    screen, WALL_COLOR,
                    (cell_x, cell_y), (cell_x, cell_y + cell_size), thickness,
                )
            if value & WALL_EAST:
                pygame.draw.line(
                    screen, WALL_COLOR,
                    (cell_x + cell_size, cell_y),
                    (cell_x + cell_size, cell_y + cell_size), thickness,
                )


def draw_player(
    screen: "pygame.Surface",
    grid_pos: tuple[int, int],
    cell_size: int,
    offset: tuple[int, int] = (0, 0),
) -> None:
    """Draw the player at a grid position (placeholder circle for now).

    Args:
        screen: target pygame surface.
        grid_pos: (x, y) cell coordinates of the player.
        cell_size: size in pixels of one maze cell.
        offset: (x, y) pixel offset where the maze top-left starts.
    """
    # TODO(Nicolas): replace this circle with screen.blit(your_sprite, ...)
    ox, oy = offset
    x, y = grid_pos
    center = (ox + x * cell_size + cell_size // 2, oy + y * cell_size + cell_size // 2)
    pygame.draw.circle(screen, PLAYER_COLOR, center, max(2, cell_size // 3))
