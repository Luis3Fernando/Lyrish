"""Tests del comando /menu."""
from io import StringIO
from pathlib import Path

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from lyrish.modules.library.models import LibraryState
from lyrish.modules.songs.models import Song
from tests.fakes import FakePlayer, InMemoryLibraryStore, ScriptedKeyboard


def _songs(folder: Path, *names: str) -> tuple[Path, ...]:
    songs = tuple(folder / name for name in names)
    for song in songs:
        song.write_bytes(b"")
    return songs


def test_empty_library_explains_how_to_fill_it(session: Session, output: StringIO) -> None:
    handle_input(session, "/menu")
    assert "Tu biblioteca está vacía" in output.getvalue()


def test_plays_the_chosen_number(
    session: Session, player: FakePlayer, keyboard: ScriptedKeyboard,
    library_store: InMemoryLibraryStore, tmp_path: Path,
) -> None:
    first, second = _songs(tmp_path, "uno.mp3", "dos.mp3")
    library_store.state = LibraryState(songs=(first, second))
    keyboard.answers.append("2")
    handle_input(session, "/menu")
    assert player.played == [second.resolve()]
    assert library_store.state.history == (second.resolve(),)


def test_search_filters_the_menu(
    session: Session, output: StringIO, library_store: InMemoryLibraryStore, tmp_path: Path
) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "rock.mp3", "jazz.mp3"))
    handle_input(session, "/menu jazz")
    shown = output.getvalue()
    assert "jazz" in shown
    assert "rock" not in shown


def test_no_match_says_so(session: Session, output: StringIO, library_store: InMemoryLibraryStore, tmp_path: Path) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "rock.mp3"))
    handle_input(session, "/menu salsa")
    assert "Ninguna canción coincide con 'salsa'" in output.getvalue()


def test_enter_goes_back_without_playing(
    session: Session, player: FakePlayer, keyboard: ScriptedKeyboard,
    library_store: InMemoryLibraryStore, tmp_path: Path,
) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "uno.mp3"))
    keyboard.answers.append("")
    handle_input(session, "/menu")
    assert player.played == []


def test_invalid_number_warns(
    session: Session, output: StringIO, keyboard: ScriptedKeyboard,
    library_store: InMemoryLibraryStore, tmp_path: Path,
) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "uno.mp3"))
    keyboard.answers.append("7")
    handle_input(session, "/menu")
    assert "Elige un número del 1 al 1" in output.getvalue()


class TaggedSongReader:
    def read(self, path: Path) -> Song:
        return Song(path, title=f"Título de {path.stem}", artist="La Banda")


def test_shows_title_and_artist_from_tags(
    session: Session, output: StringIO, library_store: InMemoryLibraryStore, tmp_path: Path
) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "pista01.mp3"))
    session.song_reader = TaggedSongReader()
    handle_input(session, "/menu")
    shown = output.getvalue()
    assert "Título de pista01" in shown
    assert "La Banda" in shown


def test_without_tags_shows_file_name_and_folder(
    session: Session, output: StringIO, library_store: InMemoryLibraryStore, tmp_path: Path
) -> None:
    library_store.state = LibraryState(songs=_songs(tmp_path, "pista01.mp3"))
    handle_input(session, "/menu")
    shown = output.getvalue()
    assert "pista01" in shown
    assert tmp_path.name in shown
