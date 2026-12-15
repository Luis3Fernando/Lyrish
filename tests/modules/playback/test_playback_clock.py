"""Tests del reloj de reproducción."""
from lyrish.modules.playback.playback_clock import PlaybackClock


class FakeTime:
    def __init__(self) -> None:
        self.current = 100.0

    def __call__(self) -> float:
        return self.current


def _started_clock() -> tuple[PlaybackClock, FakeTime]:
    time = FakeTime()
    clock = PlaybackClock(time)
    clock.start()
    return clock, time


def test_elapsed_is_zero_before_start() -> None:
    assert PlaybackClock(FakeTime()).elapsed_seconds() == 0.0


def test_elapsed_counts_since_start() -> None:
    clock, time = _started_clock()
    time.current += 3
    assert clock.elapsed_seconds() == 3


def test_pause_freezes_and_resume_skips_paused_time() -> None:
    clock, time = _started_clock()
    time.current += 2
    clock.pause()
    time.current += 10
    assert clock.elapsed_seconds() == 2
    clock.resume()
    time.current += 1
    assert clock.elapsed_seconds() == 3


def test_reset_returns_to_zero() -> None:
    clock, time = _started_clock()
    time.current += 5
    clock.reset()
    assert clock.elapsed_seconds() == 0.0
