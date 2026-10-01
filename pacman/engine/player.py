from dataclasses import dataclass, field

from pacman.contracts.snapshots import Direction, PlayerSnapshot, Position
from pacman.engine.maze import DIRECTION_OFFSETS, can_move


@dataclass
class Player:
    """Represent the player's position in the maze."""

    x: int
    y: int
    direction: Direction = Direction.RIGHT
    move_interval: float = 0.2
    requested_direction: Direction | None = field(default=None, init=False)
    _movement_direction: Direction | None = field(default=None, init=False)
    _move_elapsed: float = field(default=0.0, init=False)

    def __post_init__(self) -> None:
        if self.move_interval <= 0:
            raise ValueError("move_interval must be positive")

    @property
    def position(self) -> Position:
        """Return the player's current grid position."""
        return Position(x=self.x, y=self.y)

    def move(self, dx: int, dy: int) -> None:
        """Move the player by the given offset."""
        self.x += dx
        self.y += dy

    def try_move(self, maze: list[list[int]], direction: Direction) -> bool:
        """Move in a direction when the maze passage is open."""
        if not can_move(maze, self.x, self.y, direction):
            return False

        dx, dy = DIRECTION_OFFSETS[direction]
        self.move(dx, dy)
        self.direction = direction
        return True

    def request_direction(self, direction: Direction) -> None:
        """Remember the direction requested by the presentation layer."""
        self.requested_direction = direction

    def update(self, delta_time: float, maze: list[list[int]]) -> bool:
        """Move at a fixed interval while remembering buffered turns."""
        if delta_time < 0:
            raise ValueError("delta_time cannot be negative")
        if (
            self.requested_direction is None
            and self._movement_direction is None
        ):
            self._move_elapsed = 0.0
            return False

        self._move_elapsed += delta_time
        if self._move_elapsed < self.move_interval:
            return False
        self._move_elapsed -= self.move_interval

        if (
            self.requested_direction is not None
            and can_move(
                maze,
                self.x,
                self.y,
                self.requested_direction,
            )
        ):
            self._movement_direction = self.requested_direction

        if self._movement_direction is None:
            return False
        return self.try_move(maze, self._movement_direction)

    def respawn(self, position: Position) -> None:
        """Place the player at a spawn position."""
        self.x = position.x
        self.y = position.y
        self.direction = Direction.RIGHT
        self.requested_direction = None
        self._movement_direction = None
        self._move_elapsed = 0.0

    def snapshot(self) -> PlayerSnapshot:
        """Return an immutable representation for the presentation layer."""
        return PlayerSnapshot(
            grid_pos=self.position,
            direction=self.direction,
        )
