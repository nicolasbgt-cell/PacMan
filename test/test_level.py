from pacman.contracts.snapshots import Position
from pacman.engine.level import Level


def test_player_starts_in_maze_center() -> None:
    maze = [[0] * 7 for _ in range(5)]

    level = Level(maze)

    assert level.player_start == Position(x=3, y=2)


def test_super_pacgums_start_in_four_corners() -> None:
    maze = [[0] * 7 for _ in range(5)]

    level = Level(maze)

    assert level.super_pacgums == {
        Position(x=0, y=0),
        Position(x=6, y=0),
        Position(x=0, y=4),
        Position(x=6, y=4),
    }


def test_pacgums_fill_remaining_cells() -> None:
    maze = [[0] * 5 for _ in range(5)]

    level = Level(maze)

    assert len(level.pacgums) == 20
    assert level.player_start not in level.pacgums
    assert level.pacgums.isdisjoint(level.super_pacgums)


def test_consume_pacgum_removes_it() -> None:
    maze = [[0] * 5 for _ in range(5)]
    level = Level(maze)
    position = Position(x=1, y=0)

    assert position in level.pacgums

    consumed = level.consume_pacgum(position)

    assert consumed
    assert position not in level.pacgums


def test_pacgum_can_only_be_consumed_once() -> None:
    maze = [[0] * 5 for _ in range(5)]
    level = Level(maze)
    position = Position(x=1, y=0)

    first_consumption = level.consume_pacgum(position)
    second_consumption = level.consume_pacgum(position)

    assert first_consumption
    assert not second_consumption


def test_consume_super_pacgum_removes_it() -> None:
    maze = [[0] * 5 for _ in range(5)]
    level = Level(maze)
    position = Position(x=0, y=0)

    first_consumption = level.consume_super_pacgum(position)
    second_consumption = level.consume_super_pacgum(position)

    assert first_consumption
    assert not second_consumption


def test_ghosts_start_in_four_corners() -> None:
    maze = [[0] * 7 for _ in range(5)]
    level = Level(maze)

    assert level.ghost_starts == (
        Position(x=0, y=0),
        Position(x=6, y=0),
        Position(x=0, y=4),
        Position(x=6, y=4),
    )


def test_pacgums_are_not_placed_in_fully_closed_cells() -> None:
    maze = [
        [0, 0, 0],
        [0, 0, 15],
        [0, 0, 0],
    ]

    level = Level(maze)

    assert Position(2, 1) not in level.pacgums
