"""Tests del orden de búsqueda de letras."""
from pathlib import Path

from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.lyrics.service import LyricsService
from lyrish.modules.songs.models import Song

SONG = Song(Path("cancion.mp3"))
LYRICS = [LyricLine(1.0, "Hola")]


class FakeSource:
    def __init__(self, lines: list[LyricLine] | None) -> None:
        self.lines = lines
        self.asked = False

    def find(self, song: Song) -> list[LyricLine] | None:
        self.asked = True
        return self.lines


def test_returns_first_source_with_lyrics_and_stops() -> None:
    empty, found, never_asked = FakeSource(None), FakeSource(LYRICS), FakeSource([LyricLine(2.0, "Otra")])
    assert LyricsService([empty, found, never_asked]).find_lyrics(SONG) == LYRICS
    assert empty.asked
    assert not never_asked.asked


def test_empty_lyrics_count_as_not_found() -> None:
    assert LyricsService([FakeSource([]), FakeSource(LYRICS)]).find_lyrics(SONG) == LYRICS


def test_returns_none_when_no_source_has_lyrics() -> None:
    assert LyricsService([FakeSource(None)]).find_lyrics(SONG) is None


def test_without_sources_returns_none() -> None:
    assert LyricsService([]).find_lyrics(SONG) is None
