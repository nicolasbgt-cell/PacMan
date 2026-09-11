from pacman.engine.player import Player
from pacman.contracts.maze_sources import WALL_EAST, WALL_NORTH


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

    moved = player.try_move(maze, WALL_EAST)

    assert moved
    assert (player.x, player.y) == (1, 0)


def test_player_stays_in_place_when_wall_blocks_passage() -> None:
    player = Player(x=0, y=0)
    maze = [[WALL_EAST, 0]]

    moved = player.try_move(maze, WALL_EAST)

    assert not moved
    assert (player.x, player.y) == (0, 0)


def test_player_stays_in_place_at_maze_boundary() -> None:
    player = Player(x=0, y=0)
    maze = [[0]]

    moved = player.try_move(maze, WALL_NORTH)

    assert not moved
    assert (player.x, player.y) == (0, 0)
