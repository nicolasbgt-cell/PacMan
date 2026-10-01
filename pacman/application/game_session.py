from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass

from pacman.contracts.commands import Command
from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import EngineSnapshot, Screen, SessionSnapshot
from pacman.engine.game_engine import GameEngine


EngineFactory = Callable[[int], GameEngine]


@dataclass
class GameSession:
    """Manage score, lives, timer and progression around the engine."""

    engine: GameEngine
    engine_factory: EngineFactory | None = None
    max_levels: int = 10
    level_max_time: float = 90.0
    initial_lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    invincible: bool = False

    def __post_init__(self) -> None:
        if self.max_levels < 1:
            raise ValueError("max_levels must be at least 1")
        if self.level_max_time <= 0:
            raise ValueError("level_max_time must be positive")
        if self.initial_lives < 1:
            raise ValueError("initial_lives must be at least 1")
        self.screen = Screen.MENU
        self.score = 0
        self.lives = self.initial_lives
        self.level = 1
        self.remaining_time = self.level_max_time
        self.paused = False
        self.victory = False
        self.game_over = False

    def start_game(self) -> None:
        """Start a fresh game on level one."""
        self.score = 0
        self.lives = self.initial_lives
        self.victory = False
        self.game_over = False
        self.paused = False
        self.start_level(1)

    def start_level(self, index: int) -> None:
        """Start a level, using the factory when one is available."""
        if not 1 <= index <= self.max_levels:
            raise ValueError("level index is outside the configured range")
        self.level = index
        if self.engine_factory is None:
            self.engine.restart_level()
        else:
            self.engine = self.engine_factory(index)
        self.remaining_time = self.level_max_time
        self.screen = Screen.PLAY
        self.paused = False

    def toggle_pause(self) -> None:
        """Pause or resume an active game."""
        if self.screen is Screen.PLAY:
            self.screen = Screen.PAUSE
            self.paused = True
        elif self.screen is Screen.PAUSE:
            self.screen = Screen.PLAY
            self.paused = False

    def handle_command(self, command: Command) -> None:
        """Handle session commands and forward movement to the engine."""
        if command is Command.PAUSE:
            self.toggle_pause()
        elif self.screen is Screen.PLAY and not self.paused:
            self.engine.handle_command(command)

    def _lose_life(self) -> None:
        if self.invincible:
            return
        self.lives -= 1
        if self.lives <= 0:
            self.lives = 0
            self.game_over = True
            self.screen = Screen.GAME_OVER
            return
        self.engine.reset_entities()
        self.remaining_time = self.level_max_time

    def _complete_level(self) -> None:
        if self.level >= self.max_levels:
            self.victory = True
            self.screen = Screen.VICTORY
            return
        self.start_level(self.level + 1)

    def handle_engine_events(
        self,
        events: Iterable[GameEvent],
    ) -> None:
        """Apply engine events to score, lives and progression."""
        for event in events:
            if event is GameEvent.PACGUM_EATEN:
                self.score += self.points_per_pacgum
            elif event is GameEvent.SUPER_PACGUM_EATEN:
                self.score += self.points_per_super_pacgum
            elif event is GameEvent.GHOST_EATEN:
                self.score += self.points_per_ghost
            elif event is GameEvent.PLAYER_HIT:
                self._lose_life()
            elif event is GameEvent.LEVEL_CLEARED:
                self._complete_level()

    def update(self, delta_time: float) -> list[GameEvent]:
        """Advance the timer and engine while gameplay is active."""
        if delta_time < 0:
            raise ValueError("delta_time cannot be negative")
        if self.screen is not Screen.PLAY or self.paused:
            return []

        self.remaining_time = max(0.0, self.remaining_time - delta_time)
        if self.remaining_time == 0:
            if self.invincible:
                self.remaining_time = self.level_max_time
            else:
                self._lose_life()
            return []

        events = self.engine.update(delta_time)
        self.handle_engine_events(events)
        return events

    def session_snapshot(self) -> SessionSnapshot:
        """Return an immutable view of the session state."""
        return SessionSnapshot(
            screen=self.screen,
            score=self.score,
            lives=self.lives,
            level=self.level,
            remaining_time=self.remaining_time,
            paused=self.paused,
            victory=self.victory,
            game_over=self.game_over,
        )

    def engine_snapshot(self) -> EngineSnapshot:
        """Return the engine snapshot used by the presentation layer."""
        return self.engine.get_snapshot()
