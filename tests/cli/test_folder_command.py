"""Tests del comando /carpeta."""
from io import StringIO
from pathlib import Path

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from tests.fakes import FakeSongScanner, InMemoryLibraryStore


def test_without_folders_explains_how_to_add_one(session: Session, output: StringIO) -> None:
    handle_input(session, "/carpeta")
    assert "/carpeta [ruta]" in output.getvalue()


def test_adds_folder_and_reports_song_count(
    session: Session, output: StringIO, scanner: FakeSongScanner, library_store: InMemoryLibraryStore, tmp_path: Path
) -> None:
    scanner.songs_by_folder[tmp_path.resolve()] = (tmp_path / "a.mp3", tmp_path / "b.mp3")
    handle_input(session, f'/carpeta "{tmp_path}"')
    assert library_store.state.folders == (tmp_path.resolve(),)
    assert "Carpeta guardada con 2 canciones" in output.getvalue()


def test_lists_saved_folders(session: Session, output: StringIO, tmp_path: Path) -> None:
    handle_input(session, f"/carpeta {tmp_path}")
    handle_input(session, "/carpetas")
    assert "Carpetas de música" in output.getvalue()


def test_missing_folder_reports_error(session: Session, output: StringIO, tmp_path: Path) -> None:
    handle_input(session, f"/carpeta {tmp_path / 'no-existe'}")
    assert "No encontré la carpeta" in output.getvalue()
