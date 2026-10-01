from pathlib import Path
from types import SimpleNamespace

import pytest

from pacman.application.bootstrap import build_application
from pacman.config.config_loader import GameConfig, LevelConfig
from pacman.contracts.snapshots import Position, Screen


def test_build_application_connects_config_to_real_engine(
    tmp_path: Path,
) -> None:
    levels = tuple(
        LevelConfig(width=5, height=5, seed=42)
        for _ in range(10)
    )
    config = GameConfig(
        highscore_filename="scores.json",
        levels=levels,
        lives=4,
        level_max_time=30.0,
    )

    application = build_application(config, tmp_path)

    assert application.session_snapshot().screen is Screen.MENU
    assert application.session_snapshot().lives == 4
    assert application.engine_snapshot().player.grid_pos == Position(2, 2)


def test_second_level_requests_a_random_seed(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    random_ranges: list[tuple[int, int]] = []

    def _randint(minimum: int, maximum: int) -> int:
        random_ranges.append((minimum, maximum))
        return 123456

    monkeypatch.setattr(
        "pacman.application.bootstrap.random",
        SimpleNamespace(randint=_randint),
    )

    levels = (
        LevelConfig(width=5, height=5, seed=42),
        LevelConfig(width=5, height=5, seed=None),
    )
    application = build_application(
        GameConfig(levels=levels),
        tmp_path,
    )

    assert random_ranges == []

    application.session.start_level(2)

    assert random_ranges == [(0, 999_999)]
