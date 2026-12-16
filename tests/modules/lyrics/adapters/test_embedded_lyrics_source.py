"""Tests de la fuente de letras guardadas en las etiquetas del audio."""
from pathlib import Path

from lyrish.modules.lyrics.adapters.embedded_lyrics_source import EmbeddedLyricsSource
from lyrish.modules.lyrics.models import LyricLine
from lyrish.modules.songs.models import Song

PATH = Path("cancion.mp3")


def test_parses_synced_embedded_lyrics() -> None:
    song = Song(PATH, embedded_lyrics="[00:01.00]Hola\n[00:02.00]Mundo")
    assert EmbeddedLyricsSource().find(song) == [LyricLine(1.0, "Hola"), LyricLine(2.0, "Mundo")]


def test_without_embedded_lyrics_returns_none() -> None:
    assert EmbeddedLyricsSource().find(Song(PATH)) is None


def test_plain_lyrics_without_times_are_not_synced() -> None:
    assert EmbeddedLyricsSource().find(Song(PATH, embedded_lyrics="Hola\nMundo")) == []
