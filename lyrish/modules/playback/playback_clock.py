"""Reloj que mide cuánto lleva sonando una canción, sin contar las pausas."""
from typing import Callable


class PlaybackClock:
    def __init__(self, now: Callable[[], float]) -> None:
        self._now = now
        self._started_at: float | None = None
        self._paused_at: float | None = None
        self._paused_seconds = 0.0

    def start(self) -> None:
        self.reset()
        self._started_at = self._now()

    def reset(self) -> None:
        self._started_at = None
        self._paused_at = None
        self._paused_seconds = 0.0

    def pause(self) -> None:
        if self._started_at is None or self._paused_at is not None:
            return
        self._paused_at = self._now()

    def resume(self) -> None:
        if self._paused_at is None:
            return
        self._paused_seconds += self._now() - self._paused_at
        self._paused_at = None

    def elapsed_seconds(self) -> float:
        if self._started_at is None:
            return 0.0
        current = self._now() if self._paused_at is None else self._paused_at
        return current - self._started_at - self._paused_seconds
