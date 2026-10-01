from pacman.contracts.snapshots import Position
from pacman.engine.collision import (
    Consumable,
    detect_consumable,
    detect_crossing,
    detect_player_ghost,
)
from pacman.engine.ghost import Ghost
from pacman.engine.level import Level
from pacman.engine.player import Player


def test_detects_pacgum_at_position() -> None:
    level = Level([[0] * 5 for _ in range(5)])

    assert detect_consumable(Position(1, 0), level) is Consumable.PACGUM


def test_detects_super_pacgum_at_position() -> None:
    level = Level([[0] * 5 for _ in range(5)])

    assert (
        detect_consumable(Position(0, 0), level)
        is Consumable.SUPER_PACGUM
    )


def test_returns_none_when_cell_has_no_consumable() -> None:
    level = Level([[0] * 5 for _ in range(5)])

    assert detect_consumable(level.player_start, level) is None


def test_detects_ghost_on_player_cell() -> None:
    player = Player(x=2, y=2)
    expected = Ghost(x=2, y=2, color="red")
    ghosts = [Ghost(x=0, y=0, color="pink"), expected]

    assert detect_player_ghost(player, ghosts) is expected


def test_detects_entities_crossing_between_cells() -> None:
    assert detect_crossing(
        player_previous=Position(0, 0),
        player_current=Position(1, 0),
        ghost_previous=Position(1, 0),
        ghost_current=Position(0, 0),
    )
