"""Tests del comando /quitar."""
from io import StringIO
from pathlib import Path

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from lyrish.modules.library.models import LibraryState
from tests.fakes import InMemoryLibraryStore, ScriptedKeyboard

ROCK = Path("C:/Música/Rock")
JAZZ = Path("C:/Música/Jazz")


def test_without_folders_says_so(session: Session, output: StringIO) -> None:
    handle_input(session, "/quitar")
    assert "No tienes carpetas guardadas" in output.getvalue()


def test_removes_folder_by_number(session: Session, output: StringIO, library_store: InMemoryLibraryStore) -> None:
    library_store.state = LibraryState(folders=(ROCK, JAZZ))
    handle_input(session, "/quitar 2")
    assert library_store.state.folders == (ROCK,)
    assert "Quité la carpeta" in output.getvalue()


def test_without_number_lists_folders_and_asks(
    session: Session, output: StringIO, keyboard: ScriptedKeyboard, library_store: InMemoryLibraryStore
) -> None:
    library_store.state = LibraryState(folders=(ROCK, JAZZ))
    keyboard.answers.append("1")
    handle_input(session, "/quitar")
    assert "Carpetas de música" in output.getvalue()
    assert library_store.state.folders == (JAZZ,)


def test_enter_keeps_every_folder(
    session: Session, keyboard: ScriptedKeyboard, library_store: InMemoryLibraryStore
) -> None:
    library_store.state = LibraryState(folders=(ROCK,))
    keyboard.answers.append("")
    handle_input(session, "/quitar")
    assert library_store.state.folders == (ROCK,)


def test_invalid_number_warns_and_keeps_folders(
    session: Session, output: StringIO, library_store: InMemoryLibraryStore
) -> None:
    library_store.state = LibraryState(folders=(ROCK,))
    handle_input(session, "/quitar rock")
    assert "Elige un número del 1 al 1" in output.getvalue()
    assert library_store.state.folders == (ROCK,)
