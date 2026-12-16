"""Contratos del módulo de biblioteca."""
from pathlib import Path
from typing import Protocol

from lyrish.modules.library.models import LibraryState


class LibraryStore(Protocol):
    def load(self) -> LibraryState: ...

    def save(self, state: LibraryState) -> None: ...


class SongScanner(Protocol):
    def find_songs(self, folder: Path) -> tuple[Path, ...]: ...
