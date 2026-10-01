from dataclasses import dataclass


@dataclass(frozen=True)
class HighscoreEntry:

    """A player name with its score in the highscore table."""

    name: str
    score: int
