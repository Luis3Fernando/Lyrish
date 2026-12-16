"""Tests del nombre de archivo de una letra en la biblioteca."""
from pathlib import Path

from lyrish.modules.lyrics.lyrics_file_name import lyrics_file_name
from lyrish.modules.songs.models import Song


def test_uses_artist_and_title() -> None:
    assert lyrics_file_name(Song(Path("x.mp3"), title="Canción", artist="Artista")) == "Artista - Canción.lrc"


def test_without_artist_uses_song_name() -> None:
    assert lyrics_file_name(Song(Path("musica/pista 01.mp3"))) == "pista 01.lrc"


def test_replaces_characters_not_allowed_in_file_names() -> None:
    song = Song(Path("x.mp3"), title='¿Qué? "Sí": a/b', artist="AC/DC")
    assert lyrics_file_name(song) == "AC_DC - ¿Qué_ _Sí__ a_b.lrc"
