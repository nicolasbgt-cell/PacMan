import pytest
from pacman.generation.amazing_adapter import generate

def test_dimensions_match() -> None:
    """The maze grid shape must match the requested width/height."""
    data = generate(width=21, height=21, seed=42)
    assert len(data.maze) == data.height
    assert all(len(row) == data.width for row in data.maze)

def test_seed_reproducibility() -> None:
    """The same seed should produce the same maze."""
    data1 = generate(width=21, height=21, seed=42)
    data2 = generate(width=21, height=21, seed=42)
    assert data1.maze == data2.maze

def test_different_seeds() -> None:
    """Different seeds should produce different mazes."""
    data1 = generate(width=21, height=21, seed=42)
    data2 = generate(width=21, height=21, seed=43)
    assert data1.maze != data2.maze

def test_invalid_dimensions() -> None:
    """Invalid dimensions should raise a ValueError."""
    with pytest.raises(ValueError):
        generate(width=20, height=21, seed=42)  # Width is even
    with pytest.raises(ValueError):
        generate(width=21, height=20, seed=42)  # Height is even
    with pytest.raises(ValueError):
        generate(width=-1, height=21, seed=42)  # Negative width
    with pytest.raises(ValueError):
        generate(width=21, height=-1, seed=42)  # Negative height

def test_invalid_seed() -> None:
    """Invalid seed types should raise a TypeError."""
    with pytest.raises(TypeError):
        generate(width=21, height=21, seed="not_an_int")  # Seed is not an int
    with pytest.raises(TypeError):
        generate(width=21, height=21, seed=None)  # Seed is None

def test_large_maze_generation() -> None:
    """Test generating a large maze to ensure performance and correctness."""
    data = generate(width=101, height=101, seed=42)
    assert len(data.maze) == data.height
    assert all(len(row) == data.width for row in data.maze)

def test_small_maze_generation() -> None:
    """Test generating a small maze to ensure performance and correctness."""
    data = generate(width=5, height=5, seed=42)
    assert len(data.maze) == data.height
    assert all(len(row) == data.width for row in data.maze)

def test_maze_structure() -> None:
    """Test that the maze structure is valid (e.g., walls and paths)."""
    data = generate(width=21, height=21, seed=42)
    # Check that the maze contains only valid characters (e.g., walls and paths)
    valid_chars = {'#', ' '}
    for row in data.maze:
        assert all(char in valid_chars for char in row)

def test_maze_entrance_exit() -> None:
    """Test that the maze has a valid entrance and exit."""
    data = generate(width=21, height=21, seed=42)
    # Assuming the entrance is at (0, 1) and exit is at (height-1, width-2)
    assert data.maze[0][1] == ' '  # Entrance
    assert data.maze[data.height - 1][data.width - 2] == ' '  # Exit

def test_maze_path_exists() -> None:
    """Test that there is a valid path from entrance to exit."""
    data = generate(width=21, height=21, seed=42)
    # Implement a simple pathfinding algorithm (e.g., BFS or DFS) to check for a path
    from collections import deque

    start = (0, 1)  # Entrance
    end = (data.height - 1, data.width - 2)  # Exit
    queue = deque([start])
    visited = set()
    visited.add(start)

    while queue:
        current = queue.popleft()
        if current == end:
            break
        x, y = current
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < data.height and 0 <= ny < data.width and data.maze[nx][ny] == ' ' and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny))

    assert end in visited  # Ensure the exit is reachable

