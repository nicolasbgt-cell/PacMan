from dataclasses import dataclass

from pacman.engine.maze import DIRECTION_OFFSETS, can_move


@dataclass
class Player:
    """Represent the player's position in the maze."""

    x: int
    y: int

    def move(self, dx: int, dy: int) -> None:
        """Move the player by the given offset."""
        self.x += dx
        self.y += dy

    def try_move(self, maze: list[list[int]], direction: int) -> bool:
        """Move in a direction when the maze passage is open."""
        if not can_move(maze, self.x, self.y, direction):
            return False

        dx, dy = DIRECTION_OFFSETS[direction]
        self.move(dx, dy)
        return True
