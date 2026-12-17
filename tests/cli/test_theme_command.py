"""Tests del comando /tema."""
from io import StringIO

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.session import Session
from lyrish.cli.themes.catalog import DEFAULT_THEME, THEMES
from tests.fakes import InMemorySettingsStore, ScriptedPicker


def test_theme_command_changes_theme(session: Session) -> None:
    handle_input(session, "/tema Retro")
    assert session.terminal.theme.name == "retro"


def test_unknown_theme_keeps_current(session: Session, output: StringIO) -> None:
    handle_input(session, "/tema inexistente")
    assert session.terminal.theme == DEFAULT_THEME
    assert "No existe el tema" in output.getvalue()


def test_without_arguments_offers_every_theme(session: Session, picker: ScriptedPicker) -> None:
    handle_input(session, "/tema")
    assert all(theme.name in picker.offered_text() for theme in THEMES)


def test_choice_starts_on_the_active_theme(session: Session, picker: ScriptedPicker) -> None:
    handle_input(session, "/tema matrix")
    handle_input(session, "/tema")
    assert picker.default_indexes == [THEMES.index(session.terminal.theme)]


def test_chosen_theme_is_applied_and_saved(
    session: Session, picker: ScriptedPicker, settings_store: InMemorySettingsStore
) -> None:
    picker.choices.append(THEMES.index(THEMES[2]))
    handle_input(session, "/tema")
    assert session.terminal.theme == THEMES[2]
    assert settings_store.settings.theme == THEMES[2].name


def test_cancelling_the_choice_keeps_the_theme(
    session: Session, settings_store: InMemorySettingsStore
) -> None:
    handle_input(session, "/tema")
    assert session.terminal.theme == DEFAULT_THEME
    assert settings_store.settings.theme is None


def test_changed_theme_is_saved(session: Session, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/tema matrix")
    assert settings_store.settings.theme == "matrix"


def test_unknown_theme_is_not_saved(session: Session, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/tema inexistente")
    assert settings_store.settings.theme is None
