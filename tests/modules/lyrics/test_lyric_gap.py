"""Tests de las pausas de la letra y su cuenta regresiva."""
from pytest import approx

from lyrish.modules.lyrics.lyric_gap import find_gap
from lyrish.modules.lyrics.models import LyricGap, LyricLine, LyricPosition

FIRST = LyricLine(10.0, "Hola")
BREAK = LyricLine(20.0, "")
QUICK_NEXT = LyricLine(14.0, "Mundo")
LATE_NEXT = LyricLine(40.0, "Mundo")


def test_sung_line_is_not_a_gap() -> None:
    assert find_gap(LyricPosition(None, FIRST, QUICK_NEXT), 11.0) is None


def test_intro_far_from_first_line_has_no_countdown() -> None:
    assert find_gap(LyricPosition(None, None, FIRST), 2.0) == LyricGap(countdown=None)


def test_countdown_fills_in_the_last_seconds() -> None:
    gap = find_gap(LyricPosition(None, None, FIRST), 8.5)
    assert gap is not None
    assert gap.countdown == approx(0.5)


def test_empty_line_marks_an_instrumental_break() -> None:
    assert find_gap(LyricPosition(FIRST, BREAK, LATE_NEXT), 25.0) == LyricGap(countdown=None)


def test_break_at_the_end_has_no_countdown() -> None:
    assert find_gap(LyricPosition(FIRST, BREAK, None), 90.0) == LyricGap(countdown=None)


def test_line_held_long_before_a_far_line_becomes_a_gap() -> None:
    assert find_gap(LyricPosition(None, FIRST, LATE_NEXT), 18.0) == LyricGap(countdown=None)


def test_line_is_not_held_before_its_time() -> None:
    assert find_gap(LyricPosition(None, FIRST, LATE_NEXT), 17.0) is None


def test_slow_line_with_close_next_line_is_never_held() -> None:
    close_next = LyricLine(20.0, "Mundo")
    assert find_gap(LyricPosition(None, FIRST, close_next), 19.0) is None


def test_last_line_is_held_after_a_while() -> None:
    assert find_gap(LyricPosition(None, FIRST, None), 30.0) == LyricGap(countdown=None)
