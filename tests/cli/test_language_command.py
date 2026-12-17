"""Tests del comando /idioma."""
from io import StringIO

from lyrish.cli.dispatcher import handle_input
from lyrish.cli.languages.catalog import DEFAULT_LANGUAGE, LANGUAGES
from lyrish.cli.languages.english import ENGLISH
from lyrish.cli.session import Session
from tests.fakes import InMemorySettingsStore


def test_language_command_switches_language(session: Session, output: StringIO) -> None:
    handle_input(session, "/idioma en")
    assert session.terminal.language == ENGLISH
    assert "Language switched to English." in output.getvalue()


def test_english_name_of_the_command_works(session: Session) -> None:
    handle_input(session, "/language EN")
    assert session.terminal.language == ENGLISH


def test_messages_follow_the_new_language(session: Session, output: StringIO) -> None:
    handle_input(session, "/idioma en")
    handle_input(session, "/nada-de-nada")
    assert "Unknown command" in output.getvalue()


def test_changed_language_is_saved(session: Session, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/idioma en")
    assert settings_store.settings.language == "en"


def test_unknown_language_keeps_current(session: Session, output: StringIO, settings_store: InMemorySettingsStore) -> None:
    handle_input(session, "/idioma xx")
    assert session.terminal.language == DEFAULT_LANGUAGE
    assert settings_store.settings.language is None
    assert "No existe el idioma" in output.getvalue()


def test_without_arguments_lists_languages(session: Session, output: StringIO) -> None:
    handle_input(session, "/idioma")
    assert all(language.name in output.getvalue() for language in LANGUAGES)
    assert "/idioma [código]" in output.getvalue()
