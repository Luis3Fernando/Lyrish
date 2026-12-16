"""Busca la letra de una canción probando las fuentes en orden hasta que una la tenga."""
from typing import Iterable

from lyrish.modules.lyrics.interfaces import LyricsSource
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class LyricsService:
    def __init__(self, sources: Iterable[LyricsSource]) -> None:
        self._sources = tuple(sources)

    def find_lyrics(self, song: Song) -> list[LyricLine] | None:
        for source in self._sources:
            lines = source.find(song)
            if lines:
                return lines
        return None
