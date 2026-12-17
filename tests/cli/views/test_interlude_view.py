"""Tests del ecualizador y la cuenta regresiva que llenan las pausas sin letra."""
from lyrish.cli.views.interlude_view import (
    BAR_COUNT,
    BAR_LEVELS,
    BAR_SEPARATOR,
    DOT_EMPTY,
    DOT_FILLED,
    render_countdown,
    render_equalizer,
    render_interlude,
)
from lyrish.modules.lyrics.models import LyricGap


def _bars(elapsed_seconds: float) -> list[str]:
    return render_equalizer(elapsed_seconds).plain.split(BAR_SEPARATOR)


def test_equalizer_draws_every_bar() -> None:
    bars = _bars(1.0)
    assert len(bars) == BAR_COUNT
    assert all(bar in BAR_LEVELS for bar in bars)


def test_equalizer_moves_with_time() -> None:
    assert _bars(1.0) != _bars(1.2)


def test_countdown_fills_one_dot_at_a_time() -> None:
    assert render_countdown(0.1).plain.count(DOT_FILLED) == 1
    assert render_countdown(0.5).plain.count(DOT_FILLED) == 2
    assert render_countdown(0.9).plain.count(DOT_FILLED) == 3
    assert DOT_EMPTY not in render_countdown(1.0).plain


def test_interlude_shows_equalizer_until_countdown_starts() -> None:
    assert render_interlude(LyricGap(countdown=None), 1.0).plain == render_equalizer(1.0).plain
    assert render_interlude(LyricGap(countdown=0.5), 1.0).plain == render_countdown(0.5).plain
