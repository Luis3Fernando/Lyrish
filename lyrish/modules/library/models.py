"""Modelos del módulo de biblioteca."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LibraryState:
    folders: tuple[Path, ...] = ()
    songs: tuple[Path, ...] = ()
    history: tuple[Path, ...] = ()


@dataclass(frozen=True)
class LibraryEntry:
    path: Path
    is_recent: bool
