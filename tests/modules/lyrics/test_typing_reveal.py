"""Tests de cuántas letras se ven mientras la línea se escribe sola."""
from lyrish.modules.lyrics.models import LyricLine, LyricPosition
from lyrish.modules.lyrics.typing_reveal import visible_characters

TEN_LETTERS = LyricLine(10.0, "abcdefghij")
SOON_AFTER = LyricLine(11.0, "Siguiente")
LONG_AFTER = LyricLine(60.0, "Siguiente")


def test_without_current_line_nothing_is_visible() -> None:
    assert visible_characters(LyricPosition(None, None, SOON_AFTER), 5.0) == 0


def test_line_starts_hidden() -> None:
    assert visible_characters(LyricPosition(None, TEN_LETTERS, SOON_AFTER), 10.0) == 0


def test_short_line_types_within_its_share_of_time() -> None:
    position = LyricPosition(None, TEN_LETTERS, SOON_AFTER)
    assert visible_characters(position, 10.33) == 5
    assert visible_characters(position, 10.61) == 10


def test_long_line_types_at_slowest_speed() -> None:
    position = LyricPosition(None, TEN_LETTERS, LONG_AFTER)
    assert visible_characters(position, 10.35) == 5


def test_last_line_types_at_slowest_speed() -> None:
    assert visible_characters(LyricPosition(None, TEN_LETTERS, None), 11.0) == 10


def test_never_shows_more_than_the_line() -> None:
    assert visible_characters(LyricPosition(None, TEN_LETTERS, SOON_AFTER), 30.0) == 10


def test_lines_at_the_same_time_show_at_once() -> None:
    same_time = LyricLine(10.0, "Otra")
    assert visible_characters(LyricPosition(None, TEN_LETTERS, same_time), 10.0) == 10
