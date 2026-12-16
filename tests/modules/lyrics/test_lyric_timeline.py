"""Tests de la ubicación de la línea que suena."""
from lyrish.modules.lyrics.lyric_timeline import locate_line
from lyrish.modules.lyrics.models import LyricLine, LyricPosition

FIRST = LyricLine(10.0, "Hola")
SECOND = LyricLine(12.5, "Mundo")
THIRD = LyricLine(20.0, "Adiós")
LINES = [FIRST, SECOND, THIRD]


def test_before_first_line_only_upcoming() -> None:
    assert locate_line(LINES, 3.0) == LyricPosition(None, None, FIRST)


def test_line_starts_exactly_at_its_time() -> None:
    assert locate_line(LINES, 10.0) == LyricPosition(None, FIRST, SECOND)


def test_middle_line_has_previous_and_upcoming() -> None:
    assert locate_line(LINES, 13.0) == LyricPosition(FIRST, SECOND, THIRD)


def test_after_last_line_has_no_upcoming() -> None:
    assert locate_line(LINES, 99.0) == LyricPosition(SECOND, THIRD, None)


def test_without_lines_everything_is_empty() -> None:
    assert locate_line([], 5.0) == LyricPosition(None, None, None)
