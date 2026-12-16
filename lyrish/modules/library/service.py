"""Biblioteca del usuario: guarda carpetas y canciones reproducidas, y busca entre todas ellas."""
from dataclasses import replace
from pathlib import Path
from typing import Iterable

from lyrish.modules.library.interfaces import LibraryStore, SongScanner
from lyrish.modules.library.models import LibraryEntry
from lyrish.modules.library.song_search import matches_query

HISTORY_LIMIT = 50


class LibraryService:
    def __init__(self, store: LibraryStore, scanner: SongScanner) -> None:
        self._store = store
        self._scanner = scanner

    def folders(self) -> tuple[Path, ...]:
        return self._store.load().folders

    def add_folder(self, folder: Path) -> int:
        state = self._store.load()
        if folder not in state.folders:
            self._store.save(replace(state, folders=(*state.folders, folder)))
        return len(self._scanner.find_songs(folder))

    def remove_folder(self, folder: Path) -> None:
        state = self._store.load()
        self._store.save(replace(state, folders=tuple(saved for saved in state.folders if saved != folder)))

    def remember_played(self, song: Path) -> None:
        state = self._store.load()
        history = _unique((song, *state.history))[:HISTORY_LIMIT]
        self._store.save(replace(state, songs=_unique((*state.songs, song)), history=history))

    def search(self, query: str) -> tuple[LibraryEntry, ...]:
        state = self._store.load()
        scanned = (song for folder in state.folders for song in self._scanner.find_songs(folder))
        recent = set(state.history)
        return tuple(
            LibraryEntry(song, song in recent)
            for song in _unique((*state.history, *state.songs, *scanned))
            if matches_query(song, query)
        )


def _unique(paths: Iterable[Path]) -> tuple[Path, ...]:
    return tuple(dict.fromkeys(paths))
