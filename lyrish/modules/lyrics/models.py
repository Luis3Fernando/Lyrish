"""Modelos del módulo de letras."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LyricLine:
    start_seconds: float
    text: str


@dataclass(frozen=True)
class LyricPosition:
    previous: LyricLine | None
    current: LyricLine | None
    upcoming: LyricLine | None


@dataclass(frozen=True)
class LyricGap:
    countdown: float | None
