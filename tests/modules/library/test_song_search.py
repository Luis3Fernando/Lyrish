"""Tests de la búsqueda de canciones por palabras."""
from pathlib import Path

from lyrish.modules.library.song_search import matches_query

SONG = Path("C:/Users/alguien/Música/Soda Stereo/Canción Animal/De Música Ligera.mp3")


def test_empty_query_matches_everything() -> None:
    assert matches_query(SONG, "   ")


def test_ignores_case_and_accents() -> None:
    assert matches_query(SONG, "MUSICA ligera")


def test_every_word_must_appear() -> None:
    assert not matches_query(SONG, "ligera cerati")


def test_matches_artist_and_album_folders() -> None:
    assert matches_query(SONG, "soda animal")


def test_ignores_folders_far_above_the_song() -> None:
    assert not matches_query(SONG, "alguien")
