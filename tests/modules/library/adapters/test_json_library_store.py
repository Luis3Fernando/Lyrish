"""Tests de la biblioteca guardada en JSON."""
from pathlib import Path

from lyrish.modules.library.adapters.json_library_store import JsonLibraryStore
from lyrish.modules.library.models import LibraryState

STATE = LibraryState(
    folders=(Path("C:/Música"),),
    songs=(Path("C:/Música/canción.mp3"),),
    history=(Path("C:/Música/canción.mp3"),),
)


def test_saved_state_is_loaded_back(tmp_path: Path) -> None:
    file = tmp_path / "datos" / "library.json"
    JsonLibraryStore(file).save(STATE)
    assert JsonLibraryStore(file).load() == STATE


def test_missing_file_is_an_empty_library(tmp_path: Path) -> None:
    assert JsonLibraryStore(tmp_path / "library.json").load() == LibraryState()


def test_corrupt_file_is_an_empty_library(tmp_path: Path) -> None:
    file = tmp_path / "library.json"
    file.write_text("{ esto no es json", encoding="utf-8")
    assert JsonLibraryStore(file).load() == LibraryState()


def test_ignores_values_with_wrong_types(tmp_path: Path) -> None:
    file = tmp_path / "library.json"
    file.write_text('{"folders": "C:/x", "songs": ["a.mp3", 3], "history": null}', encoding="utf-8")
    assert JsonLibraryStore(file).load() == LibraryState(songs=(Path("a.mp3"),))
