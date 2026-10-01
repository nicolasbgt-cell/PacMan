from pacman.contracts.snapshots import Screen


GAMEPLAY_SCREENS = frozenset({Screen.PLAY, Screen.PAUSE})
END_SCREENS = frozenset({Screen.VICTORY, Screen.GAME_OVER})
MENU_SCREENS = frozenset(
    {
        Screen.MENU,
        Screen.HIGHSCORES,
        Screen.INSTRUCTIONS,
        Screen.PLAYER_NAME,
    }
)


def is_gameplay_screen(screen: Screen) -> bool:
    """Return whether a screen belongs to an active game."""
    return screen in GAMEPLAY_SCREENS


def is_end_screen(screen: Screen) -> bool:
    """Return whether a screen represents a finished game."""
    return screen in END_SCREENS


def is_menu_screen(screen: Screen) -> bool:
    """Return whether a screen belongs to menu navigation."""
    return screen in MENU_SCREENS
