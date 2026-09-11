from enum import Enum, auto
from pathlib import Path


class Theme(Enum):

    THEME_RED = auto()
    THEME_BLUE = auto()

    @property
    def choice_of_theme(self) -> Path:

        if self == Theme.THEME_RED:
            return Path("assets/theme_red")
        elif self == Theme.THEME_BLUE:
            return Path("assets/theme_blue")
