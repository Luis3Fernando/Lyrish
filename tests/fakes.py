"""Dobles de prueba que reemplazan a los adaptadores: reproductor, lector, biblioteca, carpetas y teclado falsos."""
from pathlib import Path

from lyrish.modules.library.models import LibraryState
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


class InMemoryLibraryStore:
    def __init__(self, state: LibraryState = LibraryState()) -> None:
        self.state = state

    def load(self) -> LibraryState:
        return self.state

    def save(self, state: LibraryState) -> None:
        self.state = state


class FakeSongScanner:
    def __init__(self, songs_by_folder: dict[Path, tuple[Path, ...]] | None = None) -> None:
        self.songs_by_folder = songs_by_folder or {}

    def find_songs(self, folder: Path) -> tuple[Path, ...]:
        return self.songs_by_folder.get(folder, ())


class ScriptedKeyboard:
    def __init__(self) -> None:
        self.answers: list[str] = []

    def __call__(self) -> str:
        if not self.answers:
            raise EOFError
        return self.answers.pop(0)
