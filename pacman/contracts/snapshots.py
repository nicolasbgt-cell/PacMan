from dataclasses import dataclass
from enum import Enum, auto


class Direction(Enum):

    """Directions in which an entity can move."""

    UP = auto()
    RIGHT = auto()
    DOWN = auto()
    LEFT = auto()


class GhostState(Enum):

    """Behaviour states of a ghost."""

    NORMAL = auto()
    FRIGHTENED = auto()
    EATEN = auto()


class Screen(Enum):

    """Screens that the application can display."""

    MENU = auto()
    PLAY = auto()
    PAUSE = auto()
    PLAYER_NAME = auto()
    HIGHSCORES = auto()
    INSTRUCTIONS = auto()
    VICTORY = auto()
    GAME_OVER = auto()


@dataclass(frozen=True)
class Position:

    """Cell position in the maze grid."""

    x: int
    y: int


@dataclass(frozen=True)
class MazeSnapshot:

    """Immutable view of the maze for the presentation."""

    height: int
    width: int
    maze: tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class PlayerSnapshot:

    """Immutable view of the player for the presentation."""

    grid_pos: Position
    direction: Direction


@dataclass(frozen=True)
class GhostSnapshot:

    """Immutable view of a ghost for the presentation."""

    grid_pos: Position
    direction: Direction
    color: str
    state: GhostState


@dataclass(frozen=True)
class EngineSnapshot:

    """Immutable view of the game engine for the presentation."""

    maze: MazeSnapshot
    player: PlayerSnapshot
    ghosts: tuple[GhostSnapshot, ...]
    pacgums: frozenset[Position]
    super_pacgums: frozenset[Position]


@dataclass(frozen=True)
class SessionSnapshot:

    """Immutable view of score, lives and timer for the presentation."""

    screen: Screen
    score: int
    lives: int
    level: int
    remaining_time: float
    paused: bool
    victory: bool
    game_over: bool
