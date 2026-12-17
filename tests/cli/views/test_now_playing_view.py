"""Tests de la pantalla de reproducción."""
from pathlib import Path

from rich.console import Console, RenderableType

from lyrish.cli.languages.catalog import DEFAULT_LANGUAGE
from lyrish.cli.languages.english import ENGLISH
from lyrish.cli.themes.catalog import DEFAULT_THEME
from lyrish.cli.views.interlude_view import BAR_LEVELS, DOT_FILLED
from lyrish.cli.views.now_playing_view import TYPING_CURSOR, format_clock, render_now_playing
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.songs.models import Song

CONSOLE_WIDTH = 80
SONG = Song(Path("cancion.mp3"))
TEXTS = DEFAULT_LANGUAGE.texts
NO_LEVEL = None
POSITION = LyricPosition(LyricLine(1.0, "Antes"), LyricLine(2.0, "Ahora"), LyricLine(3.0, "Después"))


def _text_of(renderable: RenderableType) -> str:
    console = Console(width=CONSOLE_WIDTH, color_system=None, theme=DEFAULT_THEME.to_rich_theme())
    with console.capture() as capture:
        console.print(renderable)
    return capture.get()


def test_formats_minutes_and_seconds() -> None:
    assert format_clock(83.9) == "1:23"


def test_shows_previous_and_typed_current_line() -> None:
    shown = _text_of(render_now_playing(SONG, POSITION, 2.9, NO_LEVEL, TEXTS))
    assert all(text in shown for text in ("Antes", "Ahora", "cancion"))
    assert TYPING_CURSOR not in shown


def test_hides_upcoming_line() -> None:
    assert "Después" not in _text_of(render_now_playing(SONG, POSITION, 2.9, NO_LEVEL, TEXTS))


def test_current_line_types_with_cursor() -> None:
    shown = _text_of(render_now_playing(SONG, POSITION, 2.15, NO_LEVEL, TEXTS))
    assert f"Ah{TYPING_CURSOR}" in shown
    assert "Ahora" not in shown


def test_without_lyrics_says_so() -> None:
    assert "Letra no disponible" in _text_of(render_now_playing(SONG, None, 0.0, NO_LEVEL, TEXTS))


def test_known_duration_shows_total() -> None:
    song = Song(Path("cancion.mp3"), duration_seconds=180.0)
    assert "1:00 / 3:00" in _text_of(render_now_playing(song, None, 60.0, NO_LEVEL, TEXTS))


def test_shows_artist_when_known() -> None:
    song = Song(Path("cancion.mp3"), title="Título", artist="Artista")
    shown = _text_of(render_now_playing(song, None, 0.0, NO_LEVEL, TEXTS))
    assert "Título" in shown
    assert "Artista" in shown


def test_unknown_duration_shows_only_elapsed() -> None:
    shown = _text_of(render_now_playing(SONG, None, 60.0, NO_LEVEL, TEXTS))
    assert "1:00" in shown
    assert "/" not in shown


def test_speaks_the_given_language() -> None:
    shown = _text_of(render_now_playing(SONG, None, 0.0, NO_LEVEL, ENGLISH.texts))
    assert "Lyrics not available" in shown
    assert "stops the song" in shown


def test_intro_shows_countdown_before_first_line() -> None:
    position = LyricPosition(None, None, LyricLine(10.0, "Primera"))
    shown = _text_of(render_now_playing(SONG, position, 9.5, NO_LEVEL, TEXTS))
    assert DOT_FILLED in shown
    assert "Primera" not in shown


def test_instrumental_break_clears_the_lyrics() -> None:
    position = LyricPosition(LyricLine(1.0, "Antes"), LyricLine(5.0, ""), LyricLine(40.0, "Después"))
    shown = _text_of(render_now_playing(SONG, position, 10.0, NO_LEVEL, TEXTS))
    assert "Antes" not in shown
    assert any(level in shown for level in BAR_LEVELS)


def test_held_line_is_cleared_while_music_plays() -> None:
    position = LyricPosition(LyricLine(1.0, "Antes"), LyricLine(5.0, "Larga"), LyricLine(40.0, "Después"))
    shown = _text_of(render_now_playing(SONG, position, 20.0, NO_LEVEL, TEXTS))
    assert "Larga" not in shown
    assert "Antes" not in shown
    assert any(level in shown for level in BAR_LEVELS)


def test_without_lyrics_the_equalizer_plays() -> None:
    shown = _text_of(render_now_playing(SONG, None, 3.0, NO_LEVEL, TEXTS))
    assert any(level in shown for level in BAR_LEVELS)
