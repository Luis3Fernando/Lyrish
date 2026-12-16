"""Envuelve una fuente de letras y guarda lo que encuentra, para no buscarlo de nuevo."""
from lyrish.modules.lyrics.interfaces import LyricsSource, LyricsStore
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class SavingLyricsSource:
    def __init__(self, source: LyricsSource, store: LyricsStore) -> None:
        self._source = source
        self._store = store

    def find(self, song: Song) -> list[LyricLine] | None:
        lines = self._source.find(song)
        if lines:
            self._store.save(song, lines)
        return lines
