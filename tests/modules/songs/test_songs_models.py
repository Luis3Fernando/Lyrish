"""Tests de los modelos del módulo de canciones."""
from pathlib import Path

from lyrish.modules.songs.models import Song


def test_song_name_prefers_title() -> None:
    assert Song(Path("pista01.mp3"), title="Mi canción").name == "Mi canción"


def test_song_name_falls_back_to_file_name() -> None:
    assert Song(Path("musica/pista01.mp3")).name == "pista01"
