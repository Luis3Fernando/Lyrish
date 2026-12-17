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

NO_LEVEL = None


def _bars(elapsed_seconds: float) -> list[str]:
    return render_equalizer(elapsed_seconds, NO_LEVEL).plain.split(BAR_SEPARATOR)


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
    assert render_interlude(LyricGap(countdown=None), 1.0, NO_LEVEL).plain == render_equalizer(1.0, NO_LEVEL).plain
    assert render_interlude(LyricGap(countdown=0.5), 1.0, NO_LEVEL).plain == render_countdown(0.5).plain


def _tallest_bar(level: float) -> int:
    return max(BAR_LEVELS.index(bar) for bar in render_equalizer(1.0, level).plain.split(BAR_SEPARATOR))


def test_loud_music_makes_taller_bars_than_quiet_music() -> None:
    assert _tallest_bar(1.0) > _tallest_bar(0.3)


def test_silence_flattens_the_equalizer() -> None:
    assert set(render_equalizer(1.0, 0.0).plain.split(BAR_SEPARATOR)) == {BAR_LEVELS[0]}
