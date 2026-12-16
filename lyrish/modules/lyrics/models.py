"""Modelos del módulo de letras."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LyricLine:
    start_seconds: float
    text: str


@dataclass(frozen=True)
class Song:
    path: Path
    title: str | None = None
    artist: str | None = None
    duration_seconds: float | None = None

    @property
    def name(self) -> str:
        return self.title or self.path.stem


@dataclass(frozen=True)
class LyricPosition:
    previous: LyricLine | None
    current: LyricLine | None
    upcoming: LyricLine | None
