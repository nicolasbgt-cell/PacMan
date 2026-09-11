from pacman.engine.game_engine import GameEngine
from pacman.engine.player import Player
from pacman.contracts.commands import Command
from pacman.contracts.maze_sources import WALL_EAST


def test_move_right() -> None:
    player = Player(x=0, y=0)
    maze = [[0, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_RIGHT)

    assert player.x == 1
    assert player.y == 0


def test_move_right_is_blocked_by_wall() -> None:
    player = Player(x=0, y=0)
    maze = [[WALL_EAST, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_RIGHT)

    assert player.x == 0
    assert player.y == 0


def test_move_left() -> None:
    player = Player(x=1, y=0)
    maze = [[0, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_LEFT)

    assert player.x == 0
    assert player.y == 0


def test_move_up() -> None:
    player = Player(x=0, y=1)
    maze = [[0], [0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_UP)

    assert player.x == 0
    assert player.y == 0


def test_move_down() -> None:
    player = Player(x=0, y=0)
    maze = [[0], [0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_DOWN)

    assert player.x == 0
    assert player.y == 1
