from pathlib import Path

from pacman.application.application import Application
from pacman.application.game_session import GameSession
from pacman.application.screen_state import (
    is_end_screen,
    is_gameplay_screen,
    is_menu_screen,
)
from pacman.contracts.commands import Command
from pacman.contracts.snapshots import Position, Screen
from pacman.engine.game_engine import GameEngine
from pacman.services.cheat_service import CheatCommand
from pacman.services.highscore_service import HighscoreService


def make_application() -> Application:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    return Application(GameSession(engine=engine))


def test_confirm_starts_game_from_menu() -> None:
    application = make_application()

    application.handle_command(Command.CONFIRM)

    assert application.session_snapshot().screen is Screen.PLAY


def test_movement_command_is_forwarded_during_game() -> None:
    application = make_application()
    application.handle_command(Command.CONFIRM)
    application.session.engine.player.respawn(Position(1, 1))

    application.handle_command(Command.MOVE_RIGHT)
    application.update(
        application.session.engine.player.move_interval,
    )

    assert application.engine_snapshot().player.grid_pos == Position(2, 1)


def test_back_returns_to_menu() -> None:
    application = make_application()
    application.handle_command(Command.CONFIRM)

    application.handle_command(Command.BACK)

    assert application.session_snapshot().screen is Screen.MENU


def test_quit_command_sets_quit_request() -> None:
    application = make_application()

    application.handle_command(Command.QUIT)

    assert application.quit_requested


def test_cheat_is_routed_through_application() -> None:
    application = make_application()
    application.handle_command(Command.CONFIRM)

    application.handle_cheat(CheatCommand.EXTRA_LIFE)

    assert application.session_snapshot().lives == 4


def test_screen_helpers_classify_screens() -> None:
    assert is_gameplay_screen(Screen.PLAY)
    assert is_gameplay_screen(Screen.PAUSE)
    assert is_end_screen(Screen.VICTORY)
    assert is_end_screen(Screen.GAME_OVER)
    assert not is_end_screen(Screen.MENU)
    assert is_menu_screen(Screen.INSTRUCTIONS)


def test_confirm_after_game_over_requests_player_name() -> None:
    application = make_application()
    application.session.screen = Screen.GAME_OVER

    application.handle_command(Command.CONFIRM)

    assert application.session.screen is Screen.PLAYER_NAME


def test_submit_player_name_saves_score_and_returns_to_menu(
    tmp_path: Path,
) -> None:
    application = make_application()
    application.highscore_service = HighscoreService(
        tmp_path / "highscores.json"
    )
    application.session.score = 420
    application.session.screen = Screen.PLAYER_NAME

    application.submit_player_name("Ada")

    assert application.session.screen is Screen.MENU
    assert application.highscores()[0].name == "Ada"
    assert application.highscores()[0].score == 420
