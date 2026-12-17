"""Decide si la letra está en pausa y cuánto avanzó la cuenta regresiva antes de que vuelva."""
from lyrish.modules.lyrics.models import LyricGap, LyricLine, LyricPosition

HELD_LINE_SECONDS = 8.0
COUNTDOWN_SECONDS = 3.0
SHORTEST_HELD_LINE_SECONDS = HELD_LINE_SECONDS + COUNTDOWN_SECONDS


def find_gap(position: LyricPosition, elapsed_seconds: float) -> LyricGap | None:
    if not _is_paused(position, elapsed_seconds):
        return None
    return LyricGap(countdown=_countdown(position.upcoming, elapsed_seconds))


def _is_held_line(position: LyricPosition, elapsed_seconds: float) -> bool:
    line = position.current
    if line is None or not line.text.strip():
        return False
    if elapsed_seconds - line.start_seconds < HELD_LINE_SECONDS:
        return False
    if position.upcoming is None:
        return True
    return position.upcoming.start_seconds - line.start_seconds >= SHORTEST_HELD_LINE_SECONDS


def _is_paused(position: LyricPosition, elapsed_seconds: float) -> bool:
    line = position.current
    if line is None or not line.text.strip():
        return True
    return _is_held_line(position, elapsed_seconds)


def _countdown(upcoming: LyricLine | None, elapsed_seconds: float) -> float | None:
    if upcoming is None:
        return None
    seconds_left = upcoming.start_seconds - elapsed_seconds
    if seconds_left > COUNTDOWN_SECONDS:
        return None
    return 1.0 - seconds_left / COUNTDOWN_SECONDS
