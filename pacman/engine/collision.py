from __future__ import annotations

from collections.abc import Iterable
from enum import Enum, auto
from typing import TYPE_CHECKING

from pacman.contracts.snapshots import Position

if TYPE_CHECKING:
    from pacman.engine.ghost import Ghost
    from pacman.engine.level import Level
    from pacman.engine.player import Player


class Consumable(Enum):
    PACGUM = auto()
    SUPER_PACGUM = auto()


def detect_consumable(
    position: Position,
    level: Level,
) -> Consumable | None:
    """Return the consumable located at a position, if any."""
    if position in level.super_pacgums:
        return Consumable.SUPER_PACGUM
    if position in level.pacgums:
        return Consumable.PACGUM
    return None


def detect_player_ghost(
    player: Player,
    ghosts: Iterable[Ghost],
) -> Ghost | None:
    """Return the first ghost occupying the player's cell."""
    player_position = player.position
    return next(
        (ghost for ghost in ghosts if ghost.position == player_position),
        None,
    )


def detect_crossing(
    player_previous: Position,
    player_current: Position,
    ghost_previous: Position,
    ghost_current: Position,
) -> bool:
    """Return whether the player and a ghost crossed between two cells."""
    return (
        player_previous == ghost_current
        and player_current == ghost_previous
    )
