"""Tests de la fuente que guarda lo que encuentra."""
from pathlib import Path

from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.lyrics.saving_lyrics_source import SavingLyricsSource
from lyrish.modules.songs.models import Song

SONG = Song(Path("cancion.mp3"))
LYRICS = [LyricLine(1.0, "Hola")]


class FixedSource:
    def __init__(self, lines: list[LyricLine] | None) -> None:
        self.lines = lines

    def find(self, song: Song) -> list[LyricLine] | None:
        return self.lines


class RecordingStore:
    def __init__(self) -> None:
        self.saved: list[tuple[Song, list[LyricLine]]] = []

    def save(self, song: Song, lines: list[LyricLine]) -> None:
        self.saved.append((song, lines))


def test_saves_and_returns_found_lyrics() -> None:
    store = RecordingStore()
    assert SavingLyricsSource(FixedSource(LYRICS), store).find(SONG) == LYRICS
    assert store.saved == [(SONG, LYRICS)]


def test_does_not_save_when_nothing_found() -> None:
    store = RecordingStore()
    assert SavingLyricsSource(FixedSource(None), store).find(SONG) is None
    assert store.saved == []
