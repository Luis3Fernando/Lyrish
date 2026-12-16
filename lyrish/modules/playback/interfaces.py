"""Contratos del módulo de reproducción."""
from pathlib import Path
from typing import Protocol


class PlaybackError(Exception):
    pass


class Player(Protocol):
    def play(self, path: Path) -> None: ...

    def stop(self) -> None: ...

    def pause(self) -> None: ...

    def resume(self) -> None: ...

    def is_playing(self) -> bool: ...

    def elapsed_seconds(self) -> float: ...
