import json
from pathlib import Path

import pytest

from pacman.services.highscore_service import Highscore, HighscoreService


def test_missing_file_starts_with_empty_highscores(tmp_path: Path) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    assert service.highscores == []


def test_add_highscore_sorts_and_persists_entries(tmp_path: Path) -> None:
    path = tmp_path / "highscores.json"
    service = HighscoreService(path)

    service.add_highscore("Ada", 100)
    service.add_highscore("Grace", 300)

    assert service.highscores == [
        Highscore(name="Grace", score=300),
        Highscore(name="Ada", score=100),
    ]
    assert json.loads(path.read_text(encoding="utf-8"))[0]["name"] == "Grace"


def test_only_top_ten_scores_are_kept(tmp_path: Path) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    for score in range(12):
        service.add_highscore(f"P{score}", score)

    assert len(service.highscores) == 10
    assert service.highscores[0].score == 11
    assert service.highscores[-1].score == 2


def test_invalid_highscore_is_rejected(tmp_path: Path) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    with pytest.raises(ValueError):
        service.add_highscore("", -1)


def test_player_name_with_space_is_accepted(tmp_path: Path) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    service.add_highscore("Tiph 42", 100)

    assert service.highscores[0] == Highscore(
        name="Tiph 42",
        score=100,
    )


def test_player_name_longer_than_ten_characters_is_rejected(
    tmp_path: Path,
) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    with pytest.raises(ValueError):
        service.add_highscore("Moulinette42", 100)


def test_player_name_with_punctuation_is_rejected(tmp_path: Path) -> None:
    service = HighscoreService(tmp_path / "highscores.json")

    with pytest.raises(ValueError):
        service.add_highscore("Marc!", 100)
