"""Dev tool: visualize the maze produced by amazing_adapter.generate().

This is NOT the game itself, just a debug/reference viewer so both team
members can look at the same maze while building their own part
(graphics for Nicolas, engine/rules for Tiphaine).

Usage:
    python3 maze_viewer.py [--width 21] [--height 21] [--seed 42]

Controls:
    R           regenerate with a new random seed
    UP / DOWN   change cell size (zoom in / out)
    ESC / close window   quit

Reusable part:
    draw_maze(screen, maze, cell_size, offset=(0, 0))
    is the function to import from your own script (game or Tiphaine's
    test harness) to render the same maze and draw your player/ghosts
    on top of it.
"""

from __future__ import annotations

import argparse
import random
import sys
from typing import Optional

import pygame

# --- Adjust these imports to match your actual project layout -------------
# generate()/MazeData: your maze-generation adapter (already written).
# draw_maze()/draw_player()/WALL_*: THIS is the "link" between files —
# these functions are defined once in pacman/presentation/renderer.py,
# and both this dev-tool script AND the real pac-man.py import them from
# there. You never copy/paste the drawing code, you import it.
try:
    from pacman.generation.amazing_adapter import generate
    from pacman.contracts.maze_sources import MazeData
    from pacman.presentation.renderer import (
        draw_maze, draw_player, WALL_NORTH, WALL_EAST, WALL_SOUTH, WALL_WEST,
    )
except ImportError as exc:
    print(
        f"Import failed: {exc}\n"
        "Adjust the imports at the top of maze_viewer.py to match your "
        "project structure, and make sure you run this script from the "
        "repo root (the folder that contains the 'pacman' package).",
        file=sys.stderr,
    )
    sys.exit(1)


BG_COLOR = (0, 0, 0)
TEXT_COLOR = (255, 255, 255)

DEFAULT_CELL_SIZE = 24
MIN_CELL_SIZE = 6
MAX_CELL_SIZE = 60


def generate_maze(width: int, height: int, seed: Optional[int]) -> "MazeData":
    """Call the assigned A-Maze-ing adapter with error handling.

    Args:
        width: maze width.
        height: maze height.
        seed: seed to use, or None for a random one.

    Returns:
        The generated MazeData.
    """
    used_seed = seed if seed is not None else random.randint(0, 999_999)
    try:
        return generate(width, height, used_seed)
    except RuntimeError as exc:
        print(f"Maze generation failed (seed={used_seed}): {exc}", file=sys.stderr)
        sys.exit(1)


# This is Tiphaine's part: it lives here for now as a stand-in so the demo
# is playable, but her real engine code should define this (or something
# equivalent) in her own module — not in the rendering file above.
def can_move(maze: list[list[int]], x: int, y: int, direction_bit: int) -> bool:
    """Return True if there is no wall in the given direction from (x, y)."""
    return not (maze[y][x] & direction_bit)


def main() -> None:
    """Run the interactive maze viewer with a movable test player."""
    parser = argparse.ArgumentParser(description="Pac-Man maze viewer (dev tool)")
    parser.add_argument("--width", type=int, default=21)
    parser.add_argument("--height", type=int, default=21)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    pygame.init()
    pygame.display.set_caption("Maze viewer (dev tool)")
    font = pygame.font.SysFont(None, 22)

    cell_size = DEFAULT_CELL_SIZE
    current_seed: Optional[int] = args.seed
    maze_data = generate_maze(args.width, args.height, current_seed)
    player_x, player_y = maze_data.width // 2, maze_data.height // 2

    hud_height = 30
    screen = pygame.display.set_mode(
        (args.width * cell_size, args.height * cell_size + hud_height)
    )
    clock = pygame.time.Clock()

    # keyboard key -> (dx, dy, wall bit blocking that move)
    move_keys = {
        pygame.K_UP: (0, -1, WALL_NORTH), pygame.K_w: (0, -1, WALL_NORTH),
        pygame.K_DOWN: (0, 1, WALL_SOUTH), pygame.K_s: (0, 1, WALL_SOUTH),
        pygame.K_LEFT: (-1, 0, WALL_WEST), pygame.K_a: (-1, 0, WALL_WEST),
        pygame.K_RIGHT: (1, 0, WALL_EAST), pygame.K_d: (1, 0, WALL_EAST),
    }

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    current_seed = random.randint(0, 999_999)
                    maze_data = generate_maze(args.width, args.height, current_seed)
                    player_x = maze_data.width // 2
                    player_y = maze_data.height // 2
                elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                    cell_size = min(MAX_CELL_SIZE, cell_size + 2)
                elif event.key == pygame.K_MINUS:
                    cell_size = max(MIN_CELL_SIZE, cell_size - 2)
                elif event.key in move_keys:
                    dx, dy, wall_bit = move_keys[event.key]
                    if can_move(maze_data.maze, player_x, player_y, wall_bit):
                        player_x += dx
                        player_y += dy

        screen_width = maze_data.width * cell_size
        screen_height = maze_data.height * cell_size + hud_height
        if screen.get_size() != (screen_width, screen_height):
            screen = pygame.display.set_mode((screen_width, screen_height))

        screen.fill(BG_COLOR)
        draw_maze(screen, maze_data.maze, cell_size, offset=(0, hud_height))
        draw_player(screen, (player_x, player_y), cell_size, offset=(0, hud_height))

        hud_text = (
            f"seed={current_seed}  size={maze_data.width}x{maze_data.height}  "
            f"cell={cell_size}px  [R] new maze  [+/-] zoom  [arrows/WASD] move"
        )
        text_surface = font.render(hud_text, True, TEXT_COLOR)
        screen.blit(text_surface, (4, 4))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
