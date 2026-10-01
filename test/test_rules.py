from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import GhostState, Position
from pacman.engine.ghost import Ghost
from pacman.engine.level import Level
from pacman.engine.player import Player
from pacman.engine.rules import (
    is_level_cleared,
    resolve_consumption,
    resolve_ghost_collisions,
)


def test_resolves_pacgum_consumption() -> None:
    level = Level([[0] * 5 for _ in range(5)])
    position = Position(1, 0)

    events = resolve_consumption(position, level)

    assert events == [GameEvent.PACGUM_EATEN]
    assert position not in level.pacgums


def test_resolves_super_pacgum_consumption() -> None:
    level = Level([[0] * 5 for _ in range(5)])
    position = Position(0, 0)

    events = resolve_consumption(position, level)

    assert events == [GameEvent.SUPER_PACGUM_EATEN]
    assert position not in level.super_pacgums


def test_reports_level_cleared_after_last_consumable() -> None:
    level = Level([[0] * 3 for _ in range(3)])
    position = Position(1, 0)
    level.pacgums = {position}
    level.super_pacgums.clear()

    events = resolve_consumption(position, level)

    assert events == [GameEvent.PACGUM_EATEN, GameEvent.LEVEL_CLEARED]
    assert is_level_cleared(level)


def test_normal_ghost_hits_player() -> None:
    player = Player(x=1, y=1)
    ghost = Ghost(x=1, y=1, color="red")

    events = resolve_ghost_collisions(player, [ghost])

    assert events == [GameEvent.PLAYER_HIT]


def test_frightened_ghost_is_eaten() -> None:
    player = Player(x=1, y=1)
    ghost = Ghost(x=1, y=1, color="red")
    ghost.set_frightened(6.0)

    events = resolve_ghost_collisions(player, [ghost])

    assert events == [GameEvent.GHOST_EATEN]
    assert ghost.state is GhostState.EATEN


def test_eaten_ghost_is_harmless() -> None:
    player = Player(x=1, y=1)
    ghost = Ghost(x=1, y=1, color="red")
    ghost.mark_eaten()

    assert resolve_ghost_collisions(player, [ghost]) == []
