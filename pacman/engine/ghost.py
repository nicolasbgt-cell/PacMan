from collections import deque
from dataclasses import dataclass, field
import random

from pacman.contracts.snapshots import (
    Direction,
    GhostSnapshot,
    GhostState,
    Position,
)
from pacman.engine.maze import DIRECTION_OFFSETS, can_move


OPPOSITE_DIRECTIONS = {
    Direction.UP: Direction.DOWN,
    Direction.RIGHT: Direction.LEFT,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
}


@dataclass
class Ghost:
    """Represent a ghost and its temporary gameplay state."""

    x: int
    y: int
    color: str
    direction: Direction = Direction.LEFT
    state: GhostState = GhostState.NORMAL
    move_interval: float = 0.25
    rng: random.Random = field(
        default_factory=random.Random,
        repr=False,
        compare=False,
    )
    home: Position = field(init=False)
    frightened_remaining: float = field(default=0.0, init=False)
    eaten_remaining: float = field(default=0.0, init=False)
    _move_elapsed: float = field(default=0.0, init=False)
    _has_moved: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        if self.move_interval <= 0:
            raise ValueError("move_interval must be positive")
        self.home = self.position

    @property
    def position(self) -> Position:
        """Return the ghost's current grid position."""
        return Position(x=self.x, y=self.y)

    def available_directions(
        self,
        maze: list[list[int]],
    ) -> list[Direction]:
        """Return every direction currently open to the ghost."""
        return [
            direction
            for direction in Direction
            if can_move(maze, self.x, self.y, direction)
        ]

    def choose_direction(
        self,
        maze: list[list[int]],
        target: Position,
    ) -> Direction | None:
        """Choose a path-aware chase or flee direction."""
        choices = self.available_directions(maze)
        if not choices:
            return None

        if self._has_moved and len(choices) > 1:
            reverse = OPPOSITE_DIRECTIONS[self.direction]
            choices = [
                direction for direction in choices if direction is not reverse
            ]

        path_distances = self._path_distances(maze, target)
        distances: dict[Direction, int] = {}
        for direction in choices:
            dx, dy = DIRECTION_OFFSETS[direction]
            start = Position(self.x + dx, self.y + dy)
            distance = path_distances.get(start)
            if distance is not None:
                distances[direction] = distance

        if not distances:
            return self.rng.choice(choices)

        if self.state is GhostState.FRIGHTENED:
            best_distance = max(distances.values())
        else:
            best_distance = min(distances.values())
        best_directions = [
            direction
            for direction, distance in distances.items()
            if distance == best_distance
        ]
        return self.rng.choice(best_directions)

    def _path_distances(
        self,
        maze: list[list[int]],
        target: Position,
    ) -> dict[Position, int]:
        """Return shortest maze distances from every reachable cell."""
        queue: deque[Position] = deque([target])
        distances = {target: 0}
        while queue:
            position = queue.popleft()
            for direction in Direction:
                if not can_move(
                    maze,
                    position.x,
                    position.y,
                    direction,
                ):
                    continue
                dx, dy = DIRECTION_OFFSETS[direction]
                neighbor = Position(position.x + dx, position.y + dy)
                if neighbor in distances:
                    continue
                distances[neighbor] = distances[position] + 1
                queue.append(neighbor)
        return distances

    def chase_target(
        self,
        maze: list[list[int]],
        player_position: Position,
        player_direction: Direction,
    ) -> Position:
        """Return a color-specific target cell for this ghost."""
        if self.color == "red":
            return player_position
        if self.color == "pink":
            return self._project_target(
                maze,
                player_position,
                player_direction,
                distance=4,
            )
        if self.color == "blue":
            return self._project_target(
                maze,
                player_position,
                player_direction,
                distance=2,
            )
        if self.color == "orange":
            distance = abs(self.x - player_position.x) + abs(
                self.y - player_position.y
            )
            if distance <= 6 and maze and maze[-1]:
                return Position(0, len(maze) - 1)
        return player_position

    def _project_target(
        self,
        maze: list[list[int]],
        origin: Position,
        direction: Direction,
        distance: int,
    ) -> Position:
        """Project and clamp a target inside the maze."""
        if not maze:
            return origin
        dx, dy = DIRECTION_OFFSETS[direction]
        target_y = min(max(origin.y + dy * distance, 0), len(maze) - 1)
        if not maze[target_y]:
            return origin
        target_x = min(
            max(origin.x + dx * distance, 0),
            len(maze[target_y]) - 1,
        )
        return Position(target_x, target_y)

    def try_move(
        self,
        maze: list[list[int]],
        direction: Direction,
    ) -> bool:
        """Move one cell when the requested passage is open."""
        if not can_move(maze, self.x, self.y, direction):
            return False
        dx, dy = DIRECTION_OFFSETS[direction]
        self.x += dx
        self.y += dy
        self.direction = direction
        self._has_moved = True
        return True

    def set_frightened(self, duration: float) -> None:
        """Make a living ghost edible for a limited duration."""
        if duration <= 0 or self.state is GhostState.EATEN:
            return
        self.state = GhostState.FRIGHTENED
        self.frightened_remaining = duration

    def mark_eaten(self, respawn_delay: float = 5.0) -> None:
        """Mark the ghost as eaten until its respawn delay expires."""
        self.state = GhostState.EATEN
        self.frightened_remaining = 0.0
        self.eaten_remaining = max(0.0, respawn_delay)

    def respawn(self) -> None:
        """Return the ghost to its home cell in its normal state."""
        self.x = self.home.x
        self.y = self.home.y
        self.direction = Direction.LEFT
        self.state = GhostState.NORMAL
        self.frightened_remaining = 0.0
        self.eaten_remaining = 0.0
        self._move_elapsed = 0.0
        self._has_moved = False

    def update_state(self, delta_time: float) -> None:
        """Advance frightened and eaten timers."""
        if delta_time < 0:
            raise ValueError("delta_time cannot be negative")
        if self.state is GhostState.FRIGHTENED:
            self.frightened_remaining -= delta_time
            if self.frightened_remaining <= 0:
                self.state = GhostState.NORMAL
                self.frightened_remaining = 0.0
        elif self.state is GhostState.EATEN:
            self.eaten_remaining -= delta_time
            if self.eaten_remaining <= 0:
                self.respawn()

    def update(
        self,
        delta_time: float,
        maze: list[list[int]],
        player_position: Position,
        player_direction: Direction = Direction.RIGHT,
    ) -> None:
        """Advance the ghost's state and autonomous movement."""
        was_eaten = self.state is GhostState.EATEN
        self.update_state(delta_time)
        if was_eaten or self.state is GhostState.EATEN:
            return

        self._move_elapsed += delta_time
        while self._move_elapsed >= self.move_interval:
            self._move_elapsed -= self.move_interval
            target = self.chase_target(
                maze,
                player_position,
                player_direction,
            )
            direction = self.choose_direction(maze, target)
            if direction is None:
                break
            self.try_move(maze, direction)

    def snapshot(self) -> GhostSnapshot:
        """Return an immutable representation for the presentation layer."""
        return GhostSnapshot(
            grid_pos=self.position,
            direction=self.direction,
            color=self.color,
            state=self.state,
        )
