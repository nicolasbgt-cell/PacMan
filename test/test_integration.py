from collections import deque

import pytest

from pacman.contracts.snapshots import Direction
from pacman.engine.maze import DIRECTION_OFFSETS, can_move
from pacman.generation.amazing_adapter import generate


def test_dimensions_match() -> None:
    data = generate(width=21, height=21, seed=42)

    assert len(data.maze) == data.height
    assert all(len(row) == data.width for row in data.maze)


def test_seed_reproducibility() -> None:
    first = generate(width=21, height=21, seed=42)
    second = generate(width=21, height=21, seed=42)

    assert first.maze == second.maze


def test_different_seeds_produce_different_mazes() -> None:
    first = generate(width=21, height=21, seed=42)
    second = generate(width=21, height=21, seed=43)

    assert first.maze != second.maze


def test_even_dimensions_are_supported_by_assigned_generator() -> None:
    data = generate(width=20, height=20, seed=42)

    assert len(data.maze) == 20
    assert all(len(row) == 20 for row in data.maze)


def test_invalid_seed_type_is_rejected() -> None:
    with pytest.raises(TypeError):
        generate(
            width=21,
            height=21,
            seed="not_an_int",  # type: ignore[arg-type]
        )


def test_large_maze_generation() -> None:
    data = generate(width=101, height=101, seed=42)

    assert len(data.maze) == 101
    assert all(len(row) == 101 for row in data.maze)


def test_small_maze_generation() -> None:
    data = generate(width=5, height=5, seed=42)

    assert len(data.maze) == 5
    assert all(len(row) == 5 for row in data.maze)


def test_maze_contains_wall_codes() -> None:
    data = generate(width=21, height=21, seed=42)

    assert all(
        isinstance(cell, int) and 0 <= cell <= 15
        for row in data.maze
        for cell in row
    )


def test_path_exists_from_center_to_exit_corner() -> None:
    data = generate(width=21, height=21, seed=42)
    start = (data.width // 2, data.height // 2)
    exit_corner = (0, 0)
    queue = deque([start])
    visited = {start}

    while queue:
        x, y = queue.popleft()
        for direction in Direction:
            if not can_move(data.maze, x, y, direction):
                continue
            dx, dy = DIRECTION_OFFSETS[direction]
            destination = (x + dx, y + dy)
            if destination not in visited:
                visited.add(destination)
                queue.append(destination)

    assert exit_corner in visited
