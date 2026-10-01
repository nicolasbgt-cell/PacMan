import pytest

from pacman.application.game_session import EngineFactory, GameSession
from pacman.contracts.commands import Command
from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import Position, Screen
from pacman.engine.game_engine import GameEngine


def make_session(
    *,
    engine_factory: EngineFactory | None = None,
    max_levels: int = 10,
    level_max_time: float = 90.0,
    initial_lives: int = 3,
) -> GameSession:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    return GameSession(
        engine=engine,
        engine_factory=engine_factory,
        max_levels=max_levels,
        level_max_time=level_max_time,
        initial_lives=initial_lives,
    )


def test_new_session_starts_in_menu() -> None:
    session = make_session()

    assert session.screen is Screen.MENU
    assert session.lives == 3
    assert session.score == 0


def test_start_game_enters_first_level() -> None:
    session = make_session()

    session.start_game()

    assert session.screen is Screen.PLAY
    assert session.level == 1
    assert session.remaining_time == 90.0


def test_engine_events_increase_score() -> None:
    session = make_session()

    session.handle_engine_events(
        [
            GameEvent.PACGUM_EATEN,
            GameEvent.SUPER_PACGUM_EATEN,
            GameEvent.GHOST_EATEN,
        ]
    )

    assert session.score == 260


def test_player_hit_loses_life_and_respawns() -> None:
    session = make_session()
    session.start_game()
    session.engine.player.respawn(Position(1, 0))

    session.handle_engine_events([GameEvent.PLAYER_HIT])

    assert session.lives == 2
    assert session.engine.player.position == session.engine.level.player_start


def test_last_life_sets_game_over() -> None:
    session = make_session(initial_lives=1)
    session.start_game()

    session.handle_engine_events([GameEvent.PLAYER_HIT])

    assert session.lives == 0
    assert session.game_over
    assert session.screen is Screen.GAME_OVER


def test_pause_stops_timer_and_movement_commands() -> None:
    session = make_session()
    session.start_game()
    start = session.engine.player.position

    session.handle_command(Command.PAUSE)
    session.handle_command(Command.MOVE_RIGHT)
    session.update(1.0)

    assert session.paused
    assert session.remaining_time == 90.0
    assert session.engine.player.position == start


def test_timer_expiration_costs_one_life() -> None:
    session = make_session(level_max_time=1.0)
    session.start_game()

    session.update(1.0)

    assert session.lives == 2
    assert session.remaining_time == 1.0


def test_invincibility_restarts_expired_timer_without_life_loss() -> None:
    session = make_session(level_max_time=1.0)
    session.start_game()
    session.invincible = True

    session.update(1.0)

    assert session.lives == 3
    assert session.remaining_time == 1.0
    assert session.screen is Screen.PLAY


def test_level_cleared_starts_next_level_with_factory() -> None:
    created_levels: list[int] = []

    def factory(index: int) -> GameEngine:
        created_levels.append(index)
        return GameEngine.from_maze([[0] * 5 for _ in range(5)])

    session = make_session(engine_factory=factory, max_levels=2)
    session.start_game()

    session.handle_engine_events([GameEvent.LEVEL_CLEARED])

    assert session.level == 2
    assert created_levels == [1, 2]
    assert session.screen is Screen.PLAY


def test_last_level_cleared_sets_victory() -> None:
    session = make_session(max_levels=1)
    session.start_game()

    session.handle_engine_events([GameEvent.LEVEL_CLEARED])

    assert session.victory
    assert session.screen is Screen.VICTORY


def test_negative_delta_time_is_rejected() -> None:
    session = make_session()
    session.start_game()

    with pytest.raises(ValueError):
        session.update(-0.1)


def test_snapshots_expose_current_session_and_engine() -> None:
    session = make_session()
    session.start_game()

    assert session.session_snapshot().lives == 3
    assert session.engine_snapshot().player.grid_pos == Position(2, 2)
