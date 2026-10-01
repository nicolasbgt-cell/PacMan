from pacman.contracts.events import GameEvent


def test_game_events_are_defined() -> None:
    event_names = {event.name for event in GameEvent}

    assert event_names == {
        "PACGUM_EATEN",
        "SUPER_PACGUM_EATEN",
        "GHOST_EATEN",
        "PLAYER_HIT",
        "LEVEL_CLEARED",
    }
