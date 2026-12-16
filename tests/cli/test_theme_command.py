"""Tests del comando /tema."""
from io import StringIO

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from lyrish.cli.themes.catalog import DEFAULT_THEME, THEMES
from tests.fakes import InMemorySettingsStore


def test_theme_command_changes_theme(session: Session) -> None:
    handle_input(session, "/tema Retro")
    assert session.terminal.theme.name == "retro"


def test_unknown_theme_keeps_current(session: Session, output: StringIO) -> None:
    handle_input(session, "/tema inexistente")
    assert session.terminal.theme == DEFAULT_THEME
    assert "No existe el tema" in output.getvalue()


def test_theme_command_without_arguments_lists_themes(session: Session, output: StringIO) -> None:
    handle_input(session, "/tema")
    assert all(theme.name in output.getvalue() for theme in THEMES)
    assert "/tema [nombre]" in output.getvalue()


def test_changed_theme_is_saved(session: Session, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/tema matrix")
    assert settings_store.settings.theme == "matrix"


def test_unknown_theme_is_not_saved(session: Session, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/tema inexistente")
    assert settings_store.settings.theme is None
