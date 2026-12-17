"""Dobles de prueba que reemplazan a los adaptadores: reproductor, lector, volumen, biblioteca, configuración, documentos, carpetas y selector falsos."""
from pathlib import Path
from typing import Sequence

from lyrish.cli.themes.models import ColorTheme
from lyrish.cli.views.layout import ChoiceLabel
from lyrish.modules.library.models import LibraryState
from lyrish.modules.settings.models import Settings
from lyrish.modules.songs.models import Song
from lyrish.modules.visualizer.models import LoudnessProfile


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


class FixedLoudnessReader:
    def __init__(self, profile: LoudnessProfile | None = None) -> None:
        self.profile = profile

    def read(self, path: Path) -> LoudnessProfile | None:
        return self.profile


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


class ScriptedPicker:
    def __init__(self) -> None:
        self.choices: list[int | None] = []
        self.offered: list[Sequence[ChoiceLabel]] = []
        self.default_indexes: list[int] = []

    def __call__(
        self, message: ChoiceLabel, labels: Sequence[ChoiceLabel], default_index: int, theme: ColorTheme
    ) -> int | None:
        self.offered.append(labels)
        self.default_indexes.append(default_index)
        return self.choices.pop(0) if self.choices else None

    def offered_text(self) -> str:
        return "\n".join("".join(text for _, text in label) for labels in self.offered for label in labels)


class InMemorySettingsStore:
    def __init__(self) -> None:
        self.settings = Settings()

    def load(self) -> Settings:
        return self.settings

    def save(self, settings: Settings) -> None:
        self.settings = settings


class InMemoryDocument:
    def __init__(self, data: object | None = None) -> None:
        self.data = data

    def read(self) -> object | None:
        return self.data

    def write(self, data: object) -> None:
        self.data = data
