from pathlib import Path

from pacman.config.config_loader import (
    GameConfig,
    load_config,
    remove_comments,
    validate_config,
)


def test_remove_comments_keeps_valid_json() -> None:
    content = """# main comment
{
  // secondary comment
  "lives": 4
}
"""

    assert '"lives": 4' in remove_comments(content)
    assert "comment" not in remove_comments(content)


def test_defaults_provide_ten_levels() -> None:
    config = GameConfig()

    assert len(config.levels) == 10
    assert config.lives == 3


def test_loads_valid_commented_config(tmp_path: Path) -> None:
    path = tmp_path / "config.json"
    path.write_text(
        '# game settings\n{"lives": 5, "level_max_time": 30}',
        encoding="utf-8",
    )

    config = load_config(path)

    assert config.lives == 5
    assert config.level_max_time == 30.0
    assert len(config.levels) == 10


def test_invalid_file_uses_safe_defaults(tmp_path: Path) -> None:
    path = tmp_path / "config.json"
    path.write_text("not json", encoding="utf-8")

    assert load_config(path) == GameConfig()


def test_invalid_values_are_replaced_by_defaults() -> None:
    config = validate_config(
        {
            "lives": -1,
            "points_per_pacgum": "many",
            "level_max_time": 0,
            "levels": [{"width": 1, "height": 5, "seed": 10}],
        }
    )

    assert config.lives == 3
    assert config.points_per_pacgum == 10
    assert config.level_max_time == 90.0
    assert config.levels[0].width == 21


def test_only_first_level_keeps_a_fixed_seed() -> None:
    config = validate_config(
        {
            "levels": [
                {"width": 5, "height": 5, "seed": 42},
                {"width": 5, "height": 5, "seed": 99},
            ]
        }
    )

    assert config.levels[0].seed == 42
    assert config.levels[1].seed is None
