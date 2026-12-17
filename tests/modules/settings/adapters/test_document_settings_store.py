"""Tests de la configuración guardada en un documento JSON."""
from lyrish.modules.settings.adapters.document_settings_store import DocumentSettingsStore
from lyrish.modules.settings.models import Settings
from tests.fakes import InMemoryDocument


def test_saved_settings_are_loaded_back() -> None:
    store = DocumentSettingsStore(InMemoryDocument())
    store.save(Settings(theme="retro"))
    assert store.load() == Settings(theme="retro")


def test_empty_document_uses_defaults() -> None:
    assert DocumentSettingsStore(InMemoryDocument()).load() == Settings()


def test_ignores_theme_with_wrong_type() -> None:
    assert DocumentSettingsStore(InMemoryDocument({"theme": 7})).load() == Settings()


def test_saved_language_is_loaded_back() -> None:
    store = DocumentSettingsStore(InMemoryDocument())
    store.save(Settings(theme="retro", language="en"))
    assert store.load() == Settings(theme="retro", language="en")


def test_ignores_language_with_wrong_type() -> None:
    assert DocumentSettingsStore(InMemoryDocument({"language": ["en"]})).load() == Settings()
