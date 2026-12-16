"""Contratos del módulo de letras."""
from typing import Protocol

from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class LyricsSource(Protocol):
    def find(self, song: Song) -> list[LyricLine] | None: ...
