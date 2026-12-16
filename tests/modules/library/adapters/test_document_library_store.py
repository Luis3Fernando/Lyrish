"""Tests de la biblioteca guardada en un documento JSON."""
from pathlib import Path

from lyrish.modules.library.adapters.document_library_store import DocumentLibraryStore
from lyrish.modules.library.models import LibraryState
from tests.fakes import InMemoryDocument

STATE = LibraryState(
    folders=(Path("C:/Música"),),
    songs=(Path("C:/Música/canción.mp3"),),
    history=(Path("C:/Música/canción.mp3"),),
)


def test_saved_state_is_loaded_back() -> None:
    store = DocumentLibraryStore(InMemoryDocument())
    store.save(STATE)
    assert store.load() == STATE


def test_empty_document_is_an_empty_library() -> None:
    assert DocumentLibraryStore(InMemoryDocument()).load() == LibraryState()


def test_ignores_values_with_wrong_types() -> None:
    document = InMemoryDocument({"folders": "C:/x", "songs": ["a.mp3", 3], "history": None})
    assert DocumentLibraryStore(document).load() == LibraryState(songs=(Path("a.mp3"),))
