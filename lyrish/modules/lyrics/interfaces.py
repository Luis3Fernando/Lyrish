"""Contratos del módulo de letras."""
from typing import Mapping, Protocol

from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song


class LyricsSource(Protocol):
    def find(self, song: Song) -> list[LyricLine] | None: ...


class LyricsStore(Protocol):
    def save(self, song: Song, lines: list[LyricLine]) -> None: ...


class JsonHttpClient(Protocol):
    def get_json(self, url: str, params: Mapping[str, str]) -> object | None: ...
