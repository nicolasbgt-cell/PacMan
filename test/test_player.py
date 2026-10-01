import pytest

from pacman.contracts.maze_sources import WALL_EAST, WALL_NORTH
from pacman.contracts.snapshots import Direction, Position
from pacman.engine.player import Player


def test_player_starts_at_given_position() -> None:
    player = Player(x=3, y=4)

    assert player.x == 3
    assert player.y == 4


def test_player_moves_by_given_offset() -> None:
    player = Player(x=3, y=4)

    player.move(dx=1, dy=0)

    assert player.x == 4
    assert player.y == 4


def test_player_moves_north() -> None:
    player = Player(x=3, y=4)

    player.move(dx=0, dy=-1)

    assert player.x == 3
    assert player.y == 3


def test_player_moves_when_passage_is_open() -> None:
    player = Player(x=0, y=0)
    maze = [[0, 0]]

    moved = player.try_move(maze, Direction.RIGHT)

    assert moved
    assert (player.x, player.y) == (1, 0)


def test_player_stays_in_place_when_wall_blocks_passage() -> None:
    player = Player(x=0, y=0)
    maze = [[WALL_EAST, 0]]

    moved = player.try_move(maze, Direction.RIGHT)

    assert not moved
    assert (player.x, player.y) == (0, 0)


def test_player_stays_in_place_at_maze_boundary() -> None:
    player = Player(x=0, y=0)
    maze = [[0]]

    moved = player.try_move(maze, Direction.UP)

    assert not moved
    assert (player.x, player.y) == (0, 0)


def test_player_waits_for_move_interval() -> None:
    player = Player(x=0, y=0, move_interval=0.2)
    maze = [[0, 0]]

    player.request_direction(Direction.RIGHT)

    assert not player.update(0.1, maze)
    assert player.position == Position(0, 0)

    assert player.update(0.1, maze)
    assert player.position == Position(1, 0)


def test_player_continues_without_another_command() -> None:
    player = Player(x=0, y=0, move_interval=0.2)
    maze = [[0, 0, 0]]

    player.request_direction(Direction.RIGHT)

    assert player.update(0.2, maze)
    assert player.update(0.2, maze)
    assert player.position == Position(2, 0)


def test_player_keeps_moving_until_buffered_turn_is_open() -> None:
    player = Player(x=0, y=1, move_interval=0.2)
    maze = [
        [0, 0, 0],
        [0, WALL_NORTH, 0],
        [0, 0, 0],
    ]

    player.request_direction(Direction.RIGHT)
    player.update(0.2, maze)
    player.request_direction(Direction.UP)

    assert player.update(0.2, maze)
    assert player.position == Position(2, 1)

    assert player.update(0.2, maze)
    assert player.position == Position(2, 0)


def test_respawn_clears_automatic_movement() -> None:
    player = Player(x=0, y=0, move_interval=0.2)
    maze = [[0, 0, 0]]
    player.request_direction(Direction.RIGHT)
    player.update(0.2, maze)

    player.respawn(Position(0, 0))

    assert not player.update(0.2, maze)
    assert player.position == Position(0, 0)


def test_player_rejects_invalid_time_values() -> None:
    player = Player(x=0, y=0)

    with pytest.raises(ValueError):
        player.update(-0.1, [[0]])
