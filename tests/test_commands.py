from lyrish.cli import commands, ui
from lyrish.cli.session import Session


def test_exit_command_stops_session():
    session = Session()
    commands.handle_input(session, "/salir")
    assert session.running is False


def test_alias_works():
    session = Session()
    commands.handle_input(session, "/q")
    assert session.running is False


def test_theme_command_changes_theme(monkeypatch):
    monkeypatch.setattr(ui, "show_welcome", lambda: None)
    commands.handle_input(Session(), "/tema retro")
    assert ui.current_theme() == "retro"
    commands.handle_input(Session(), "/tema neon")
    assert ui.current_theme() == "neon"


def test_unknown_command_suggests_closest(capsys):
    commands.handle_input(Session(), "/temaa")
    assert "/tema" in capsys.readouterr().out
