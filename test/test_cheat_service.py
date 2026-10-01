from pacman.application.game_session import GameSession
from pacman.contracts.snapshots import Screen
from pacman.engine.game_engine import GameEngine
from pacman.services.cheat_service import CheatCommand, CheatService


def make_session(max_levels: int = 10) -> GameSession:
    engine = GameEngine.from_maze([[0] * 5 for _ in range(5)])
    session = GameSession(engine=engine, max_levels=max_levels)
    session.start_game()
    return session


def test_invincibility_prevents_life_loss() -> None:
    session = make_session()
    cheats = CheatService()

    cheats.handle_cheat(CheatCommand.TOGGLE_INVINCIBILITY, session)
    session._lose_life()

    assert session.lives == 3


def test_ghost_freeze_is_toggled() -> None:
    session = make_session()
    cheats = CheatService()

    cheats.handle_cheat(CheatCommand.TOGGLE_GHOST_FREEZE, session)

    assert session.engine.ghosts_frozen


def test_extra_life_adds_one_life() -> None:
    session = make_session()

    CheatService().handle_cheat(CheatCommand.EXTRA_LIFE, session)

    assert session.lives == 4


def test_skip_last_level_sets_victory() -> None:
    session = make_session(max_levels=1)

    CheatService().handle_cheat(CheatCommand.SKIP_LEVEL, session)

    assert session.screen is Screen.VICTORY
