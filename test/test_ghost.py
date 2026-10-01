import random

import pytest

from pacman.contracts.snapshots import Direction, GhostState, Position
from pacman.engine.ghost import Ghost


def test_normal_ghost_moves_towards_player() -> None:
    ghost = Ghost(x=1, y=0, color="red")
    maze = [[0, 0, 0]]

    direction = ghost.choose_direction(maze, Position(2, 0))

    assert direction is Direction.RIGHT


def test_frightened_ghost_moves_away_from_player() -> None:
    ghost = Ghost(x=1, y=0, color="red")
    ghost.set_frightened(2.0)
    maze = [[0, 0, 0]]

    direction = ghost.choose_direction(maze, Position(2, 0))

    assert direction is Direction.LEFT


def test_frightened_state_expires() -> None:
    ghost = Ghost(x=0, y=0, color="red")
    ghost.set_frightened(2.0)

    ghost.update_state(2.0)

    assert ghost.state is GhostState.NORMAL


def test_eaten_ghost_respawns_at_home_after_delay() -> None:
    ghost = Ghost(x=0, y=0, color="red")
    ghost.x = 2
    ghost.mark_eaten(respawn_delay=5.0)

    ghost.update_state(5.0)

    assert ghost.position == Position(0, 0)
    assert ghost.state is GhostState.NORMAL


def test_respawned_ghost_does_not_move_during_same_update() -> None:
    ghost = Ghost(x=0, y=0, color="red")
    ghost.x = 2
    ghost.mark_eaten(respawn_delay=5.0)

    ghost.update(5.0, [[0, 0, 0]], Position(2, 0))

    assert ghost.position == ghost.home


def test_negative_delta_time_is_rejected() -> None:
    ghost = Ghost(x=0, y=0, color="red")

    with pytest.raises(ValueError):
        ghost.update_state(-0.1)


def test_ghost_snapshot_exposes_rendering_state() -> None:
    ghost = Ghost(x=2, y=3, color="pink")

    snapshot = ghost.snapshot()

    assert snapshot.grid_pos == Position(2, 3)
    assert snapshot.direction is Direction.LEFT
    assert snapshot.color == "pink"
    assert snapshot.state is GhostState.NORMAL


def test_ghost_uses_maze_path_instead_of_manhattan_distance() -> None:
    ghost = Ghost(x=0, y=1, color="red", rng=random.Random(0))
    maze = [
        [9, 5, 3],
        [12, 7, 14],
        [15, 15, 15],
    ]

    direction = ghost.choose_direction(maze, Position(2, 1))

    assert direction is Direction.UP


def test_ghost_avoids_reversing_when_another_path_exists() -> None:
    ghost = Ghost(x=0, y=0, color="red")
    maze = [[0, 0, 0]]
    ghost.try_move(maze, Direction.RIGHT)

    direction = ghost.choose_direction(maze, Position(0, 0))

    assert direction is Direction.RIGHT


def test_ghost_can_reverse_at_dead_end() -> None:
    ghost = Ghost(x=1, y=0, color="red")
    maze = [[0, 0]]
    ghost.try_move(maze, Direction.RIGHT)

    direction = ghost.choose_direction(maze, Position(0, 0))

    assert direction is Direction.LEFT


def test_equivalent_ghost_paths_are_not_always_chosen_identically() -> None:
    ghost = Ghost(x=1, y=1, color="red", rng=random.Random(0))
    maze = [[0] * 3 for _ in range(3)]

    directions = {
        ghost.choose_direction(maze, Position(1, 1))
        for _ in range(12)
    }

    assert len(directions) > 1


def test_ghost_colors_use_different_targets() -> None:
    maze = [[0] * 9 for _ in range(9)]
    player_position = Position(4, 4)

    red = Ghost(x=4, y=5, color="red")
    pink = Ghost(x=4, y=5, color="pink")
    blue = Ghost(x=4, y=5, color="blue")
    orange = Ghost(x=4, y=5, color="orange")

    assert red.chase_target(
        maze, player_position, Direction.RIGHT
    ) == Position(4, 4)
    assert pink.chase_target(
        maze, player_position, Direction.RIGHT
    ) == Position(8, 4)
    assert blue.chase_target(
        maze, player_position, Direction.RIGHT
    ) == Position(6, 4)
    assert orange.chase_target(
        maze, player_position, Direction.RIGHT
    ) == Position(0, 8)
