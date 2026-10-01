import random
from pathlib import Path

from pacman.application.application import Application
from pacman.application.game_session import GameSession
from pacman.config.config_loader import GameConfig
from pacman.engine.game_engine import GameEngine
from pacman.generation.amazing_adapter import generate
from pacman.services.highscore_service import HighscoreService


def build_application(
    config: GameConfig,
    config_directory: str | Path = ".",
) -> Application:
    """Compose generation, engine, session and persistent services."""

    def create_engine(level_index: int) -> GameEngine:
        level_config = config.levels[level_index - 1]
        seed = level_config.seed
        if seed is None:
            seed = random.randint(0, 999_999)
        maze_data = generate(
            width=level_config.width,
            height=level_config.height,
            seed=seed,
        )
        engine = GameEngine.from_maze(maze_data.maze)
        engine.frightened_duration = config.frightened_duration
        return engine

    engine = create_engine(1)
    session = GameSession(
        engine=engine,
        engine_factory=create_engine,
        max_levels=len(config.levels),
        level_max_time=config.level_max_time,
        initial_lives=config.lives,
        points_per_pacgum=config.points_per_pacgum,
        points_per_super_pacgum=config.points_per_super_pacgum,
        points_per_ghost=config.points_per_ghost,
    )
    highscore_path = Path(config.highscore_filename)
    if not highscore_path.is_absolute():
        highscore_path = Path(config_directory) / highscore_path
    return Application(
        session=session,
        highscore_service=HighscoreService(highscore_path),
    )
