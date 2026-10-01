from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


LOGGER = logging.getLogger(__name__)
DEFAULT_LEVEL_COUNT = 10


@dataclass(frozen=True)
class LevelConfig:
    width: int = 21
    height: int = 21
    seed: int | None = None


def _default_levels() -> tuple[LevelConfig, ...]:
    return tuple(
        LevelConfig(seed=42 if index == 0 else None)
        for index in range(DEFAULT_LEVEL_COUNT)
    )


@dataclass(frozen=True)
class GameConfig:
    highscore_filename: str = "highscores.json"
    levels: tuple[LevelConfig, ...] = field(default_factory=_default_levels)
    lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    level_max_time: float = 90.0
    frightened_duration: float = 6.0


def remove_comments(content: str) -> str:
    """Remove full-line JSON comments beginning with # or //."""
    return "\n".join(
        line
        for line in content.splitlines()
        if not line.lstrip().startswith(("#", "//"))
    )


def _safe_int(
    data: dict[str, Any],
    key: str,
    default: int,
    minimum: int,
) -> int:
    value: object = data.get(key, default)
    if isinstance(value, bool) or not isinstance(value, int):
        LOGGER.warning("Invalid %s; using %s", key, default)
        return default
    if value < minimum:
        LOGGER.warning("Invalid %s; using %s", key, default)
        return default
    return int(value)


def _safe_seed(
    data: dict[str, Any],
    default: int | None,
) -> int | None:
    if "seed" not in data:
        return default

    value: object = data["seed"]
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        LOGGER.warning("Invalid seed; using %s", default)
        return default

    return int(value)


def _safe_float(
    data: dict[str, Any],
    key: str,
    default: float,
    minimum: float,
) -> float:
    value = data.get(key, default)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        LOGGER.warning("Invalid %s; using %s", key, default)
        return default
    value = float(value)
    if value < minimum:
        LOGGER.warning("Invalid %s; using %s", key, default)
        return default
    return value


def _parse_levels(value: Any) -> tuple[LevelConfig, ...]:
    if not isinstance(value, list):
        LOGGER.warning("Invalid levels; using default levels")
        return _default_levels()

    levels: list[LevelConfig] = []

    for index, raw_level in enumerate(value):
        if not isinstance(raw_level, dict):
            LOGGER.warning(
                "Invalid level %s; using safe defaults",
                index + 1,
            )
            raw_level = {}

        seed = (
            _safe_seed(raw_level, default=42)
            if index == 0
            else None
        )

        levels.append(
            LevelConfig(
                width=_safe_int(raw_level, "width", 21, 3),
                height=_safe_int(raw_level, "height", 21, 3),
                seed=seed,
            )
        )

    if len(levels) < DEFAULT_LEVEL_COUNT:
        LOGGER.warning("At least 10 levels are required; adding defaults")
        levels.extend(
            LevelConfig(seed=42 if index == 0 else None)
            for index in range(len(levels), DEFAULT_LEVEL_COUNT)
        )

    return tuple(levels)


def validate_config(data: Any) -> GameConfig:
    """Convert raw JSON data to a validated game configuration."""
    if not isinstance(data, dict):
        LOGGER.warning("Configuration root must be an object; using defaults")
        return GameConfig()

    highscore_filename = data.get("highscore_filename", "highscores.json")
    if (
        not isinstance(highscore_filename, str)
        or not highscore_filename.strip()
    ):
        LOGGER.warning("Invalid highscore_filename; using highscores.json")
        highscore_filename = "highscores.json"

    return GameConfig(
        highscore_filename=highscore_filename,
        levels=_parse_levels(data.get("levels", [])),
        lives=_safe_int(data, "lives", 3, 1),
        points_per_pacgum=_safe_int(data, "points_per_pacgum", 10, 0),
        points_per_super_pacgum=_safe_int(
            data,
            "points_per_super_pacgum",
            50,
            0,
        ),
        points_per_ghost=_safe_int(data, "points_per_ghost", 200, 0),
        level_max_time=_safe_float(
            data,
            "level_max_time",
            90.0,
            1.0,
        ),
        frightened_duration=_safe_float(
            data,
            "frightened_duration",
            6.0,
            0.1,
        ),
    )


def load_config(path: str | Path) -> GameConfig:
    """Load a commented JSON config, falling back safely on any error."""
    try:
        content = Path(path).read_text(encoding="utf-8")
        data = json.loads(remove_comments(content))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        LOGGER.warning("Could not load configuration %s: %s", path, error)
        return GameConfig()
    return validate_config(data)
