"""Recorre una carpeta y sus subcarpetas en el disco buscando canciones."""
import os
from pathlib import Path
from typing import Callable

SongFilter = Callable[[Path], bool]


class FileSystemSongScanner:
    def __init__(self, is_song: SongFilter) -> None:
        self._is_song = is_song

    def find_songs(self, folder: Path) -> tuple[Path, ...]:
        files = (Path(root) / name for root, _, names in os.walk(folder) for name in names)
        return tuple(sorted(path for path in files if self._is_song(path)))
