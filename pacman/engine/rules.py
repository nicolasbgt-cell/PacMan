from collections.abc import Iterable

from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import GhostState, Position
from pacman.engine.collision import Consumable, detect_consumable
from pacman.engine.ghost import Ghost
from pacman.engine.level import Level
from pacman.engine.player import Player


def is_level_cleared(level: Level) -> bool:
    """Return whether every consumable has been eaten."""
    return not level.pacgums and not level.super_pacgums


def resolve_consumption(
    position: Position,
    level: Level,
) -> list[GameEvent]:
    """Consume an item and return the resulting engine events."""
    consumable = detect_consumable(position, level)
    events: list[GameEvent] = []

    if consumable is Consumable.PACGUM:
        level.consume_pacgum(position)
        events.append(GameEvent.PACGUM_EATEN)
    elif consumable is Consumable.SUPER_PACGUM:
        level.consume_super_pacgum(position)
        events.append(GameEvent.SUPER_PACGUM_EATEN)

    if events and is_level_cleared(level):
        events.append(GameEvent.LEVEL_CLEARED)
    return events


def resolve_ghost_collisions(
    player: Player,
    ghosts: Iterable[Ghost],
) -> list[GameEvent]:
    """Resolve contacts between the player and every ghost."""
    events: list[GameEvent] = []
    for ghost in ghosts:
        if ghost.position != player.position:
            continue
        if ghost.state is GhostState.NORMAL:
            return [GameEvent.PLAYER_HIT]
        if ghost.state is GhostState.FRIGHTENED:
            ghost.mark_eaten()
            events.append(GameEvent.GHOST_EATEN)
    return events
