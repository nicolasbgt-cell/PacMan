from enum import Enum, auto


class GameEvent(Enum):

    """Gameplay events reported by the engine to the session."""

    PACGUM_EATEN = auto()
    SUPER_PACGUM_EATEN = auto()
    GHOST_EATEN = auto()
    PLAYER_HIT = auto()
    LEVEL_CLEARED = auto()
