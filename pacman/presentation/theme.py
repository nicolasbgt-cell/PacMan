from enum import Enum, auto
from pacman.paths import asset_path
from pathlib import Path


class Theme(Enum):

    """Graphical themes available in the game."""

    THEME_RED = auto()
    THEME_BLUE = auto()

    @property
    def choice_of_theme(self) -> Path:

        """Return the folder that holds the assets of the theme."""

        if self == Theme.THEME_RED:
            return asset_path("assets", "theme_red")
        elif self == Theme.THEME_BLUE:
            return asset_path("assets", "theme_blue")
