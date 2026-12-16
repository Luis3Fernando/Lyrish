"""Dobles de prueba que reemplazan a los adaptadores: lector de canciones, reproductor y espera falsos."""
from pathlib import Path

from lyrish.modules.songs.models import Song


class FakePlayer:
    def __init__(self) -> None:
        self.played: list[Path] = []
        self.stopped = False
        self.remaining_frames = 0
        self.elapsed = 0.0

    def play(self, path: Path) -> None:
        self.played.append(path)

    def stop(self) -> None:
        self.stopped = True

    def pause(self) -> None:
        return None

    def resume(self) -> None:
        return None

    def is_playing(self) -> bool:
        if self.remaining_frames == 0:
            return False
        self.remaining_frames -= 1
        return True

    def elapsed_seconds(self) -> float:
        return self.elapsed


def skip_wait(seconds: float) -> None:
    return None


class PathOnlySongReader:
    def read(self, path: Path) -> Song:
        return Song(path)
