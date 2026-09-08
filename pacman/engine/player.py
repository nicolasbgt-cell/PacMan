from dataclasses import dataclass


@dataclass
class Player:
    """Represent the player's position in the maze."""

    x: int
    y: int


    def move(self, dx: int, dy: int) -> None:
        """Move the player by the given offset."""
        self.x += dx
        self.y += dy
