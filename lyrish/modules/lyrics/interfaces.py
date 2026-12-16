"""Contratos del módulo de letras."""
from typing import Protocol

from lyrish.modules.lyrics.models import LyricLine, Song


class LyricsSource(Protocol):
    def find(self, song: Song) -> list[LyricLine] | None: ...
