from __future__ import annotations

import json
import logging
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class Highscore:
    name: str
    score: int


class HighscoreService:
    """Load, rank and persist the ten best scores."""

    def __init__(self, path: str | Path, limit: int = 10) -> None:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        self.path = Path(path)
        self.limit = limit
        self.highscores = self.load_highscores()

    @staticmethod
    def _parse_entry(value: Any) -> Highscore | None:
        if not isinstance(value, dict):
            return None
        name = value.get("name")
        score = value.get("score")
        if not isinstance(name, str):
            return None

        clean_name = name.strip()
        if (
            not clean_name
            or len(clean_name) > 10
            or not all(
                character.isalnum() or character == " "
                for character in clean_name
            )
            or isinstance(score, bool)
            or not isinstance(score, int)
            or score < 0
        ):
            return None
        return Highscore(name=clean_name, score=score)

    def load_highscores(self) -> list[Highscore]:
        """Load valid entries; return an empty list on file errors."""
        try:
            raw_entries = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            LOGGER.warning(
                "Could not load highscores %s: %s",
                self.path,
                error,
            )
            return []

        if not isinstance(raw_entries, list):
            LOGGER.warning("Invalid highscore file %s; ignoring it", self.path)
            return []
        entries = [self._parse_entry(entry) for entry in raw_entries]
        valid_entries = [entry for entry in entries if entry is not None]
        return sorted(
            valid_entries,
            key=lambda entry: entry.score,
            reverse=True,
        )[: self.limit]

    def add_highscore(self, name: str, score: int) -> None:
        """Add a score, keep the top entries and save them to disk."""
        entry = self._parse_entry({"name": name, "score": score})
        if entry is None:
            raise ValueError("name and score must define a valid highscore")
        self.highscores.append(entry)
        self.highscores.sort(key=lambda value: value.score, reverse=True)
        del self.highscores[self.limit:]
        self.save_highscores()

    def save_highscores(self) -> None:
        """Persist highscores as readable JSON."""
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(
                json.dumps(
                    [asdict(entry) for entry in self.highscores],
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
        except OSError as error:
            LOGGER.warning(
                "Could not save highscores %s: %s",
                self.path,
                error,
            )
