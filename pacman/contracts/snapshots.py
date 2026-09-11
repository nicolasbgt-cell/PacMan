from dataclasses import dataclass
from enum import Enum, auto


class Direction(Enum):

    UP = auto()
    RIGHT = auto()
    DOWN = auto()
    LEFT = auto()


class GhostState(Enum):

    NORMAL = auto()
    FRIGHTENED = auto()
    EATEN = auto()


class Screen(Enum):

    MENU = auto()
    PLAY = auto()
    PAUSE = auto()
    PLAYER_NAME = auto()
    HIGHSCORES = auto()
    VICTORY = auto()
    GAME_OVER = auto()


@dataclass(frozen=True)
class Position:

    x: int
    y: int


@dataclass(frozen=True)
class MazeSnapshot:

    height: int
    width: int
    maze: tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class PlayerSnapshot:

    grid_pos: Position
    direction: Direction


@dataclass(frozen=True)
class GhostSnapshot:

    grid_pos: Position
    direction: Direction
    color: str
    state: GhostState


@dataclass(frozen=True)
class EngineSnapshot:

    maze: MazeSnapshot
    player: PlayerSnapshot
    ghosts: tuple[GhostSnapshot, ...]
    pacgums: frozenset[Position]
    super_pacgums: frozenset[Position]


@dataclass(frozen=True)
class SessionSnapshot:

    screen: Screen
    score: int
    lives: int
    level: int
    remaining_time: float
    paused: bool
    victory: bool
    game_over: bool
