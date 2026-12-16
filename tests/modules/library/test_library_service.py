"""Tests de la biblioteca: carpetas, canciones recordadas, historial y búsqueda."""
from pathlib import Path

from lyrish.modules.library.models import LibraryEntry, LibraryState
from lyrish.modules.library.service import HISTORY_LIMIT, LibraryService
from tests.fakes import FakeSongScanner, InMemoryLibraryStore

FOLDER = Path("musica")
FIRST = Path("musica/uno.mp3")
SECOND = Path("musica/dos.mp3")
LOOSE = Path("descargas/suelta.mp3")


def _library(state: LibraryState = LibraryState()) -> tuple[LibraryService, InMemoryLibraryStore]:
    store = InMemoryLibraryStore(state)
    return LibraryService(store, FakeSongScanner({FOLDER: (FIRST, SECOND)})), store


def test_add_folder_saves_it_once_and_counts_songs() -> None:
    library, store = _library()
    assert library.add_folder(FOLDER) == 2
    library.add_folder(FOLDER)
    assert store.state.folders == (FOLDER,)


def test_remember_played_puts_song_first_in_history_and_saves_it() -> None:
    library, store = _library()
    library.remember_played(FIRST)
    library.remember_played(LOOSE)
    library.remember_played(FIRST)
    assert store.state.history == (FIRST, LOOSE)
    assert store.state.songs == (FIRST, LOOSE)


def test_history_keeps_only_the_latest_songs() -> None:
    library, store = _library()
    for number in range(HISTORY_LIMIT + 5):
        library.remember_played(Path(f"{number}.mp3"))
    assert len(store.state.history) == HISTORY_LIMIT
    assert store.state.history[0] == Path(f"{HISTORY_LIMIT + 4}.mp3")


def test_search_lists_recent_first_then_saved_then_folders_without_repeats() -> None:
    library, _ = _library(LibraryState(folders=(FOLDER,), songs=(LOOSE, SECOND), history=(SECOND,)))
    assert library.search("") == (
        LibraryEntry(SECOND, True),
        LibraryEntry(LOOSE, False),
        LibraryEntry(FIRST, False),
    )


def test_search_filters_by_words() -> None:
    library, _ = _library(LibraryState(folders=(FOLDER,), songs=(LOOSE,)))
    assert library.search("suelta") == (LibraryEntry(LOOSE, False),)


def test_remove_folder_forgets_it_and_its_songs_but_keeps_played_ones() -> None:
    library, store = _library(LibraryState(folders=(FOLDER, Path("otra")), history=(FIRST,)))
    library.remove_folder(FOLDER)
    assert store.state.folders == (Path("otra"),)
    assert [entry.path for entry in library.search("")] == [FIRST]
