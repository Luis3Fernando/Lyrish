"""Modelos del módulo de letras."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LyricLine:
    start_seconds: float
    text: str
