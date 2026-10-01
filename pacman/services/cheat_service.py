from enum import Enum, auto

from pacman.application.game_session import GameSession
from pacman.contracts.events import GameEvent


class CheatCommand(Enum):
    TOGGLE_INVINCIBILITY = auto()
    TOGGLE_GHOST_FREEZE = auto()
    SKIP_LEVEL = auto()
    EXTRA_LIFE = auto()


class CheatService:
    """Apply explicit review cheats to a game session."""

    def handle_cheat(
        self,
        command: CheatCommand,
        session: GameSession,
    ) -> None:
        if command is CheatCommand.TOGGLE_INVINCIBILITY:
            session.invincible = not session.invincible
        elif command is CheatCommand.TOGGLE_GHOST_FREEZE:
            session.engine.ghosts_frozen = not session.engine.ghosts_frozen
        elif command is CheatCommand.SKIP_LEVEL:
            session.handle_engine_events([GameEvent.LEVEL_CLEARED])
        elif command is CheatCommand.EXTRA_LIFE:
            session.lives += 1
