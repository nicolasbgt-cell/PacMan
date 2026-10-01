from dataclasses import dataclass, field

from pacman.application.game_session import GameSession
from pacman.contracts.commands import Command
from pacman.contracts.events import GameEvent
from pacman.contracts.snapshots import EngineSnapshot, Screen, SessionSnapshot
from pacman.services.cheat_service import CheatCommand, CheatService
from pacman.services.highscore_service import Highscore, HighscoreService


@dataclass
class Application:
    """Expose the engine and session through a presentation-neutral API."""

    session: GameSession
    highscore_service: HighscoreService | None = None
    cheat_service: CheatService = field(default_factory=CheatService)
    quit_requested: bool = False

    def handle_command(self, command: Command) -> None:
        """Route a neutral command according to the current screen."""
        if command is Command.QUIT:
            self.quit_requested = True
            return

        if command is Command.BACK:
            self.session.screen = Screen.MENU
            self.session.paused = False
            return

        if command is Command.CONFIRM:
            if self.session.screen is Screen.MENU:
                self.session.start_game()
                return
            if self.session.screen in {Screen.GAME_OVER, Screen.VICTORY}:
                self.session.screen = Screen.PLAYER_NAME
                return

        self.session.handle_command(command)

    def show_highscores(self) -> None:
        """Open the highscore screen."""
        self.session.screen = Screen.HIGHSCORES

    def show_instructions(self) -> None:
        """Open the instructions screen."""
        self.session.screen = Screen.INSTRUCTIONS

    def handle_cheat(self, command: CheatCommand) -> None:
        """Apply a review cheat without exposing the session to the UI."""
        self.cheat_service.handle_cheat(command, self.session)

    def submit_player_name(self, name: str) -> None:
        """Persist the final score and return to the main menu."""
        if self.session.screen is not Screen.PLAYER_NAME:
            raise RuntimeError("player name is not currently requested")
        if self.highscore_service is not None:
            self.highscore_service.add_highscore(name, self.session.score)
        self.session.screen = Screen.MENU

    def highscores(self) -> tuple[Highscore, ...]:
        """Return ranked highscores for presentation."""
        if self.highscore_service is None:
            return ()
        return tuple(self.highscore_service.highscores)

    def update(self, delta_time: float) -> list[GameEvent]:
        """Advance the current game session."""
        return self.session.update(delta_time)

    def session_snapshot(self) -> SessionSnapshot:
        """Return the current session snapshot for presentation."""
        return self.session.session_snapshot()

    def engine_snapshot(self) -> EngineSnapshot:
        """Return the current engine snapshot for presentation."""
        return self.session.engine_snapshot()
