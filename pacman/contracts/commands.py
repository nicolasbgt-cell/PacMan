from enum import auto, Enum


class Command(Enum):

    MOVE_UP = auto()
    MOVE_RIGHT = auto()
    MOVE_DOWN = auto()
    MOVE_LEFT = auto()
    PAUSE = auto()
    CONFIRM = auto()
    BACK = auto()
    QUIT = auto()
