"""Contratos del módulo de canciones."""
from pathlib import Path
from typing import Protocol

from lyrish.modules.songs.models import Song


class SongReader(Protocol):
    def read(self, path: Path) -> Song: ...
