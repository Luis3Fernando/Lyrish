"""Tests de la lectura de rutas pegadas por el usuario."""
from pathlib import Path

from lyrish.cli.user_path import parse_user_path


def test_removes_quotes_and_spaces() -> None:
    assert parse_user_path('  "C:/Música/canción.mp3"  ') == Path("C:/Música/canción.mp3")


def test_expands_home_folder() -> None:
    assert parse_user_path("~/musica") == Path.home() / "musica"
