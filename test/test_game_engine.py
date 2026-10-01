from pacman.contracts.commands import Command
from pacman.contracts.events import GameEvent
from pacman.contracts.maze_sources import WALL_EAST
from pacman.contracts.snapshots import GhostState, Position
from pacman.engine.game_engine import GameEngine
from pacman.engine.ghost import Ghost
from pacman.engine.player import Player


def test_move_command_is_applied_during_update() -> None:
    player = Player(x=0, y=0)
    maze = [[0, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_RIGHT)

    assert player.x == 0

    engine.update(player.move_interval)

    assert player.x == 1
    assert player.y == 0


def test_move_right_is_blocked_by_wall() -> None:
    player = Player(x=0, y=0)
    maze = [[WALL_EAST, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_RIGHT)
    engine.update(player.move_interval)

    assert player.x == 0
    assert player.y == 0


def test_move_left() -> None:
    player = Player(x=1, y=0)
    maze = [[0, 0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_LEFT)
    engine.update(player.move_interval)

    assert player.x == 0
    assert player.y == 0


def test_move_up() -> None:
    player = Player(x=0, y=1)
    maze = [[0], [0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_UP)
    engine.update(player.move_interval)

    assert player.x == 0
    assert player.y == 0


def test_move_down() -> None:
    player = Player(x=0, y=0)
    maze = [[0], [0]]
    engine = GameEngine(player=player, maze=maze)

    engine.handle_command(Command.MOVE_DOWN)
    engine.update(player.move_interval)

    assert player.x == 0
    assert player.y == 1


def test_engine_consumes_pacgum_at_player_position() -> None:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    engine.player.respawn(Position(1, 0))

    events = engine.update(0.0)

    assert GameEvent.PACGUM_EATEN in events
    assert Position(1, 0) not in engine.level.pacgums


def test_super_pacgum_frightens_ghosts() -> None:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    engine.player.respawn(Position(0, 0))

    events = engine.update(0.0)

    assert GameEvent.SUPER_PACGUM_EATEN in events
    assert all(
        ghost.state is GhostState.EATEN
        for ghost in engine.ghosts
        if ghost.position == Position(0, 0)
    )
    assert all(
        ghost.state is GhostState.FRIGHTENED
        for ghost in engine.ghosts
        if ghost.position != Position(0, 0)
    )


def test_engine_reports_player_hit_by_normal_ghost() -> None:
    ghost = Ghost(x=1, y=1, color="red")
    engine = GameEngine(
        player=Player(x=1, y=1),
        maze=[[0] * 3 for _ in range(3)],
        ghosts=[ghost],
    )

    assert GameEvent.PLAYER_HIT in engine.update(0.0)


def test_reset_entities_restores_spawn_positions() -> None:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    engine.player.move(1, 0)
    engine.ghosts[0].x = 2

    engine.reset_entities()

    assert engine.player.position == engine.level.player_start
    assert engine.ghosts[0].position == engine.ghosts[0].home


def test_engine_snapshot_contains_entities_and_consumables() -> None:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])

    snapshot = engine.get_snapshot()

    assert snapshot.player.grid_pos == Position(2, 2)
    assert len(snapshot.ghosts) == 4
    assert snapshot.pacgums == frozenset(engine.level.pacgums)
    assert snapshot.super_pacgums == frozenset(
        engine.level.super_pacgums
    )
