"""Modelos del módulo de canciones."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Song:
    path: Path
    title: str | None = None
    artist: str | None = None
    duration_seconds: float | None = None
    embedded_lyrics: str | None = None

    @property
    def name(self) -> str:
        return self.title or self.path.stem
