"""Tests de la pantalla de reproducción."""
from pathlib import Path

from rich.console import Console, RenderableType

from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.cli.views.now_playing_view import format_clock, render_now_playing
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.songs.models import Song

CONSOLE_WIDTH = 80
SONG = Song(Path("cancion.mp3"))


def _text_of(renderable: RenderableType) -> str:
    console = Console(width=CONSOLE_WIDTH, color_system=None, theme=DEFAULT_THEME.to_rich_theme())
    with console.capture() as capture:
        console.print(renderable)
    return capture.get()


def test_formats_minutes_and_seconds() -> None:
    assert format_clock(83.9) == "1:23"


def test_shows_surrounding_lines() -> None:
    position = LyricPosition(LyricLine(1.0, "Antes"), LyricLine(2.0, "Ahora"), LyricLine(3.0, "Después"))
    shown = _text_of(render_now_playing(SONG, position, 2.0))
    assert all(text in shown for text in ("Antes", "Ahora", "Después", "cancion"))


def test_without_lyrics_says_so() -> None:
    assert "Letra no disponible" in _text_of(render_now_playing(SONG, None, 0.0))


def test_known_duration_shows_total() -> None:
    song = Song(Path("cancion.mp3"), duration_seconds=180.0)
    assert "1:00 / 3:00" in _text_of(render_now_playing(song, None, 60.0))


def test_shows_artist_when_known() -> None:
    song = Song(Path("cancion.mp3"), title="Título", artist="Artista")
    shown = _text_of(render_now_playing(song, None, 0.0))
    assert "Título" in shown
    assert "Artista" in shown


def test_unknown_duration_shows_only_elapsed() -> None:
    shown = _text_of(render_now_playing(SONG, None, 60.0))
    assert "1:00" in shown
    assert "/" not in shown
