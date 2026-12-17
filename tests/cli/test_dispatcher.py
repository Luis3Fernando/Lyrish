"""Tests del despacho de lo que escribe el usuario."""
from io import StringIO
from pathlib import Path

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from tests.fakes import FakePlayer


def test_empty_input_does_nothing(session: Session, output: StringIO) -> None:
    handle_input(session, "   ")
    assert output.getvalue() == ""
    assert session.running


def test_exit_command_stops_session(session: Session) -> None:
    handle_input(session, "/salir")
    assert session.running is False


def test_alias_is_case_insensitive(session: Session) -> None:
    handle_input(session, "/Q")
    assert session.running is False


def test_unknown_command_suggests_closest(session: Session, output: StringIO) -> None:
    handle_input(session, "/temaa")
    assert "¿Quisiste decir /tema?" in output.getvalue()


def test_unknown_command_without_match_points_to_help(session: Session, output: StringIO) -> None:
    handle_input(session, "/zzzzzz")
    assert "/ayuda" in output.getvalue()


def test_help_lists_every_command(session: Session, output: StringIO) -> None:
    handle_input(session, "/ayuda")
    texts = session.terminal.texts
    assert all(command.in_language(texts).signature in output.getvalue() for command in session.commands)


def test_missing_file_reports_error(session: Session, output: StringIO, tmp_path: Path) -> None:
    handle_input(session, str(tmp_path / "missing.mp3"))
    assert "No encontré el archivo" in output.getvalue()


def test_unsupported_format_warns(session: Session, output: StringIO, tmp_path: Path) -> None:
    document = tmp_path / "notes.txt"
    document.write_text("hola")
    handle_input(session, str(document))
    assert "Formato no soportado" in output.getvalue()


def test_quoted_audio_path_is_played(session: Session, player: FakePlayer, tmp_path: Path) -> None:
    song = tmp_path / "song.mp3"
    song.write_bytes(b"")
    handle_input(session, f'"{song}"')
    assert player.played == [song.resolve()]


def test_played_song_is_remembered(session: Session, tmp_path: Path) -> None:
    song = tmp_path / "song.mp3"
    song.write_bytes(b"")
    handle_input(session, str(song))
    assert [entry.path for entry in session.library.search("")] == [song.resolve()]
