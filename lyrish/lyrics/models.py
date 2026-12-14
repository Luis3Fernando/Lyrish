"""Modelos del dominio. Sin dependencias externas."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LyricLine:
    time: float  # segundos desde el inicio de la canción
    text: str
