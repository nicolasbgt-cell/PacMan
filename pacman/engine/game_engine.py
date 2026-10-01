from dataclasses import dataclass, field

from pacman.contracts.commands import Command
from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import (
    Direction,
    EngineSnapshot,
    MazeSnapshot,
)
from pacman.engine.ghost import Ghost
from pacman.engine.level import Level
from pacman.engine.player import Player
from pacman.engine.rules import (
    resolve_consumption,
    resolve_ghost_collisions,
)


GHOST_COLORS = ("red", "pink", "blue", "orange")


@dataclass
class GameEngine:
    player: Player
    maze: list[list[int]]
    ghosts: list[Ghost] = field(default_factory=list)
    frightened_duration: float = 6.0
    ghosts_frozen: bool = False
    level: Level = field(init=False)

    def __post_init__(self) -> None:
        self.level = Level(self.maze)
        if not self.ghosts:
            self.ghosts = self._create_ghosts()

    def _create_ghosts(self) -> list[Ghost]:
        return [
            Ghost(x=position.x, y=position.y, color=color)
            for position, color in zip(
                self.level.ghost_starts,
                GHOST_COLORS,
            )
        ]

    @classmethod
    def from_maze(cls, maze: list[list[int]]) -> "GameEngine":
        """Create a complete engine with entities at their spawn points."""
        level = Level(maze)
        return cls(
            player=Player(
                x=level.player_start.x,
                y=level.player_start.y,
            ),
            maze=maze,
        )

    def handle_command(self, command: Command) -> None:
        if command is Command.MOVE_RIGHT:
            self.player.request_direction(Direction.RIGHT)
        elif command is Command.MOVE_LEFT:
            self.player.request_direction(Direction.LEFT)
        elif command is Command.MOVE_UP:
            self.player.request_direction(Direction.UP)
        elif command is Command.MOVE_DOWN:
            self.player.request_direction(Direction.DOWN)

    def update(self, delta_time: float) -> list[GameEvent]:
        """Advance gameplay and return events for the game session."""
        if delta_time < 0:
            raise ValueError("delta_time cannot be negative")

        self.player.update(delta_time, self.maze)

        events = resolve_consumption(self.player.position, self.level)
        if GameEvent.SUPER_PACGUM_EATEN in events:
            for ghost in self.ghosts:
                ghost.set_frightened(self.frightened_duration)

        collision_events = resolve_ghost_collisions(
            self.player,
            self.ghosts,
        )
        events.extend(collision_events)
        if GameEvent.PLAYER_HIT in collision_events:
            return events

        if not self.ghosts_frozen:
            for ghost in self.ghosts:
                ghost.update(
                    delta_time,
                    self.maze,
                    self.player.position,
                    self.player.direction,
                )

        events.extend(resolve_ghost_collisions(self.player, self.ghosts))
        return events

    def reset_entities(self) -> None:
        """Return the player and ghosts to their spawn points."""
        self.player.respawn(self.level.player_start)
        for ghost in self.ghosts:
            ghost.respawn()

    def restart_level(self) -> None:
        """Restore consumables and entities on the current maze."""
        self.level = Level(self.maze)
        self.player.respawn(self.level.player_start)
        self.ghosts = self._create_ghosts()

    def get_snapshot(self) -> EngineSnapshot:
        """Return an immutable view of the current engine state."""
        maze_snapshot = MazeSnapshot(
            height=len(self.maze),
            width=len(self.maze[0]),
            maze=tuple(tuple(row) for row in self.maze),
        )
        return EngineSnapshot(
            maze=maze_snapshot,
            player=self.player.snapshot(),
            ghosts=tuple(ghost.snapshot() for ghost in self.ghosts),
            pacgums=frozenset(self.level.pacgums),
            super_pacgums=frozenset(self.level.super_pacgums),
        )
