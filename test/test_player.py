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